"""Transcribe the two source-data workbooks into CSV, keeping every cell's stored text.

Reads (not committed; see README "How to reproduce", step 1):
    sources/source_data/ED Fig 1/ED Fig 1e.xlsx
    sources/source_data/ED Fig 2/ED Fig 2b.xlsx
from the paper's Source Data file 41467_2025_60835_MOESM4_ESM.zip.

Writes:
    ed_fig_1e_passive_properties.csv   one row per sheet row 2-65 (30 BT, 34 ST neurons)
    ed_fig_2b_roi_fluorescence.csv     one row per sheet row 3-13 (columns ROI_1 to ROI_7)

The numbers are copied as the text stored in the workbook XML (<v> elements), not re-parsed
floats, so the CSV holds exactly what the file holds.
"""

import csv
import re
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources" / "source_data"


def read_cells(path):
    """Return {cell_ref: text} for Sheet1, resolving shared strings."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            xml = z.read("xl/sharedStrings.xml").decode("utf-8")
            for si in re.findall(r"<si>(.*?)</si>", xml, flags=re.S):
                shared.append("".join(re.findall(r"<t[^>]*>(.*?)</t>", si, flags=re.S)))
        xml = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
    cells = {}
    for m in re.finditer(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)', xml, flags=re.S):
        ref, attrs, body = m.group(1), m.group(2), m.group(3) or ""
        v = re.search(r"<v>(.*?)</v>", body, flags=re.S)
        if v is None:
            continue
        text = v.group(1)
        if 't="s"' in attrs:
            text = shared[int(text)]
        cells[ref] = text
    return cells


def main():
    # ED Fig 1e: header row 1, data rows 2-65, columns A-F
    c = read_cells(SRC / "ED Fig 1" / "ED Fig 1e.xlsx")
    cols = "ABCDEF"
    header = [c[f"{k}1"] for k in cols]
    with open(HERE / "ed_fig_1e_passive_properties.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sheet_row"] + header)
        for r in range(2, 66):
            w.writerow([r] + [c[f"{k}{r}"] for k in cols])

    # ED Fig 2b: row 1 'Fluorescence int. (a.u.)' (A1), row 2 ROI names, data rows 3-13, columns A-G
    c = read_cells(SRC / "ED Fig 2" / "ED Fig 2b.xlsx")
    cols = "ABCDEFG"
    print("ED Fig 2b.xlsx A1:", c["A1"])
    header = [c[f"{k}2"] for k in cols]
    with open(HERE / "ed_fig_2b_roi_fluorescence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sheet_row"] + header)
        for r in range(3, 14):
            w.writerow([r] + [c[f"{k}{r}"] for k in cols])
    print("wrote ed_fig_1e_passive_properties.csv (64 rows) and ed_fig_2b_roi_fluorescence.csv (11 rows)")


if __name__ == "__main__":
    main()
