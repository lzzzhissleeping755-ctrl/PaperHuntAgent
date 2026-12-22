"""Offline end-to-end and unit tests for Paper Research Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

from optimize_weights import fit_combined_weights
from pipeline import compute_combined_score, run_pipeline
from record_feedback import append_feedback
from src.config import PipelineConfig
from src.schemas import EvaluationReport, PaperScoreAccessible, PipelineInput


def test_e2e_mock_pipeline(tmp_path: Path) -> None:
    """Verify full 3-stage pipeline: Search -> Score (incl. OA circuit-breaker) -> Eval -> Rank -> Logs."""
    project_root = Path(__file__).resolve().parent.parent
    tmp_logs = tmp_path / "logs"
    tmp_outputs = tmp_path / "outputs"
    tmp_logs.mkdir()
    tmp_outputs.mkdir()
    (tmp_outputs / "cache").mkdir()

    class IsolatedConfig(PipelineConfig):
        @property
        def logs_dir(self) -> Path:
            return tmp_logs

        @property
        def outputs_dir(self) -> Path:
            return tmp_outputs

    iso_cfg = IsolatedConfig(
        llm_provider="mock",
        llm_model="mock-v1",
        prompt_lang="zh",
        project_root=project_root,
    )

    inp = PipelineInput(
        user_query="Multi-agent AI system for alpha factor mining",
        max_papers=5,
    )
    report = run_pipeline(inp, iso_cfg, use_cache=True)

    assert len(report.ranking) == 2
    assert len(report.inaccessible) == 1
    assert report.inaccessible[0]["scoring_aborted"] is True

    r1, r2 = report.ranking[0], report.ranking[1]
    assert r1.combined_score >= r2.combined_score
    assert r1.title.startswith("RD-Agent-Quant")
    assert r1.quality_score == 87
    assert r1.feasibility_score == 88
    assert r1.combined_score == round(0.5 * 87 + 0.5 * 88)

    assert (tmp_outputs / "final_report.json").exists()
    assert (tmp_outputs / "latest_report.md").exists()
    assert (tmp_logs / "run_log.jsonl").exists()

    log_lines = [
        json.loads(line)
        for line in (tmp_logs / "run_log.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(log_lines) == 2
    assert 0.0 <= log_lines[0]["normalized_features"]["A"] <= 1.0
    assert log_lines[0]["normalized_features"]["Q"] == 0.87

    fb_path = tmp_logs / "feedback.jsonl"
    append_feedback(
        feedback_path=fb_path,
        winner=r1.title,
        loser=r2.title,
        reason="Stronger open-source Qlib integration",
        run_id=report.run_id,
    )
    fb_rows = [json.loads(l) for l in fb_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    wq, wf, matched = fit_combined_weights(log_lines, fb_rows, prior_wq=0.5)
    assert matched == 1
    assert abs((wq + wf) - 1.0) < 1e-6


def test_schema_score_recalculation_and_alias() -> None:
    """Verify Pydantic enforces base_total/final_score math and overall_feasibility_score alias."""
    score = PaperScoreAccessible.model_validate(
        {
            "access_status": "accessible",
            "access_source": "arXiv",
            "base_scores": {"A": 20, "B": 20, "C": 16, "D": 10, "E": 10, "base_total": 999},
            "relevance": {"coefficient": 0.8, "reason": "Single-agent alpha mining"},
            "final_score": 0,
            "top_strength": "Good backtest",
            "top_weakness": "Limited code",
        }
    )
    assert score.base_scores.base_total == 76
    assert score.final_score == round(76 * 0.8)

    ev = EvaluationReport.model_validate(
        {
            "paper_title": "Test Paper",
            "repo_status": "not_found",
            "repo_url": None,
            "quality_score": 61,
            "overall_feasibility_score": 55,
            "audit_dimensions": [],
            "critical_blockers": ["No repo found"],
            "adaptation_effort_estimate": "High",
        }
    )
    assert ev.feasibility_score == 55
    assert compute_combined_score(61, 55, {"combined_weights": {"quality_score": 0.5, "feasibility_score": 0.5}}) == 58
