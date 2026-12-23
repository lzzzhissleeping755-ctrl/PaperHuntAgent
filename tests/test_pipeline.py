"""Offline end-to-end and unit tests for Paper Research Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

from optimize_weights import fit_combined_weights
from pipeline import compute_combined_score, run_pipeline
from record_feedback import append_feedback
from src.agents.evaluation_agent import EvaluationAgent
from src.config import PipelineConfig
from src.llm_client import LLMClient
from src.schemas import EvaluationReport, PaperCandidate, PaperScoreAccessible, PipelineInput
from src.tools.academic import AcademicTools
from src.tools.registry import ToolRegistry
from src.tools.report_reader import ReportReaderTools


def _make_isolated_config(tmp_path: Path, project_root: Path) -> PipelineConfig:
    tmp_logs = tmp_path / "logs"
    tmp_outputs = tmp_path / "outputs"
    tmp_logs.mkdir(exist_ok=True)
    tmp_outputs.mkdir(exist_ok=True)
    (tmp_outputs / "cache").mkdir(exist_ok=True)

    class IsolatedConfig(PipelineConfig):
        @property
        def logs_dir(self) -> Path:
            return tmp_logs

        @property
        def outputs_dir(self) -> Path:
            return tmp_outputs

    return IsolatedConfig(
        llm_provider="mock",
        llm_model="mock-v1",
        prompt_lang="zh",
        project_root=project_root,
    )


def test_e2e_mock_pipeline_and_persistent_logs(tmp_path: Path) -> None:
    """Verify full 3-stage pipeline in search mode, cost/lookahead fields, and persistent run logs."""
    project_root = Path(__file__).resolve().parent.parent
    iso_cfg = _make_isolated_config(tmp_path, project_root)

    inp = PipelineInput(
        mode="search",
        user_query="Multi-agent AI system for alpha factor mining",
        max_papers=5,
    )
    report = run_pipeline(inp, iso_cfg, use_cache=True)

    assert report.mode == "search"
    assert len(report.ranking) == 2
    assert len(report.inaccessible) == 1
    assert report.inaccessible[0]["scoring_aborted"] is True

    r1, r2 = report.ranking[0], report.ranking[1]
    assert r1.combined_score >= r2.combined_score
    assert r1.title.startswith("RD-Agent-Quant")
    assert r1.quality_score == 87
    assert r1.feasibility_score == 88
    assert r1.combined_score == round(0.5 * 87 + 0.5 * 88)
    assert r1.reproduction_cost_estimate
    assert r1.lookahead_bias_risk

    # Verify persistent run log (.log) & structured trace (.jsonl)
    assert report.log_file and report.trace_file
    run_log_file = iso_cfg.logs_dir / "runs" / f"{report.run_id}.log"
    trace_file = iso_cfg.logs_dir / "runs" / f"{report.run_id}_trace.jsonl"
    assert run_log_file.exists() and run_log_file.stat().st_size > 0
    assert trace_file.exists()
    trace_rows = [
        json.loads(line)
        for line in trace_file.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(trace_rows) >= 5  # 1 search + 3 score + 2 eval
    assert all("agent_name" in row and "latency_ms" in row for row in trace_rows)

    md_text = (iso_cfg.outputs_dir / "latest_report.md").read_text(encoding="utf-8")
    assert "Reproduction Cost" in md_text
    assert "Look-ahead Bias Risk" in md_text

    log_lines = [
        json.loads(line)
        for line in (iso_cfg.logs_dir / "run_log.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(log_lines) == 2

    fb_path = iso_cfg.logs_dir / "feedback.jsonl"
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


def test_report_mode_unusable_gate_and_strict_2024_filter(tmp_path: Path) -> None:
    """Verify report mode excludes closed-source items with no GitHub/prompts as unusable and drops 2023 papers."""
    project_root = Path(__file__).resolve().parent.parent
    iso_cfg = _make_isolated_config(tmp_path, project_root)

    inp = PipelineInput(
        mode="report",
        report_paths=["reports/quant_agents_2025.pdf"],
        max_papers=5,
    )
    report = run_pipeline(inp, iso_cfg, use_cache=False)

    assert report.mode == "report"
    assert len(report.ranking) == 2
    assert len(report.inaccessible) == 1
    assert "Report Self" in report.inaccessible[0]["available_metadata"]["title"]
    titles = [r.title for r in report.ranking]
    assert not any("2023" in t for t in titles)
    assert all(r.source_report == "quant_agents_2025.pdf" for r in report.ranking)


def test_hybrid_mode_dedup_and_cap(tmp_path: Path) -> None:
    """Verify hybrid mode prioritizes report items, deduplicates RD-Agent-Quant, and respects max_papers."""
    project_root = Path(__file__).resolve().parent.parent
    iso_cfg = _make_isolated_config(tmp_path, project_root)

    inp = PipelineInput(
        mode="hybrid",
        user_query="Multi-agent alpha mining",
        report_paths=["reports/quant_agents_2025.pdf"],
        max_papers=4,
    )
    report = run_pipeline(inp, iso_cfg, use_cache=False)

    assert report.mode == "hybrid"
    assert len(report.ranking) == 3
    assert len(report.inaccessible) == 1
    titles = [r.title for r in report.ranking]
    assert len(titles) == len(set(titles))
    assert any("QuantAgent" in t for t in titles)
    assert any("AlphaAgent" in t for t in titles)


def test_blind_evaluation_omits_quality_score_from_llm_input(tmp_path: Path) -> None:
    """Verify EvaluationAgent does NOT leak quality_score into the LLM prompt payload, then injects it after."""
    project_root = Path(__file__).resolve().parent.parent
    iso_cfg = _make_isolated_config(tmp_path, project_root)
    captured: list[str] = []

    class SpyLLM(LLMClient):
        def run_with_tools(self, system_prompt, user_message, tools=None, agent_name="agent"):
            captured.append(user_message)
            return super().run_with_tools(system_prompt, user_message, tools=tools, agent_name=agent_name)

    agent = EvaluationAgent(iso_cfg, SpyLLM(iso_cfg), ToolRegistry(iso_cfg))
    paper = PaperCandidate(
        title="RD-Agent-Quant: Co-Evolving Factors and Models via Multi-Agent Loops",
        github_repo="mock://repo/RD-Agent",
    )
    res = agent.run(paper=paper, quality_score=91)
    assert len(captured) == 1
    assert "quality_score" not in captured[0]
    assert res.quality_score == 91
    assert res.usability_status == "usable"


def test_long_pdf_appendix_section_index_and_targeted_paging(tmp_path: Path) -> None:
    """Verify AcademicTools indexes late Appendix/Prompt pages beyond page 12 and supports start_page/end_page."""
    project_root = Path(__file__).resolve().parent.parent
    iso_cfg = _make_isolated_config(tmp_path, project_root)

    chunks = [(f"Page {i} standard methodology and market background. ").ljust(3000, "x") for i in range(1, 14)]
    chunks.append(
        "Appendix B: Full System Prompt Template and Hyperparameter Table. "
        + ("y" * 2800)
    )
    sample = tmp_path / "long_paper.md"
    sample.write_text("".join(chunks), encoding="utf-8")

    academic = AcademicTools(iso_cfg)
    oa = academic.search_open_access_papers(title="Long Paper", local_file_path=str(sample))
    assert oa["status"] == "found"

    sec = academic.fetch_paper_sections(local_file_path=str(sample))
    assert sec["status"] == "ok"
    assert sec["total_pages_extracted"] >= 14
    assert 14 in sec["section_index"]["appendix_pages"]
    assert 14 in sec["section_index"]["prompt_pages"]
    assert any(p["page"] == 14 for p in sec["pages"])

    targeted = academic.fetch_paper_sections(local_file_path=str(sample), start_page=14, end_page=14)
    assert len(targeted["pages"]) == 1
    assert targeted["pages"][0]["page"] == 14
    assert "System Prompt Template" in targeted["pages"][0]["text"]


def test_report_reader_tools(tmp_path: Path) -> None:
    """Verify ReportReaderTools structure scan, keyword search, and page reading."""
    sample = tmp_path / "sample_report.md"
    sample.write_text(
        "# Quant AI Agents Report\n\n"
        "Section 2: Multi-Agent Alpha Mining frameworks such as RD-Agent-Quant [1].\n\n"
        "References\n[1] RD-Agent-Quant (2025)\n",
        encoding="utf-8",
    )
    reader = ReportReaderTools(project_root=tmp_path)
    struct = reader.inspect_report_structure(str(sample))
    assert struct["total_pages"] == 1
    assert 1 in struct["detected_reference_pages"]

    hits = reader.search_report_text(str(sample), "Alpha Mining, RD-Agent")
    assert hits["hit_count"] >= 2

    pages = reader.read_report_pages(str(sample), 1, 1)
    assert len(pages["pages"]) == 1
    assert "References" in pages["pages"][0]["text"]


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
            "usability_status": "unusable",
            "repo_status": "not_found",
            "repo_url": None,
            "quality_score": 61,
            "overall_feasibility_score": 0,
            "audit_dimensions": [],
            "critical_blockers": ["No repo found"],
            "adaptation_effort_estimate": "N/A",
            "reproduction_cost_estimate": "N/A",
            "lookahead_bias_risk": "Unverifiable",
        }
    )
    assert ev.feasibility_score == 0
    assert ev.usability_status == "unusable"
    assert (
        compute_combined_score(
            61, 55, {"combined_weights": {"quality_score": 0.5, "feasibility_score": 0.5}}
        )
        == 58
    )
