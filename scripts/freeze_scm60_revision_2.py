#!/usr/bin/env python3
"""Freeze the answer-free 60-task SCM-Cert-Bench Revision 2 dataset."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from build_scm60_revision_2 import CLARIFICATIONS, EXCLUDED, load_jsonl, sha256_bytes

SOURCE_REL = "data/gold/golden_tasks_questions_only.jsonl"
REPLACEMENT_REL = (
    "data/gold/proposals/"
    "bqa_s2_kraljic_weighted_port_automation_001.questions_only.json"
)
OUTPUT_REL = "data/gold/scm60_tasks_revision_2_questions_only.jsonl"
MANIFEST_REL = "data/gold/scm60_tasks_revision_2_manifest.json"
REPLACEMENT_ID = "sc_kraljic_weighted_port_automation_001"
APPROVED_REPLACEMENT_SHA256 = (
    "bf4eabc6dc0dcdaa321af3fad9f9972c53225d56b4c12c9633472531502c175b"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--selection", type=Path, required=True)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    source = root / SOURCE_REL
    replacement_path = root / REPLACEMENT_REL
    output = root / OUTPUT_REL
    manifest_path = root / MANIFEST_REL

    source_bytes = source.read_bytes()
    replacement_bytes = replacement_path.read_bytes()
    if sha256_bytes(replacement_bytes) != APPROVED_REPLACEMENT_SHA256:
        raise SystemExit("replacement public proposal hash mismatch")
    replacement = json.loads(replacement_bytes)
    if replacement.get("task_id") != REPLACEMENT_ID or replacement.get("t_shirt_size") != "L":
        raise SystemExit("replacement identity or size mismatch")
    if set(replacement) != {"task_id", "scenario_context", "agent_prompt", "t_shirt_size"}:
        raise SystemExit("unsafe replacement public shape")

    rows = {row["task_id"]: row for row in load_jsonl(source)}
    selection = json.loads(args.selection.read_text(encoding="utf-8"))
    selected_ids = [row["task_id"] for row in selection["tasks"]]
    if len(selected_ids) != 60 or len(set(selected_ids)) != 60 or EXCLUDED not in selected_ids:
        raise SystemExit("selection must contain the exact 60 unique tasks and excluded source")

    frozen: list[dict] = []
    changed: list[dict] = []
    for task_id in selected_ids:
        if task_id == EXCLUDED:
            continue
        row = dict(rows[task_id])
        if set(row) != {"task_id", "scenario_context", "agent_prompt", "t_shirt_size"}:
            raise SystemExit(f"unsafe public shape: {task_id}")
        if task_id in CLARIFICATIONS:
            row["agent_prompt"] = (
                row["agent_prompt"].rstrip()
                + "\n\nClarification: "
                + CLARIFICATIONS[task_id]
            )
            changed.append(
                {"task_id": task_id, "change": "kernel_preserving_prompt_clarification"}
            )
        frozen.append(row)
    frozen.append(replacement)
    changed.append(
        {
            "task_id": REPLACEMENT_ID,
            "change": "researcher_approved_new_same_family_replacement",
            "replaces": EXCLUDED,
        }
    )

    frozen.sort(key=lambda row: ({"S": 0, "M": 1, "L": 2}[row["t_shirt_size"]], row["task_id"]))
    if len(frozen) != 60 or len({row["task_id"] for row in frozen}) != 60:
        raise SystemExit("Revision 2 must contain exactly 60 unique tasks")
    counts = {size: sum(row["t_shirt_size"] == size for row in frozen) for size in ("S", "M", "L")}
    if counts != {"S": 8, "M": 25, "L": 27}:
        raise SystemExit(f"Revision 2 size balance mismatch: {counts}")

    output_bytes = b"".join(
        (json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
        for row in frozen
    )
    output.write_bytes(output_bytes)
    manifest = {
        "schema_version": "0.2",
        "revision_id": "SCM60-R2",
        "status": "FROZEN_PENDING_RESEARCH_FACTORY_BINDING",
        "source": {"path": SOURCE_REL, "sha256": sha256_bytes(source_bytes)},
        "selection_sha256": sha256_bytes(args.selection.read_bytes()),
        "dataset": {
            "path": OUTPUT_REL,
            "sha256": sha256_bytes(output_bytes),
            "task_count": len(frozen),
            "size_counts": counts,
        },
        "rendering": {
            "provider_payload_fields": ["scenario_context", "agent_prompt"],
            "canonical_template": "Scenario context:\n{scenario_context}\n\nTask:\n{agent_prompt}",
            "context_delivery_task_ids": ["quanzhou_port_forecast_001", "sc_wacc_001"],
        },
        "changes": changed,
        "replacement": {
            "excluded_task_id": EXCLUDED,
            "replacement_task_id": REPLACEMENT_ID,
            "replacement_public_proposal_sha256": sha256_bytes(replacement_bytes),
            "researcher_authorized": True,
            "independent_public_audit_required": True,
            "kernel": "weighted_kraljic_strategy_classification",
        },
        "answer_fields_present": False,
        "provider_execution_authorized": False,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"WROTE {len(frozen)} answer-free SCM60 Revision 2 tasks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
