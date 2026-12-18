"""Read-only checks for two blinded runs. No network requests or ledger writes."""
import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate JSON key")
        obj[key] = value
    return obj


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"),
                      object_pairs_hook=unique_object)


def validate(kind, data):
    schema = load(ROOT / "schemas" / f"{kind}.schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    error = next(validator.iter_errors(data), None)
    if error:
        # Do not echo abstracts, reasons or other potentially private values.
        raise ValueError(f"{kind} {error.json_path}: failed {error.validator}")


def index(rows):
    result = {r["record_id"]: r for r in rows}
    if len(result) != len(rows):
        raise ValueError("Repeated record_id within one file")
    return result


def expected(checks):
    if "not_met" in checks.values():
        return "exclude"
    if "unknown" in checks.values():
        return "unclear"
    return "include"


def compare(request, first, second):
    validate("request", request)
    records = index(request["records"])
    runs = []
    flags = []
    for run in (first, second):
        validate("response", run)
        for field in ("protocol_version", "criteria_version", "batch_id", "stage"):
            if run[field] != request[field]:
                raise ValueError(f"Mismatch in {field}")
        rows = index(run["results"])
        if rows.keys() - records.keys():
            raise ValueError("Unexpected record_id")
        for rid, row in rows.items():
            checks = row["criteria_items_checked"]
            if set(checks) != set(request["required_items"]):
                raise ValueError(f"Incorrect criteria keys for {rid}")
            if row["decision"] != expected(checks):
                flags.append({"record_id": rid, "run_id": run["run_id"],
                              "issue": "decision_conflicts_with_required_items"})
        runs.append(rows)
    for field in ("evaluator_id", "run_id"):
        if first[field] == second[field]:
            raise ValueError(f"Repeated {field}")
    a, b = runs
    agree, disagree, pending, unclear = [], [], [], []
    for rid in records:
        missing = [run["run_id"] for run, rows in zip((first, second), runs)
                   if rid not in rows]
        if missing:
            pending.append({"record_id": rid, "missing_runs": missing})
            continue
        if a[rid]["decision"] == b[rid]["decision"]:
            agree.append(rid)
            if a[rid]["decision"] == "unclear":
                unclear.append(rid)
        else:
            disagree.append(rid)
    paired = len(agree) + len(disagree)
    return {"batch_id": request["batch_id"], "stage": request["stage"],
            "criteria_version": request["criteria_version"],
            "n_requested": len(records), "n_paired": paired,
            "n_agree": len(agree), "n_disagree": len(disagree), "n_pending": len(pending),
            "raw_agreement": len(agree) / paired if paired else None,
            "agree": agree, "disagree": disagree, "pending": pending,
            "both_unclear": unclear, "flags": flags,
            "human_review_required": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("first", type=Path)
    parser.add_argument("second", type=Path)
    args = parser.parse_args()
    try:
        report = compare(load(args.request), load(args.first), load(args.second))
    except (OSError, ValueError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
