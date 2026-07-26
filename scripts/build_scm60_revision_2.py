#!/usr/bin/env python3
"""Build the answer-free SCM60 Revision 2 candidate deterministically."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

SOURCE_REL = "data/gold/golden_tasks_questions_only.jsonl"
OUTPUT_REL = "data/gold/scm60_tasks_revision_2_candidate_questions_only.jsonl"
MANIFEST_REL = "data/gold/scm60_tasks_revision_2_candidate_manifest.json"
EXCLUDED = "kraljic_strategic_item_analysis_001"

CLARIFICATIONS = {
    "MPS_PAB_Calc_Rotterdam_2025H1": (
        "For this task, Week 13 is the target and the end of the supplied planning horizon; "
        "do not extrapolate to Week 26."
    ),
    "atp_qingdao_terminal_001": (
        "No customer orders occur after Period 4 within this task. For Period 4, subtract "
        "Orders4 only."
    ),
    "bde75e36-ae38-4732-98dc-59967b6f7c64": (
        "Use A2 = 0.577 for subgroup size n=5 and UCL_xbar = x-double-bar + A2 * R-bar."
    ),
    "SC_CSL_001": (
        "For this task, use the stated formula as the governing model with the supplied weekly "
        "quantities; report the resulting dimensionless decimal without additional unit conversion."
    ),
    "sc_avail_calc_001": (
        "Use the stipulated congestion-adjusted MTTR exactly as defined: multiplying by 0.75 "
        "reduces the MTTR for this calculation."
    ),
    "sc_failure_rate_arken_001": (
        "Interpret the result as the observed pilot exposure rate per million operating hours; "
        "do not annualize it."
    ),
    "supply_chain_load_calc_001": (
        "Apply setup time to every container: total load = quantity * (setup time per container "
        "+ run time per TEU * average TEU per container)."
    ),
    "supply_chain_turnover_2024_001": (
        "Compute annual depreciation from the full ending complement of 147 Quay Cranes and 106 "
        "Yard Cranes, then apply the 85% utilization factor."
    ),
    "demand_forecast_001": (
        "Compute the sample standard deviation using n-1, multiply it by 1.3, and round the final "
        "standard deviation to two decimal places."
    ),
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--selection", type=Path, required=True)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    source = root / SOURCE_REL
    output = root / OUTPUT_REL
    manifest_path = root / MANIFEST_REL

    source_bytes = source.read_bytes()
    rows = {row["task_id"]: row for row in load_jsonl(source)}
    selection = json.loads(args.selection.read_text(encoding="utf-8"))
    selected_ids = [row["task_id"] for row in selection["tasks"]]
    if len(selected_ids) != 60 or len(set(selected_ids)) != 60:
        raise SystemExit("selection must contain exactly 60 unique tasks")
    missing = sorted(set(selected_ids) - rows.keys())
    if missing:
        raise SystemExit(f"selected public tasks missing: {missing}")

    candidate: list[dict] = []
    changed: list[dict] = []
    for task_id in selected_ids:
        if task_id == EXCLUDED:
            continue
        row = dict(rows[task_id])
        if set(row) != {"task_id", "scenario_context", "agent_prompt", "t_shirt_size"}:
            raise SystemExit(f"unsafe public shape: {task_id}")
        if task_id in CLARIFICATIONS:
            row["agent_prompt"] = row["agent_prompt"].rstrip() + "\n\nClarification: " + CLARIFICATIONS[task_id]
            changed.append({"task_id": task_id, "change": "kernel_preserving_prompt_clarification"})
        candidate.append(row)

    candidate.sort(key=lambda row: ({"S": 0, "M": 1, "L": 2}[row["t_shirt_size"]], row["task_id"]))
    output_bytes = b"".join(
        (json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
        for row in candidate
    )
    output.write_bytes(output_bytes)
    counts = {size: sum(row["t_shirt_size"] == size for row in candidate) for size in ("S", "M", "L")}
    manifest = {
        "schema_version": "0.1",
        "revision_id": "SCM60-R2-CANDIDATE",
        "status": "BLOCKED_REPLACEMENT_REQUIRED",
        "source": {"path": SOURCE_REL, "sha256": sha256_bytes(source_bytes)},
        "selection_sha256": sha256_bytes(args.selection.read_bytes()),
        "candidate": {
            "path": OUTPUT_REL,
            "sha256": sha256_bytes(output_bytes),
            "task_count": len(candidate),
            "size_counts": counts,
        },
        "rendering": {
            "provider_payload_fields": ["scenario_context", "agent_prompt"],
            "canonical_template": "Scenario context:\\n{scenario_context}\\n\\nTask:\\n{agent_prompt}",
            "context_delivery_task_ids": ["quanzhou_port_forecast_001", "sc_wacc_001"],
        },
        "changes": changed,
        "excluded_task_id": EXCLUDED,
        "replacement": {
            "status": "researcher_decision_required",
            "required_size": "L",
            "required_family": "strategy_and_classification",
            "required_kernel": "kraljic_or_equivalent_unique_strategy_classification",
            "reason": "No independently audited unused same-family L-sized reserve exists in the precommitted reserve population.",
        },
        "answer_fields_present": False,
        "provider_execution_authorized": False,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"WROTE {len(candidate)} answer-free candidate tasks; replacement remains blocked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
