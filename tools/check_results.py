#!/usr/bin/env python3
"""Regenerate all versioned model outputs and compare their semantic CSV values."""
from __future__ import annotations

import csv
import math
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOBS = (
    ("etudes.flettner.rotor_model", "sensibilite_rotor.csv",
     {"wind_m_s", "wind_to_deg", "axial_force_n", "saved_shaft_kw",
      "rotor_electric_kw", "net_fuel_equivalent_kw", "net_saving_percent"}),
    ("etudes.combinaisons.hybrid_budgets", "assemblages_scenarios.csv", {"value"}),
    ("etudes.combinaisons.frontier", "frontieres_assemblages.csv", {"value"}),
)
REL_TOL = 1e-10
ABS_TOL = 1e-9


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.reader(file, strict=True)
        header = next(reader, [])
        rows = list(reader)
    if not header or len(header) != len(set(header)):
        raise ValueError(f"{path}: invalid header")
    if not rows or any(len(row) != len(header) for row in rows):
        raise ValueError(f"{path}: missing or malformed rows")
    return header, rows


def compare_csv(expected, actual, numerical):
    fields, left = read_csv(expected)
    actual_fields, right = read_csv(actual)
    if fields != actual_fields or not numerical <= set(fields):
        raise ValueError(f"{expected.name}: columns differ")
    if len(left) != len(right):
        raise ValueError(f"{expected.name}: row count {len(left)} != {len(right)}")
    for number, (a, b) in enumerate(zip(left, right), start=2):
        for field, x, y in zip(fields, a, b):
            if field in numerical:
                x, y = float(x), float(y)
                same = (math.isfinite(x) and math.isfinite(y)
                        and math.isclose(x, y, rel_tol=REL_TOL, abs_tol=ABS_TOL))
            else:
                same = x == y
            if not same:
                raise ValueError(f"{expected.name}:{number}:{field}: {x!r} != {y!r}")


def main():
    with tempfile.TemporaryDirectory() as tmp:
        for module, name, numerical in JOBS:
            generated = Path(tmp) / name
            subprocess.run([sys.executable, "-m", module, "--out", str(generated)],
                           cwd=ROOT, check=True)
            compare_csv(ROOT / "resultats" / name, generated, numerical)
            print(f"OK: {name} reproduced")


if __name__ == "__main__":
    main()
