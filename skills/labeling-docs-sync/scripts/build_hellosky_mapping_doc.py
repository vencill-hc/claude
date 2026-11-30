"""Build the HelloSky-to-Nova industry mapping workbook: HelloSky sectors to Nova industries, for client sign-off.

Four tabs: the target-taxonomy statement, the settled mappings (sectors copied verbatim from the Crunchbase or
LinkedIn table), the open mappings (sectors with a recorded decision, that decision as the recommendation, and a
client decision column), and the exception report (sectors that map to no Nova industry).

Sources: HELLOSKY_TO_UNIVERSE_INDUSTRIES and the vendor tables from `industry_mappings.py` on origin/main (the
module imports only Enum, so it is read with `git show` and no checkout is touched); the sector vocabulary from
local psql `reference_data`; decisions and reasons from the CSVs under `DAT107`.

  uv run --with openpyxl python3 -I <this file> <out.xlsx>
"""

import csv
import importlib.util
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

REPO = Path.home() / "Documents/git/data-universe-pipelines"
DAT107 = Path.home() / ("Documents/git/workpod/projects/hellosky-ingestion/threads/"
                        "vvencill-dat-107-map-hellosky-sectors-to-data-universe-industries")
NONE = "(none)"
WRAP = Alignment(wrap_text=True, vertical="top")


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True, text=True).stdout


def load_mappings():
    src = Path(tempfile.mkdtemp()) / "industry_mappings.py"
    src.write_text(git("show", "origin/main:src/constants/industry_mappings.py"))
    spec = importlib.util.spec_from_file_location("industry_mappings", src)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def psql(sql):
    out = subprocess.run(["psql", "-d", "reference_data", "-At", "-c", sql], check=True, capture_output=True, text=True)
    return [line for line in out.stdout.splitlines() if line]


def labels(values):
    return ", ".join(v.value if hasattr(v, "value") else str(v) for v in values) or NONE


def add_table(ws, start_row, headers, rows, widths):
    for c, h in enumerate(headers, 1):
        ws.cell(row=start_row, column=c, value=h).font = Font(bold=True)
    for r, row in enumerate(rows, start_row + 1):
        for c, v in enumerate(row, 1):
            ws.cell(row=r, column=c, value=v).alignment = WRAP
    for c, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.freeze_panes = ws.cell(row=start_row + 1, column=1)
    return start_row + 1 + len(rows)


def intro(ws, text, cols, height=95):
    ws.cell(row=1, column=1, value=text).alignment = WRAP
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=cols)
    ws.row_dimensions[1].height = height
    return 3


def reasons():
    """Sector -> reason: proposals.csv rows by key, and review-CSV reasons by key, which take precedence."""
    proposed = {r["key"]: r for r in csv.DictReader((DAT107 / "proposals/proposals.csv").open())}
    review = {r["key"]: r["reason"] for r in csv.DictReader((DAT107 / "proposals/review-2026-10-30.csv").open())}
    return proposed, review


def main(out):
    m = load_mappings()
    cb, li, hs = m.CRUNCHBASE_TO_UNIVERSE_INDUSTRIES, m.LINKEDIN_TO_UNIVERSE_INDUSTRIES, m.HELLOSKY_TO_UNIVERSE_INDUSTRIES
    head = git("rev-parse", "--short", "origin/main").strip()
    stamp = f" Generated from the mapping code on main as of {date.today().isoformat()} (commit {head})."
    vocabulary = sorted(set(psql("select sector from hellosky_filter_sectors")) | set(psql("select sector from hellosky_sectors")),
                        key=str.lower)
    rulings = {r["sector"]: r for r in csv.DictReader((DAT107 / "data/rulings.csv").open())}
    proposed, review = reasons()

    settled, open_rows, exceptions, missing_reason = [], [], [], []
    for s in vocabulary:
        ruling = rulings.get(s)
        if ruling is None:
            in_cb, in_li = s in cb, s in li
            basis = ("Crunchbase and LinkedIn mappings (agree)" if in_cb and in_li
                     else "Crunchbase mapping" if in_cb else "LinkedIn mapping")
            targets = labels(cb[s] if in_cb else li[s])
            settled.append([s, targets, basis])
            if targets == NONE:
                exceptions.append([s, "Settled", f"The {basis.removesuffix(' (agree)')} maps it to no industry."])
            continue
        rec = labels(hs.get(s, [])) if ruling["ruling"] != "defer" else "Deferred"
        p = proposed.get(s, {})
        # labels match the proposal, so the proposal's reason applies
        same = split(p.get("labels", "")) == split(ruling["du_labels"])
        reason = review.get(s) or (p.get("reason", "") if same else "") or ruling["note"]
        reason = reason.replace("your ", "the ").replace("Your ", "The ")
        if not reason or reason.startswith("review "):
            missing_reason.append(s)
        vendor = "; ".join(f"{name}: {labels(t[s])}" for name, t in (("Crunchbase", cb), ("LinkedIn", li)) if s in t)
        open_rows.append([s, rec, reason, vendor, "", ""])
        if rec in (NONE, "Deferred"):
            why = "Deferred: needs a company pull before a call." if rec == "Deferred" else f"Recommended no industry. {reason}"
            exceptions.append([s, "Open", why])

    wb = Workbook()
    ws = wb.active
    ws.title = "Target taxonomy"
    ws.column_dimensions["A"].width = 110
    for r, text in enumerate([
        "Target taxonomy",
        "Nova keeps its existing industry labels as the target taxonomy. HelloSky sectors map into those labels; no "
        "HelloSky sector becomes a Nova industry in its own right, and no Nova label is renamed or retired to fit "
        "HelloSky.",
        f"HelloSky has {len(vocabulary):,} sectors. {len(settled):,} are named exactly like a Crunchbase category or a "
        "LinkedIn industry Nova already maps, and copy that mapping (Settled mappings tab). The other "
        f"{len(open_rows)} either match neither vendor or match two vendors that disagree; each carries a "
        "recommendation for EZ to keep, re-map, or answer with a proposed new label (Open mappings tab). Sectors "
        "that end up with no Nova industry are listed on the Exception report tab.",
        "EZ approval: [ ] Approved   [ ] Not approved      Name / date: ____________",
        stamp.strip(),
    ], 1):
        ws.cell(row=r * 2 - 1, column=1, value=text).alignment = WRAP
    ws.cell(row=1, column=1).font = Font(bold=True, size=14)

    ws = wb.create_sheet("Settled mappings")
    r = intro(ws, "HelloSky sectors that are named exactly like a Crunchbase category or a LinkedIn industry. Each copies "
                  "the Nova industries that source already maps to, so no new decision is needed. Where a sector "
                  "matches both sources, both agree." + stamp, cols=3, height=60)
    add_table(ws, r, ["HelloSky sector", "Nova industries", "Basis"], settled, [48, 60, 36])

    ws = wb.create_sheet("Open mappings")
    r = intro(ws, "HelloSky sectors no existing mapping settles: either neither Crunchbase nor LinkedIn has the name, or "
                  "both have it and map it differently. Each row carries our recommendation and the reason for it, "
                  "drawn from how the sector is used across the 180-company HelloSky sample. Broad scope words and "
                  "business-model tags (Services, B2G) are recommended to map to no industry. Please fill in EZ "
                  "decision: keep (accept the recommendation), re-map (name the Nova industries in EZ notes), or "
                  "propose new label (name it in EZ notes)." + stamp, cols=6, height=90)
    end = add_table(ws, r, ["HelloSky sector", "Recommendation", "Reason", "Existing vendor mappings",
                            "EZ decision", "EZ notes"], open_rows, [36, 40, 60, 40, 18, 40])
    dv = DataValidation(type="list", formula1='"keep,re-map,propose new label"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"E{r + 1}:E{end - 1}")

    ws = wb.create_sheet("Exception report")
    r = intro(ws, "HelloSky sectors that map to no Nova industry. A company tagged only with these sectors gets no "
                  "industry from HelloSky. Settled rows inherit the gap from the Crunchbase or LinkedIn mapping; open "
                  "rows are recommendations EZ can overturn on the Open mappings tab.", cols=3, height=50)
    add_table(ws, r, ["HelloSky sector", "Tab", "Why"], exceptions, [40, 12, 90])

    wb.save(out)
    print(f"{len(vocabulary)} sectors: settled {len(settled)}, open {len(open_rows)}, exceptions {len(exceptions)}; main {head}")
    print(f"open rows missing a reason: {missing_reason or 'none'}")
    assert len(settled) + len(open_rows) == len(vocabulary)
    for s, rec, *_ in open_rows:  # the recommendation must be what main ships
        assert rec == "Deferred" or rec == labels(hs.get(s, [])), s


def split(pipe_list):
    return {x.strip() for x in pipe_list.split("|") if x.strip()}


if __name__ == "__main__":
    main(sys.argv[1])
