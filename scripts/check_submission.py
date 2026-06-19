#!/usr/bin/env python3
import argparse
import csv
from pathlib import Path


def check_submission(path: Path, id_column: str, target_column: str):
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise SystemExit("empty CSV or missing header")

        missing = [col for col in [id_column, target_column] if col not in reader.fieldnames]
        if missing:
            raise SystemExit(f"missing required columns: {missing}")

        row_count = 0
        seen_ids = set()
        for row in reader:
            row_count += 1
            sample_id = row[id_column]
            target = row[target_column]
            if sample_id == "":
                raise SystemExit(f"row {row_count}: empty id")
            if sample_id in seen_ids:
                raise SystemExit(f"row {row_count}: duplicate id {sample_id}")
            if target == "":
                raise SystemExit(f"row {row_count}: empty target")
            seen_ids.add(sample_id)

    print(f"ok: {row_count} rows, columns={reader.fieldnames}")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--id-column", default="id")
    parser.add_argument("--target-column", default="target")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    check_submission(args.csv_path, args.id_column, args.target_column)

