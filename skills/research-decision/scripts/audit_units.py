"""Read an anonymized result/source map. Exit 0 clean, 1 review, 2 bad input."""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

FIELDS = ("report_id", "study_id", "cohort_id", "synthesis_id", "result_id")


def counts(rows):
    names = ("reports", "studies", "cohorts", "syntheses", "results")
    return {name: len({row[i] for row in rows}) for i, name in enumerate(names)}


def audit(source):
    reader = csv.DictReader(source, strict=True)
    header = reader.fieldnames or []
    if len(set(header)) != len(header) or not all(field in header for field in FIELDS):
        raise ValueError("Expected unique headers including " + ", ".join(FIELDS))

    first = {}
    issues = []
    analyses = defaultdict(list)
    # Each relationship must be checked separately. Reuse across analyses is allowed.
    checks = [
        ((1,), (2,), "cohort_multiple_studies"),
        ((1, 2), (4,), "result_inconsistent_origin"),
        ((0,), (4,), "result_multiple_reports"),
        ((4,), (3, 2), "multiple_results_per_cohort"),
    ]
    groups = [defaultdict(set) for _ in checks]
    for record in reader:
        if None in record or None in record.values():
            raise ValueError(f"Row width mismatch near line {reader.line_num}")
        row = tuple(record[key].strip() for key in FIELDS)
        if not all(row):
            raise ValueError(f"Missing ID near line {reader.line_num}")
        if row in first:
            issues.append({"code": "duplicate_row", "lines": [first[row], reader.line_num]})
            continue
        first[row] = reader.line_num
        analyses[row[3]].append(row)
        for group, (values, keys, _) in zip(groups, checks):
            group[tuple(row[i] for i in keys)].add(tuple(row[i] for i in values))

    if not first:
        raise ValueError("No data rows")
    for group, (values, keys, code) in zip(groups, checks):
        for key, linked in sorted(group.items()):
            if len(linked) > 1:
                issues.append({"code": code, **dict(zip((FIELDS[i] for i in keys), key)),
                               "linked": [dict(zip((FIELDS[i] for i in values), item))
                                          for item in sorted(linked)]})
    return {"counts": counts(first),
            "by_synthesis": {k: counts(v) for k, v in sorted(analyses.items())},
            "review": issues}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    path = parser.parse_args().csv_file
    try:
        with path.open(encoding="utf-8-sig", newline="") as source:
            output = audit(source)
    except (OSError, ValueError, csv.Error) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 1 if output["review"] else 0


if __name__ == "__main__":
    sys.exit(main())
