"""Unified multi-provider LLM client with native tool-calling loop.

Supports:
- Google Gemini (`google-genai`)
- OpenAI & OpenAI-compatible endpoints (GPT, DeepSeek, OpenRouter, vLLM, Ollama)
- Anthropic Claude (`anthropic`)
- Built-in deterministic `mock` mode for offline smoke testing
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from typing import Any, Callable

from src.config import PipelineConfig

logger = logging.getLogger(__name__)


@dataclass
class ToolSpec:
    """Provider-agnostic tool definition."""

    name: str
    description: str
    parameters: dict[str, Any]
    handler: Callable[..., Any]


class LLMClient:
    """Runs system + user prompts with iterative tool calling across providers."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config
        self.provider = config.llm_provider
        self.model = config.llm_model

    def run_with_tools(
        self,
        system_prompt: str,
        user_message: str,
        tools: list[ToolSpec] | None = None,
        agent_name: str = "agent",
    ) -> str:
        """Execute a conversation loop with tool calls and return the final text."""
        tools = tools or []
        if self.provider == "mock":
            return self._run_mock(agent_name=agent_name, user_message=user_message, tools=tools)
        if self.provider == "gemini":
            return self._run_gemini(system_prompt, user_message, tools)
        if self.provider == "openai":
            return self._run_openai(system_prompt, user_message, tools)
        if self.provider == "anthropic":
            return self._run_anthropic(system_prompt, user_message, tools)
        raise ValueError(
            f"Unsupported LLM_PROVIDER='{self.provider}'. "
            "Use one of: gemini, openai, anthropic, mock."
        )

    @staticmethod
    def _execute_tool(tool_map: dict[str, ToolSpec], name: str, args: dict[str, Any]) -> str:
        spec = tool_map.get(name)
        if not spec:
            return json.dumps({"error": f"Unknown tool: {name}"}, ensure_ascii=False)
        try:
            logger.info("  [Tool Call] %s(%s)", name, json.dumps(args, ensure_ascii=False)[:180])
            result = spec.handler(**args)
            serialized = json.dumps(result, ensure_ascii=False, default=str)
            if len(serialized) > 28000:
                serialized = serialized[:28000] + '... [TRUNCATED]"}'
            return serialized
        except Exception as exc:
            logger.warning("  [Tool Error] %s failed: %s", name, exc)
            return json.dumps({"error": str(exc)}, ensure_ascii=False)

    def _run_gemini(
        self, system_prompt: str, user_message: str, tools: list[ToolSpec]
    ) -> str:
        from google import genai
        from google.genai import types

        if not self.config.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY is not set in .env or environment.")

        client = genai.Client(api_key=self.config.gemini_api_key)
        tool_map = {t.name: t for t in tools}

        gemini_tools = None
        if tools:
            declarations = [
                types.FunctionDeclaration(
                    name=t.name,
                    description=t.description,
                    parameters_json_schema=t.parameters,
                )
                for t in tools
            ]
            gemini_tools = [types.Tool(function_declarations=declarations)]

        config = types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=self.config.llm_temperature,
            tools=gemini_tools,
        )

        contents: list[Any] = [
            types.Content(role="user", parts=[types.Part.from_text(text=user_message)])
        ]

        for _ in range(self.config.max_tool_rounds):
            response = client.models.generate_content(
                model=self.model,
                contents=contents,
                config=config,
            )
            candidate_content = response.candidates[0].content
            contents.append(candidate_content)

            function_calls = response.function_calls or []
            if not function_calls:
                return response.text or ""

            response_parts = []
            for fc in function_calls:
                args = dict(fc.args) if fc.args else {}
                output_str = self._execute_tool(tool_map, fc.name, args)
                try:
                    output_obj = json.loads(output_str)
                    if not isinstance(output_obj, dict):
                        output_obj = {"result": output_obj}
                except json.JSONDecodeError:
                    output_obj = {"raw_output": output_str}
                response_parts.append(
                    types.Part.from_function_response(name=fc.name, response=output_obj)
                )

            contents.append(types.Content(role="user", parts=response_parts))

        final_resp = client.models.generate_content(
            model=self.model,
            contents=contents
            + [
                types.Content(
                    role="user",
                    parts=[types.Part.from_text(text="Tool call budget reached. Output the final JSON now.")],
                )
            ],
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=self.config.llm_temperature,
            ),
        )
        return final_resp.text or ""

    def _run_openai(
        self, system_prompt: str, user_message: str, tools: list[ToolSpec]
    ) -> str:
        from openai import OpenAI

        if not self.config.openai_api_key:
            raise RuntimeError("OPENAI_API_KEY is not set in .env or environment.")

        client = OpenAI(
            api_key=self.config.openai_api_key,
            base_url=self.config.openai_base_url,
            timeout=self.config.request_timeout,
        )
        tool_map = {t.name: t for t in tools}
        openai_tools = [
            {
                "type": "function",
                "function": {
                    "name": t.name,
                    "description": t.description,
                    "parameters": t.parameters,
                },
            }
            for t in tools
        ] or None

        messages: list[dict[str, Any]] = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ]

        for _ in range(self.config.max_tool_rounds):
            kwargs: dict[str, Any] = {
                "model": self.model,
                "messages": messages,
                "temperature": self.config.llm_temperature,
            }
            if openai_tools:
                kwargs["tools"] = openai_tools

            resp = client.chat.completions.create(**kwargs)
            msg = resp.choices[0].message

            if not msg.tool_calls:
                return msg.content or ""

            messages.append(
                {
                    "role": "assistant",
                    "content": msg.content or "",
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments,
                            },
                        }
                        for tc in msg.tool_calls
                    ],
                }
            )

            for tc in msg.tool_calls:
                try:
                    args = json.loads(tc.function.arguments or "{}")
                except json.JSONDecodeError:
                    args = {}
                output_str = self._execute_tool(tool_map, tc.function.name, args)
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": output_str,
                    }
                )

        messages.append(
            {"role": "user", "content": "Tool call budget reached. Output the final JSON now."}
        )
        final = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=self.config.llm_temperature,
        )
        return final.choices[0].message.content or ""

    def _run_anthropic(
        self, system_prompt: str, user_message: str, tools: list[ToolSpec]
    ) -> str:
        import anthropic

        if not self.config.anthropic_api_key:
            raise RuntimeError("ANTHROPIC_API_KEY is not set in .env or environment.")

        client = anthropic.Anthropic(api_key=self.config.anthropic_api_key)
        tool_map = {t.name: t for t in tools}
        claude_tools = [
            {
                "name": t.name,
                "description": t.description,
                "input_schema": t.parameters,
            }
            for t in tools
        ]

        messages: list[dict[str, Any]] = [{"role": "user", "content": user_message}]

        for _ in range(self.config.max_tool_rounds):
            kwargs: dict[str, Any] = {
                "model": self.model,
                "max_tokens": 4096,
                "temperature": self.config.llm_temperature,
                "system": system_prompt,
                "messages": messages,
            }
            if claude_tools:
                kwargs["tools"] = claude_tools

            resp = client.messages.create(**kwargs)
            messages.append({"role": "assistant", "content": resp.content})

            tool_uses = [b for b in resp.content if getattr(b, "type", None) == "tool_use"]
            if not tool_uses:
                text_blocks = [b.text for b in resp.content if getattr(b, "type", None) == "text"]
                return "\n".join(text_blocks)

            tool_results = []
            for tu in tool_uses:
                output_str = self._execute_tool(tool_map, tu.name, dict(tu.input or {}))
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": tu.id,
                        "content": output_str,
                    }
                )
            messages.append({"role": "user", "content": tool_results})

        messages.append(
            {"role": "user", "content": "Tool call budget reached. Output the final JSON now."}
        )
        final = client.messages.create(
            model=self.model,
            max_tokens=4096,
            temperature=self.config.llm_temperature,
            system=system_prompt,
            messages=messages,
        )
        return "\n".join(b.text for b in final.content if getattr(b, "type", None) == "text")

    @staticmethod
    def _run_mock(agent_name: str, user_message: str, tools: list[ToolSpec]) -> str:
        if agent_name == "paper_search_agent":
            return json.dumps(
                [
                    {
                        "title": "AlphaAgent: LLM-Driven Multi-Agent Framework for Formulaic Alpha Mining",
                        "doi": "10.48550/arXiv.2502.16789",
                        "authors": ["Alice Chen", "Bob Zhang"],
                        "year": 2025,
                        "venue": "arXiv / KDD",
                        "abstract_snippet": "We propose AlphaAgent, a multi-agent system with idea, factor, and evaluation agents for autonomous alpha mining with walk-forward validation.",
                        "discovery_method": "semantic_search",
                        "github_repo": "mock://repo/AlphaAgent",
                    },
                    {
                        "title": "RD-Agent-Quant: Co-Evolving Factors and Models via Multi-Agent Loops",
                        "doi": "10.48550/arXiv.2505.15155",
                        "authors": ["Carol Li", "David Wang"],
                        "year": 2025,
                        "venue": "arXiv",
                        "abstract_snippet": "RD-Agent-Quant automates factor-model co-optimization using specialized research and development agents evaluated on CSI300 and US ETFs.",
                        "discovery_method": "github_ecosystem",
                        "github_repo": "mock://repo/RD-Agent",
                    },
                    {
                        "title": "Paywalled Multi-Agent Trading Study Without Open Preprint",
                        "doi": "10.9999/paywalled.2025.001",
                        "authors": ["Eve Smith"],
                        "year": 2025,
                        "venue": "Journal of Finance",
                        "abstract_snippet": "A proprietary multi-agent trading architecture tested on institutional equity portfolios.",
                        "discovery_method": "semantic_search",
                        "github_repo": None,
                    },
                ],
                ensure_ascii=False,
            )

        if agent_name == "paper_score_agent":
            if "Paywalled" in user_message:
                return json.dumps(
                    {
                        "access_status": "restricted_or_missing",
                        "scoring_aborted": True,
                        "available_metadata": {
                            "title": "Paywalled Multi-Agent Trading Study Without Open Preprint",
                            "doi": "10.9999/paywalled.2025.001",
                            "authors": ["Eve Smith"],
                            "year": 2025,
                            "venue": "Journal of Finance",
                        },
                        "missing_critical_info": [
                            "No Open Access PDF found via arXiv, Unpaywall, CORE, or Semantic Scholar."
                        ],
                        "fallback_action": "Obtain PDF manually via institutional subscription.",
                    },
                    ensure_ascii=False,
                )

            if "RD-Agent" in user_message:
                return json.dumps(
                    {
                        "access_status": "accessible",
                        "access_source": "arXiv",
                        "base_scores": {
                            "A": 12,
                            "B": 25,
                            "C": 20,
                            "D": 15,
                            "E": 15,
                            "base_total": 87,
                        },
                        "relevance": {
                            "coefficient": 1.0,
                            "reason": "Multi-agent factor-model co-evolution directly targeting quantitative alpha mining.",
                        },
                        "final_score": 87,
                        "top_strength": "Full open-source Qlib-integrated codebase with strong community adoption.",
                        "top_weakness": "Preprint status and high LLM token cost during multi-round evolution.",
                    },
                    ensure_ascii=False,
                )

            return json.dumps(
                {
                    "access_status": "accessible",
                    "access_source": "arXiv",
                    "base_scores": {
                        "A": 20,
                        "B": 20,
                        "C": 16,
                        "D": 10,
                        "E": 10,
                        "base_total": 76,
                    },
                    "relevance": {
                        "coefficient": 1.0,
                        "reason": "Dedicated multi-agent framework for formulaic alpha factor generation.",
                    },
                    "final_score": 76,
                    "top_strength": "Clear AST-regularized factor originality control across multiple agents.",
                    "top_weakness": "Transaction cost sensitivity analysis is limited.",
                },
                ensure_ascii=False,
            )

        if agent_name == "evaluation_agent":
            payload = {}
            try:
                payload = json.loads(user_message)
            except json.JSONDecodeError:
                pass
            title = payload.get("title", "Unknown Paper")
            q_score = int(payload.get("quality_score", 80))
            repo = payload.get("github_repo")
            is_rd = "RD-Agent" in title
            return json.dumps(
                {
                    "paper_title": title,
                    "repo_status": "found" if repo else "not_found",
                    "repo_url": repo,
                    "quality_score": q_score,
                    "feasibility_score": 88 if is_rd else 78,
                    "audit_dimensions": [
                        {
                            "dimension": "System Design & Prompt Transparency",
                            "conclusion": "All agent roles and prompt templates are explicitly published in prompts/.",
                            "evidence_chain": [
                                {
                                    "source": "Paper PDF",
                                    "location": "Page 4, Figure 2",
                                    "snippet": "Factor Proposer -> Evaluator -> Feedback Loop architecture.",
                                },
                                {
                                    "source": "GitHub Repo",
                                    "location": "README.md, Lines 25-42",
                                    "snippet": "Multi-agent workflow with configurable prompt YAML files.",
                                },
                            ],
                        },
                        {
                            "dimension": "Engineering & Environment Viability",
                            "conclusion": "Modern Python 3.10+ dependencies with Dockerfile and pinned requirements.",
                            "evidence_chain": [
                                {
                                    "source": "GitHub Repo",
                                    "location": "pyproject.toml, Lines 1-20",
                                    "snippet": "requires-python >= 3.10, pydantic, qlib.",
                                }
                            ],
                        },
                        {
                            "dimension": "Control Flow & Hidden Black-boxes",
                            "conclusion": "Max iterations and temperature are exposed in config; sliding window memory is documented.",
                            "evidence_chain": [
                                {
                                    "source": "Paper PDF",
                                    "location": "Page 7, Implementation Details",
                                    "snippet": "temperature=0.3, max_rounds=10, top-k memory retention.",
                                }
                            ],
                        },
                        {
                            "dimension": "Evaluation Replicability",
                            "conclusion": "Uses standard IC, ICIR, Annualized Return, Sharpe, and MaxDD against Buy&Hold and LightGBM.",
                            "evidence_chain": [
                                {
                                    "source": "Paper PDF",
                                    "location": "Page 8, Table 2",
                                    "snippet": "Metrics: IC, ICIR, AR, IR, MaxDD compared with Alpha158.",
                                }
                            ],
                        },
                        {
                            "dimension": "Domain Adaptation Effort",
                            "conclusion": "Data loader is cleanly decoupled; ETF OHLCV integration requires minimal edits.",
                            "evidence_chain": [
                                {
                                    "source": "GitHub Repo",
                                    "location": "src/data_loader.py, Lines 10-28",
                                    "snippet": "load_market_data(path) returns standard OHLCV MultiIndex DataFrame.",
                                }
                            ],
                        },
                    ],
                    "critical_blockers": [],
                    "adaptation_effort_estimate": "Low (1-2 hours, adapt data_loader.py to local ETF CSV/Parquet)",
                },
                ensure_ascii=False,
            )

        return "{}"
