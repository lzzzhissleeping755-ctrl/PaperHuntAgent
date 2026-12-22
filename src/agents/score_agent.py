"""Agent 2: PaperScoreAgent — single-paper OA verification and two-stage quality scoring."""

from __future__ import annotations

import json
import logging

from src.agents.base import BaseAgent
from src.config import PipelineConfig
from src.llm_client import LLMClient
from src.schemas import (
    PaperCandidate,
    PaperScoreAccessible,
    PaperScoreInaccessible,
    PaperScoreResult,
)
from src.tools.registry import ToolRegistry

logger = logging.getLogger(__name__)


class PaperScoreAgent(BaseAgent):
    agent_name = "paper_score_agent"

    def __init__(self, config: PipelineConfig, llm: LLMClient, registry: ToolRegistry) -> None:
        super().__init__(config, llm)
        self.registry = registry

    def run(self, paper: PaperCandidate) -> PaperScoreResult:
        user_msg = (
            "Evaluate the following SINGLE paper. Remember to execute Phase 0 "
            "(`search_open_access_papers`) FIRST before scoring, and output ONLY valid JSON.\n\n"
            f"{json.dumps(paper.model_dump(), ensure_ascii=False, indent=2)}"
        )

        logger.info("[Agent 2: PaperScoreAgent] Scoring: %s", paper.title)
        parsed = self._call_and_parse_json(
            user_message=user_msg,
            tools=self.registry.score_agent_tools(),
        )
        if not isinstance(parsed, dict):
            raise ValueError(f"PaperScoreAgent expected JSON object, got {type(parsed).__name__}")

        if (
            parsed.get("access_status") == "restricted_or_missing"
            or parsed.get("scoring_aborted") is True
        ):
            inaccessible = PaperScoreInaccessible.model_validate(parsed)
            if not inaccessible.available_metadata:
                inaccessible.available_metadata = {
                    "title": paper.title,
                    "doi": paper.doi,
                    "authors": paper.authors,
                    "year": paper.year,
                    "venue": paper.venue,
                }
            logger.info("[Agent 2: PaperScoreAgent] Circuit-breaker triggered (inaccessible).")
            return inaccessible

        result = PaperScoreAccessible.model_validate(parsed)
        logger.info(
            "[Agent 2: PaperScoreAgent] Q=%d (base=%d, rel=%.2f, source=%s)",
            result.final_score,
            result.base_scores.base_total,
            result.relevance.coefficient,
            result.access_source,
        )
        return result
