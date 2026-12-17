"""Summarize timed collection trials from a benchtop water-flow test."""
import csv
from collections import defaultdict
from math import isfinite
from pathlib import Path
from statistics import mean, stdev
import sys


def flow_ml_min(volume_ml, elapsed_s):
    if not (isfinite(volume_ml) and volume_ml >= 0):
        raise ValueError("volume must be finite and nonnegative")
    if not (isfinite(elapsed_s) and elapsed_s > 0):
        raise ValueError("collection time must be positive")
    return 60.0 * volume_ml / elapsed_s


def summarize(path):
    """Group by setup and motor voltage. Each trial gets equal weight."""
    groups = defaultdict(list)
    with Path(path).open(newline="", encoding="utf-8-sig") as source:
        for line, row in enumerate(csv.DictReader(source), start=2):
            try:
                setup = row["setup"].strip()
                voltage = float(row["voltage_V"])
                if not setup or not isfinite(voltage) or voltage < 0:
                    raise ValueError("invalid group or voltage")
                rate = flow_ml_min(float(row["volume_mL"]), float(row["time_s"]))
            except (TypeError, AttributeError, KeyError, ValueError) as exc:
                raise ValueError(f"Invalid input at row {line}: {exc}") from exc
            groups[(setup, voltage)].append(rate)
    if not groups:
        raise ValueError("No trials found")
    for (setup, voltage), trials in sorted(groups.items()):
        spread = stdev(trials) if len(trials) > 1 else None
        yield setup, voltage, len(trials), mean(trials), spread


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("example_water_trials.csv")
    print("Setup            Volts   Runs   Mean (mL/min)   Sample SD (mL/min)")
    for name, volts, n, avg, sd in summarize(path):
        spread = "n/a" if sd is None else f"{sd:.3f}"
        print(f"{name:<16} {volts:5.2f} {n:6d} {avg:15.3f} {spread:20}")
