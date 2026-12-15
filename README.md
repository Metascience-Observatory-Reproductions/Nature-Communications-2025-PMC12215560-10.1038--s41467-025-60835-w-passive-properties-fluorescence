# Reproducing data in "Thalamocortical feedback selectively controls pyramidal neuron excitability" with a random number generator

**Summary**

- All 397 numeric cells of two source-data workbooks are reproduced exactly by NumPy's legacy generator with `np.random.seed(42)`: `ED Fig 1e.xlsx` (passive properties of 30 BT and 34 ST neurons, 320 cells, equal to all 16 stored digits) and `ED Fig 2b.xlsx` (fluorescence of ROI_1 to ROI_7, 77 cells, 2 decimals).
- Each column is one call of `np.random.normal(mean, sd, n)`. For ED Fig 1e the means and SDs are exactly the "mean ± s.e.m." values printed in the Supplementary Fig. 1e table; for ED Fig 2b the SD is an s.e.m. of 2.0 to 2.3 times √11.
- The paper presents these files as source data for whole-cell recordings in brain slices and for fluorescence measured in regions of interest. We found no statement that any values were simulated.
- The file's values do not give the table's P values: Vm, Rin and tau_fast differ between BT and ST at P < 0.01 in the file, where the table prints 0.87, 0.38 and 0.08. The plotted points of Supplementary Fig. 2b differ from the file's ROI means by up to 8.6 units.

## Paper

Federico Brandalise, Ronan Chéreau, I-Wen Chen, David van Oorschot, Claudia Morin Raig, Tanika Bawa, Nandkishor Mule, Stéphane Pagès, Foivos Markopoulos and Anthony Holtmaat, "Thalamocortical feedback selectively controls pyramidal neuron excitability", *Nature Communications* 16, article 5663 (2025). DOI: [10.1038/s41467-025-60835-w](https://doi.org/10.1038/s41467-025-60835-w). Europe PMC: [PMC12215560](https://europepmc.org/article/PMC/PMC12215560).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at [doi.org/10.1038/s41467-025-60835-w](https://doi.org/10.1038/s41467-025-60835-w) and download its Source Data file (`41467_2025_60835_MOESM4_ESM.zip`, under "Source data"; also in the PMC Open Access bucket at `https://pmc-oa-opendata.s3.amazonaws.com/PMC12215560.1/41467_2025_60835_MOESM4_ESM.zip`). In the zip:
   - `Source data/ED Fig 1/ED Fig 1e.xlsx`, sheet `Sheet1`, cells A2:E65 (columns `Vm (mV)`, `Rin (mOhm)`, `tau_fast (ms)`, `tau_slow (ms)`, `Capacitance (pF)`; column F `Group` is BT in rows 2-31 and ST in rows 32-65);
   - `Source data/ED Fig 2/ED Fig 2b.xlsx`, sheet `Sheet1`, cells A3:G13 (columns `ROI_1` to `ROI_7`).

   `ed_fig_1e_passive_properties.csv` and `ed_fig_2b_roi_fluorescence.csv` in this repository are transcriptions of those cells (the text the workbooks store), so you can check them against the originals.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2025-PMC12215560-10.1038--s41467-025-60835-w-passive-properties-fluorescence.git
   cd Nature-Communications-2025-PMC12215560-10.1038--s41467-025-60835-w-passive-properties-fluorescence
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`, `np.random.normal`), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   ED Fig 1e  BT Vm (mV)           normal(-73.2, 3.75)  draws 0-29: 30 of 30
   ED Fig 1e  BT Rin (mOhm)        normal(161.0, 16.0)  draws 30-59: 30 of 30
   ED Fig 1e  BT tau_fast (ms)     normal(0.43, 0.06)  draws 60-89: 30 of 30
   ED Fig 1e  BT tau_slow (ms)     normal(2.2, 0.2)  draws 90-119: 30 of 30
   ED Fig 1e  BT Capacitance (pF)  normal(43.1, 2.56)  draws 120-149: 30 of 30
   ED Fig 1e  ST Vm (mV)           normal(-72.4, 2.9)  draws 150-183: 34 of 34
   ED Fig 1e  ST Rin (mOhm)        normal(177.4, 18.0)  draws 184-217: 34 of 34
   ED Fig 1e  ST tau_fast (ms)     normal(0.68, 0.13)  draws 218-251: 34 of 34
   ED Fig 1e  ST tau_slow (ms)     normal(4.2, 0.8)  draws 252-285: 34 of 34
   ED Fig 1e  ST Capacitance (pF)  normal(78.4, 4.7)  draws 286-319: 34 of 34
   ED Fig 2b  ROI_1  normal(90.5, 2.0 * sqrt(11)), 2 dp  draws 0-10: 11 of 11
   ED Fig 2b  ROI_2  normal(91.0, 2.2 * sqrt(11)), 2 dp  draws 11-21: 11 of 11
   ED Fig 2b  ROI_3  normal(90.8, 2.1 * sqrt(11)), 2 dp  draws 22-32: 11 of 11
   ED Fig 2b  ROI_4  normal(91.2, 2.0 * sqrt(11)), 2 dp  draws 33-43: 11 of 11
   ED Fig 2b  ROI_5  normal(91.0, 2.3 * sqrt(11)), 2 dp  draws 44-54: 11 of 11
   ED Fig 2b  ROI_6  normal(90.7, 2.1 * sqrt(11)), 2 dp  draws 55-65: 11 of 11
   ED Fig 2b  ROI_7  normal(90.3, 2.0 * sqrt(11)), 2 dp  draws 66-76: 11 of 11

   ED Fig 1e: 320 cells, stored to 16 significant digits; ED Fig 2b: 77 cells, 2 decimals
   397 of 397 published cells reproduced exactly by NumPy RandomState(42).
   ```
   Success is the last line `397 of 397 ...` and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** In any Python with NumPy:
   ```python
   import numpy as np

   np.random.seed(42)
   vm = np.random.normal(-73.2, 3.75, 3)                              # ED Fig 1e, BT 'Vm (mV)'
   print(["%.16G" % v for v in vm])

   np.random.seed(42)
   print(np.round(np.random.normal(90.5, 2.0 * np.sqrt(11), 3), 2))   # ED Fig 2b, ROI_1
   ```
   prints
   ```
   ['-71.33732192620788', '-73.71849112939195', '-70.77116798212241']
   [93.79 89.58 94.8 ]
   ```
   | printed | published cell |
   |---|---|
   | -71.33732192620788 | `ED Fig 1e.xlsx` A2 (BT, Vm) |
   | -73.71849112939195 | `ED Fig 1e.xlsx` A3 |
   | -70.77116798212241 | `ED Fig 1e.xlsx` A4 |
   | 93.79, 89.58, 94.8 | `ED Fig 2b.xlsx` A3, A4, A5 (ROI_1) |

## Dataset

The two workbooks are part of the Source Data file. Their names match Supplementary Figs. 1e and 2b of the Supplementary Information (`41467_2025_60835_MOESM1_ESM.pdf`).

- Results: "Passive electrophysiological parameters of BT and ST neurons were comparable, apart from the slow time constant and capacitance, which was likely a consequence of the morphological differences (Supplementary Fig. 1d, e)."
- Supplementary Fig. 1e caption (Supplementary Information): "Summary table of the passive properties of BT and ST neurons (Wilcoxon signed-rank test used for all parameters). Data displayed as mean ± s.e.m. Source data are provided as a Source Data file." The table header gives "BT (n = 30)" and "ST (n = 34)", the row counts of `ED Fig 1e.xlsx`.
- Supplementary Fig. 1d caption: "The passive properties were assessed by analyzing the changes in current to a hyperpolarizing step from -70 mV to -80 mV (right)."
- Results: "this allowed comparisons of input strength from a particular afferent between nearby BT and ST neurons that were surrounded by a similar density of opsin-expressing axons (Supplementary Fig. 2b)."
- Supplementary Fig. 2b caption: "a series of regions of interest (squares of 50 µm) were drawn below the pia, in which the average fluorescence of the YFP signal was measured. In this example, the quantification shows that for these neighboring recorded cells, the expression is relatively similar (right)."
- Data availability: "The data used to generate the figures is freely available at the CERN data repository Zenodo" and "Source data are provided with this paper."

The words simulated, synthetic, seed and hypothetical do not occur in the article. "Random" occurs only for the random forests decoder of Fig. 7 and its code.

## Finding

```python
import numpy as np

# ED Fig 1e.xlsx: passive properties of 30 BT and 34 ST neurons.
# Mean and sd of each column are the numbers in the Supplementary Fig. 1e table.
np.random.seed(42)

# BT neurons, sheet rows 2-31, one column after another
bt_vm = np.random.normal(-73.2, 3.75, 30)        # Vm (mV), draws 0-29
bt_rin = np.random.normal(161.0, 16.0, 30)       # Rin (mOhm), draws 30-59
bt_tau_fast = np.random.normal(0.43, 0.06, 30)   # tau_fast (ms), draws 60-89
bt_tau_slow = np.random.normal(2.2, 0.2, 30)     # tau_slow (ms), draws 90-119
bt_cap = np.random.normal(43.1, 2.56, 30)        # Capacitance (pF), draws 120-149

# ST neurons, sheet rows 32-65
st_vm = np.random.normal(-72.4, 2.9, 34)         # Vm (mV), draws 150-183
st_rin = np.random.normal(177.4, 18.0, 34)       # Rin (mOhm), draws 184-217
st_tau_fast = np.random.normal(0.68, 0.13, 34)   # tau_fast (ms), draws 218-251
st_tau_slow = np.random.normal(4.2, 0.8, 34)     # tau_slow (ms), draws 252-285
st_cap = np.random.normal(78.4, 4.7, 34)         # Capacitance (pF), draws 286-319

# ED Fig 2b.xlsx: fluorescence of ROI_1 to ROI_7, 11 values each (sheet rows 3-13).
# The seed is set again, so these reuse draws 0-76. sd = s.e.m. x sqrt(11), 2 decimals.
np.random.seed(42)
n = 11
roi_1 = np.round(np.random.normal(90.5, 2.0 * np.sqrt(n), n), 2)   # draws 0-10
roi_2 = np.round(np.random.normal(91.0, 2.2 * np.sqrt(n), n), 2)   # draws 11-21
roi_3 = np.round(np.random.normal(90.8, 2.1 * np.sqrt(n), n), 2)   # draws 22-32
roi_4 = np.round(np.random.normal(91.2, 2.0 * np.sqrt(n), n), 2)   # draws 33-43
roi_5 = np.round(np.random.normal(91.0, 2.3 * np.sqrt(n), n), 2)   # draws 44-54
roi_6 = np.round(np.random.normal(90.7, 2.1 * np.sqrt(n), n), 2)   # draws 55-65
roi_7 = np.round(np.random.normal(90.3, 2.0 * np.sqrt(n), n), 2)   # draws 66-76

# Write the two sheets as the workbooks store them (16 significant digits; 2 decimals)
print("Vm (mV),Rin (mOhm),tau_fast (ms),tau_slow (ms),Capacitance (pF),Group")
for i in range(30):
    print("%.16G,%.16G,%.16G,%.16G,%.16G,BT" % (bt_vm[i], bt_rin[i], bt_tau_fast[i], bt_tau_slow[i], bt_cap[i]))
for i in range(34):
    print("%.16G,%.16G,%.16G,%.16G,%.16G,ST" % (st_vm[i], st_rin[i], st_tau_fast[i], st_tau_slow[i], st_cap[i]))
print()
print("ROI_1,ROI_2,ROI_3,ROI_4,ROI_5,ROI_6,ROI_7")
for i in range(n):
    print(roi_1[i], roi_2[i], roi_3[i], roi_4[i], roi_5[i], roi_6[i], roi_7[i], sep=",")
```

- **Distributions.** Every column is normal. In ED Fig 1e the ten (mean, sd) pairs are the ten "mean ± s.e.m." entries of the Supplementary Fig. 1e table, digit for digit (observation 2). In ED Fig 2b the means are 90.3 to 91.2 and the SDs are 2.0, 2.2, 2.1, 2.0, 2.3, 2.1 and 2.0 times √11 (n = 11); these constants lie inside the narrow ranges that reproduce all 11 values of each ROI (observation 6).
- **Stream positions.** ED Fig 1e: draws 0-319 of one stream, BT before ST and columns in sheet order, with no draw skipped. ED Fig 2b: the seed is set again and ROI_1 to ROI_7 take draws 0-76 in order, so ED Fig 2b re-uses the first 77 numbers of ED Fig 1e (BT Vm, BT Rin and the first 17 BT tau_fast values; observation 9).
- **Precision.** ED Fig 1e stores the generated doubles to 16 significant digits; every stored text equals `"%.16G" % value`. ED Fig 2b holds the values rounded to 2 decimals. No derived columns.
- **What the paper says.** The values are presented as measured passive properties and fluorescence intensities; we found no statement that they were generated.

See "How to reproduce" for running and checking it.

## Published vs generated values

`ED Fig 1e.xlsx`, first two and last row of each group (generated written to 16 significant digits; all 320 cells in `compare.csv`):

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Vm (mV)</th><th colspan="2">Rin (mOhm)</th><th colspan="2">tau_fast (ms)</th><th colspan="2">tau_slow (ms)</th><th colspan="2">Capacitance (pF)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>BT</td><td>-71.33732192620788</td><td>-71.33732192620788</td><td>151.3726942043297</td><td>151.3726942043297</td><td>0.4012495457292826</td><td>0.4012495457292826</td><td>2.219415509869608</td><td>2.219415509869608</td><td>45.1250417844302</td><td>45.1250417844302</td></tr>
<tr><td>3</td><td>BT</td><td>-73.71849112939195</td><td>-73.71849112939195</td><td>190.636450952143</td><td>190.636450952143</td><td>0.418860461400171</td><td>0.418860461400171</td><td>2.393728998106578</td><td>2.393728998106578</td><td>40.77196811572547</td><td>40.77196811572547</td></tr>
<tr><td>31</td><td>BT</td><td>-74.29385156172479</td><td>-74.29385156172479</td><td>176.6087220339577</td><td>176.6087220339577</td><td>0.4607960459868014</td><td>0.4607960459868014</td><td>2.350386606537355</td><td>2.350386606537355</td><td>43.86028076347696</td><td>43.86028076347696</td></tr>
<tr><td>32</td><td>ST</td><td>-71.67357073399697</td><td>-71.67357073399697</td><td>173.3776698641347</td><td>173.3776698641347</td><td>0.6169027387822166</td><td>0.6169027387822166</td><td>5.897724957610107</td><td>5.897724957610107</td><td>77.68661005333277</td><td>77.68661005333277</td></tr>
<tr><td>33</td><td>ST</td><td>-71.39530019245878</td><td>-71.39530019245878</td><td>190.2520088936577</td><td>190.2520088936577</td><td>0.690643638120222</td><td>0.690643638120222</td><td>5.025972208440917</td><td>5.025972208440917</td><td>81.16509087047751</td><td>81.16509087047751</td></tr>
<tr><td>65</td><td>ST</td><td>-71.00082999579477</td><td>-71.00082999579477</td><td>173.1372650786798</td><td>173.1372650786798</td><td>0.7993220531171209</td><td>0.7993220531171209</td><td>2.638329760381999</td><td>2.638329760381999</td><td>77.78832764447189</td><td>77.78832764447189</td></tr>
</table>

`ED Fig 2b.xlsx`, first two and last row of each ROI (generated rounded to 2 decimals; all 77 cells in `compare.csv`). Cell B3 is stored as `87.6` and cell B5 as `77.040000000000006`, the same double as 77.04:

<table>
<tr><th rowspan="2">column</th><th colspan="2">sheet row 3</th><th colspan="2">sheet row 4</th><th colspan="2">sheet row 13</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>ROI_1</td><td>93.79</td><td>93.79</td><td>89.58</td><td>89.58</td><td>87.43</td><td>87.43</td></tr>
<tr><td>ROI_2</td><td>87.6</td><td>87.6</td><td>92.77</td><td>92.77</td><td>89.35</td><td>89.35</td></tr>
<tr><td>ROI_3</td><td>91.27</td><td>91.27</td><td>80.88</td><td>80.88</td><td>90.71</td><td>90.71</td></tr>
<tr><td>ROI_4</td><td>84.18</td><td>84.18</td><td>96.66</td><td>96.66</td><td>89.2</td><td>89.2</td></tr>
<tr><td>ROI_5</td><td>79.72</td><td>79.72</td><td>85.51</td><td>85.51</td><td>98.86</td><td>98.86</td></tr>
<tr><td>ROI_6</td><td>97.19</td><td>97.19</td><td>84.85</td><td>84.85</td><td>100.15</td><td>100.15</td></tr>
<tr><td>ROI_7</td><td>89.82</td><td>89.82</td><td>96.96</td><td>96.96</td><td>90.88</td><td>90.88</td></tr>
</table>

## Supplementary Fig. 2b compared with the source data

Supplementary Fig. 2b (right part of panel b) plots one point with an error bar per ROI, on a "Fluo. int. (%max)" axis from 40 to 100. It is a raster image; points and bar ends were read off it with the axis calibrated on its own ticks (±0.5 units), by `make_overlays.py`, which writes `figure_comparison.csv`.

| ROI | plotted point | plotted bar (±) | file mean | file SD | file s.e.m. | point − file mean | file cells reproduced |
|---|---|---|---|---|---|---|---|
| ROI_1 | 84.3 | 7.7 | 92.92 | 4.9 | 1.48 | -8.6 | 11 of 11 |
| ROI_2 | 87.7 | 8.1 | 86.88 | 7.25 | 2.19 | 0.9 | 11 of 11 |
| ROI_3 | 88.7 | 8.1 | 89.39 | 6.07 | 1.83 | -0.7 | 11 of 11 |
| ROI_4 | 89.2 | 8.1 | 88.88 | 6.05 | 1.82 | 0.3 | 11 of 11 |
| ROI_5 | 88.0 | 7.8 | 89.53 | 7.24 | 2.18 | -1.5 | 11 of 11 |
| ROI_6 | 86.3 | 7.8 | 90.88 | 6.29 | 1.9 | -4.6 | 11 of 11 |
| ROI_7 | 83.8 | 7.8 | 91.73 | 7.72 | 2.33 | -7.9 | 11 of 11 |

- The panel does not plot the file's means. Three of the seven points lie within 1.0 of the file mean (ROI_2, ROI_3, ROI_4); ROI_1, ROI_6 and ROI_7 are plotted 8.6, 4.6 and 7.9 units lower than the file's means, and ROI_5 1.5 lower.
- The published error bars are ±7.7 to ±8.1 for every ROI. The file's SDs are 4.90 to 7.72 and its s.e.m. 1.48 to 2.33.
- The axis is labelled "%max"; the file's header is "Fluorescence int. (a.u.)" and 7 of its 77 values exceed 100 (maximum 103.7).

## Figure overlays

Left: the panel as published. Right: the same panel with the file's values on top, drawn just to the right of each published point: red open circle, the mean of the 11 file values (all 77 cells are reproduced by the generator); solid red bar, mean ± SD; dotted red lines, mean ± s.e.m.

![Supplementary Fig. 2b: published, and with the ED Fig 2b.xlsx values drawn on top](overlays/figure_S2b_overlay.png)

Supplementary Fig. 2b of Brandalise et al. 2025 (CC BY 4.0), with the ED Fig 2b.xlsx values drawn on top.

## Supporting observations (`python checks.py`)

1. `ED Fig 1e.xlsx` has 30 BT rows then 34 ST rows, the n of the Supplementary Fig. 1e table.
2. The table's ten "mean ± s.e.m." entries equal the generator's ten (mean, sd) constants. The file's SDs are 0.61 to 1.23 times the printed ± values; its s.e.m. is 0.11 to 0.21 times them.
3. Recomputed from the file, BT and ST differ at P < 0.01 in all five columns (Wilcoxon rank-sum P = 0.0092 for Vm, 8.2e-06 for Rin, 3.5e-10 for tau_fast; t-tests smaller still). The table prints 0.87, 0.38, 0.08, "< 0.02 *" and "< 0.01 **". The caption names a Wilcoxon signed-rank test, a paired test, which 30 BT and 34 ST neurons do not allow.
4. Stream positions of ED Fig 1e: 10 consecutive blocks covering draws 0-319.
5. ED Fig 1e cells carry 14 to 16 significant digits (292 of 320 have 16).
6. ED Fig 2b: for each ROI, the range of (mean, sd) that reproduces all 11 values is narrow (e.g. ROI_1: mean 90.4993-90.5004, sd/√11 1.9999-2.0003) and contains the constants used.
7. ED Fig 2b: 7 of 77 values exceed 100 on a panel labelled %max.
8. Supplementary Fig. 2b: plotted points against file means, as in the table above.
9. The 77 standard-normal numbers implied by ED Fig 2b equal those implied by the first 77 cells of ED Fig 1e (correlation 1.000000).

## Supplementary Fig. 1e compared with the source data

Supplementary Fig. 1e is a table (typeset as an image in the Supplementary Information), not a plot, so the comparison is numerical (observations 2 and 3): its means and ± values are the generator's constants, and its P values for Vm, Rin and tau_fast are not those of the file's values.

## Not explained

- Why the table's ± values, described as s.e.m., equal the SD used for each column, and why the table's P values for Vm, Rin and tau_fast (0.87, 0.38, 0.08) differ from those of the file (all below 0.01).
- Which numbers Supplementary Fig. 2b plots: its points and error bars agree with neither the file's means and SDs nor the generator's constants (90.3 to 91.2).
- What the 11 rows of `ED Fig 2b.xlsx` are: the caption describes one example slice with 7 ROIs.
- No cell of either workbook is left unreproduced.

## Open checks

- The data availability statement points to a Zenodo record (10.5281/zenodo.10210325) with the data and the "principal Matlab code"; it was not downloaded here. It may hold the recordings behind Supplementary Fig. 1e and 2b, or code that explains these files.
- SCREEN_SENTENCE

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(-72.4, 2.9, 184)` | — | 150–183 | 34 of 34 |
| F1B2 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(177.4, 18, 218)` | — | 184–217 | 34 of 34 |
| F1B3 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(0.68, 0.13, 252)` | — | 218–251 | 34 of 34 |
| F1B4 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(4.2, 0.8, 286)` | — | 252–285 | 34 of 34 |
| F1B5 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(78.4, 4.7, 320)` | — | 286–319 | 34 of 34 |
| F1B6 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(-73.2, 3.75, 30)` | — | 0–29 | 30 of 30 |
| F1B7 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(161, 16, 60)` | — | 30–59 | 30 of 30 |
| F1B8 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(0.43, 0.06, 90)` | — | 60–89 | 30 of 30 |
| F1B9 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(2.2, 0.2, 120)` | — | 90–119 | 30 of 30 |
| F1B10 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(43.1, 2.56, 150)` | — | 120–149 | 30 of 30 |
| F2B1 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(90.4997, 6.6335, 11)` | — | 0–10 | 11 of 11 |
| F2B2 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(91, 7.297, 22)` | — | 11–21 | 11 of 11 |
| F2B3 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(90.801, 6.965, 33)` | — | 22–32 | 11 of 11 |
| F2B4 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(91.201, 6.635, 44)` | — | 33–43 | 11 of 11 |
| F2B5 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(91.001, 7.627, 55)` | — | 44–54 | 11 of 11 |
| F2B6 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(90.699, 6.965, 66)` | — | 55–65 | 11 of 11 |
| F2B7 | 41467_2025_60835_MOESM4_ESM.zip.contents/Source da | `np.random.seed(42)`, then `np.random.normal(90.3, 6.634, 77)` | — | 66–76 | 11 of 11 |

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
| `ed_fig_1e_passive_properties.csv` | `ED Fig 1e.xlsx`, sheet rows 2-65, as stored |
| `ed_fig_2b_roi_fluorescence.csv` | `ED Fig 2b.xlsx`, sheet rows 3-13, as stored |
| `extract_source_data.py` | writes the two CSVs from the workbooks in `sources/` |
| `replay.py` | regenerates all 397 cells with NumPy and writes `compare.csv` |
| `compare.csv` | published, generated and diff for every cell |
| `checks.py` | table, P-value, stream and figure checks (needs SciPy) |
| `make_overlays.py` | reads Supplementary Fig. 2b, writes the overlay and `figure_comparison.csv` |
| `figure_comparison.csv` | Supplementary Fig. 2b points and bars against the file, per ROI |
| `overlays/figure_S2b_overlay.png` | the overlay image |
| `screen/` | `rngdetect screen` results for the other source-data workbooks |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py   # needs sources/41467_2025_60835_MOESM1_ESM.pdf
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by the Swiss National Science Foundation Grant Numbers 31003A_173125 and 310030_204562 and the International Foundation for Research in Paraplegia (chair Alain Rossier to AH)."
