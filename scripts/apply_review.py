#!/usr/bin/env python3
"""Apply the researchers' review decisions to the repository (ADR-R025).

The decisions are made on the review page (revisao-eusoumabel.web.app) and stored in
Firestore under a path derived from the review password. With --fetch they are exported
to analysis/review/decisions.json, which is versioned as evidence; without it the
existing export is used. The review items (ids, keys and suggestions) are in
analysis/review/items.json.

The script then:
- writes the confirmed subcategory of every reviewed type into
  analysis/type_mapping/type_mapping.csv (method manual, manual_generic or
  manual_out_of_scope, which map_types.py never overwrites);
- measures the agreement between the automatic mapping and the researchers on the
  blind sample, before replacing those rows with the researchers' answers;
- adds the violations confirmed in the ground-truth review to the sample metadata;
- writes analysis/review/review_report.md with the figures for the article.

Afterwards run validate_dataset.py, generate_ground_truth.py, calculate_metrics.py for
each round and compare_rounds.py.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
from collections import Counter
from pathlib import Path

from map_types import FIELDS, MAPPING_PATH, TAXONOMY_PATH

ROOT = Path(__file__).resolve().parent.parent
REVIEW_DIR = ROOT / "analysis" / "review"
ITEMS_PATH = REVIEW_DIR / "items.json"
DECISIONS_PATH = REVIEW_DIR / "decisions.json"
RESOLUTIONS_PATH = REVIEW_DIR / "resolutions.json"
REPORT_PATH = REVIEW_DIR / "review_report.md"
SAMPLES_DIR = ROOT / "dataset" / "samples"

# Public web configuration of the review page; access is controlled by the password hash.
FIRESTORE = "https://firestore.googleapis.com/v1/projects/site-343f3/databases/(default)/documents"
API_KEY = "AIzaSyA522cKMIPW6asGutmqHyD8fqUrjre_eSI"
REVIEWERS = {"mabel": "Mabel", "joao": "J", "consenso": "Mabel e J (consenso)"}


def fetch_decisions() -> dict:
    key = os.getenv("REVIEW_KEY")
    if not key:
        raise SystemExit("Set REVIEW_KEY to the SHA-256 of the review password to use --fetch.")
    decisions, token = {}, ""
    while True:
        url = f"{FIRESTORE}/revisao/{key}/decisions?pageSize=300&key={API_KEY}" + (f"&pageToken={token}" if token else "")
        # curl instead of urllib: some Python installs on macOS ship without root certificates.
        payload = json.loads(subprocess.run(["curl", "-sf", url], capture_output=True, text=True, check=True).stdout)
        for document in payload.get("documents", []):
            fields = {name: next(iter(value.values())) for name, value in document["fields"].items()}
            decisions[document["name"].rsplit("/", 1)[1]] = fields
        token = payload.get("nextPageToken", "")
        if not token:
            return dict(sorted(decisions.items()))


def owners(items: list[dict]) -> dict:
    """Same fixed split as the review page: items alternate in list order."""
    return {item["id"]: ("joao" if index % 2 else "mabel") for index, item in enumerate(items)}


def taxonomy_index() -> tuple[dict, dict]:
    taxonomy = json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))
    by_code, category_of = {}, {}
    for category, data in taxonomy["categories"].items():
        for key, item in data["violations"].items():
            by_code[item["code"]] = key
            category_of[item["code"]] = category
    return by_code, category_of


def mapping_row(choice: str, category_of: dict) -> tuple[str, str, str]:
    """Return (subcategory, category, method) for a choice made on the review page."""
    if choice == "GEN-SEM":
        return "", "semantics", "manual_generic"
    if choice == "GEN-INT":
        return "", "interaction", "manual_generic"
    if choice == "OUT":
        return "", "", "manual_out_of_scope"
    return choice, category_of[choice], "manual"


def cohen_kappa(pairs: list[tuple[str, str]]) -> float | None:
    if not pairs:
        return None
    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum(left[label] * right[label] for label in left) / (n * n)
    return round((observed - expected) / (1 - expected), 3) if expected < 1 else 1.0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fetch", action="store_true", help="Export the decisions from Firestore first (needs REVIEW_KEY).")
    parser.add_argument("--dry-run", action="store_true", help="Report what would change without writing.")
    args = parser.parse_args()

    if args.fetch:
        decisions = fetch_decisions()
        if not args.dry_run:
            DECISIONS_PATH.write_text(json.dumps(decisions, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    else:
        decisions = json.loads(DECISIONS_PATH.read_text(encoding="utf-8"))
    # Joint decisions taken after the individual review override the individual ones.
    resolved = []
    if RESOLUTIONS_PATH.exists():
        for item_id, decision in json.loads(RESOLUTIONS_PATH.read_text(encoding="utf-8")).items():
            if not item_id.startswith("_"):
                decisions[item_id] = decision
                resolved.append(item_id)
    items = json.loads(ITEMS_PATH.read_text(encoding="utf-8"))
    by_code, category_of = taxonomy_index()

    # Completeness per reviewer and tab.
    progress, pending = [], []
    for tab in ("map", "spot", "gt"):
        owner = owners(items[tab])
        for reviewer in ("mabel", "joao"):
            mine = [item for item in items[tab] if owner[item["id"]] == reviewer]
            done = [item for item in mine if decisions.get(item["id"], {}).get("choice") and decisions[item["id"]].get("choice") != "DISCUSS"]
            progress.append((tab, reviewer, len(done), len(mine)))
            pending += [item["id"] for item in mine if item not in done]

    with MAPPING_PATH.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    index = {(r["round"], r["model"], r["prompt"], r["raw_type"]): r for r in rows}

    # Blind sample: agreement with the automatic mapping, measured before any change.
    spot_pairs, spot_category_pairs = [], []
    for item in items["spot"]:
        choice = decisions.get(item["id"], {}).get("choice")
        row = index[(item["round"], item["model"], item["prompt"], item["type"])]
        if not choice:
            continue
        human, human_category, _ = mapping_row(choice, category_of)
        human_label = human or ("OUT" if choice == "OUT" else choice)
        spot_pairs.append((row["subcategory"], human_label))
        spot_category_pairs.append((row["category"], human_category))

    # Mapping and blind-sample decisions become manual rows.
    changed_map, altered = 0, []
    for item in items["map"] + items["spot"]:
        choice = decisions.get(item["id"], {}).get("choice")
        if not choice:
            continue
        row = index[(item["round"], item["model"], item["prompt"], item["type"])]
        subcategory, category, method = mapping_row(choice, category_of)
        row.update(subcategory=subcategory, category=category, method=method)
        changed_map += 1
        if "sug" in item and choice != item["sug"]:
            altered.append((item["id"], item["sug"], choice))

    # Ground-truth review: violations confirmed by the researchers.
    gt_changes, gt_kept, gt_discuss = [], [], []
    for item in items["gt"]:
        decision = decisions.get(item["id"], {})
        choice = decision.get("choice")
        if choice == "KEEP":
            gt_kept.append(item["id"])
        elif choice == "DISCUSS":
            gt_discuss.append(item["id"])
        elif choice == "FIX" and decision.get("sub"):
            gt_changes.append((item, decision["sub"], decision.get("note", ""), decision.get("by", "")))

    if not args.dry_run:
        with MAPPING_PATH.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        for item, code, note, by in gt_changes:
            path = SAMPLES_DIR / item["sample"] / "metadata.json"
            meta = json.loads(path.read_text(encoding="utf-8"))
            variant = meta["ground_truth"][item["variant"]]
            if any(v["id"] == code for v in variant["violations"]):
                continue
            variant["has_violation"] = True
            variant["violations"].append({
                "id": code,
                "type": by_code[code],
                "description": note or "Violation confirmed in the ground-truth review (ADR-R025).",
                "confidence": "review",
                "review": {"date": "2026-12", "reviewer": REVIEWERS.get(by, by)},
            })
            path.write_text(json.dumps(meta, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")

    agreement = sum(a == b for a, b in spot_pairs)
    category_agreement = sum(a == b for a, b in spot_category_pairs)
    lines = [
        "# Revisão do mapeamento e do ground truth (ADR-R025)", "",
        "## Progresso", "", "| Aba | Revisor | Decididos |", "| --- | --- | --- |",
        *[f"| {tab} | {REVIEWERS[r]} | {done}/{total} |" for tab, r, done, total in progress], "",
        "## Mapeamento assistido", "",
        f"- Tipos confirmados ou alterados: {changed_map - len(spot_pairs)} de {len(items['map'])}.",
        f"- Sugestões alteradas pelas pesquisadoras: {len(altered)}"
        + (f" ({', '.join(f'{i}: {s} → {c}' for i, s, c in altered)})." if altered else "."), "",
        "## Amostra cega do mapeamento automático", "",
        f"- Itens classificados: {len(spot_pairs)} de {len(items['spot'])}.",
        f"- Concordância na subcategoria: {agreement}/{len(spot_pairs)}"
        + (f" ({agreement / len(spot_pairs):.0%}), kappa de Cohen {cohen_kappa(spot_pairs)}." if spot_pairs else "."),
        f"- Concordância na categoria: {category_agreement}/{len(spot_category_pairs)}"
        + (f" ({category_agreement / len(spot_category_pairs):.0%})." if spot_category_pairs else "."), "",
        "## Revisão do ground truth", "",
        f"- Violações acrescentadas: {len(gt_changes)}"
        + (" (" + "; ".join(f"{i['sample']} {i['variant']}: {code}" for i, code, _, _ in gt_changes) + ")." if gt_changes else "."),
        f"- Decididas em conjunto depois da revisão individual: {len(resolved)}"
        + (f" ({', '.join(resolved)})." if resolved else "."),
        f"- Mantidas sem violação: {len(gt_kept)}. Para discutir: {len(gt_discuss)}"
        + (f" ({', '.join(gt_discuss)})." if gt_discuss else "."),
    ]
    missing_notes = [i["id"] for i, _, note, _ in gt_changes if not note]
    if missing_notes:
        lines.append(f"- Correções sem justificativa registrada: {', '.join(missing_notes)}.")
    if pending:
        lines += ["", f"Itens ainda sem decisão: {len(pending)}."]
    report = "\n".join(lines) + "\n"
    if not args.dry_run:
        REPORT_PATH.write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
