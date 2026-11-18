# Reproducing data in "Joint-level proprioceptive deficits and postural instability in Fibromyalgia: a biomechanical assessment using digital inclinometry and dynamic posturography" with a random number generator

**Summary**
- All **1,134 numeric cells** of the supplementary `Table1.xlsx` (108 participants, 12 columns) equal the output of one seeded NumPy generator, `np.random.seed(42)` followed by `np.random.normal(mean, sd, 54)` for 21 consecutive blocks, rounded to 2 decimals.
- The paper presents the file as its participant data (54 people with fibromyalgia syndrome, FMS, and 54 controls) and does not say the values were simulated.
- The means and SDs that the paper prints in Tables 1 and 2, and its Cohen's d values, equal the generator's parameters, not the statistics of the spreadsheet itself.
- The correlations and regression coefficients in the Results are not found in the spreadsheet (all nine joint-sense vs stability correlations have |r| of at most 0.212).

## Paper

Kandakurti P. K., Reddy R. S., Alnakhli H. H., Alkhamis B. A., Koura G. M., ALMohiza M. A., Alyazedi F. M., Mukherjee D., Rao V. S. "Joint-level proprioceptive deficits and postural instability in Fibromyalgia: a biomechanical assessment using digital inclinometry and dynamic posturography." *Frontiers in Bioengineering and Biotechnology* 2025; 13: 1622679. doi:10.3389/fbioe.2025.1622679 · [Europe PMC](https://europepmc.org/article/PMC/PMC12457825).

## Dataset

`Table1.xlsx` is the paper's only supplementary file. It has 108 rows (54 `FMS`, then 54 `Control`) and 14 columns (Group, Gender and 12 numeric ones); Duration_Months, WPI and SS are empty for controls. `fibromyalgia_table1.csv` transcribes it.

What the paper says about the participants and the data:
- Abstract (Methods): "A total of 108 participants (54 with FMS, 54 age-matched healthy controls) were assessed."
- Participants: "Participants were recruited consecutively from patients attending the outpatient rheumatology and physical therapy clinics at King Khalid University Hospital and affiliated community health centers between June 2022 and August 2023."
- Table 1 caption: "Demographic Characteristics of the study population."
- Data availability statement: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary Material."
- Nothing in the article mentions simulated, synthetic or randomly generated values; its only use of "random" concerns future study design.

## Finding

```python
np.random.seed(42)
for group in ("FMS", "Control"):
    for column in COLUMNS_IN_SHEET_ORDER:        # skipping Gender, and Duration/WPI/SS for controls
        values = np.round(np.random.normal(mean[group][column], sd[group][column], 54), 2)
```

- **Distributions.** Each column is a normal draw of 54 values with a (mean, SD) pair per group, listed in `replay.py`. The pairs are the roundest values that reproduce every cell, so they were fitted, not read off the paper; the paper prints them at the same or lower precision (observation 1).
- **Stream positions.** The 12 FMS columns take draws 0-647 in spreadsheet order (Age 0-53, BMI 54-107, and so on to Direction_Control 594-647). The 9 control columns take draws 648-1133 in the same order. There is no gap and no unused draw.
- **Derived columns.** None; every numeric column is a primary block.
- **Gender** is not part of this stream (see Not explained).
- Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv` and exits non-zero on any mismatch. Its last line:

```
1134 of 1134 cells reproduced (published == round(generated, 2)).
```

The paper says it used SPSS version 24, so there is no R or MATLAB replay.

## Published vs generated values

First and last participant of each group (10 of the 12 columns; `compare.csv` has all 1,134 cells with the exact generated values and the differences):

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Group</th><th colspan="2">Age</th><th colspan="2">BMI</th><th colspan="2">Education_Years</th><th colspan="2">WPI</th><th colspan="2">Hip_JRS</th><th colspan="2">Knee_JRS</th><th colspan="2">Ankle_JRS</th><th colspan="2">Reaction_Time</th><th colspan="2">Max_Excursion</th><th colspan="2">Direction_Control</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>FMS</td><td>68.65</td><td>68.65</td><td>27.83</td><td>27.83</td><td>15.33</td><td>15.33</td><td>7.14</td><td>7.14</td><td>2.81</td><td>2.81</td><td>8.02</td><td>8.02</td><td>3.06</td><td>3.06</td><td>1.62</td><td>1.62</td><td>7.26</td><td>7.26</td><td>79.2</td><td>79.2</td></tr>
<tr><td>55</td><td>FMS</td><td>69.42</td><td>69.42</td><td>26</td><td>26</td><td>16.68</td><td>16.68</td><td>9.74</td><td>9.74</td><td>4.86</td><td>4.86</td><td>0.2</td><td>0.2</td><td>1.84</td><td>1.84</td><td>1.65</td><td>1.65</td><td>6.64</td><td>6.64</td><td>69.51</td><td>69.51</td></tr>
<tr><td>56</td><td>Control</td><td>62.84</td><td>62.84</td><td>22.73</td><td>22.73</td><td>18.82</td><td>18.82</td><td></td><td></td><td>1.85</td><td>1.85</td><td>1.05</td><td>1.05</td><td>0.52</td><td>0.52</td><td>0.99</td><td>0.99</td><td>9.72</td><td>9.72</td><td>91.78</td><td>91.78</td></tr>
<tr><td>109</td><td>Control</td><td>74.22</td><td>74.22</td><td>29.33</td><td>29.33</td><td>13.3</td><td>13.3</td><td></td><td></td><td>3.55</td><td>3.55</td><td>1.59</td><td>1.59</td><td>0.21</td><td>0.21</td><td>0.94</td><td>0.94</td><td>10.81</td><td>10.81</td><td>93.74</td><td>93.74</td></tr>
</table>
## Supporting observations (`python checks.py`)

1. **The printed means and SDs are the generator's parameters.** For example, FMS age is printed as 65.3 ± 6.6 and generated with 65.36 ± 6.63, while the spreadsheet's own FMS age is 63.96 ± 6.04. All 21 printed mean ± SD pairs of Tables 1 and 2 agree with the parameters at the printed digits, some cut off (65.36 printed 65.3) and some rounded (0.86 printed 0.9).
2. **The Table 2 effect sizes and the Results' mean differences follow from the parameters.** Cohen's d computed from the parameters gives 1.86, 1.80, 1.87, 3.53, -2.67 and -3.48, which is 6 of 6 printed values. The data give 2.18, 1.52, 1.69, 3.47, -2.65 and -3.28. The Results text's mean differences (2.53, 2.51, 2.24, 0.97, -3.44, -22.64) are differences of the parameters; the data's are 2.47, 2.33, 2.03, 0.88, -3.42, -23.25.
3. **Table 1 p-values.** A t-test from the parameters gives p = 0.756 for age and 0.001 for education, as printed; the data give 0.405 and 9.0e-06.
4. **The reported correlations are not in the data.** In the FMS rows, hip JRS vs reaction time is r = +0.104 (paper -0.513), vs maximum excursion -0.007 (paper +0.524), vs direction control -0.097 (paper +0.593). The printed p-values do not fit n = 54 either: r = 0.513 gives p = 7e-05, not 0.005, and r = 0.593 is printed with a larger p (0.006) than r = 0.524 (0.004).
5. **Table 3 is not reproduced by the data.** One-predictor regressions in the FMS rows give slopes from -0.70 to 0.74 and standardised coefficients from -0.21 to 0.16, none significant (p of 0.124 or more), against printed β of 0.085-0.451 with p of 0.003 or below.
6. **Rows that conflict with the stated criteria.** The Methods require WPI "of at least 7" and SS "five or higher". In the data 15 of 54 FMS rows fail one of them (12 with WPI below 7, 3 with SS below 5). 49 of 54 WPI values are non-integer, and 3 SS values exceed 12 (the top of the 2016 ACR SS scale; outside knowledge, not from the paper). Ten control Ankle_JRS values are negative, and ages run from 41.3 to 87.8 although the Objective speaks of "elderly individuals".
7. **Gender counts differ from Table 1.** The spreadsheet has 28 male / 26 female FMS and 27 / 27 controls; Table 1 prints 25 / 29 and 28 / 26.

## Not explained

- **Gender (108 cells).** No `np.random.choice` or `randint` recipe tried reproduces it: seeds 0-1999 with ten probability vectors reach at best 0.685 agreement, which is chance level, and continuing the seed-42 stream after the last block gives 0.444. The numeric stream has no gap where it could have been drawn, so it came from another source or seed, or from a recipe not tried. Table 1's gender p-value (0.710) is not reproduced by a chi-square on its printed counts (0.564, or 0.700 with continuity correction).
- **Correlations and regressions.** Where the printed r, p, β and SE values come from is unknown (observations 4 and 5).
- **Why the printed summaries match the parameters.** Possibly the tables came first and the spreadsheet was generated from them, or one script made both; the repository cannot tell.

## Open checks

- Whether a different, real data file exists. No earlier version was found (a web search showed no preprint or thesis).
- The origin of the Gender column, and of the printed correlations and regression results.
- The workbook's properties list creator "RAVI SHANKAR YERRAGONDA REDDY" and creation and last-save times of 2025-04-10 09:40 and 09:42 (`checks.py`, item 8, needs `sources/Table1.xlsx`).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

These flagged papers share authors with this one (all list King Khalid University in their XML):

- Related flagged paper (no reproduction repo yet): Alkhamis BA et al. Cervical proprioception, postural control, and pain: unraveling the interconnected challenges in rheumatoid arthritis. J Orthop Surg Res 2025. doi:10.1186/s13018-025-05572-y. Shared: Alkhamis, Koura, Reddy.
- Related flagged paper (no reproduction repo yet): ALMohiza MA et al. Exploring the dynamics of stability and lumbar proprioception in hypermobility syndrome: a comparative and mediation analysis. J Orthop Surg Res 2025. doi:10.1186/s13018-025-05683-6. Shared: ALMohiza, Reddy.
- Related flagged paper (no reproduction repo yet): Alqahtani TA et al. Impact of early vs. delayed physical therapy on functional recovery, proprioception, and return to sport after anterior cruciate ligament (ACL) reconstruction: a cross-sectional study. J Orthop Surg Res 2025. doi:10.1186/s13018-025-06054-x. Shared: Alnakhli, Alyazedi, Kandakurti, Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis BA et al. Balancing act: Unraveling the link between muscle strength, proprioception, and stability in unilateral hip osteoarthritis. PLOS ONE 2024. doi:10.1371/journal.pone.0298625. Shared: Alkhamis, Reddy, Koura, Mukherjee.
- Related flagged paper (no reproduction repo yet): Anand S et al. Estimation of cervicocephalic kinesthetic perception and its correlation with fall risk in adults with diabetes and without diabetes experiencing cervical pain: A comparative study. PLOS One 2025. doi:10.1371/journal.pone.0323457. Shared: Mukherjee, Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Koura GM et al. Rehabilitation-oriented assessment of functional asymmetry and sensorimotor deficits following total knee arthroplasty: implications for therapeutic strategies in musculoskeletal care. Front Med 2026. doi:10.3389/fmed.2026.1760680. Shared: Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Kardm SM et al. Sensorimotor dysfunction and postural instability in older adults with type 2 diabetes mellitus: the role of proprioception and neuropathy. Front Aging Neurosci 2025. doi:10.3389/fnagi.2025.1615399. Shared: Alnakhli, Alkhamis, Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani MS et al. Translational insights into pain mechanisms and balance impairments in aging: a cross-sectional study. Front Aging Neurosci 2025. doi:10.3389/fnagi.2025.1656854. Shared: Reddy.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. Association between transcranial direct current stimulation and disability and quality of life in individuals with Parkinsonism: cross-sectional study. Front Neurol 2025. doi:10.3389/fneur.2025.1601778. Shared: Reddy.
- Related flagged paper (no reproduction repo yet): Koura G et al. Proprioceptive deficits and postural instability in adolescent idiopathic scoliosis: a comparative study of balance control and key predictors. Front Pediatr 2025. doi:10.3389/fped.2025.1595125. Shared: Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis BA et al. Cognition, fear, and falls: psychological predictors of balance impairment in community-dwelling older adults. Front Psychiatry 2025. doi:10.3389/fpsyt.2025.1610894. Shared: Alkhamis, Almohiza, Alnakhli, Koura, Mukherjee, Alyazedi, Reddy.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. Exploring the impact of physiotherapy on health outcomes in older adults with chronic diseases: a cross-sectional analysis. Front Public Health 2024. doi:10.3389/fpubh.2024.1415882. Shared: Reddy, Alkhamis, ALMohiza, Koura, Alnakhli, Mukherjee, Rao.
- Related flagged paper (no reproduction repo yet): Alshahrani A et al. Chronic low back pain and postural instability: interaction effects of pain severity, age, BMI, and disability. Front Public Health 2025. doi:10.3389/fpubh.2025.1497079. Shared: Reddy.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. Shoulder muscle weakness and proprioceptive impairments in type 2 diabetes mellitus: exploring correlations for improved clinical management. PeerJ 2024. doi:10.7717/peerj.17630. Shared: Reddy, ALMohiza, Alkhamis, Koura, Mukherjee, Alnakhli.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. Core muscle endurance and psychosocial factors affecting functional mobility in chronic low back pain: cross-sectional results. PeerJ 2025. doi:10.7717/peerj.20372. Shared: Reddy, Alnakhli, Alkhamis, Koura, Mukherjee, Alyazedi.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(65.36, 6.63, 54)` | — | 0–53 | 54 of 54 |
| F1B2 | Table1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(64.89, 8.89, 702)` | — | 648–701 | 54 of 54 |
| F1B3 | Table1.xlsx [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(25.63, 2.13, 108)` | — | 54–107 | 54 of 54 |
| F1B4 | Table1.xlsx [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(24.12, 1.98, 756)` | — | 702–755 | 54 of 54 |
| F1B5 | Table1.xlsx [Sheet1], column 'Education_Years' | `np.random.seed(42)`, then `np.random.normal(14.67, 2.56, 162)` | — | 108–161 | 54 of 54 |
| F1B6 | Table1.xlsx [Sheet1], column 'Education_Years' | `np.random.seed(42)`, then `np.random.normal(16.86, 3.98, 810)` | — | 756–809 | 54 of 54 |
| F1B7 | Table1.xlsx [Sheet1], column 'Duration_Months' | `np.random.seed(42)`, then `np.random.normal(36.36, 12.34, 216)` | — | 162–215 | 54 of 54 |
| F1B8 | Table1.xlsx [Sheet1], column 'WPI' | `np.random.seed(42)`, then `np.random.normal(9.36, 2.87, 270)` | — | 216–269 | 54 of 54 |
| F1B9 | Table1.xlsx [Sheet1], column 'SS' | `np.random.seed(42)`, then `np.random.normal(7.85, 2.78, 324)` | — | 270–323 | 54 of 54 |
| F1B10 | Table1.xlsx [Sheet1], column 'Hip_JRS' | `np.random.seed(42)`, then `np.random.normal(4.54, 1.72, 378)` | — | 324–377 | 54 of 54 |
| F1B11 | Table1.xlsx [Sheet1], column 'Hip_JRS' | `np.random.seed(42)`, then `np.random.normal(2.01, 0.86, 864)` | — | 810–863 | 54 of 54 |
| F1B12 | Table1.xlsx [Sheet1], column 'Knee_JRS' | `np.random.seed(42)`, then `np.random.normal(3.97, 1.85, 432)` | — | 378–431 | 54 of 54 |
| F1B13 | Table1.xlsx [Sheet1], column 'Knee_JRS' | `np.random.seed(42)`, then `np.random.normal(1.46, 0.67, 918)` | — | 864–917 | 54 of 54 |
| F1B14 | Table1.xlsx [Sheet1], column 'Ankle_JRS' | `np.random.seed(42)`, then `np.random.normal(3.35, 1.06, 486)` | — | 432–485 | 54 of 54 |
| F1B15 | Table1.xlsx [Sheet1], column 'Ankle_JRS' | `np.random.seed(42)`, then `np.random.normal(1.11, 1.32, 972)` | — | 918–971 | 54 of 54 |
| F1B16 | Table1.xlsx [Sheet1], column 'Max_Excursion' | `np.random.seed(42)`, then `np.random.normal(6.23, 1.23, 594)` | — | 540–593 | 54 of 54 |
| F1B17 | Table1.xlsx [Sheet1], column 'Max_Excursion' | `np.random.seed(42)`, then `np.random.normal(9.67, 1.34, 1080)` | — | 1026–1079 | 54 of 54 |
| F1B18 | Table1.xlsx [Sheet1], column 'Direction_Control' | `np.random.seed(42)`, then `np.random.normal(69.99, 8.88, 648)` | — | 594–647 | 54 of 54 |
| F1B19 | Table1.xlsx [Sheet1], column 'Direction_Control' | `np.random.seed(42)`, then `np.random.normal(92.63, 2.45, 1134)` | — | 1080–1133 | 54 of 54 |
| F1B20 | Table1.xlsx [Sheet1], column 'Reaction_Time' | `np.random.seed(42)`, then `np.random.normal(1.86, 0.37, 540)` | — | 486–539 | 54 of 54 |
| F1B21 | Table1.xlsx [Sheet1], column 'Reaction_Time' | `np.random.seed(42)`, then `np.random.normal(0.89, 0.12, 1026)` | — | 972–1025 | 54 of 54 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `fibromyalgia_table1.csv` | the supplementary `Table1.xlsx` transcribed, with the paper's column names |
| `replay.py` | regenerates all 1,134 numeric cells with NumPy and compares them; writes `compare.csv`; exits non-zero on a mismatch |
| `compare.csv` | published, generated and diff for every numeric cell |
| `checks.py` | the supporting observations and the Gender search |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | local copy of `Table1.xlsx`; gitignored, not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declare that financial support was received for the research and/or publication of this article. Deanship of Scientific Research, King Khalid University: RGP.2/22/46."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
