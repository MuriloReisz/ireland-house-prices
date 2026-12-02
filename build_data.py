import json, statistics, sys
from collections import defaultdict
sys.path.insert(0, '.')
from src.ppr import COUNTIES, new_client, download, file_lines, iter_sales

out = sys.argv[1]
with new_client() as c:
    body = download(c, "PPR-ALL.zip")
cy = defaultdict(list); m = defaultdict(list); cnt_new = defaultdict(lambda: [0, 0]); yr = defaultdict(list)
for s in iter_sales(file_lines("PPR-ALL.zip", body)):
    p = s["priceEur"]
    if p is None or s["notFullMarketPrice"] or p < 10000 or s["county"] not in COUNTIES:
        continue
    y = s["dateOfSale"][:4]
    cy[(s["county"], y)].append(p)
    m[s["dateOfSale"][:7]].append(p)
    yr[y].append(p)
    cnt_new[y][0 if s["propertyType"] == "new" else 1] += 1
med = lambda v: round(statistics.median(v))
data = {
  "countyYear": {f"{k[0]}|{k[1]}": {"median": med(v), "count": len(v)} for k, v in cy.items()},
  "year": {k: {"median": med(v), "count": len(v)} for k, v in sorted(yr.items())},
  "month": {k: {"median": med(v), "count": len(v)} for k, v in sorted(m.items())},
  "newVsSecondHand": {y: {"new": a, "secondHand": b} for y, (a, b) in sorted(cnt_new.items())},
  "source": "Residential Property Price Register © Property Services Regulatory Authority (propertypriceregister.ie), re-used under the PSRA's re-use terms: https://www.psr.ie/re-use-of-public-sector-information/",
  "note": "Full-market-price sales only. New homes are often listed without 13.5% VAT.",
}
json.dump(data, open(out, "w"))
print(len(data["countyYear"]), "county-years;", len(data["month"]), "months; last month", list(data["month"])[-1])
