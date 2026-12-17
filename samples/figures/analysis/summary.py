"""Write a self-contained SVG directly; use Run Figure Task, not Managed Rebuild.

Usage: python3 analysis/summary.py data/decay.csv figures/decay-summary.svg
Only the Python standard library is needed.
"""

import csv
from pathlib import Path
import sys


def main(data_path: str, output_path: str) -> None:
    with open(data_path, newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    points = " ".join(
        f"{50 + float(row['time_s']) * 50:g},{250 - float(row['activity']) * 0.2:g}"
        for row in rows
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320" role="img" aria-labelledby="title desc">
  <title id="title">Decay summary</title>
  <desc id="desc">Activity drops from 1000 to 50 counts per second over ten seconds.</desc>
  <rect width="640" height="320" fill="white"/>
  <g fill="#24292f" font-family="sans-serif" font-size="16">
    <text x="50" y="28">Decay summary (Python standard library)</text>
    <text x="220" y="300">Time (seconds, 0 to 10)</text>
    <text x="55" y="275">0</text><text x="540" y="275">10</text>
    <text x="8" y="55">1000</text><text x="25" y="250">0</text>
  </g>
  <path d="M50 45V250H560" fill="none" stroke="#57606a"/>
  <polyline points="{points}" fill="none" stroke="#1f6feb" stroke-width="3"/>
</svg>
'''
    Path(output_path).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: summary.py <data.csv> <out.svg>")
    main(sys.argv[1], sys.argv[2])
