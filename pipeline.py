#!/usr/bin/env python3
"""Orchestrator (non-Agent) for Paper Research Pipeline.

Supports 3 Stage-1 ingestion modes:
  - `search`: PaperSearchAgent (academic API + citation graph + GitHub ecosystem)
  - `report`: ReportExtractAgent (local PDF research report itself + body + references)
  - `hybrid`: ReportExtractAgent first (priority quota), then PaperSearchAgent to fill
              remaining slots up to `max_papers` with DOI/title deduplication.

Downstream Stage 2 (PaperScoreAgent) & Stage 3 (EvaluationAgent) remain unified,
with persistent human-readable run logs (`logs/runs/<run_id>.log`) and structured
agent/tool execution traces (`logs/runs/<run_id>_trace.jsonl`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.agents import (
    EvaluationAgent,
    PaperSearchAgent,
    PaperScoreAgent,
    ReportExtractAgent,
)
from src.config import PipelineConfig, load_config
from src.llm_client import LLMClient
from src.schemas import (
    EvaluationReport,
    FinalReport,
    PaperCandidate,
    PaperScoreAccessible,
    PaperScoreInaccessible,
    PipelineInput,
    RankingEntry,
    RunLogRecord,
    SeedPaper,
)
from src.tools.registry import ToolRegistry

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("pipeline")


def load_weights(weights_path: Path) -> dict[str, Any]:
    """Load current ranking weights and version from weights.json."""
    if not weights_path.exists():
        return {
            "version": "v1",
            "combined_weights": {"quality_score": 0.5, "feasibility_score": 0.5},
        }
    return json.loads(weights_path.read_text(encoding="utf-8"))


def compute_combined_score(
    quality_score: int, feasibility_score: int, weights: dict[str, Any]
) -> int:
    cw = weights.get("combined_weights", {})
    w_q = float(cw.get("quality_score", 0.5))
    w_f = float(cw.get("feasibility_score", 0.5))
    total_w = w_q + w_f
    if total_w <= 0:
        w_q, w_f = 0.5, 0.5
    else:
        w_q, w_f = w_q / total_w, w_f / total_w
    return int(min(100, max(0, round(w_q * quality_score + w_f * feasibility_score))))


def _cache_key(paper: PaperCandidate) -> str:
    raw = (paper.doi or paper.title).strip().lower()
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def _deduplicate_and_cap(
    primary: list[PaperCandidate],
    secondary: list[PaperCandidate],
    max_papers: int,
) -> list[PaperCandidate]:
    """Merge primary (report) + secondary (search) candidates with DOI/title dedup and total cap."""
    merged: list[PaperCandidate] = []
    seen_dois: set[str] = set()
    seen_titles: set[str] = set()

    for paper in [*primary, *secondary]:
        doi_key = (paper.doi or "").strip().lower()
        title_key = paper.title.strip().lower()
        if (doi_key and doi_key in seen_dois) or title_key in seen_titles:
            continue
        if doi_key:
            seen_dois.add(doi_key)
        seen_titles.add(title_key)
        merged.append(paper)
        if len(merged) >= max_papers:
            break

    return merged


def _display_path(path: Path, project_root: Path) -> str:
    try:
        return str(path.resolve().relative_to(project_root.resolve()))
    except ValueError:
        return str(path)


def _render_markdown_report(report: FinalReport) -> str:
    """Generate a clean human-readable Markdown summary for Antigravity / GitHub."""
    lines = [
        f"# Paper Research Pipeline Report (`{report.run_id}`)",
        "",
        f"- **Created At (UTC)**: {report.created_at}",
        f"- **Mode**: `{report.mode}`",
        f"- **Query**: {report.user_query}",
    ]
    if report.report_paths:
        lines.append(f"- **Input Reports**: {', '.join(report.report_paths)}")
    if report.log_file:
        lines.append(f"- **Run Log**: `{report.log_file}`")
    if report.trace_file:
        lines.append(f"- **Agent Trace**: `{report.trace_file}`")
    lines.extend(
        [
            f"- **Weights Version**: `{report.weights_version}` "
            f"(Q={report.weights_used['quality_score']:.2f}, F={report.weights_used['feasibility_score']:.2f})",
            f"- **Summary**: {report.summary}",
            "",
            "## Final Ranking",
            "",
            "| Rank | Title | Year | Source | Q | F | Combined | Repo |",
            "|---:|---|---:|---|---:|---:|---:|---|",
        ]
    )
    for r in report.ranking:
        repo_cell = f"[GitHub]({r.repo_url})" if r.repo_url else r.repo_status
        src_cell = (
            f"{r.discovery_method} ({r.source_report})"
            if r.source_report
            else (r.discovery_method or "search")
        )
        lines.append(
            f"| {r.rank} | {r.title} | {r.year or '-'} | {src_cell} | {r.quality_score} | "
            f"{r.feasibility_score} | **{r.combined_score}** | {repo_cell} |"
        )

    if report.inaccessible:
        lines.extend(["", "## Inaccessible / Unusable Papers (Circuit-Breaker)", ""])
        for item in report.inaccessible:
            meta = item.get("available_metadata", {})
            lines.append(
                f"- **{meta.get('title', 'Unknown')}** (DOI: `{meta.get('doi')}`) — "
                f"{item.get('fallback_action', 'Manual access required')}"
            )

    lines.extend(["", "## Per-Paper Feasibility Audit Details", ""])
    for rep in report.reports:
        lines.append(
            f"### {rep['paper_title']} (Q={rep['quality_score']}, F={rep['feasibility_score']})"
        )
        lines.append(f"- **Repo**: `{rep['repo_status']}` {rep.get('repo_url') or ''}")
        lines.append(f"- **Adaptation Effort**: {rep.get('adaptation_effort_estimate', '-')}")
        lines.append(
            f"- **Reproduction Cost (API / Compute)**: {rep.get('reproduction_cost_estimate') or '-'}"
        )
        lines.append(
            f"- **LLM Temporal Leakage / Look-ahead Bias Risk**: {rep.get('lookahead_bias_risk') or '-'}"
        )
        blockers = rep.get("critical_blockers") or []
        lines.append(f"- **Critical Blockers**: {', '.join(blockers) if blockers else 'None'}")
        lines.append("")
        for dim in rep.get("audit_dimensions", []):
            lines.append(f"  - **{dim['dimension']}**: {dim['conclusion']}")
            for ev in dim.get("evidence_chain", []):
                lines.append(
                    f"    - *[{ev['source']} | {ev['location']}]* `{ev['snippet']}`"
                )
        lines.append("")

    return "\n".join(lines)


def run_pipeline(
    pipeline_input: PipelineInput,
    config: PipelineConfig,
    use_cache: bool = False,
) -> FinalReport:
    """Execute the full 3-stage pipeline and persist reports, run logs, and agent traces."""
    run_id = uuid.uuid4().hex[:8]
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    weights = load_weights(config.weights_path)
    weights_version = str(weights.get("version", "v1"))
    cw = weights.get("combined_weights", {"quality_score": 0.5, "feasibility_score": 0.5})

    runs_log_dir = config.logs_dir / "runs"
    runs_log_dir.mkdir(parents=True, exist_ok=True)
    run_log_file = runs_log_dir / f"{run_id}.log"
    trace_file = runs_log_dir / f"{run_id}_trace.jsonl"

    file_handler = logging.FileHandler(run_log_file, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )
    root_logger = logging.getLogger()
    prev_root_level = root_logger.level
    if prev_root_level == logging.NOTSET or prev_root_level > logging.INFO:
        root_logger.setLevel(logging.INFO)
    root_logger.addHandler(file_handler)

    try:
        llm = LLMClient(config, trace_file=trace_file)
        registry = ToolRegistry(config)
        search_agent = PaperSearchAgent(config, llm, registry)
        report_agent = ReportExtractAgent(config, llm, registry)
        score_agent = PaperScoreAgent(config, llm, registry)
        eval_agent = EvaluationAgent(config, llm, registry)

        logger.info(
            "=== Run %s started (mode=%s, provider=%s, model=%s, lang=%s, max_papers=%d) ===",
            run_id,
            pipeline_input.mode,
            config.llm_provider,
            config.llm_model,
            config.prompt_lang,
            pipeline_input.max_papers,
        )

        # Stage 1: Mode-based ingestion router
        if pipeline_input.mode == "search":
            candidates = search_agent.run(pipeline_input)
        elif pipeline_input.mode == "report":
            candidates = report_agent.run(pipeline_input)
        else:  # hybrid: report papers get priority slots, search fills remaining quota
            report_candidates = report_agent.run(pipeline_input)
            remaining = pipeline_input.max_papers - len(report_candidates)
            if remaining > 0:
                logger.info(
                    "[Hybrid Router] Report yielded %d papers; running PaperSearchAgent to fill up to %d remaining slots.",
                    len(report_candidates),
                    remaining,
                )
                search_candidates = search_agent.run(pipeline_input)
                candidates = _deduplicate_and_cap(
                    primary=report_candidates,
                    secondary=search_candidates,
                    max_papers=pipeline_input.max_papers,
                )
            else:
                logger.info(
                    "[Hybrid Router] Report already filled max_papers=%d quota; skipping web search to save tokens.",
                    pipeline_input.max_papers,
                )
                candidates = report_candidates[: pipeline_input.max_papers]

        scored_entries: list[tuple[PaperCandidate, PaperScoreAccessible, EvaluationReport]] = []
        inaccessible_list: list[dict[str, Any]] = []
        cache_dir = config.outputs_dir / "cache"

        # Stage 2 & 3: Single-paper loop (Score -> inject Q -> Evaluate)
        for idx, paper in enumerate(candidates, start=1):
            logger.info("--- Paper %d/%d: %s ---", idx, len(candidates), paper.title)
            ckey = _cache_key(paper)
            cache_file = cache_dir / f"{ckey}.json"

            score_res: PaperScoreAccessible | PaperScoreInaccessible | None = None
            eval_res: EvaluationReport | None = None

            if use_cache and cache_file.exists():
                try:
                    cached = json.loads(cache_file.read_text(encoding="utf-8"))
                    if cached.get("inaccessible"):
                        inaccessible_list.append(cached["score"])
                        logger.info("  [Cache Hit] Inaccessible paper skipped.")
                        continue
                    score_res = PaperScoreAccessible.model_validate(cached["score"])
                    eval_res = EvaluationReport.model_validate(cached["evaluation"])
                    logger.info(
                        "  [Cache Hit] Loaded Q=%d, F=%d.",
                        score_res.final_score,
                        eval_res.feasibility_score,
                    )
                except Exception:
                    score_res, eval_res = None, None

            if score_res is None:
                try:
                    score_res = score_agent.run(paper)
                except Exception as exc:
                    logger.error("  [Score Error] %s: %s", paper.title, exc)
                    inaccessible_list.append(
                        PaperScoreInaccessible(
                            available_metadata=paper.model_dump(),
                            missing_critical_info=[f"Scoring runtime error: {exc}"],
                            fallback_action="Inspect error log and retry this paper.",
                        ).model_dump()
                    )
                    continue

            if isinstance(score_res, PaperScoreInaccessible):
                inaccessible_list.append(score_res.model_dump())
                if use_cache:
                    cache_file.write_text(
                        json.dumps(
                            {"inaccessible": True, "score": score_res.model_dump()},
                            ensure_ascii=False,
                            indent=2,
                        ),
                        encoding="utf-8",
                    )
                continue

            if not paper.github_repo and score_res.discovered_github_repo:
                paper.github_repo = score_res.discovered_github_repo
            if not paper.pdf_url and score_res.discovered_pdf_url:
                paper.pdf_url = score_res.discovered_pdf_url

            if eval_res is None:
                try:
                    eval_res = eval_agent.run(paper=paper, quality_score=score_res.final_score)
                except Exception as exc:
                    logger.error("  [Eval Error] %s: %s", paper.title, exc)
                    eval_res = EvaluationReport(
                        paper_title=paper.title,
                        repo_status="found" if paper.github_repo else "not_found",
                        repo_url=paper.github_repo,
                        quality_score=score_res.final_score,
                        feasibility_score=0,
                        critical_blockers=[f"Evaluation runtime error: {exc}"],
                        adaptation_effort_estimate="Unknown (evaluation failed)",
                    )

            if eval_res.usability_status == "unusable":
                logger.info(
                    "  [Unusable Circuit-Breaker] %s excluded from ranking (no accessible GitHub repo or complete prompts).",
                    paper.title,
                )
                unusable_entry = PaperScoreInaccessible(
                    available_metadata=paper.model_dump(),
                    missing_critical_info=eval_res.critical_blockers
                    or ["No matching public GitHub repository or complete reproducible prompts found."],
                    fallback_action="Excluded as unusable (open-source repo or complete reproducible prompts required).",
                ).model_dump()
                inaccessible_list.append(unusable_entry)
                if use_cache:
                    cache_file.write_text(
                        json.dumps(
                            {"inaccessible": True, "score": unusable_entry},
                            ensure_ascii=False,
                            indent=2,
                        ),
                        encoding="utf-8",
                    )
                continue

            if use_cache:
                cache_file.write_text(
                    json.dumps(
                        {
                            "inaccessible": False,
                            "score": score_res.model_dump(),
                            "evaluation": eval_res.model_dump(),
                        },
                        ensure_ascii=False,
                        indent=2,
                    ),
                    encoding="utf-8",
                )

            scored_entries.append((paper, score_res, eval_res))

        ranked_rows: list[tuple[int, PaperCandidate, PaperScoreAccessible, EvaluationReport]] = []
        for paper, score_res, eval_res in scored_entries:
            combined = compute_combined_score(
                quality_score=score_res.final_score,
                feasibility_score=eval_res.feasibility_score,
                weights=weights,
            )
            ranked_rows.append((combined, paper, score_res, eval_res))

        ranked_rows.sort(
            key=lambda row: (row[0], row[3].feasibility_score, row[2].final_score),
            reverse=True,
        )

        ranking_entries: list[RankingEntry] = []
        reports_out: list[dict[str, Any]] = []
        scores_out: list[dict[str, Any]] = []
        log_records: list[RunLogRecord] = []

        for rank_idx, (combined, paper, score_res, eval_res) in enumerate(ranked_rows, start=1):
            ranking_entries.append(
                RankingEntry(
                    rank=rank_idx,
                    title=paper.title,
                    doi=paper.doi,
                    year=paper.year,
                    venue=paper.venue,
                    discovery_method=paper.discovery_method,
                    source_report=paper.source_report,
                    quality_score=score_res.final_score,
                    feasibility_score=eval_res.feasibility_score,
                    combined_score=combined,
                    repo_status=eval_res.repo_status,
                    repo_url=eval_res.repo_url,
                    top_strength=score_res.top_strength,
                    top_weakness=score_res.top_weakness,
                    critical_blockers=eval_res.critical_blockers,
                    reproduction_cost_estimate=eval_res.reproduction_cost_estimate,
                    lookahead_bias_risk=eval_res.lookahead_bias_risk,
                )
            )
            reports_out.append(eval_res.model_dump())
            scores_out.append({"paper_title": paper.title, **score_res.model_dump()})

            bs = score_res.base_scores
            log_records.append(
                RunLogRecord(
                    run_id=run_id,
                    timestamp=created_at,
                    weights_version=weights_version,
                    title=paper.title,
                    doi=paper.doi,
                    normalized_features={
                        "A": round(bs.A / 25.0, 4),
                        "B": round(bs.B / 25.0, 4),
                        "C": round(bs.C / 20.0, 4),
                        "D": round(bs.D / 15.0, 4),
                        "E": round(bs.E / 15.0, 4),
                        "relevance": round(score_res.relevance.coefficient, 4),
                        "Q": round(score_res.final_score / 100.0, 4),
                        "F": round(eval_res.feasibility_score / 100.0, 4),
                    },
                    quality_score=score_res.final_score,
                    feasibility_score=eval_res.feasibility_score,
                    combined_score=combined,
                    rank=rank_idx,
                )
            )

        if ranking_entries:
            top = ranking_entries[0]
            risk_note = "; ".join(top.critical_blockers) if top.critical_blockers else top.top_weakness
            summary = (
                f"Top pick: {top.title} (Q={top.quality_score}, F={top.feasibility_score}, "
                f"combined={top.combined_score}, repo={top.repo_status}); "
                f"Key risk/note: {risk_note}. "
                f"Evaluated {len(ranking_entries)} accessible papers; "
                f"{len(inaccessible_list)} inaccessible."
            )
        else:
            summary = (
                f"No accessible papers ranked (0 evaluated, {len(inaccessible_list)} inaccessible)."
            )

        final_report = FinalReport(
            run_id=run_id,
            created_at=created_at,
            mode=pipeline_input.mode,
            user_query=pipeline_input.user_query,
            seed_paper=pipeline_input.seed_paper,
            report_paths=pipeline_input.report_paths,
            weights_version=weights_version,
            weights_used={
                "quality_score": float(cw.get("quality_score", 0.5)),
                "feasibility_score": float(cw.get("feasibility_score", 0.5)),
            },
            ranking=ranking_entries,
            reports=reports_out,
            scores=scores_out,
            inaccessible=inaccessible_list,
            summary=summary,
            log_file=_display_path(run_log_file, config.project_root),
            trace_file=_display_path(trace_file, config.project_root),
        )

        report_json = json.dumps(final_report.model_dump(), ensure_ascii=False, indent=2)
        (config.outputs_dir / f"{run_id}_final_report.json").write_text(report_json, encoding="utf-8")
        (config.outputs_dir / "final_report.json").write_text(report_json, encoding="utf-8")

        md_report = _render_markdown_report(final_report)
        (config.outputs_dir / f"{run_id}_report.md").write_text(md_report, encoding="utf-8")
        (config.outputs_dir / "latest_report.md").write_text(md_report, encoding="utf-8")

        run_log_path = config.logs_dir / "run_log.jsonl"
        with run_log_path.open("a", encoding="utf-8") as fh:
            for rec in log_records:
                fh.write(json.dumps(rec.model_dump(), ensure_ascii=False) + "\n")

        logger.info("=== Run %s complete! ===", run_id)
        logger.info("Summary: %s", summary)
        logger.info("Saved JSON: %s", config.outputs_dir / "final_report.json")
        logger.info("Saved Markdown: %s", config.outputs_dir / "latest_report.md")
        logger.info("Saved Run Log: %s", run_log_file)
        logger.info("Saved Agent Trace: %s", trace_file)
        return final_report
    finally:
        root_logger.removeHandler(file_handler)
        root_logger.setLevel(prev_root_level)
        file_handler.flush()
        file_handler.close()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Paper Research Pipeline (Search / Report / Hybrid -> Score -> Audit -> Ranking)"
    )
    parser.add_argument(
        "--mode",
        type=str,
        default=None,
        choices=["search", "report", "hybrid"],
        help="Ingestion mode: search (web), report (local PDF), or hybrid (both, capped by max_papers)",
    )
    parser.add_argument(
        "--report",
        action="append",
        dest="reports",
        default=None,
        help="Path to a local PDF/MD research report (repeatable: --report a.pdf --report b.pdf)",
    )
    parser.add_argument("--input", type=str, default=None, help="Path to JSON input file")
    parser.add_argument("--query", type=str, default=None, help="Inline research query string")
    parser.add_argument("--seed-title", type=str, default=None, help="Optional Seed Paper title")
    parser.add_argument("--seed-doi", type=str, default=None, help="Optional Seed Paper DOI")
    parser.add_argument("--max-papers", type=int, default=None, help="Max candidate papers (default: 10)")
    parser.add_argument(
        "--provider",
        type=str,
        default=None,
        choices=["gemini", "openai", "anthropic", "mock"],
        help="Override LLM_PROVIDER from .env",
    )
    parser.add_argument("--model", type=str, default=None, help="Override LLM_MODEL from .env")
    parser.add_argument(
        "--lang",
        type=str,
        default=None,
        choices=["zh", "en"],
        help="Override PROMPT_LANG from .env",
    )
    parser.add_argument(
        "--use-cache",
        action="store_true",
        help="Reuse per-paper cached Score/Eval results in outputs/cache/",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    config = load_config(
        provider_override=args.provider,
        model_override=args.model,
        lang_override=args.lang,
    )

    if args.input:
        raw_input = json.loads(Path(args.input).read_text(encoding="utf-8"))
        if args.mode:
            raw_input["mode"] = args.mode
        if args.reports:
            raw_input["report_paths"] = args.reports
        if args.max_papers is not None:
            raw_input["max_papers"] = args.max_papers
        pipeline_input = PipelineInput.model_validate(raw_input)
    elif args.reports or args.query:
        inferred_mode = args.mode or ("report" if args.reports and not args.query else "search")
        if args.reports and args.query and not args.mode:
            inferred_mode = "hybrid"
        seed = (
            SeedPaper(title=args.seed_title, doi=args.seed_doi)
            if args.seed_title
            else None
        )
        pipeline_input = PipelineInput(
            mode=inferred_mode,
            user_query=args.query
            or "Multi-agent AI system for alpha factor mining and discovery in quantitative trading",
            seed_paper=seed,
            report_paths=args.reports or [],
            max_papers=args.max_papers if args.max_papers is not None else 10,
        )
    else:
        default_input = config.project_root / "example_input.json"
        if not default_input.exists():
            logger.error("Provide --input <file.json>, --report <pdf>, or --query <text>.")
            return 1
        raw_input = json.loads(default_input.read_text(encoding="utf-8"))
        if args.mode:
            raw_input["mode"] = args.mode
        if args.max_papers is not None:
            raw_input["max_papers"] = args.max_papers
        pipeline_input = PipelineInput.model_validate(raw_input)

    run_pipeline(pipeline_input, config, use_cache=args.use_cache)
    return 0


if __name__ == "__main__":
    sys.exit(main())
