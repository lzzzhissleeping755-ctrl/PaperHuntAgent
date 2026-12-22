"""Agent 1: PaperSearchAgent — literature retrieval and lightweight heuristic screening."""

from __future__ import annotations

import json
import logging

from src.agents.base import BaseAgent
from src.config import PipelineConfig
from src.llm_client import LLMClient
from src.schemas import PaperCandidate, PipelineInput
from src.tools.registry import ToolRegistry

logger = logging.getLogger(__name__)


class PaperSearchAgent(BaseAgent):
    agent_name = "paper_search_agent"

    def __init__(self, config: PipelineConfig, llm: LLMClient, registry: ToolRegistry) -> None:
        super().__init__(config, llm)
        self.registry = registry

    def run(self, pipeline_input: PipelineInput) -> list[PaperCandidate]:
        payload = {
            "user_query": pipeline_input.user_query,
            "seed_paper": (
                pipeline_input.seed_paper.model_dump() if pipeline_input.seed_paper else None
            ),
            "target_count": pipeline_input.max_papers,
        }
        user_msg = (
            "Please retrieve and screen candidate papers for the following research input. "
            "Use the available search tools and output ONLY the final JSON array.\n\n"
            f"{json.dumps(payload, ensure_ascii=False, indent=2)}"
        )

        logger.info("[Agent 1: PaperSearchAgent] Searching for: %s", pipeline_input.user_query)
        parsed = self._call_and_parse_json(
            user_message=user_msg,
            tools=self.registry.search_agent_tools(),
        )

        if isinstance(parsed, dict) and "papers" in parsed:
            parsed = parsed["papers"]
        if not isinstance(parsed, list):
            raise ValueError(f"PaperSearchAgent expected JSON list, got {type(parsed).__name__}")

        candidates: list[PaperCandidate] = []
        seen_titles: set[str] = set()
        for item in parsed:
            if not isinstance(item, dict) or not item.get("title"):
                continue
            title_key = item["title"].strip().lower()
            if title_key in seen_titles:
                continue
            seen_titles.add(title_key)
            candidates.append(PaperCandidate.model_validate(item))
            if len(candidates) >= pipeline_input.max_papers:
                break

        logger.info("[Agent 1: PaperSearchAgent] Returned %d candidate papers.", len(candidates))
        return candidates
