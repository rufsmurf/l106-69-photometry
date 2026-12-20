"""Recompute the L 106-69 visit from visit.csv with Python 3 (standard library).
The fitted reference flux for each exposure is an input. There is no network I/O.
Reported errors exclude common calibration errors. See the accompanying note.
"""
import csv
from math import sqrt
from pathlib import Path

with Path(__file__).with_name("visit.csv").open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
assert len(rows) == len({row["image"] for row in rows}) == 9
selected = [row for row in rows if (int(row["flag"]) & 0x617) == 0 and 0 < float(row["error_mJy"]) < float("inf")]
assert len(selected) == 8
assert all((r in selected) == (r["used"] == "True") for r in rows)


def estimate(label, sample):
    total_weight = 0.0
    weighted_sum = 0.0
    for row in sample:
        flux = float(row["flux_mJy"])
        baseline = float(row["reference_mJy"])
        error = float(row["error_mJy"])
        weight = (baseline / error) ** 2
        total_weight += weight
        weighted_sum += weight * (flux / baseline - 1)
    excess = 100 * weighted_sum / total_weight
    error_pp = 100 / sqrt(total_weight)
    print(f"{label:<16} n={len(sample)}  excess {excess:+.2f}%  formal error {error_pp:.2f} pp")
    return excess, error_pp


if __name__ == "__main__":
    value, formal = estimate("Primary", selected)
    print(f"Primary error with historical scatter scaling: {formal * 1.07271:.2f} pp")
    estimate("All", rows)
    estimate("Flag zero", [r for r in rows if int(r["flag"]) == 0])
    for camera in ("bm", "bn", "bp"):
        estimate("Without " + camera, [r for r in selected if not r["image"].startswith(camera)])
