#!/usr/bin/env python3
import ast
import json
import logging
import re
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

import pandas as pd


LOG = logging.getLogger("etl_bronze_to_silver")


@dataclass(frozen=True)
class Paths:
    repo_root: Path
    ctts_dir: Path
    retail_dir: Path
    ports_dir: Path
    econ_train_csv: Path
    silver_dir: Path


def _repo_paths() -> Paths:
    repo_root = Path(__file__).resolve().parents[1]
    return Paths(
        repo_root=repo_root,
        ctts_dir=repo_root / "data" / "knowledge_base" / "ctts",
        retail_dir=repo_root / "data" / "numbers" / "retail",
        ports_dir=repo_root / "data" / "numbers" / "ports",
        econ_train_csv=repo_root
        / "data"
        / "numbers"
        / "economics"
        / "econ_logic_qa"
        / "data"
        / "train.csv",
        silver_dir=repo_root / "data" / "silver",
    )


def _uuid4_str() -> str:
    return str(uuid.uuid4())


def _is_nan(value: Any) -> bool:
    if isinstance(value, (list, tuple, dict, set)):
        return False
    try:
        res = pd.isna(value)
    except Exception:
        return False
    return bool(res) if isinstance(res, (bool,)) else False


def _clean_json_value(value: Any) -> Any:
    if _is_nan(value):
        return None
    if isinstance(value, (pd.Timestamp,)):
        return value.isoformat()
    return value


def _safe_literal_list(value: Any, *, context: str) -> List[str]:
    if value is None or _is_nan(value):
        return []
    if isinstance(value, list):
        return [str(v) for v in value]
    if isinstance(value, tuple):
        return [str(v) for v in value]
    if isinstance(value, str):
        stripped = value.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            try:
                parsed = ast.literal_eval(stripped)
                if isinstance(parsed, list):
                    return [str(v) for v in parsed]
            except Exception as exc:
                LOG.warning("Failed to parse list literal (%s): %r (%s)", context, value, exc)
        return [value]
    return [str(value)]


def _infer_domain_tag(filename: str, intent: str) -> str:
    name = filename.lower()
    rules: List[Tuple[re.Pattern[str], str]] = [
        (re.compile(r"(mrp|material)"), "mrp"),
        (re.compile(r"(capacity)"), "capacity_planning"),
        (re.compile(r"(inventory|safety_stock|eoq)"), "inventory"),
        (re.compile(r"(scheduling|toc|dbr)"), "scheduling"),
        (re.compile(r"(quality|iso|tqm)"), "quality"),
    ]
    for pattern, tag in rules:
        if pattern.search(name):
            return tag

    intent_l = (intent or "").lower()
    for pattern, tag in rules:
        if pattern.search(intent_l):
            return tag
    return "general"


def extract_ctts(ctts_dir: Path) -> List[Dict[str, Any]]:
    records: List[Dict[str, Any]] = []
    required = {"intent", "required_variables", "mathematical_constraints", "suggested_tools"}

    for path in sorted(ctts_dir.glob("*.json")):
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            LOG.warning("CTTs: skipping unreadable JSON file %s (%s)", path.name, exc)
            continue

        if isinstance(raw, list):
            ctts = raw
        elif isinstance(raw, dict) and isinstance(raw.get("ctts"), list):
            ctts = raw["ctts"]
        else:
            LOG.warning("CTTs: skipping unrecognized structure %s", path.name)
            continue

        for idx, ctt in enumerate(ctts):
            if not isinstance(ctt, dict):
                LOG.warning("CTTs: skipping non-dict record %s[%d]", path.name, idx)
                continue
            missing = required - set(ctt.keys())
            if missing:
                LOG.warning("CTTs: skipping record with missing keys %s in %s[%d]", sorted(missing), path.name, idx)
                continue

            intent = str(ctt.get("intent", "")).strip()
            rec = {
                "id": _uuid4_str(),
                "domain_tag": _infer_domain_tag(path.name, intent),
                "intent": intent,
                "required_variables": _safe_literal_list(
                    ctt.get("required_variables"), context=f"{path.name}[{idx}].required_variables"
                ),
                "mathematical_constraints": str(ctt.get("mathematical_constraints", "")).strip(),
                "suggested_tools": _safe_literal_list(
                    ctt.get("suggested_tools"), context=f"{path.name}[{idx}].suggested_tools"
                ),
                "source_file": path.name,
            }
            records.append(rec)

    return records


RETAIL_CATEGORY_MAP = {
    0: "Beverages",
    1: "Dairy",
    2: "Household",
    3: "Personal Care",
    4: "Snacks",
}


def _retail_product_category(value: Any, *, source: str, row_index: int) -> Optional[str]:
    if value is None or _is_nan(value):
        return None
    if isinstance(value, str):
        s = value.strip()
        # If numeric string, attempt mapping.
        if re.fullmatch(r"\d+", s):
            try:
                code = int(s)
                if code in RETAIL_CATEGORY_MAP:
                    return RETAIL_CATEGORY_MAP[code]
                LOG.warning("Retail: unexpected Product_Category code %r at %s[%d]", code, source, row_index)
                return s
            except Exception:
                return s
        return s
    if isinstance(value, (int,)):
        code = int(value)
        if code in RETAIL_CATEGORY_MAP:
            return RETAIL_CATEGORY_MAP[code]
        LOG.warning("Retail: unexpected Product_Category code %r at %s[%d]", code, source, row_index)
        return str(code)
    try:
        # handle numpy ints
        code = int(value)
        if code in RETAIL_CATEGORY_MAP:
            return RETAIL_CATEGORY_MAP[code]
        LOG.warning("Retail: unexpected Product_Category code %r at %s[%d]", code, source, row_index)
        return str(code)
    except Exception:
        return str(value)


def _to_number(value: Any) -> Optional[float]:
    if value is None or _is_nan(value):
        return None
    try:
        num = pd.to_numeric(value, errors="coerce")
    except Exception:
        return None
    if _is_nan(num):
        return None
    try:
        # Convert numpy scalars to native python
        return float(num) if isinstance(num, (float, int)) else float(num.item())
    except Exception:
        try:
            return float(num)
        except Exception:
            return None


def extract_retail_numbers(retail_dir: Path) -> List[Dict[str, Any]]:
    records: List[Dict[str, Any]] = []
    for path in sorted(retail_dir.rglob("*.csv")):
        try:
            df = pd.read_csv(path)
        except Exception as exc:
            LOG.warning("Retail: skipping unreadable CSV %s (%s)", path, exc)
            continue

        for row_index, row in df.iterrows():
            try:
                sales_volume = _to_number(row.get("Sales_Volume"))
                price = _to_number(row.get("Price"))
                if price is None:
                    price = _to_number(row.get("new_price"))
                supplier_cost = _to_number(row.get("Supplier_Cost"))
                replenishment_lead_time = _to_number(row.get("Replenishment_Lead_Time"))
                stock_level = _to_number(row.get("Stock_Level"))

                if sales_volume is None and row.get("Sales_Volume") is not None:
                    LOG.warning("Retail: Sales_Volume could not be parsed at %s[%d]", path.name, row_index)

                record_id = _uuid4_str()
                rec = {
                    "id": record_id,
                    "product_category": _retail_product_category(
                        row.get("Product_Category"), source=path.name, row_index=int(row_index)
                    ),
                    "sales_volume": sales_volume,
                    "price": price,
                    "supplier_cost": supplier_cost,
                    "replenishment_lead_time": replenishment_lead_time,
                    "stock_level": stock_level,
                    # ADR-008 aliases
                    "sku_id": record_id,
                    "daily_demand": sales_volume,
                    "unit_cost": supplier_cost,
                    "lead_time_days": replenishment_lead_time,
                }
                records.append({k: _clean_json_value(v) for k, v in rec.items()})
            except Exception as exc:
                LOG.warning("Retail: skipping row %s[%d] (%s)", path.name, row_index, exc)
                continue

    return records


def _canonical_entity_key(name: str) -> str:
    s = name.lower().strip()
    s = re.sub(r"^port of\s+", "", s)
    s = re.sub(r"[^a-z0-9\s]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _choose_entity_name(row: pd.Series) -> Optional[str]:
    preferred_cols = [
        "Name [Entity Name]",
        "port_name [Port name (string, max 255 characters).]",
        "port_name [Port Name (string, max 255 characters).]",
        "terminal_name [Terminal name (string, max 255 characters).]",
        "terminal_name [Terminal Name (string, max 255 characters).]",
    ]
    for col in preferred_cols:
        if col in row and not _is_nan(row.get(col)):
            val = row.get(col)
            if isinstance(val, str) and val.strip():
                return val.strip()
    # fallback: any column that ends with [Entity Name]
    for col in row.index:
        if col.endswith("[Entity Name]") and not _is_nan(row.get(col)):
            val = row.get(col)
            if isinstance(val, str) and val.strip():
                return val.strip()
    return None


def _normalize_ports_attribute_key(column_name: str) -> str:
    key = column_name
    if " [" in key:
        key = key.split(" [", 1)[0]
    key = key.strip()
    return key


def _ports_base_entities_from_csvs(ports_dir: Path) -> Dict[str, Dict[str, Any]]:
    entities: Dict[str, Dict[str, Any]] = {}
    for path in sorted(ports_dir.glob("entities-*.csv")):
        try:
            df = pd.read_csv(path)
        except Exception as exc:
            LOG.warning("Ports: skipping unreadable CSV %s (%s)", path.name, exc)
            continue

        for row_index, row in df.iterrows():
            try:
                entity_name = _choose_entity_name(row)
                if not entity_name:
                    LOG.warning("Ports: missing entity name at %s[%d]", path.name, row_index)
                    continue
                key = _canonical_entity_key(entity_name)

                if key not in entities:
                    entities[key] = {
                        "id": _uuid4_str(),
                        "entity_name": entity_name,
                        "attributes": {},
                    }
                # Prefer first-seen display name; but if existing is generic and new is more specific, update.
                if len(entity_name) > len(str(entities[key].get("entity_name", ""))):
                    entities[key]["entity_name"] = entity_name

                attrs: Dict[str, Any] = entities[key]["attributes"]
                for col in df.columns:
                    if "Reasoning" in col or "Citations" in col:
                        continue
                    val = row.get(col)
                    val = _clean_json_value(val)
                    if val is None:
                        continue
                    attr_key = _normalize_ports_attribute_key(col)
                    # Keep identity fields too (useful for traceability / joins).
                    attrs[attr_key] = val
            except Exception as exc:
                LOG.warning("Ports: skipping row %s[%d] (%s)", path.name, row_index, exc)
                continue

    return entities


def _find_best_entity_match(
    entities: Dict[str, Dict[str, Any]], name: str, *, context: str
) -> Optional[Dict[str, Any]]:
    key = _canonical_entity_key(name)
    if not key:
        return None
    if key in entities:
        return entities[key]

    candidates = [k for k in entities.keys() if k and (k in key or key in k)]
    if not candidates:
        LOG.warning("Ports JSON augment: no match for %r (%s)", name, context)
        return None

    # Prefer closest length match.
    candidates.sort(key=lambda k: abs(len(k) - len(key)))
    if len(candidates) > 1 and abs(len(candidates[0]) - len(key)) == abs(len(candidates[1]) - len(key)):
        LOG.warning("Ports JSON augment: ambiguous match for %r (%s): %r", name, context, candidates[:5])
    return entities[candidates[0]]


def _merge_attribute(attrs: Dict[str, Any], key: str, value: Any) -> None:
    value = _clean_json_value(value)
    if value is None:
        return
    attrs[key] = value


def _ports_augment_from_parallel_jsons(ports_dir: Path, entities: Dict[str, Dict[str, Any]]) -> None:
    max_string_len = 2000
    for path in sorted(ports_dir.glob("Parallel_*.json")):
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            LOG.warning("Ports: skipping unreadable JSON %s (%s)", path.name, exc)
            continue

        if not isinstance(raw, dict):
            continue
        output = raw.get("output")
        if not isinstance(output, dict):
            continue

        # Case 1: Tri-Hub style port_profiles list
        port_profiles = output.get("port_profiles")
        if isinstance(port_profiles, list):
            for idx, profile in enumerate(port_profiles):
                if not isinstance(profile, dict):
                    continue
                port_name = profile.get("port_name")
                if not port_name:
                    continue
                entity = _find_best_entity_match(entities, str(port_name), context=f"{path.name}:port_profiles[{idx}]")
                if not entity:
                    continue
                attrs = entity["attributes"]
                _merge_attribute(attrs, "report_tri_hub.port_profile", profile)

        # Case 2: Ultra-Large readiness metrics dict with port_name
        metrics = output.get("comparative_ulcv_readiness_metrics")
        if isinstance(metrics, dict) and metrics.get("port_name"):
            port_name = str(metrics.get("port_name"))
            entity = _find_best_entity_match(entities, port_name, context=f"{path.name}:comparative_ulcv_readiness_metrics")
            if entity:
                attrs = entity["attributes"]
                m = dict(metrics)
                m.pop("port_name", None)
                _merge_attribute(attrs, "report_ulcv.ulcv_readiness_metrics", m)

        # Case 3: prefixed blocks (rotterdam_/hamburg_/antwerp_bruges_)
        for prefix, entity_guess in [
            ("rotterdam_", "Rotterdam"),
            ("hamburg_", "Hamburg"),
            ("antwerp_bruges_", "Antwerp-Bruges"),
        ]:
            relevant: Dict[str, Any] = {}
            for k, v in output.items():
                if not isinstance(k, str) or not k.startswith(prefix):
                    continue
                if isinstance(v, str) and len(v) > max_string_len:
                    LOG.warning("Ports JSON augment: skipping long field %s.%s (%d chars)", path.name, k, len(v))
                    continue
                relevant[k] = v
            if not relevant:
                continue

            entity = _find_best_entity_match(entities, entity_guess, context=f"{path.name}:{prefix}*")
            if not entity:
                continue
            attrs = entity["attributes"]
            _merge_attribute(attrs, f"report_ulcv.{prefix.rstrip('_')}_blocks", relevant)


def extract_ports_entities(ports_dir: Path) -> List[Dict[str, Any]]:
    entities = _ports_base_entities_from_csvs(ports_dir)
    _ports_augment_from_parallel_jsons(ports_dir, entities)
    return list(entities.values())


def extract_econ_stories(train_csv: Path) -> List[Dict[str, Any]]:
    try:
        df = pd.read_csv(train_csv)
    except Exception as exc:
        LOG.error("Economics: failed to read train.csv %s (%s)", train_csv, exc)
        return []

    records: List[Dict[str, Any]] = []
    expected_cols = ["Question", "A", "B", "C", "D", "Answer"]
    for col in expected_cols:
        if col not in df.columns:
            LOG.error("Economics: missing expected column %r in %s", col, train_csv)
            return []

    for row_index, row in df.iterrows():
        try:
            q = str(row.get("Question", "")).strip()
            a = str(row.get("A", "")).strip()
            b = str(row.get("B", "")).strip()
            c = str(row.get("C", "")).strip()
            d = str(row.get("D", "")).strip()
            ans_raw = str(row.get("Answer", "")).strip()

            narrative_context = "\n".join(
                [
                    f"Question: {q}",
                    f"A: {a}",
                    f"B: {b}",
                    f"C: {c}",
                    f"D: {d}",
                    f"Answer: {ans_raw}",
                ]
            )

            events = {"A": a, "B": b, "C": c, "D": d}
            seq_letters = [tok.strip() for tok in re.split(r"[,\s]+", ans_raw) if tok.strip()]
            seq_parts: List[str] = []
            for letter in seq_letters:
                up = letter.upper()
                if up in events and events[up]:
                    seq_parts.append(f"{up} -> {events[up]}")
            logical_resolution = "; ".join(seq_parts) if seq_parts else ans_raw

            records.append(
                {
                    "id": _uuid4_str(),
                    "narrative_context": narrative_context,
                    "logical_resolution": logical_resolution,
                }
            )
        except Exception as exc:
            LOG.warning("Economics: skipping row train.csv[%d] (%s)", row_index, exc)
            continue

    return records


def _write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    paths = _repo_paths()

    if not paths.ctts_dir.exists():
        LOG.error("Missing CTTs directory: %s", paths.ctts_dir)
        return 2
    if not paths.retail_dir.exists():
        LOG.error("Missing retail directory: %s", paths.retail_dir)
        return 2
    if not paths.ports_dir.exists():
        LOG.error("Missing ports directory: %s", paths.ports_dir)
        return 2
    if not paths.econ_train_csv.exists():
        LOG.error("Missing econ train.csv: %s", paths.econ_train_csv)
        return 2

    paths.silver_dir.mkdir(parents=True, exist_ok=True)

    silver_ctts = extract_ctts(paths.ctts_dir)
    silver_retail = extract_retail_numbers(paths.retail_dir)
    silver_ports = extract_ports_entities(paths.ports_dir)
    silver_econ = extract_econ_stories(paths.econ_train_csv)

    _write_json(paths.silver_dir / "silver_ctts.json", silver_ctts)
    _write_json(paths.silver_dir / "silver_retail_numbers.json", silver_retail)
    _write_json(paths.silver_dir / "silver_ports_entities.json", silver_ports)
    _write_json(paths.silver_dir / "silver_econ_stories.json", silver_econ)

    LOG.info("Wrote %d CTT records to data/silver/silver_ctts.json", len(silver_ctts))
    LOG.info("Wrote %d retail records to data/silver/silver_retail_numbers.json", len(silver_retail))
    LOG.info("Wrote %d ports entities to data/silver/silver_ports_entities.json", len(silver_ports))
    LOG.info("Wrote %d econ stories to data/silver/silver_econ_stories.json", len(silver_econ))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
