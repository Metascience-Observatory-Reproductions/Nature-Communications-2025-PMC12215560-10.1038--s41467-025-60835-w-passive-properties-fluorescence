"""Consistency checks that need no random-number generator.

Uses the transcriptions ed_fig_1e_passive_properties.csv and ed_fig_2b_roi_fluorescence.csv,
figure_comparison.csv (written by make_overlays.py) and the Supplementary Fig. 1e table,
transcribed below from the Supplementary Information PDF (page 3, panel e).
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
COLS = ["Vm (mV)", "Rin (mOhm)", "tau_fast (ms)", "tau_slow (ms)", "Capacitance (pF)"]

# Supplementary Fig. 1e: "Summary table of the passive properties of BT and ST neurons
# (Wilcoxon signed-rank test used for all parameters). Data displayed as mean ± s.e.m."
TABLE_1E = {  # column: (BT mean, BT ±, ST mean, ST ±, P value as printed)
    "Vm (mV)": ("-73.20", "3.75", "-72.4", "2.90", "0.87"),
    "Rin (mOhm)": ("161.0", "16.0", "177.4", "18.0", "0.38"),
    "tau_fast (ms)": ("0.43", "0.06", "0.68", "0.13", "0.08"),
    "tau_slow (ms)": ("2.2", "0.2", "4.2", "0.8", "< 0.02 *"),
    "Capacitance (pF)": ("43.1", "2.56", "78.4", "4.7", "< 0.01 **"),
}
# Constants in replay.py (mean, sd of np.random.normal)
REPLAY_1E = {
    "BT": [(-73.2, 3.75), (161.0, 16.0), (0.43, 0.06), (2.2, 0.2), (43.1, 2.56)],
    "ST": [(-72.4, 2.9), (177.4, 18.0), (0.68, 0.13), (4.2, 0.8), (78.4, 4.7)],
}
ROIS = [f"ROI_{k}" for k in range(1, 8)]
MEANS_2B = [90.5, 91.0, 90.8, 91.2, 91.0, 90.7, 90.3]
SEMS_2B = [2.0, 2.2, 2.1, 2.0, 2.3, 2.1, 2.0]


def head(n, text):
    print(f"\n{n}. {text}")


def main():
    rows = list(csv.DictReader(open(HERE / "ed_fig_1e_passive_properties.csv")))
    grp = {g: {c: np.array([float(r[c]) for r in rows if r["Group"] == g]) for c in COLS}
           for g in ("BT", "ST")}

    head(1, "ED Fig 1e.xlsx: 64 rows, 30 BT then 34 ST, as in the Supplementary Fig. 1e table "
            "header 'BT (n = 30)', 'ST (n = 34)'.")
    print(f"   BT rows: {len(grp['BT'][COLS[0]])}, ST rows: {len(grp['ST'][COLS[0]])}; "
          f"BT rows are sheet rows 2-31, ST rows 32-65: "
          f"{[r['Group'] for r in rows] == ['BT'] * 30 + ['ST'] * 34}")

    head(2, "The Supplementary Fig. 1e table (mean ± s.e.m.) prints exactly the mean and sd "
            "constants of the generator (mean, sd). The printed ± values are on the scale of the "
            "file's SDs, not of its s.e.m.")
    print(f"   {'column':<17} {'grp':<3} {'table':>17} {'replay const':>16} {'file mean':>10} "
          f"{'file SD':>8} {'file sem':>9}")
    all_equal = True
    r_sd, r_sem = [], []
    for g, k in (("BT", 0), ("ST", 2)):
        for c, (m, s) in zip(COLS, REPLAY_1E[g]):
            t_mean, t_pm = TABLE_1E[c][k], TABLE_1E[c][k + 1]
            all_equal &= float(t_mean) == m and float(t_pm) == s
            x = grp[g][c]
            r_sd.append(x.std(ddof=1) / float(t_pm))
            r_sem.append(x.std(ddof=1) / np.sqrt(len(x)) / float(t_pm))
            print(f"   {c:<17} {g:<3} {t_mean + ' ± ' + t_pm:>17} {f'{m} ± {s}':>16} "
                  f"{x.mean():>10.3f} {x.std(ddof=1):>8.3f} {x.std(ddof=1) / np.sqrt(len(x)):>9.3f}")
    print(f"   every table entry equals the replay constant: {all_equal}")
    print(f"   file SD / printed ±: {min(r_sd):.2f}-{max(r_sd):.2f}; "
          f"file s.e.m. / printed ±: {min(r_sem):.2f}-{max(r_sem):.2f}")

    head(3, "P values: the table prints 0.87, 0.38 and 0.08 for Vm, Rin and tau_fast. The file's "
            "values give P < 0.01 for every column, with a rank-sum test and with t-tests.")
    for c in COLS:
        b, s = grp["BT"][c], grp["ST"][c]
        print(f"   {c:<17} table P {TABLE_1E[c][4]:<10} file: Wilcoxon rank-sum P = "
              f"{stats.mannwhitneyu(b, s).pvalue:.2g}, Student t P = {stats.ttest_ind(b, s).pvalue:.2g}, "
              f"Welch t P = {stats.ttest_ind(b, s, equal_var=False).pvalue:.2g}")
    print("   (the caption names a Wilcoxon signed-rank test, a paired test; 30 BT and 34 ST "
          "neurons cannot be paired, so it cannot be recomputed as stated)")

    head(4, "Draw order in ED Fig 1e: one seed, consecutive draws 0-319, column by column in the "
            "sheet's column order, BT (5 x 30) before ST (5 x 34); no draw is skipped.")
    pos = 0
    for g, n in (("BT", 30), ("ST", 34)):
        for c in COLS:
            print(f"   {g} {c:<17} draws {pos}-{pos + n - 1}")
            pos += n
    print(f"   total draws used: {pos}")

    head(5, "ED Fig 1e cells are stored with 16 significant digits (no rounding to a recording "
            "precision).")
    ndig = []
    for r in rows:
        for c in COLS:
            t = r[c].lstrip("-").replace(".", "").lstrip("0")
            ndig.append(len(t.rstrip("0")) if "E" not in r[c] else None)
    vals, counts = np.unique([d for d in ndig if d is not None], return_counts=True)
    print("   significant digits stored (trailing zeros dropped):",
          dict(zip(vals.tolist(), counts.tolist())))

    # --------------------------------------------------------------- ED Fig 2b
    r2 = list(csv.DictReader(open(HERE / "ed_fig_2b_roi_fluorescence.csv")))
    X = np.array([[float(r[k]) for k in ROIS] for r in r2])

    head(6, "ED Fig 2b: for each ROI, the range of (mean, sd) that reproduces all 11 values at "
            "2 decimals, found by linear programming on the seed-42 draws; z are the standard "
            "normal draws for that ROI (consecutive draws 0-76, ROI by ROI). The constants in "
            "replay.py (mean to 0.1, sd = s.e.m. x sqrt(11) with s.e.m. 2.0-2.3) lie inside "
            "every range.")
    z = draws_numpy_free()
    for j, roi in enumerate(ROIS):
        zz = z[j * 11:(j + 1) * 11]
        A = np.c_[np.ones(11), zz]
        Aub = np.r_[A, -A]
        bub = np.r_[X[:, j] + 0.005, -(X[:, j] - 0.005)]
        lim = []
        for cvec in ([1, 0], [-1, 0], [0, 1], [0, -1]):
            res = linprog(cvec, A_ub=Aub, b_ub=bub, bounds=[(None, None)] * 2)
            lim.append(res.fun * (1 if sum(cvec) > 0 else -1))
        sd = SEMS_2B[j] * np.sqrt(11)
        inside = lim[0] <= MEANS_2B[j] <= lim[1] and lim[2] <= sd <= lim[3]
        print(f"   {roi}: mean {lim[0]:.4f}-{lim[1]:.4f}, sd {lim[2]:.4f}-{lim[3]:.4f} "
              f"(sd / sqrt(11) {lim[2] / np.sqrt(11):.4f}-{lim[3] / np.sqrt(11):.4f}); "
              f"replay {MEANS_2B[j]}, {SEMS_2B[j]} x sqrt(11) = {sd:.4f}: inside {inside}")

    head(7, "ED Fig 2b file values against the axis label of Supplementary Fig. 2b "
            "('Fluo. int. (%max)'): the file's header is 'Fluorescence int. (a.u.)'.")
    print(f"   values above 100: {(X > 100).sum()} of {X.size} (max {X.max()}); min {X.min()}")

    head(8, "Supplementary Fig. 2b as published compared with the file (figure_comparison.csv; "
            "read off the raster panel, ±0.5 units).")
    fc = list(csv.DictReader(open(HERE / "figure_comparison.csv")))
    for r in fc:
        print(f"   {r['roi']}: plotted point {r['published_point']}, bar ±{r['published_half_bar']}; "
              f"file mean {r['file_mean']}, SD {r['file_sd']}, s.e.m. {r['file_sem']}; "
              f"point - file mean = {r['point_minus_file_mean']}")
    d = [abs(float(r["point_minus_file_mean"])) for r in fc]
    print(f"   plotted points within 1.0 of the file mean: {sum(x <= 1.0 for x in d)} of {len(d)}; "
          f"largest difference {max(d)}")

    head(9, "Both files start at draw 0 of seed 42: the first 77 draws of the ED Fig 1e program "
            "(BT Vm draws 0-29, BT Rin draws 30-59, BT tau_fast draws 60-76) are the same "
            "standard-normal numbers as ED Fig 2b ROI_1 to ROI_7.")
    zb = (X - np.array(MEANS_2B)) / (np.array(SEMS_2B) * np.sqrt(11))
    zb = zb.T.reshape(-1)
    za = np.r_[(grp["BT"]["Vm (mV)"] + 73.2) / 3.75, (grp["BT"]["Rin (mOhm)"] - 161.0) / 16.0,
               (grp["BT"]["tau_fast (ms)"] - 0.43) / 0.06][:77]
    print(f"   correlation of the implied z-scores, ED Fig 1e draws 0-76 vs ED Fig 2b cells: "
          f"{np.corrcoef(za, zb)[0, 1]:.6f}")


def draws_numpy_free():
    """The 77 standard-normal draws behind ED Fig 2b, recovered from ED Fig 1e (BT Vm, Rin,
    tau_fast) so this script needs no generator: z = (value - mean) / sd."""
    rows = list(csv.DictReader(open(HERE / "ed_fig_1e_passive_properties.csv")))
    bt = [r for r in rows if r["Group"] == "BT"]
    z = [(float(r["Vm (mV)"]) + 73.2) / 3.75 for r in bt]
    z += [(float(r["Rin (mOhm)"]) - 161.0) / 16.0 for r in bt]
    z += [(float(r["tau_fast (ms)"]) - 0.43) / 0.06 for r in bt]
    return np.array(z[:77])


if __name__ == "__main__":
    main()
