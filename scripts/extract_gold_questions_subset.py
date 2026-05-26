#!/usr/bin/env python3
"""Create a shareable gold JSONL subset for agent/LLM evaluation.

Output schema is fixed to exactly these keys (no renaming):
- task_id
- scenario_context
- agent_prompt
- t_shirt_size

The script enforces:
- exact row-count parity between source and output
- exact task_id set parity
- duplicate task_id fail-fast checks
- leakage guards to ensure internal/eval fields are not emitted
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Set, Tuple


APPROVED_KEYS: Tuple[str, ...] = (
    "task_id",
    "scenario_context",
    "agent_prompt",
    "t_shirt_size",
)

FORBIDDEN_KEYS: Set[str] = {
    "ground_truth_answer",
    "ground_truth_reasoning",
    "judge_score",
    "judge_reasoning",
    "python_result",
    "is_match",
    "required_skills",
}


def _is_non_empty(value: object) -> bool:
    return isinstance(value, str) and value.strip() != ""


def _read_jsonl(path: Path) -> Iterable[Tuple[int, Dict[str, object]]]:
    with path.open("r", encoding="utf-8") as handle:
        for line_num, raw_line in enumerate(handle, 1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Line {line_num}: invalid JSON ({exc})") from exc
            if not isinstance(record, dict):
                raise ValueError(f"Line {line_num}: expected JSON object")
            yield line_num, record


def _validate_source_record(line_num: int, record: Dict[str, object]) -> None:
    missing = [key for key in APPROVED_KEYS if key not in record]
    if missing:
        raise ValueError(
            f"Line {line_num}: missing required keys in source record: {missing}"
        )

    if not _is_non_empty(record["task_id"]):
        raise ValueError(f"Line {line_num}: task_id is missing/empty")
    if not _is_non_empty(record["scenario_context"]):
        raise ValueError(f"Line {line_num}: scenario_context is missing/empty")
    if not _is_non_empty(record["agent_prompt"]):
        raise ValueError(f"Line {line_num}: agent_prompt is missing/empty")
    if not _is_non_empty(record["t_shirt_size"]):
        raise ValueError(f"Line {line_num}: t_shirt_size is missing/empty")


def _make_output_record(record: Dict[str, object]) -> Dict[str, object]:
    return {key: record[key] for key in APPROVED_KEYS}


def _validate_output_record(line_num: int, record: Dict[str, object]) -> None:
    record_keys = set(record.keys())
    approved = set(APPROVED_KEYS)
    if record_keys != approved:
        raise ValueError(
            f"Line {line_num}: output keys mismatch. "
            f"Expected {sorted(approved)}, got {sorted(record_keys)}"
        )

    leaked = sorted(record_keys.intersection(FORBIDDEN_KEYS))
    if leaked:
        raise ValueError(f"Line {line_num}: leakage guard triggered for keys: {leaked}")

    unexpected = sorted(record_keys - approved)
    if unexpected:
        raise ValueError(f"Line {line_num}: unexpected keys in output: {unexpected}")


def _write_jsonl(path: Path, records: List[Dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False))
            handle.write("\n")


def transform(source: Path, output: Path) -> int:
    source_ids: Set[str] = set()
    output_ids: Set[str] = set()
    output_records: List[Dict[str, object]] = []
    source_count = 0

    for line_num, source_record in _read_jsonl(source):
        source_count += 1
        _validate_source_record(line_num, source_record)

        task_id = str(source_record["task_id"])
        if task_id in source_ids:
            raise ValueError(f"Line {line_num}: duplicate task_id in source: {task_id}")
        source_ids.add(task_id)

        out_record = _make_output_record(source_record)
        _validate_output_record(line_num, out_record)

        if task_id in output_ids:
            raise ValueError(f"Line {line_num}: duplicate task_id in output: {task_id}")
        output_ids.add(task_id)
        output_records.append(out_record)

    _write_jsonl(output, output_records)

    output_count = len(output_records)
    if output_count != source_count:
        raise ValueError(
            f"Row count mismatch: source={source_count}, output={output_count}"
        )

    missing_in_output = sorted(source_ids - output_ids)
    extra_in_output = sorted(output_ids - source_ids)
    if missing_in_output or extra_in_output:
        raise ValueError(
            "Task ID parity check failed: "
            f"missing_in_output={missing_in_output[:5]} "
            f"extra_in_output={extra_in_output[:5]}"
        )

    print("Generation summary")
    print(f"- Source: {source}")
    print(f"- Output: {output}")
    print(f"- Source rows: {source_count}")
    print(f"- Output rows: {output_count}")
    print("- ID parity: PASS")
    print("- Leakage guard: PASS")

    return output_count


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract shareable gold tasks subset with strict validation checks"
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=Path("artifacts/hidden/complete_gold_source.jsonl"),
        help="Path to private source JSONL with complete Gold records",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/gold/golden_tasks_questions_only.jsonl"),
        help="Path to output JSONL",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        transform(args.source, args.output)
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
