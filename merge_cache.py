#!/usr/bin/env python3
"""Zero-API global leaderboard merger for Paper Research Pipeline.

Reads all cached paper results from `outputs/cache/*.json`, enriches optional
metadata from existing `outputs/*final_report.json` files when available,
deduplicates across runs (by DOI or normalized title), re-scores using
`weights.json`, and generates:
  - `outputs/master_report.md`
  - `outputs/master_report.json`

Usage:
    python merge_cache.py
    python merge_cache.py --weights weights.json --out-md outputs/master_report.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent


def normalize_title(title: str) -> str:
    """Normalize paper titles so minor spacing/punctuation diffs deduplicate cleanly."""
    text = (title or "").strip().lower()
    # Remove spaces adjacent to CJK characters (e.g. "到 AI 写" == "到AI写")
    text = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[a-z0-9])", "", text)
    text = re.sub(r"(?<=[a-z0-9])\s+(?=[\u4e00-\u9fff])", "", text)
    text = re.sub(r"\s+", " ", text)
    return text


def load_weights(weights_path: Path) -> dict[str, Any]:
    """Load ranking weights and version from weights.json."""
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


def _load_metadata_index(outputs_dir: Path) -> dict[str, dict[str, Any]]:
    """Scan existing final_report JSONs to enrich year/doi/venue/source_report if present."""
    index: dict[str, dict[str, Any]] = {}
    if not outputs_dir.exists():
        return index

    report_files = sorted(
        outputs_dir.glob("*final_report.json"),
        key=lambda p: p.stat().st_mtime,
    )
    for rpath in report_files:
        try:
            data = json.loads(rpath.read_text(encoding="utf-8"))
        except Exception:
            continue
        for entry in data.get("ranking") or []:
            tkey = normalize_title(entry.get("title", ""))
            if not tkey:
                continue
            index[tkey] = {
                "doi": entry.get("doi"),
                "year": entry.get("year"),
                "venue": entry.get("venue") or "",
                "discovery_method": entry.get("discovery_method") or "",
                "source_report": entry.get("source_report"),
            }
    return index


def _render_master_markdown(report: dict[str, Any]) -> str:
    """Render global deduplicated leaderboard and per-paper audit details."""
    w = report["weights_used"]
    lines = [
        "# Global Master Paper Ranking (Merged from Cache)",
        "",
        f"- **Generated At (UTC)**: {report['created_at']}",
        f"- **Cache Files Scanned**: {report['cache_files_scanned']}",
        f"- **Weights Version**: `{report['weights_version']}` "
        f"(Q={w['quality_score']:.2f}, F={w['feasibility_score']:.2f})",
        f"- **Summary**: {report['summary']}",
        "",
        "## Global Ranking",
        "",
        "| Rank | Title | Year | Source | Q | F | Combined | Repo |",
        "|---:|---|---:|---|---:|---:|---:|---|",
    ]

    for r in report["ranking"]:
        repo_cell = f"[GitHub]({r['repo_url']})" if r.get("repo_url") else r.get("repo_status", "-")
        src_report = r.get("source_report")
        disc = r.get("discovery_method") or "cache"
        src_cell = f"{disc} ({src_report})" if src_report else disc
        year_cell = r.get("year") or "-"
        lines.append(
            f"| {r['rank']} | {r['title']} | {year_cell} | {src_cell} | "
            f"{r['quality_score']} | {r['feasibility_score']} | **{r['combined_score']}** | {repo_cell} |"
        )

    if report["inaccessible"]:
        lines.extend(["", "## Inaccessible / Unusable Papers (Circuit-Breaker)", ""])
        for item in report["inaccessible"]:
            meta = item.get("available_metadata") or {}
            title = meta.get("title") or "Unknown"
            doi = meta.get("doi")
            doi_str = f" (DOI: `{doi}`)" if doi else ""
            reason = item.get("fallback_action") or "Excluded as inaccessible/unusable"
            lines.append(f"- **{title}**{doi_str} — {reason}")

    lines.extend(["", "## Per-Paper Feasibility Audit Details", ""])
    for rep in report["reports"]:
        lines.append(
            f"### {rep['paper_title']} (Q={rep['quality_score']}, F={rep['feasibility_score']})"
        )
        lines.append(f"- **Repo**: `{rep.get('repo_status', '-')}` {rep.get('repo_url') or ''}")
        lines.append(f"- **Adaptation Effort**: {rep.get('adaptation_effort_estimate') or '-'}")
        lines.append(
            f"- **Reproduction Cost (API / Compute)**: {rep.get('reproduction_cost_estimate') or '-'}"
        )
        lines.append(
            f"- **LLM Temporal Leakage / Look-ahead Bias Risk**: {rep.get('lookahead_bias_risk') or '-'}"
        )
        blockers = rep.get("critical_blockers") or []
        lines.append(f"- **Critical Blockers**: {', '.join(blockers) if blockers else 'None'}")
        lines.append("")
        for dim in rep.get("audit_dimensions") or []:
            lines.append(f"  - **{dim.get('dimension', 'Dimension')}**: {dim.get('conclusion', '')}")
            for ev in dim.get("evidence_chain") or []:
                lines.append(
                    f"    - *[{ev.get('source', '')} | {ev.get('location', '')}]* `{ev.get('snippet', '')}`"
                )
        lines.append("")

    return "\n".join(lines)


def merge_cache(
    cache_dir: Path,
    weights_path: Path,
    outputs_dir: Path,
    out_md: Path,
    out_json: Path,
) -> dict[str, Any]:
    """Read all cache JSON files, deduplicate, rank by weights.json, and persist outputs."""
    weights = load_weights(weights_path)
    weights_version = str(weights.get("version", "v1"))
    cw = weights.get("combined_weights", {"quality_score": 0.5, "feasibility_score": 0.5})
    meta_index = _load_metadata_index(outputs_dir)

    cache_files = (
        sorted(
            (p for p in cache_dir.iterdir() if p.is_file() and p.suffix.lower() == ".json"),
            key=lambda p: p.stat().st_mtime,
        )
        if cache_dir.exists()
        else []
    )

    usable_by_key: dict[str, tuple[float, dict[str, Any], dict[str, Any], dict[str, Any]]] = {}
    inaccessible_by_key: dict[str, tuple[float, dict[str, Any]]] = {}
    doi_to_key: dict[str, str] = {}

    for cfile in cache_files:
        try:
            payload = json.loads(cfile.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"[WARN] Skipping unreadable cache file {cfile.name}: {exc}", file=sys.stderr)
            continue

        mtime = cfile.stat().st_mtime
        is_inaccessible = bool(payload.get("inaccessible"))
        score_obj = payload.get("score") or {}
        eval_obj = payload.get("evaluation") or {}

        if not is_inaccessible and eval_obj.get("usability_status") == "unusable":
            is_inaccessible = True
            score_obj = {
                "access_status": "restricted_or_missing",
                "scoring_aborted": True,
                "available_metadata": {"title": eval_obj.get("paper_title", cfile.stem)},
                "missing_critical_info": eval_obj.get("critical_blockers")
                or ["Excluded as unusable (no accessible GitHub repo or complete prompts)."],
                "fallback_action": "Excluded as unusable (open-source repo or complete reproducible prompts required).",
            }

        if is_inaccessible:
            meta = score_obj.get("available_metadata") or {}
            title = str(meta.get("title") or cfile.stem)
            doi = (meta.get("doi") or "").strip().lower()
            tkey = normalize_title(title)
            dedup_key = doi_to_key.get(doi) if doi else None
            if not dedup_key:
                dedup_key = tkey or cfile.stem
                if doi:
                    doi_to_key[doi] = dedup_key

            # Never overwrite a usable entry with an inaccessible one
            if dedup_key in usable_by_key:
                continue
            prev = inaccessible_by_key.get(dedup_key)
            if prev is None or mtime >= prev[0]:
                inaccessible_by_key[dedup_key] = (mtime, score_obj)
            continue

        title = str(eval_obj.get("paper_title") or score_obj.get("paper_title") or cfile.stem)
        tkey = normalize_title(title)
        enriched = dict(meta_index.get(tkey) or {})
        doi = (enriched.get("doi") or "").strip().lower()

        dedup_key = doi_to_key.get(doi) if doi else None
        if not dedup_key:
            dedup_key = tkey or cfile.stem
            if doi:
                doi_to_key[doi] = dedup_key

        # Usable entry supersedes any earlier inaccessible record for the same paper
        inaccessible_by_key.pop(dedup_key, None)

        prev = usable_by_key.get(dedup_key)
        if prev is None or mtime >= prev[0]:
            usable_by_key[dedup_key] = (mtime, score_obj, eval_obj, enriched)

    ranked_rows: list[tuple[int, int, int, dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    for _mtime, score_obj, eval_obj, enriched in usable_by_key.values():
        q_score = int(score_obj.get("final_score", eval_obj.get("quality_score", 0)))
        f_score = int(eval_obj.get("feasibility_score", 0))
        combined = compute_combined_score(q_score, f_score, weights)
        eval_copy = dict(eval_obj)
        eval_copy["quality_score"] = q_score
        ranked_rows.append((combined, f_score, q_score, score_obj, eval_copy, enriched))

    ranked_rows.sort(key=lambda row: (row[0], row[1], row[2]), reverse=True)

    ranking_entries: list[dict[str, Any]] = []
    reports_out: list[dict[str, Any]] = []
    scores_out: list[dict[str, Any]] = []

    for rank_idx, (combined, f_score, q_score, score_obj, eval_obj, enriched) in enumerate(
        ranked_rows, start=1
    ):
        title = str(eval_obj.get("paper_title") or "Unknown")
        ranking_entries.append(
            {
                "rank": rank_idx,
                "title": title,
                "doi": enriched.get("doi"),
                "year": enriched.get("year"),
                "venue": enriched.get("venue") or "",
                "discovery_method": enriched.get("discovery_method") or "cache",
                "source_report": enriched.get("source_report"),
                "quality_score": q_score,
                "feasibility_score": f_score,
                "combined_score": combined,
                "repo_status": eval_obj.get("repo_status", "not_found"),
                "repo_url": eval_obj.get("repo_url"),
                "top_strength": score_obj.get("top_strength", ""),
                "top_weakness": score_obj.get("top_weakness", ""),
                "critical_blockers": eval_obj.get("critical_blockers") or [],
                "reproduction_cost_estimate": eval_obj.get("reproduction_cost_estimate", ""),
                "lookahead_bias_risk": eval_obj.get("lookahead_bias_risk", ""),
            }
        )
        reports_out.append(eval_obj)
        scores_out.append({"paper_title": title, **score_obj})

    inaccessible_list = [item for _mtime, item in inaccessible_by_key.values()]

    if ranking_entries:
        top = ranking_entries[0]
        risk_note = (
            "; ".join(top["critical_blockers"]) if top["critical_blockers"] else top["top_weakness"]
        )
        summary = (
            f"Top pick: {top['title']} (Q={top['quality_score']}, F={top['feasibility_score']}, "
            f"combined={top['combined_score']}, repo={top['repo_status']}); "
            f"Key risk/note: {risk_note}. "
            f"Merged {len(ranking_entries)} usable papers and {len(inaccessible_list)} inaccessible/unusable "
            f"from {len(cache_files)} cache files."
        )
    else:
        summary = (
            f"No usable papers ranked (0 usable, {len(inaccessible_list)} inaccessible/unusable "
            f"from {len(cache_files)} cache files)."
        )

    master_report = {
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "cache_files_scanned": len(cache_files),
        "weights_version": weights_version,
        "weights_used": {
            "quality_score": float(cw.get("quality_score", 0.5)),
            "feasibility_score": float(cw.get("feasibility_score", 0.5)),
        },
        "ranking": ranking_entries,
        "reports": reports_out,
        "scores": scores_out,
        "inaccessible": inaccessible_list,
        "summary": summary,
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(
        json.dumps(master_report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    out_md.write_text(_render_master_markdown(master_report), encoding="utf-8")
    return master_report


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Merge all cached paper results in outputs/cache/ into a global ranked leaderboard (0 API calls)."
    )
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=PROJECT_ROOT / "outputs" / "cache",
        help="Path to per-paper cache directory (default: outputs/cache)",
    )
    parser.add_argument(
        "--weights",
        type=Path,
        default=PROJECT_ROOT / "weights.json",
        help="Path to weights.json (default: weights.json)",
    )
    parser.add_argument(
        "--out-md",
        type=Path,
        default=PROJECT_ROOT / "outputs" / "master_report.md",
        help="Output Markdown leaderboard path (default: outputs/master_report.md)",
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        default=PROJECT_ROOT / "outputs" / "master_report.json",
        help="Output JSON leaderboard path (default: outputs/master_report.json)",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=10,
        help="Number of top ranked papers to preview in terminal (default: 10)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    outputs_dir = args.out_md.parent
    report = merge_cache(
        cache_dir=args.cache_dir,
        weights_path=args.weights,
        outputs_dir=outputs_dir,
        out_md=args.out_md,
        out_json=args.out_json,
    )

    print(f"=== Global Master Ranking Generated (0 API calls) ===")
    print(f"Scanned cache files : {report['cache_files_scanned']}")
    print(f"Usable ranked papers: {len(report['ranking'])}")
    print(f"Inaccessible/Unusable: {len(report['inaccessible'])}")
    print(f"Saved Markdown      : {args.out_md}")
    print(f"Saved JSON          : {args.out_json}")

    if report["ranking"] and args.top > 0:
        print(f"\nTop {min(args.top, len(report['ranking']))} Preview:")
        for row in report["ranking"][: args.top]:
            print(
                f"  #{row['rank']:>2} | Combined={row['combined_score']:>3} "
                f"(Q={row['quality_score']:>3}, F={row['feasibility_score']:>3}) | {row['title']}"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
