#!/usr/bin/env python3
"""Normalize raw experiment output into a reproducible analysis-ready schema."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_ROOT = ROOT / "results" / "raw"
NORMALIZED_ROOT = ROOT / "results" / "normalized"


def response_violations(response) -> list[dict]:
    """The violations of a response, as a list, for both response schemas.

    Schemas v1 and v2 return a list under "violations"; schema v3 returns a single
    object, or null, under "violation".
    """
    if not isinstance(response, dict):
        return []
    if "violation" in response:
        item = response["violation"]
        return [item] if isinstance(item, dict) else []
    return [item for item in response.get("violations", []) if isinstance(item, dict)]


def iterate_raw_records():
    for raw_file in sorted(RAW_ROOT.rglob("run_*.json")):
        with raw_file.open("r", encoding="utf-8") as handle:
            yield raw_file, json.load(handle)


def main():
    count = 0
    for raw_file, record in iterate_raw_records():
        response = record.get("response", {})
        violations = response_violations(response)
        status = record.get("status", "ok")
        request = record.get("request", {})
        normalized = {
            "experiment_id": record.get("experiment_id"),
            "round": raw_file.relative_to(RAW_ROOT).parts[0],
            "case_id": record.get("case_id"),
            "sample_id": request.get("sample_id"),
            "variant": request.get("variant"),
            "category": request.get("category"),
            "provider": record.get("provider"),
            "model": record.get("model"),
            "prompt": record.get("prompt"),
            "run": record.get("run"),
            "status": status,
            "valid": status == "ok",
            "predicted_has_violation": bool(violations),
            "predicted_violations": [item.get("type") for item in violations if "type" in item],
            "predicted_confidences": [item.get("confidence") for item in violations if "confidence" in item],
            "predicted_severities": [item.get("severity") for item in violations if "severity" in item],
            "predicted_count": len(violations),
        }
        out_path = NORMALIZED_ROOT / raw_file.relative_to(RAW_ROOT)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(normalized, ensure_ascii=False, indent=2), encoding="utf-8")
        count += 1

    print(f"Normalized {count} raw result files.")


if __name__ == "__main__":
    main()
