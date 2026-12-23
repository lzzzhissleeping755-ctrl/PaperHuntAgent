"""Agent 1B: ReportExtractAgent — extract 2024+ Alpha Mining papers (and substantive report_self) from local reports."""

from __future__ import annotations

import json
import logging
from pathlib import Path

from src.agents.base import BaseAgent
from src.config import PipelineConfig
from src.llm_client import LLMClient
from src.schemas import PaperCandidate, PipelineInput
from src.tools.registry import ToolRegistry

logger = logging.getLogger(__name__)


class ReportExtractAgent(BaseAgent):
    agent_name = "report_extract_agent"

    def __init__(self, config: PipelineConfig, llm: LLMClient, registry: ToolRegistry) -> None:
        super().__init__(config, llm)
        self.registry = registry

    def run(self, pipeline_input: PipelineInput) -> list[PaperCandidate]:
        if not pipeline_input.report_paths:
            raise ValueError("ReportExtractAgent requires at least one path in `report_paths`.")

        candidates: list[PaperCandidate] = []
        seen_keys: set[str] = set()

        for report_path in pipeline_input.report_paths:
            report_name = Path(report_path).name
            payload = {
                "user_query": pipeline_input.user_query,
                "report_path": report_path,
                "min_year": 2024,
                "target_count": pipeline_input.max_papers,
            }
            user_msg = (
                "Analyze the following local research report. Check: (0) whether the report ITSELF "
                "details/applies a Multi-Agent alpha mining system (emit as `report_self` with "
                "`local_file_path`), (1) papers mentioned in the body, and (2) relevant papers in "
                "References (strictly year >= 2024). Enrich external papers via "
                "`search_semantic_scholar`, then output ONLY the final JSON array.\n\n"
                f"{json.dumps(payload, ensure_ascii=False, indent=2)}"
            )

            logger.info("[Agent 1B: ReportExtractAgent] Extracting from report: %s", report_name)
            parsed = self._call_and_parse_json(
                user_message=user_msg,
                tools=self.registry.report_extract_agent_tools(),
            )

            if isinstance(parsed, dict) and "papers" in parsed:
                parsed = parsed["papers"]
            if not isinstance(parsed, list):
                raise ValueError(
                    f"ReportExtractAgent expected JSON list, got {type(parsed).__name__}"
                )

            for item in parsed:
                if not isinstance(item, dict) or not item.get("title"):
                    continue
                year = item.get("year")
                if isinstance(year, int) and year < 2024:
                    logger.info(
                        "  [Year Filter] Skipping pre-2024 item from report: %s (%d)",
                        item.get("title"),
                        year,
                    )
                    continue

                item.setdefault("source_report", report_name)
                if not item.get("discovery_method"):
                    item["discovery_method"] = "report_body"
                if item.get("discovery_method") == "report_self" and not item.get("local_file_path"):
                    item["local_file_path"] = report_path

                candidate = PaperCandidate.model_validate(item)
                dedup_key = (candidate.doi or candidate.title).strip().lower()
                title_key = candidate.title.strip().lower()
                if dedup_key in seen_keys or title_key in seen_keys:
                    continue
                seen_keys.add(dedup_key)
                seen_keys.add(title_key)
                candidates.append(candidate)

                if len(candidates) >= pipeline_input.max_papers:
                    break

            if len(candidates) >= pipeline_input.max_papers:
                break

        logger.info(
            "[Agent 1B: ReportExtractAgent] Extracted %d qualifying (2024+) candidate items.",
            len(candidates),
        )
        return candidates
