"""BaseAgent: prompt loader, tool execution wrapper, and strict JSON parser."""

from __future__ import annotations

import json
import logging
import re
from typing import Any

from src.config import PipelineConfig
from src.llm_client import LLMClient, ToolSpec

logger = logging.getLogger(__name__)

CODE_FENCE_RE = re.compile(r"```(?:json)?\s*([\s\S]*?)```", re.IGNORECASE)


class BaseAgent:
    """Shared execution base for PaperSearchAgent, PaperScoreAgent, EvaluationAgent."""

    agent_name: str = "base_agent"

    def __init__(self, config: PipelineConfig, llm: LLMClient) -> None:
        self.config = config
        self.llm = llm
        self.system_prompt = self._load_prompt()

    def _load_prompt(self) -> str:
        prompt_path = self.config.prompts_dir / f"{self.agent_name}_{self.config.prompt_lang}.md"
        if not prompt_path.exists():
            fallback = self.config.prompts_dir / f"{self.agent_name}_en.md"
            if fallback.exists():
                prompt_path = fallback
            else:
                raise FileNotFoundError(f"Prompt file not found: {prompt_path}")
        return prompt_path.read_text(encoding="utf-8")

    def _call_and_parse_json(self, user_message: str, tools: list[ToolSpec]) -> Any:
        raw = self.llm.run_with_tools(
            system_prompt=self.system_prompt,
            user_message=user_message,
            tools=tools,
            agent_name=self.agent_name,
        )
        try:
            return self._extract_json(raw)
        except ValueError as first_err:
            logger.warning(
                "[%s] JSON parse failed (%s); attempting 1-shot JSON repair.",
                self.agent_name,
                first_err,
            )
            repair_prompt = (
                "Your previous response was not valid JSON. Return ONLY the valid JSON object "
                "or array matching the required schema, with no extra text or commentary.\n\n"
                f"Previous output:\n{raw[:6000]}"
            )
            repaired = self.llm.run_with_tools(
                system_prompt="You are a strict JSON formatter. Output ONLY valid JSON.",
                user_message=repair_prompt,
                tools=[],
                agent_name=self.agent_name,
            )
            return self._extract_json(repaired)

    @staticmethod
    def _extract_json(text: str) -> Any:
        cleaned = (text or "").strip()
        if not cleaned:
            raise ValueError("Empty LLM response")

        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            pass

        for match in CODE_FENCE_RE.finditer(cleaned):
            candidate = match.group(1).strip()
            try:
                return json.loads(candidate)
            except json.JSONDecodeError:
                continue

        for open_ch, close_ch in (("[", "]"), ("{", "}")):
            start = cleaned.find(open_ch)
            end = cleaned.rfind(close_ch)
            if start != -1 and end > start:
                try:
                    return json.loads(cleaned[start : end + 1])
                except json.JSONDecodeError:
                    continue

        raise ValueError(f"Could not extract valid JSON from response: {cleaned[:240]!r}")
