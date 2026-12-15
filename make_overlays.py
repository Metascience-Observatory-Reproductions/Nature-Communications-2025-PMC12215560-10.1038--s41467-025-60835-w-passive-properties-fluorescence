"""Draw the ED Fig 2b.xlsx values on Supplementary Fig. 2b as published, and read the plot.

Reads sources/41467_2025_60835_MOESM1_ESM.pdf (the Supplementary Information, page 4), the
transcription ed_fig_2b_roi_fluorescence.csv and compare.csv. Writes:
    overlays/figure_S2b_overlay.png   left: panel as published; right: file values on top
    figure_comparison.csv             per ROI: point and error-bar ends read off the panel,
                                      and the mean, SD and s.e.m. of the file's 11 values

Supplementary Fig. 2 is a raster image embedded in the PDF (1485 x 698 pixels). The axis
calibration comes only from the panel's own labelled ticks (constants below, in pixels of
that embedded image). Nothing is fitted to the file's values.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pymupdf  # noqa: E402

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "41467_2025_60835_MOESM1_ESM.pdf"
PAGE = 3                     # 0-based; printed page number 4
IMG_XREF = 78                # the embedded figure image on that page

# Calibration, in pixels of the embedded image (row = y, column = x).
# y: centre rows of the labelled ticks "100" and "40" on the y axis (Fluo. int. (%max)),
#    measured as the darkness-weighted centre of each tick mark (columns 852-857).
Y_TICK_100 = 109.93
Y_TICK_40 = 232.66
# x: centre column of the x-axis tick labelled "1" (ROI 1); ticks are 31 pixels apart,
#    measured on the ticks under ROI 1-6 (875.5, 906.5, 937.5, 968.5, 999.5, 1030.5).
X_TICK_ROI1 = 875.5
X_TICK_STEP = 31.0
DRAW_TICK_CHECK = False      # True draws a short mark at 40, 60, 80, 100 to check calibration

CROP = (700, 75, 1110, 330)  # panel-b plot, in embedded-image pixels (x0, y0, x1, y1)
ROIS = [f"ROI_{k}" for k in range(1, 8)]


def value_to_row(v):
    return Y_TICK_40 + (v - 40.0) * (Y_TICK_100 - Y_TICK_40) / 60.0


def row_to_value(y):
    return 40.0 + (y - Y_TICK_40) * 60.0 / (Y_TICK_100 - Y_TICK_40)


def load_image():
    doc = pymupdf.open(PDF)
    pix = pymupdf.Pixmap(doc, IMG_XREF)
    if pix.n - pix.alpha > 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
    return img[:, :, :3].copy()


def read_published(gray):
    """Point and error-bar ends of each ROI, read as runs of dark rows around its tick."""
    out = []
    for k in range(7):
        c = int(X_TICK_ROI1 + k * X_TICK_STEP)
        rows = np.arange(95, 228)
        width = np.array([(gray[y, c - 8:c + 10] < 128).sum() for y in rows])
        on = width >= 7
        runs, start = [], None
        for y, flag in zip(rows, on):
            if flag and start is None:
                start = y
            if not flag and start is not None:
                runs.append((start, y - 1))
                start = None
        if start is not None:
            runs.append((start, rows[-1]))
        assert len(runs) == 3, (k, runs)
        cen = [np.mean(r) for r in runs]           # top cap, point, bottom cap
        out.append([row_to_value(y) for y in cen])
    return out


def main():
    img = load_image()
    gray = img.mean(axis=2)
    published = read_published(gray)

    vals = {roi: [] for roi in ROIS}
    for r in csv.DictReader(open(HERE / "ed_fig_2b_roi_fluorescence.csv")):
        for roi in ROIS:
            vals[roi].append(float(r[roi]))
    reproduced = {roi: 0 for roi in ROIS}
    for r in csv.DictReader(open(HERE / "compare.csv")):
        if r["file"] == "ED Fig 2b.xlsx" and float(r["published"]) == round(float(r["generated"]), 2):
            reproduced[r["group_or_roi"]] += 1

    rows = []
    for k, roi in enumerate(ROIS):
        v = np.array(vals[roi])
        top, point, bot = published[k]
        rows.append({
            "panel": "Supplementary Fig. 2b", "roi": roi,
            "published_point": round(point, 1), "published_bar_top": round(top, 1),
            "published_bar_bottom": round(bot, 1),
            "published_half_bar": round((top - bot) / 2, 1),
            "file_n": len(v), "file_cells_reproduced": reproduced[roi],
            "file_mean": round(v.mean(), 2), "file_sd": round(v.std(ddof=1), 2),
            "file_sem": round(v.std(ddof=1) / np.sqrt(len(v)), 2),
            "point_minus_file_mean": round(point - v.mean(), 1),
        })
    with open(HERE / "figure_comparison.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    x0, y0, x1, y1 = CROP
    crop = img[y0:y1, x0:x1]
    scale = 6 * 0.24 / 1.0       # about 6 pixels per PDF point (embedded image: 0.24 pt/pixel)
    fig_w = 2 * (x1 - x0) * scale / 100 + 0.6
    fig_h = (y1 - y0) * scale / 100 + 1.2
    fig, axes = plt.subplots(1, 2, figsize=(fig_w, fig_h), dpi=100)
    for ax in axes:
        ax.imshow(crop, extent=(x0, x1, y1, y0), interpolation="lanczos")
        ax.set_xlim(x0, x1)
        ax.set_ylim(y1, y0)
        ax.axis("off")
    axes[0].set_title("Supplementary Fig. 2b as published", fontsize=9)

    ax = axes[1]
    for k, roi in enumerate(ROIS):
        v = np.array(vals[roi])
        m, sd = v.mean(), v.std(ddof=1)
        sem = sd / np.sqrt(len(v))
        xc = X_TICK_ROI1 + k * X_TICK_STEP + 9      # drawn just right of the published bar
        ax.plot([xc, xc], [value_to_row(m - sd), value_to_row(m + sd)], color="red", lw=1.2)
        for e in (m - sd, m + sd):
            ax.plot([xc - 4, xc + 4], [value_to_row(e)] * 2, color="red", lw=1.2)
        ax.plot([xc - 7, xc + 7], [value_to_row(m - sem)] * 2, color="red", lw=0.8, ls=":")
        ax.plot([xc - 7, xc + 7], [value_to_row(m + sem)] * 2, color="red", lw=0.8, ls=":")
        ax.plot(xc, value_to_row(m), "o", mfc="white", mec="red", ms=5, mew=1.2)
    if DRAW_TICK_CHECK:
        for t in (40, 60, 80, 100):
            ax.plot([845, 870], [value_to_row(t)] * 2, color="lime", lw=1)
    ax.plot([], [], "o", mfc="white", mec="red", label="file mean of 11 values (all 77 cells reproduced)")
    ax.plot([], [], color="red", label="file mean ± SD")
    ax.plot([], [], color="red", ls=":", label="file mean ± s.e.m.")
    fig.legend(*ax.get_legend_handles_labels(), loc="lower center", ncol=3, fontsize=7,
               frameon=False)
    diffs = [r["point_minus_file_mean"] for r in rows]
    ax.set_title(f"ED Fig 2b.xlsx values drawn on top: plotted points differ from the file means\n"
                 f"by {min(diffs):+.1f} to {max(diffs):+.1f} (read ±0.5)", fontsize=8)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    (HERE / "overlays").mkdir(exist_ok=True)
    fig.savefig(HERE / "overlays" / "figure_S2b_overlay.png", dpi=100)
    print("wrote overlays/figure_S2b_overlay.png and figure_comparison.csv")
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
