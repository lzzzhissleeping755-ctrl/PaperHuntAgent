"""Agent 3: EvaluationAgent — blind single-paper dual-source reproducibility feasibility auditor."""

from __future__ import annotations

import json
import logging

from src.agents.base import BaseAgent
from src.config import PipelineConfig
from src.llm_client import LLMClient
from src.schemas import EvaluationReport, PaperCandidate
from src.tools.registry import ToolRegistry

logger = logging.getLogger(__name__)


class EvaluationAgent(BaseAgent):
    agent_name = "evaluation_agent"

    def __init__(self, config: PipelineConfig, llm: LLMClient, registry: ToolRegistry) -> None:
        super().__init__(config, llm)
        self.registry = registry

    def run(self, paper: PaperCandidate, quality_score: int) -> EvaluationReport:
        # Blind evaluation: intentionally omit quality_score from the LLM prompt payload
        # to eliminate anchoring bias; inject quality_score only after Agent 3 finishes.
        payload = {
            "title": paper.title,
            "doi": paper.doi,
            "authors": paper.authors,
            "year": paper.year,
            "venue": paper.venue,
            "abstract_snippet": paper.abstract_snippet,
            "github_repo": paper.github_repo,
            "pdf_url": paper.pdf_url,
            "local_file_path": paper.local_file_path,
            "discovery_method": paper.discovery_method,
        }
        user_msg = json.dumps(payload, ensure_ascii=False, indent=2)

        logger.info(
            "[Agent 3: EvaluationAgent] Auditing feasibility (blind to Q): %s",
            paper.title,
        )
        parsed = self._call_and_parse_json(
            user_message=user_msg,
            tools=self.registry.evaluation_agent_tools(),
        )
        if not isinstance(parsed, dict):
            raise ValueError(f"EvaluationAgent expected JSON object, got {type(parsed).__name__}")

        parsed["quality_score"] = int(quality_score)
        if not parsed.get("paper_title"):
            parsed["paper_title"] = paper.title

        report = EvaluationReport.model_validate(parsed)
        logger.info(
            "[Agent 3: EvaluationAgent] usability=%s, F=%d, repo_status=%s, blockers=%d",
            report.usability_status,
            report.feasibility_score,
            report.repo_status,
            len(report.critical_blockers),
        )
        return report
