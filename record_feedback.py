#!/usr/bin/env python3
"""Record pairwise human preferences into logs/feedback.jsonl."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from src.config import load_config
from src.schemas import FeedbackRecord


def append_feedback(
    feedback_path: Path,
    winner: str,
    loser: str,
    reason: str,
    run_id: str | None = None,
) -> FeedbackRecord:
    record = FeedbackRecord(
        timestamp=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        run_id=run_id,
        winner=winner.strip(),
        loser=loser.strip(),
        reason=reason.strip(),
    )
    feedback_path.parent.mkdir(parents=True, exist_ok=True)
    with feedback_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record.model_dump(), ensure_ascii=False) + "\n")
    return record


def interactive_mode(outputs_dir: Path, feedback_path: Path) -> int:
    latest = outputs_dir / "final_report.json"
    if not latest.exists():
        print("No outputs/final_report.json found. Pass --winner and --loser directly.")
        return 1

    report = json.loads(latest.read_text(encoding="utf-8"))
    ranking = report.get("ranking", [])
    if len(ranking) < 2:
        print("Need at least 2 ranked papers to record a pairwise comparison.")
        return 1

    print(f"\nRun ID: {report.get('run_id')} | Query: {report.get('user_query')}\n")
    for item in ranking:
        print(
            f"  [{item['rank']}] {item['title']} "
            f"(Q={item['quality_score']}, F={item['feasibility_score']}, "
            f"Combined={item['combined_score']})"
        )

    try:
        w_idx = int(input("\nEnter rank number of the BETTER paper (winner): ").strip()) - 1
        l_idx = int(input("Enter rank number of the WORSE paper (loser): ").strip()) - 1
        reason = input("Brief reason for this preference: ").strip()
    except (ValueError, EOFError, KeyboardInterrupt):
        print("\nCancelled.")
        return 1

    if not (0 <= w_idx < len(ranking)) or not (0 <= l_idx < len(ranking)) or w_idx == l_idx:
        print("Invalid selection.")
        return 1

    rec = append_feedback(
        feedback_path=feedback_path,
        winner=ranking[w_idx]["title"],
        loser=ranking[l_idx]["title"],
        reason=reason or "User pairwise preference",
        run_id=report.get("run_id"),
    )
    print(f"\nSaved feedback to {feedback_path}:")
    print(json.dumps(rec.model_dump(), ensure_ascii=False, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Record pairwise paper preference feedback.")
    parser.add_argument("--winner", type=str, default=None, help="Preferred paper title")
    parser.add_argument("--loser", type=str, default=None, help="Less-preferred paper title")
    parser.add_argument("--reason", type=str, default="", help="Reason for preference")
    parser.add_argument("--run-id", type=str, default=None, help="Optional run_id")
    args = parser.parse_args(argv)

    config = load_config()
    feedback_path = config.logs_dir / "feedback.jsonl"

    if args.winner and args.loser:
        rec = append_feedback(
            feedback_path=feedback_path,
            winner=args.winner,
            loser=args.loser,
            reason=args.reason or "User pairwise preference",
            run_id=args.run_id,
        )
        print(f"Saved feedback to {feedback_path}:")
        print(json.dumps(rec.model_dump(), ensure_ascii=False, indent=2))
        return 0

    return interactive_mode(config.outputs_dir, feedback_path)


if __name__ == "__main__":
    sys.exit(main())
