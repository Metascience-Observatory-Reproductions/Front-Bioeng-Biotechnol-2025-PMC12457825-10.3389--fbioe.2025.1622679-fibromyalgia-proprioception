"""Consistency checks between the supplementary Table1.xlsx data and the paper's own tables.
No generator is needed except in check 7 (a search for the Gender column).

1. Tables 1 and 2: printed means and SDs vs the recipe parameters vs the data's own statistics.
2. Table 2: mean differences and Cohen's d, from the parameters and from the data.
3. Table 1: p-values for age, education and BMI, from the parameters and from the data.
4. Results: Pearson correlations within the FMS group, as printed and in the data.
5. Table 3: regression coefficients, as printed and in the data.
6. Inclusion criteria and value ranges in the FMS rows.
7. Gender: counts vs Table 1, and a search for a generator recipe.

Run:  python checks.py      (numpy and scipy)
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "fibromyalgia_table1.csv", encoding="utf-8")))


def col(group, c):
    return np.array([float(r[c]) for r in rows if r["Group"] == group and r[c] != ""])


# recipe parameters (replay.py) and what the paper prints for them: (FMS, control), "mean ± SD"
RECIPE = {
    "Age": ((65.36, 6.63), (64.89, 8.89)), "BMI": ((25.63, 2.13), (24.12, 1.98)),
    "Education_Years": ((14.67, 2.56), (16.86, 3.98)), "Duration_Months": ((36.36, 12.34), None),
    "WPI": ((9.36, 2.87), None), "SS": ((7.85, 2.78), None),
    "Hip_JRS": ((4.54, 1.72), (2.01, 0.86)), "Knee_JRS": ((3.97, 1.85), (1.46, 0.67)),
    "Ankle_JRS": ((3.35, 1.06), (1.11, 1.32)), "Reaction_Time": ((1.86, 0.37), (0.89, 0.12)),
    "Max_Excursion": ((6.23, 1.23), (9.67, 1.34)), "Direction_Control": ((69.99, 8.88), (92.63, 2.45)),
}
PRINTED = {  # Tables 1 and 2 as printed: ((FMS mean, sd), (control mean, sd))
    "Age": ((65.3, 6.6), (64.8, 8.8)), "BMI": ((25.63, 2.13), (24.12, 1.98)),
    "Education_Years": ((14.6, 2.5), (16.8, 3.9)), "Duration_Months": ((36.3, 12.3), None),
    "WPI": ((9.3, 2.8), None), "SS": ((7.8, 2.7), None),
    "Hip_JRS": ((4.5, 1.7), (2.0, 0.9)), "Knee_JRS": ((3.9, 1.8), (1.5, 0.7)),
    "Ankle_JRS": ((3.3, 1.1), (1.1, 1.3)), "Reaction_Time": ((1.86, 0.37), (0.89, 0.12)),
    "Max_Excursion": ((6.23, 1.23), (9.67, 1.34)), "Direction_Control": ((69.99, 8.88), (92.63, 2.45)),
}

print("1. Printed mean ± SD vs recipe parameters vs the data's own mean ± SD (FMS | control)")
for c, rec in RECIPE.items():
    cells = []
    for k, grp in enumerate(("FMS", "Control")):
        if rec[k] is None:
            cells.append("-")
            continue
        x = col(grp, c)
        cells.append(f"printed {PRINTED[c][k][0]} ± {PRINTED[c][k][1]} | recipe {rec[k][0]} ± {rec[k][1]} "
                     f"| data {x.mean():.2f} ± {x.std(ddof=1):.2f}")
    print(f"  {c:18s} {'   ///   '.join(cells)}")
print("  Every printed value equals the recipe parameter at the printed digits (cut off for some, rounded for\n"
      "  others); the data's own statistics differ from both (for example FMS age: data mean 63.96, printed 65.3).")

# Table 2 printed effect sizes and mean differences
T2 = {"Hip_JRS": (2.5, 1.86), "Knee_JRS": (2.5, 1.80), "Ankle_JRS": (2.2, 1.87),
      "Reaction_Time": (0.97, 3.53), "Max_Excursion": (-3.44, -2.67), "Direction_Control": (-22.64, -3.48)}
print("\n2. Table 2 effect sizes: Cohen's d = (m1 - m2) / sqrt((s1^2 + s2^2) / 2), equal n")
print(f"  {'':18s} {'printed diff':>12s} {'printed d':>9s} | {'d, recipe':>9s} {'diff, recipe':>12s} | {'d, data':>8s} {'diff, data':>10s}")
n_d = 0
for c, (pd_, pd_d) in T2.items():
    (m1, s1), (m2, s2) = RECIPE[c]
    d_rec = (m1 - m2) / np.sqrt((s1 ** 2 + s2 ** 2) / 2)
    a, b = col("FMS", c), col("Control", c)
    d_dat = (a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
    n_d += round(d_rec, 2) == pd_d
    print(f"  {c:18s} {pd_:>12} {pd_d:>9} | {d_rec:>9.2f} {m1 - m2:>12.2f} | {d_dat:>8.2f} {a.mean() - b.mean():>10.2f}")
print(f"  Printed d equals the d computed from the recipe parameters in {n_d} of {len(T2)} rows.")
print("  The 'mean differences' in the Results text (2.53, 2.51, 2.24, 0.97, -3.44, -22.64) are the\n"
      "  differences of the recipe means; the data's own differences are in the last column.")

print("\n3. Table 1 p-values (Welch t-test; printed: age 0.756, education 0.001, BMI <0.001)")
for c in ("Age", "Education_Years", "BMI"):
    (m1, s1), (m2, s2) = RECIPE[c]
    p_rec = stats.ttest_ind_from_stats(m1, s1, 54, m2, s2, 54, equal_var=False).pvalue
    p_dat = stats.ttest_ind(col("FMS", c), col("Control", c), equal_var=False).pvalue
    print(f"  {c:16s} from recipe parameters p = {p_rec:.4g}; from the data p = {p_dat:.4g}")

print("\n4. Pearson correlations within the FMS group (n = 54): printed r, p vs the data")
PRINT_R = {("Hip_JRS", "Reaction_Time"): (-0.513, 0.005), ("Hip_JRS", "Max_Excursion"): (0.524, 0.004),
           ("Hip_JRS", "Direction_Control"): (0.593, 0.006), ("Knee_JRS", "Reaction_Time"): (-0.437, 0.011),
           ("Ankle_JRS", "Reaction_Time"): (-0.413, 0.011)}
for (j, k), (r0, p0) in PRINT_R.items():
    r, p = stats.pearsonr(col("FMS", j), col("FMS", k))
    t = abs(r0) * np.sqrt(52) / np.sqrt(1 - r0 ** 2)
    print(f"  {j:10s} vs {k:18s} printed r={r0:+.3f} p={p0}  | with n=54 that r gives p={2 * stats.t.sf(t, 52):.1e}"
          f" | data r={r:+.3f} p={p:.3f}")
rs_ = [stats.pearsonr(col("FMS", j), col("FMS", k))[0] for j in ("Hip_JRS", "Knee_JRS", "Ankle_JRS")
       for k in ("Reaction_Time", "Max_Excursion", "Direction_Control")]
print(f"  All 9 JRS-vs-LOS correlations in the data: |r| from {min(map(abs, rs_)):.3f} to {max(map(abs, rs_)):.3f}.")

print("\n5. Table 3 regressions in the FMS rows: LOS ~ JRS, one predictor each")
T3 = {("Hip_JRS", "Reaction_Time"): 0.352, ("Hip_JRS", "Max_Excursion"): 0.268, ("Hip_JRS", "Direction_Control"): 0.187,
      ("Knee_JRS", "Reaction_Time"): 0.451, ("Knee_JRS", "Max_Excursion"): 0.378, ("Knee_JRS", "Direction_Control"): 0.219,
      ("Ankle_JRS", "Reaction_Time"): 0.120, ("Ankle_JRS", "Max_Excursion"): 0.085, ("Ankle_JRS", "Direction_Control"): 0.098}
print(f"  {'predictor':10s} {'outcome':18s} {'printed β':>9s} | {'slope':>7s} {'std. β':>7s} {'p':>6s}")
for (j, k), b0 in T3.items():
    res = stats.linregress(col("FMS", j), col("FMS", k))
    print(f"  {j:10s} {k:18s} {b0:>9.3f} | {res.slope:>7.3f} {res.rvalue:>7.3f} {res.pvalue:>6.3f}")

print("\n6. FMS rows against the stated inclusion criteria and plausible ranges")
wpi, ss = col("FMS", "WPI"), col("FMS", "SS")
print(f"  Methods: WPI of at least 7 and SS of five or higher. Rows with WPI < 7: {(wpi < 7).sum()}; "
      f"SS < 5: {(ss < 5).sum()}; either: {((wpi < 7) | (ss < 5)).sum()} of 54.")
print(f"  WPI range {wpi.min()} to {wpi.max()}; non-integer WPI values: {(wpi != wpi.round()).sum()} of 54.")
print(f"  SS range {ss.min()} to {ss.max()}; values above 12 (the top of the 2016 ACR SS scale, "
      f"outside knowledge): {(ss > 12).sum()}.")
neg = {c: int((np.concatenate([col('FMS', c), col('Control', c)]) < 0).sum()) for c in RECIPE}
print(f"  Negative values by column: { {c: n for c, n in neg.items() if n} } (JRS is described as an error in degrees;\n"
      "  the paper does not say whether it is signed or absolute).")
ages = np.concatenate([col("FMS", "Age"), col("Control", "Age")])
print(f"  Age range {ages.min()} to {ages.max()}; the Objective calls the participants 'elderly individuals'.")

print("\n7. Gender")
for grp, (m_t, f_t) in (("FMS", (25, 29)), ("Control", (28, 26))):
    m = sum(r["Group"] == grp and r["Gender"] == "Male" for r in rows)
    print(f"  {grp:8s} Table 1: {m_t} male / {f_t} female; spreadsheet: {m} male / {54 - m} female")
print("  Table 1 prints p = 0.710 for 25/29 vs 28/26: chi-square on those counts gives "
      f"{stats.chi2_contingency([[25, 29], [28, 26]], correction=False)[1]:.3f} without and "
      f"{stats.chi2_contingency([[25, 29], [28, 26]])[1]:.3f} with continuity correction.")
g = np.array([r["Gender"] for r in rows])
best = (0, None)
for seed in range(2000):
    rs = np.random.RandomState(seed)
    for lab in (["Male", "Female"], ["Female", "Male"]):
        for p in (None, [0.46, 0.54], [0.54, 0.46], [0.5, 0.5], [0.48, 0.52], [0.52, 0.48], [0.4, 0.6], [0.6, 0.4], [0.55, 0.45], [0.45, 0.55]):
            st = rs.get_state()
            s = float((rs.choice(lab, 108, p=p) == g).mean())
            rs.set_state(st)
            if s > best[0]:
                best = (s, (seed, lab[0], p))
rs = np.random.RandomState(42)
rs.standard_normal(1134)
after = float((rs.choice(["Male", "Female"], 108) == g).mean())
print(f"  np.random.choice(['Male','Female'], 108, p=...) over seeds 0-1999 and 10 p-vectors: best agreement "
      f"{best[0]:.3f} (seed, first label, p = {best[1]}); that is chance level for 108 binary cells.")
print(f"  Continuing the seed-42 stream after the 1,134 normal draws: agreement {after:.3f}.")

xl = HERE / "sources" / "Table1.xlsx"
if xl.exists():
    import re, zipfile
    core = zipfile.ZipFile(xl).read("docProps/core.xml").decode()
    print("\n8. Workbook properties (only if sources/Table1.xlsx is present):",
          re.findall(r"<(?:dcterms:created|dcterms:modified|cp:lastModifiedBy)[^>]*>([^<]*)<", core))
