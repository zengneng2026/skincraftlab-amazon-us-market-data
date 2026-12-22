#!/usr/bin/env python3
"""Build the public Skincraftlab Amazon-US market-report dataset from src/data/market-research.json.

Rules (do not loosen):
- Only reports whose title contains "Amazon US" are included; other marketplaces are excluded
  because they are quoted in BRL/JPY/AUD/EUR and are not comparable.
- Every value is published verbatim in a *_raw column. A numeric column is filled ONLY when the
  published value parses unambiguously; ranges ("58-72%"), estimates ("~45%") and "TBD" stay blank
  in the numeric column and remain visible in the raw column.
- Nothing is imputed, averaged or "cleaned up" beyond stripping currency symbols, commas and "★".
"""
import csv, json, os, re, sys

SRC = os.environ.get("SRC_JSON", "/home/zbs/calla-v2-live/src/data/market-research.json")
OUT = os.path.dirname(os.path.abspath(__file__))

MONEY = re.compile(r"^\$?([0-9][0-9,]*(?:\.[0-9]+)?)([Kk])?(?:/ASIN)?$")
PLAIN = re.compile(r"^([0-9][0-9,]*(?:\.[0-9]+)?)(?:\s*(units/ASIN|units/month|units/mo|★|%))?$")


def money(s):
    """'$25.99' -> 25.99 ; '$250K/ASIN' -> 250000.0 ; anything else -> '' """
    m = MONEY.match(str(s).strip())
    if not m:
        return ""
    v = float(m.group(1).replace(",", ""))
    return round(v * 1000, 2) if m.group(2) else v


def plain(s):
    """'2,200' -> 2200 ; '4.3 ★' -> 4.3 ; '58%' -> 58 ; '60-75%' or 'TBD' -> '' """
    m = PLAIN.match(str(s).strip())
    if not m:
        return ""
    return float(m.group(1).replace(",", ""))


def numeric_only(s):
    """'32.8' -> 32.8 ; 'High Demand, Low Supply' -> '' ; 'TBD' -> '' """
    s = str(s).strip()
    if s.upper() == "TBD" or s in {"—", "-"}:
        return ""
    return float(s) if re.fullmatch(r"[0-9]+(\.[0-9]+)?", s) else ""


def main():
    reports = json.load(open(SRC, encoding="utf-8"))
    us = [r for r in reports if "Amazon US" in r["title"]]
    us.sort(key=lambda r: r["slug"])

    rep_rows, kw_rows = [], []
    for r in us:
        ms = r.get("marketStats") or {}
        rep_rows.append({
            "slug": r["slug"],
            "product": re.sub(r"\s*—.*$", "", r["title"]).strip(),
            "category": r.get("category", ""),
            "amazon_category": r.get("amazonCategory", ""),
            "report_date": r.get("reportDate", ""),
            "data_source": r.get("dataSource", ""),
            "price_usd_raw": ms.get("avgPrice", ""),
            "price_usd": money(ms.get("avgPrice", "")),
            "monthly_units_raw": ms.get("avgMonthlySales", ""),
            "monthly_units": plain(ms.get("avgMonthlySales", "")),
            "monthly_revenue_usd_raw": ms.get("avgRevenue", ""),
            "monthly_revenue_usd": money(ms.get("avgRevenue", "")),
            "rating_raw": ms.get("avgRating", ""),
            "rating": plain(ms.get("avgRating", "")),
            "gross_margin_pct_raw": ms.get("avgMargin", ""),
            "gross_margin_pct": plain(ms.get("avgMargin", "")),
            "new_entrant_units_raw": ms.get("newEntrySales", ""),
            "new_entrant_units": plain(ms.get("newEntrySales", "")),
        })
        for k in (r.get("keywords") or []):
            kw_rows.append({
                "slug": r["slug"],
                "term": k.get("term", ""),
                "monthly_search_raw": k.get("monthlySearch", ""),
                "monthly_search": plain(k.get("monthlySearch", "")),
                "supply_demand_raw": k.get("supplyDemand", ""),
                "supply_demand_numeric": numeric_only(k.get("supplyDemand", "")),
                "ppc_usd_raw": k.get("ppc", ""),
                "ppc_usd": money(k.get("ppc", "")),
            })

    os.makedirs(os.path.join(OUT, "data"), exist_ok=True)
    with open(os.path.join(OUT, "data/skincraftlab-amazon-us-market-reports.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rep_rows[0].keys()))
        w.writeheader(); w.writerows(rep_rows)
    with open(os.path.join(OUT, "data/skincraftlab-amazon-us-keywords.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(kw_rows[0].keys()))
        w.writeheader(); w.writerows(kw_rows)

    filled = lambda col: sum(1 for x in rep_rows if x[col] != "")
    print(f"reports={len(rep_rows)} keywords={len(kw_rows)}")
    print(f"window={min(x['report_date'] for x in rep_rows)}..{max(x['report_date'] for x in rep_rows)}")
    for c in ("price_usd", "monthly_units", "monthly_revenue_usd", "rating", "gross_margin_pct", "new_entrant_units"):
        print(f"  numeric-filled {c}: {filled(c)}/{len(rep_rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
