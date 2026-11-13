"""Regenerate the per-participant data in the paper's supplementary Table1.xlsx with NumPy only.

One seeded legacy NumPy generator, np.random.seed(42), draws 21 consecutive blocks of 54
normal values. Each block is column = round(normal(mean, sd, 54), 2). The (mean, sd) pairs are
the ones printed (or implied) in the paper's Tables 1 and 2; see PARAMS.

Writes compare.csv (published, generated, diff for every column) and exits non-zero unless
every one of the 1,134 numeric cells equals the generated value rounded to two decimals.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# (mean, sd) for the FMS group and the control group; None = column empty for controls
PARAMS = {
    "Age":               ((65.36, 6.63),  (64.89, 8.89)),
    "BMI":               ((25.63, 2.13),  (24.12, 1.98)),
    "Education_Years":   ((14.67, 2.56),  (16.86, 3.98)),
    "Duration_Months":   ((36.36, 12.34), None),
    "WPI":               ((9.36, 2.87),   None),
    "SS":                ((7.85, 2.78),   None),
    "Hip_JRS":           ((4.54, 1.72),   (2.01, 0.86)),
    "Knee_JRS":          ((3.97, 1.85),   (1.46, 0.67)),
    "Ankle_JRS":         ((3.35, 1.06),   (1.11, 1.32)),
    "Reaction_Time":     ((1.86, 0.37),   (0.89, 0.12)),
    "Max_Excursion":     ((6.23, 1.23),   (9.67, 1.34)),
    "Direction_Control": ((69.99, 8.88),  (92.63, 2.45)),
}
N = 54  # participants per group
COLS = list(PARAMS)  # spreadsheet column order (Gender, a text column, is not generated here)

rows = list(csv.DictReader(open(HERE / "fibromyalgia_table1.csv", encoding="utf-8")))
assert [r["Group"] for r in rows] == ["FMS"] * N + ["Control"] * N

np.random.seed(42)
gen = {}                       # (group, column) -> array of 54 generated values
for group, k in (("FMS", 0), ("Control", 1)):
    for c in COLS:             # all FMS columns in sheet order, then all control columns
        if PARAMS[c][k] is not None:
            mean, sd = PARAMS[c][k]
            gen[(group, c)] = np.random.normal(mean, sd, N)

out = []
n_ok = n_all = 0
per_col = {}
for i, r in enumerate(rows):
    group, j = r["Group"], i % N
    rec = {"sheet_row": i + 2, "Group": group}
    for c in COLS:
        if (group, c) not in gen:
            assert r[c] == "", (c, i)
            continue
        pub, g = float(r[c]), float(gen[(group, c)][j])
        d = pub - g
        rec[c + "_published"] = r[c]
        rec[c + "_generated"] = repr(g)
        rec[c + "_diff"] = "0" if d == 0 else f"{d:.2e}"
        ok = pub == round(g, 2)
        n_ok += ok
        n_all += 1
        k = per_col.setdefault((group, c), [0, 0])
        k[0] += ok
        k[1] += 1
    out.append(rec)

fields = ["sheet_row", "Group"] + [c + s for c in COLS for s in ("_published", "_generated", "_diff")]
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fields, restval="")
    w.writeheader()
    w.writerows(out)

for (group, c), (a, b) in per_col.items():
    print(f"{group:8s} {c:18s} {a} of {b}")
print(f"\n{n_ok} of {n_all} cells reproduced (published == round(generated, 2)).")
sys.exit(0 if n_ok == n_all else 1)
