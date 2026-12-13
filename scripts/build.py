"""Build CSVs of lending by China (and by all creditors) to low- and middle-income countries
from the World Bank International Debt Statistics (IDS) API.

Run from the repo root: python3 scripts/build.py           (rebuild from archive/)
                        python3 scripts/build.py --download (fetch fresh JSON into archive/ first)
"""
import csv
import gzip
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
D = ROOT / "data"
SERIES = {  # IDS series (public and publicly guaranteed external debt) -> column, US$
    "DT.DIS.DPPG.CD": "disbursements_usd",
    "DT.AMT.DPPG.CD": "principal_repayments_usd",
    "DT.INT.DPPG.CD": "interest_paid_usd",
    "DT.NFL.DPPG.CD": "net_flows_usd",
    "DT.DOD.DPPG.CD": "debt_stock_usd",
}
CREDITORS = {"730": "China", "WLD": "All creditors"}
URL = "https://api.worldbank.org/v2/sources/6/country/all/series/{s}/counterpart-area/{c}/time/all?format=json&per_page=20000&page={p}"


def download():
    for s in SERIES:
        for c in CREDITORS:
            rows, p = [], 1
            while True:
                with urllib.request.urlopen(URL.format(s=s, c=c, p=p)) as r:
                    d = json.load(r)
                rows += d["source"]["data"]
                if p >= int(d["pages"]):
                    break
                p += 1
            with gzip.open(A / f"ids-{s}-{c}.json.gz", "wt") as g:
                json.dump(rows, g)
            print(s, c, len(rows))


def load():
    out = {}
    for s, col in SERIES.items():
        for c, cname in CREDITORS.items():
            for r in json.load(gzip.open(A / f"ids-{s}-{c}.json.gz", "rt")):
                v = {x["concept"]: x for x in r["variable"]}
                year = int(v["Time"]["value"])
                if r["value"] is None or year > LAST_YEAR:
                    continue
                key = (v["Country"]["id"], v["Country"]["value"], cname, year)
                out.setdefault(key, {})[col] = round(r["value"])
    return out


LAST_YEAR = 2025  # later years in IDS are projected scheduled payments, not actuals

if __name__ == "__main__":
    A.mkdir(exist_ok=True)
    D.mkdir(exist_ok=True)
    if "--download" in sys.argv:
        download()
    data = load()
    cols = list(SERIES.values())
    rows = [dict(country_code=k[0], country=k[1], creditor=k[2], year=k[3], **{c: v.get(c, "") for c in cols})
            for k, v in sorted(data.items(), key=lambda kv: (kv[0][1], kv[0][2], kv[0][3]))]
    agg = {"MIC", "LMY", "LIC", "LMC", "UMC", "EAP", "ECA", "LAC", "MNA", "SAS", "SSA", "IDX", "IDB", "IDA", "LDC"}
    for name, keep in (("by-country.csv", lambda r: r["country_code"] not in agg and len(r["country_code"]) == 3),
                       ("by-group.csv", lambda r: r["country_code"] in agg)):
        sel = [r for r in rows if keep(r)]
        with open(D / name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(sel)
        print(name, len(sel))
