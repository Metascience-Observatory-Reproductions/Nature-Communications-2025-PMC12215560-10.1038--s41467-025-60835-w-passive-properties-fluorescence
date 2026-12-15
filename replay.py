"""Regenerate the two source-data files with NumPy's legacy generator and compare every cell.

ED Fig 1e.xlsx (passive properties, 64 neurons x 5 columns = 320 cells)
    np.random.seed(42); for BT (n = 30) then ST (n = 34), one np.random.normal(mean, sd, n)
    per column, in the column order of the sheet. The mean and sd are the numbers printed in
    the Supplementary Fig. 1e table. A cell counts as reproduced when its stored text equals
    the generated double written to 16 significant digits ('%.16G'), the precision the
    workbook stores.

ED Fig 2b.xlsx (fluorescence of ROI_1 to ROI_7, 11 rows x 7 columns = 77 cells)
    np.random.seed(42) again; for each ROI, np.random.normal(mean, sem * sqrt(11), 11),
    rounded to 2 decimals. A cell counts as reproduced when it equals round(generated, 2).

Writes compare.csv and exits non-zero if any cell is not reproduced.
Needs only NumPy (no rngdetect).
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- ED Fig 1e
COLS_1E = ["Vm (mV)", "Rin (mOhm)", "tau_fast (ms)", "tau_slow (ms)", "Capacitance (pF)"]
PARAMS_1E = {  # (mean, sd) per column, as printed in the Supplementary Fig. 1e table
    "BT": [(-73.2, 3.75), (161.0, 16.0), (0.43, 0.06), (2.2, 0.2), (43.1, 2.56)],
    "ST": [(-72.4, 2.9), (177.4, 18.0), (0.68, 0.13), (4.2, 0.8), (78.4, 4.7)],
}
N_1E = {"BT": 30, "ST": 34}

# ---------------------------------------------------------------- ED Fig 2b
ROIS = ["ROI_1", "ROI_2", "ROI_3", "ROI_4", "ROI_5", "ROI_6", "ROI_7"]
MEANS_2B = [90.5, 91.0, 90.8, 91.2, 91.0, 90.7, 90.3]
SEMS_2B = [2.0, 2.2, 2.1, 2.0, 2.3, 2.1, 2.0]
N_2B = 11


def fmt_diff(pub, gen):
    d = pub - gen
    return "0" if d == 0 else f"{d:.2e}"


def main():
    out = []
    n_ok = n_all = 0

    # ED Fig 1e: one seed, draws 0-319 in order
    rows_1e = list(csv.DictReader(open(HERE / "ed_fig_1e_passive_properties.csv")))
    np.random.seed(42)
    draw = 0
    per_block = []
    for group in ["BT", "ST"]:
        rows = [r for r in rows_1e if r["Group"] == group]
        assert len(rows) == N_1E[group]
        for col, (mean, sd) in zip(COLS_1E, PARAMS_1E[group]):
            gen = np.random.normal(mean, sd, N_1E[group])
            ok_here = 0
            for r, g in zip(rows, gen):
                text = r[col]
                ok = ("%.16G" % g) == text
                ok_here += ok
                out.append({
                    "file": "ED Fig 1e.xlsx", "sheet_row": r["sheet_row"], "group_or_roi": group,
                    "column": col, "draw": draw, "published": text, "generated": repr(float(g)),
                    "diff": fmt_diff(float(text), float(g)),
                })
                draw += 1
            n_ok += ok_here
            n_all += len(rows)
            per_block.append(f"ED Fig 1e  {group} {col:<17} normal({mean}, {sd})  draws "
                             f"{draw - len(rows)}-{draw - 1}: {ok_here} of {len(rows)}")

    # ED Fig 2b: seed 42 again, draws 0-76, one ROI after another
    rows_2b = list(csv.DictReader(open(HERE / "ed_fig_2b_roi_fluorescence.csv")))
    np.random.seed(42)
    draw = 0
    for roi, mean, sem in zip(ROIS, MEANS_2B, SEMS_2B):
        gen = np.random.normal(mean, sem * np.sqrt(N_2B), N_2B)
        ok_here = 0
        for r, g in zip(rows_2b, gen):
            text = r[roi]
            ok = float(text) == round(float(g), 2)
            ok_here += ok
            out.append({
                "file": "ED Fig 2b.xlsx", "sheet_row": r["sheet_row"], "group_or_roi": roi,
                "column": "Fluorescence int. (a.u.)", "draw": draw, "published": text,
                "generated": repr(float(g)), "diff": fmt_diff(float(text), float(g)),
            })
            draw += 1
        n_ok += ok_here
        n_all += len(rows_2b)
        per_block.append(f"ED Fig 2b  {roi}  normal({mean}, {sem} * sqrt(11)), 2 dp  draws "
                         f"{draw - N_2B}-{draw - 1}: {ok_here} of {N_2B}")

    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    for line in per_block:
        print(line)
    print()
    print("ED Fig 1e: 320 cells, stored to 16 significant digits; ED Fig 2b: 77 cells, 2 decimals")
    print(f"{n_ok} of {n_all} published cells reproduced exactly by NumPy RandomState(42).")
    return 0 if n_ok == n_all else 1


if __name__ == "__main__":
    sys.exit(main())
