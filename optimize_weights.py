#!/usr/bin/env python3
"""Low-dimensional pairwise preference optimizer for weights.json (with human approval & rollback)."""

from __future__ import annotations

import argparse
import json
import math
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.config import load_config


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def fit_combined_weights(
    run_logs: list[dict[str, Any]],
    feedbacks: list[dict[str, Any]],
    prior_wq: float = 0.5,
    reg_lambda: float = 0.2,
) -> tuple[float, float, int]:
    """Grid-search regularized Bradley-Terry log-likelihood over w_q in [0.15, 0.85]."""
    paper_qf: dict[str, tuple[float, float]] = {}
    for row in run_logs:
        title = row.get("title", "").strip().lower()
        feats = row.get("normalized_features") or {}
        if title and "Q" in feats and "F" in feats:
            paper_qf[title] = (float(feats["Q"]), float(feats["F"]))

    pairs: list[tuple[tuple[float, float], tuple[float, float]]] = []
    for fb in feedbacks:
        w_key = fb.get("winner", "").strip().lower()
        l_key = fb.get("loser", "").strip().lower()
        if w_key in paper_qf and l_key in paper_qf:
            pairs.append((paper_qf[w_key], paper_qf[l_key]))

    if not pairs:
        return round(prior_wq, 2), round(1.0 - prior_wq, 2), 0

    best_wq = prior_wq
    best_obj = -1e18
    scale = 6.0

    for step in range(15, 86):
        wq = step / 100.0
        wf = 1.0 - wq
        ll = 0.0
        for (qw, fw), (ql, fl) in pairs:
            diff = scale * ((wq * qw + wf * fw) - (wq * ql + wf * fl))
            ll += -math.log1p(math.exp(-diff)) if diff >= 0 else diff - math.log1p(math.exp(diff))
        penalty = reg_lambda * ((wq - prior_wq) ** 2) * len(pairs)
        obj = ll - penalty
        if obj > best_obj:
            best_obj = obj
            best_wq = wq

    return round(best_wq, 2), round(1.0 - best_wq, 2), len(pairs)


def bump_version(current_version: str) -> str:
    if current_version.startswith("v") and current_version[1:].isdigit():
        return f"v{int(current_version[1:]) + 1}"
    return f"{current_version}.1"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Optimize Q/F ranking weights from human feedback.")
    parser.add_argument("--approve", action="store_true", help="Non-interactive approval")
    parser.add_argument("--rollback", type=str, default=None, help="Restore weights.json from backup")
    args = parser.parse_args(argv)

    config = load_config()
    weights_path = config.weights_path

    if args.rollback:
        backup = Path(args.rollback)
        if not backup.exists():
            print(f"Backup file not found: {backup}")
            return 1
        shutil.copy2(backup, weights_path)
        print(f"Rolled back {weights_path} from {backup}.")
        return 0

    current = json.loads(weights_path.read_text(encoding="utf-8"))
    cur_wq = float(current["combined_weights"]["quality_score"])
    cur_wf = float(current["combined_weights"]["feasibility_score"])
    cur_ver = str(current.get("version", "v1"))

    run_logs = _load_jsonl(config.logs_dir / "run_log.jsonl")
    feedbacks = _load_jsonl(config.logs_dir / "feedback.jsonl")

    new_wq, new_wf, matched = fit_combined_weights(run_logs, feedbacks, prior_wq=cur_wq)
    if matched == 0:
        print("No matched pairwise feedback records found in logs/feedback.jsonl yet.")
        return 0

    new_ver = bump_version(cur_ver)
    print(f"Matched pairwise preferences: {matched}")
    print(f"Current  ({cur_ver}): quality_score={cur_wq:.2f}, feasibility_score={cur_wf:.2f}")
    print(f"Proposed ({new_ver}): quality_score={new_wq:.2f}, feasibility_score={new_wf:.2f}")

    if not args.approve:
        ans = input("\nApprove and write new weights.json? [y/N]: ").strip().lower()
        if ans != "y":
            print("Aborted. weights.json unchanged.")
            return 0

    backup_path = config.project_root / f"weights.backup.{cur_ver}.json"
    shutil.copy2(weights_path, backup_path)

    current["version"] = new_ver
    current["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    current["combined_weights"] = {"quality_score": new_wq, "feasibility_score": new_wf}
    current["notes"] = f"Fitted from {matched} pairwise preferences (previous: {cur_ver})"
    weights_path.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Updated {weights_path} to {new_ver} (backup saved at {backup_path.name}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
