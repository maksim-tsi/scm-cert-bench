#!/usr/bin/env python3
"""Validate public SCM-Cert-Bench JSONL artifacts."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ANSWER_SAFE_KEYS = {"task_id", "scenario_context", "agent_prompt", "t_shirt_size"}
FORBIDDEN_KEYS = {
    "ground_truth_answer",
    "ground_truth_reasoning",
    "judge_score",
    "judge_reasoning",
    "python_result",
    "is_match",
    "required_skills",
}


def read_jsonl(path: Path) -> tuple[int, list[str]]:
    errors: list[str] = []
    rows = 0

    if not path.exists():
        return 0, [f"missing file: {path}"]

    with path.open("r", encoding="utf-8") as handle:
        for line_num, raw_line in enumerate(handle, 1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{path}:{line_num}: invalid JSON ({exc})")
                continue
            if not isinstance(row, dict):
                errors.append(f"{path}:{line_num}: expected JSON object")
                continue
            rows += 1
            keys = set(row)
            if keys != ANSWER_SAFE_KEYS:
                errors.append(
                    f"{path}:{line_num}: expected keys {sorted(ANSWER_SAFE_KEYS)}, got {sorted(keys)}"
                )
            leaked = sorted(keys & FORBIDDEN_KEYS)
            if leaked:
                errors.append(f"{path}:{line_num}: forbidden keys present: {leaked}")

    if rows == 0:
        errors.append(f"{path}: no JSONL records found")

    return rows, errors


def main() -> int:
    path = Path("data/gold/golden_tasks_questions_only.jsonl")
    rows, errors = read_jsonl(path)

    print(f"Validating {path}...")
    if errors:
        print(f"Found {len(errors)} error(s):")
        for error in errors[:20]:
            print(f"- {error}")
        if len(errors) > 20:
            print(f"... and {len(errors) - 20} more")
        return 1

    print(f"Valid answer-safe Gold dataset: {rows} records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
