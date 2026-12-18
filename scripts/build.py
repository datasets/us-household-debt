"""Build data/*.csv from archive/hhd.xlsx (New York Fed Household Debt and Credit Report workbook).
    python3 scripts/build.py        (needs openpyxl)

  data/debt-by-type.csv                 sheet "Page 3 Data": balances by loan type, trillions of dollars
  data/delinquency-90-plus-by-type.csv  sheet "Page 12 Data": percent of balance 90+ days delinquent
  data/debt-by-delinquency-status.csv   sheet "Page 11 Data": percent of all debt by delinquency status
One row per quarter from 2003 Q1. Values are copied unchanged (Excel floats, e.g. the Total column,
are rounded to 6 decimals to drop binary noise). The build stops if a header changes, a quarter is
missing or repeated, a value is missing or negative, or the parts do not add up to the total.
"""
import csv, pathlib
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent


def fail(msg):
    raise SystemExit(f"build: {msg}")


wb = openpyxl.load_workbook(ROOT / "archive" / "hhd.xlsx", read_only=True, data_only=True)


def table(sheet, header, fields):
    rows = list(wb[sheet].iter_rows(values_only=True))
    hdr = [i for i, r in enumerate(rows) if r[0] is None and r[1] == header[0]]
    if len(hdr) != 1 or [c for c in rows[hdr[0]][1:len(header) + 1]] != header:
        fail(f"{sheet}: header changed: {rows[hdr[0]][:len(header) + 1] if hdr else 'not found'}")
    out = []
    for r in rows[hdr[0] + 1:]:
        if r[0] is None:
            continue
        label = str(r[0]).strip()
        if len(label) != 5 or label[2:4] != ":Q":
            fail(f"{sheet}: unexpected row label {label!r}")
        yy, n = int(label[:2]), int(label[4])
        year = 2000 + yy
        row = {"quarter": f"{year}-Q{n}", "date": f"{year}-{3 * n - 2:02d}-01"}
        for f, v in zip(fields, r[1:len(header) + 1]):
            if not isinstance(v, (int, float)) or v < 0:
                fail(f"{sheet} {label}: bad value {v!r} for {f}")
            row[f] = round(float(v), 6)
        out.append(row)
    expect = [f"{y}-Q{n}" for y in range(2003, 2100) for n in range(1, 5)][:len(out)]
    if [x["quarter"] for x in out] != expect:
        fail(f"{sheet}: quarters are not consecutive from 2003-Q1")
    return out


types = ["mortgage", "home_equity_revolving", "auto_loan", "credit_card", "student_loan", "other"]
debt = table("Page 3 Data", ["Mortgage", "HE Revolving", "Auto Loan", "Credit Card", "Student Loan", "Other", "Total"], types + ["total"])
for r in debt:
    if abs(sum(r[t] for t in types) - r["total"]) > 0.0005:
        fail(f"debt {r['quarter']}: parts do not add to total")
dq = table("Page 12 Data", ["MORTGAGE", "HELOC", "AUTO", "CC", "STUDENT LOAN", "OTHER", "ALL"], types + ["all"])
status = ["current", "days_30_late", "days_60_late", "days_90_late", "days_120_plus_late", "severely_derogatory"]
st = table("Page 11 Data", ["Current", "30 days late", "60 days late", "90 days late", "120+ days late", "Severely Derogatory", "Total"], status + ["total"])
for r in st:
    if abs(sum(r[s] for s in status) - 100) > 0.05:  # some quarters are published to 2 decimals
        fail(f"status {r['quarter']}: shares do not add to 100")
    del r["total"]
if not (len(debt) == len(dq) == len(st)):
    fail("tables cover different quarters")


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows, {rows[0]['quarter']} to {rows[-1]['quarter']}")


write("debt-by-type.csv", debt)
write("delinquency-90-plus-by-type.csv", dq)
write("debt-by-delinquency-status.csv", st)
