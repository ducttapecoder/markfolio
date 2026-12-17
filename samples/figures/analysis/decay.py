"""Plot the decay measurements and write the figure as a PNG.

Usage: python analysis/decay.py data/decay.csv .markfolio/figure-staging/decay-python.png

Needs Python 3 with matplotlib (for example `pip install matplotlib`); MarkFolio
installs neither. The figure is written to the path given, in one save, before
the program exits: what a Managed Rebuild expects of its task.
"""

import csv
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def main(data_path: str, out_path: str) -> None:
    with open(data_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    time = [float(row["time_s"]) for row in rows]
    activity = [float(row["activity"]) for row in rows]

    fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=100)
    ax.plot(time, activity, marker="o", color="#1f6feb")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Activity (counts/s)")
    ax.set_title("Decay (Python, matplotlib)")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    # The staging folder is git-ignored, so a fresh copy has none until a rebuild makes it.
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    fig.savefig(out_path, format="png")
    plt.close(fig)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: decay.py <data.csv> <out.png>")
    main(sys.argv[1], sys.argv[2])
