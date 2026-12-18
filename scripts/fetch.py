"""Download the New York Fed Household Debt and Credit Report workbook into archive/.
    python3 scripts/fetch.py        (standard library only)

The workbook is published once a quarter as HHD_C_Report_<YYYY>Q<n>.xlsx; this tries the newest
plausible quarters first and keeps the first that exists. Writes archive/hhd.xlsx (as downloaded),
archive/terms-of-use.html (the New York Fed's Terms of Use) and archive/sources.json
(URL, bytes, sha256, date). Requests carry an identified User-Agent with a project contact.
"""
import datetime, hashlib, json, pathlib, time, urllib.error, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://www.newyorkfed.org/medialibrary/interactives/householdcredit/data/xls/HHD_C_Report_{}Q{}.xlsx"
TERMS = "https://www.newyorkfed.org/privacy/termsofuse"


def get(url, missing_ok=False):
    for attempt in range(1, 6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if missing_ok and e.code == 404:
                return None
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
        time.sleep(10 * attempt)


today = datetime.date.today()
y, q = today.year, (today.month - 1) // 3 + 1
found = None
for _ in range(6):  # this quarter back to five quarters ago
    url = BASE.format(y, q)
    body = get(url, missing_ok=True)
    # A quarter not yet published returns 404 or an HTML page with status 200.
    if body and body.startswith(b"PK"):
        found = (url, body, f"{y}Q{q}")
        break
    y, q = (y, q - 1) if q > 1 else (y - 1, 4)
    time.sleep(2)
if not found:
    raise SystemExit("fetch: no HHD_C_Report workbook found for the last six quarters")
url, body, report = found
files = []
for name, src, b in [("hhd.xlsx", url, body), ("terms-of-use.html", TERMS, None)]:
    b = b if b is not None else get(src)
    (ARCHIVE / name).write_bytes(b)
    files.append({"name": name, "url": src, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
meta = {"retrieved": today.isoformat(), "userAgent": UA, "report": report, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{report}: {url}")
