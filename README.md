# Skincraftlab — Amazon US skincare market reports (aggregated dataset)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25519865.svg)](https://doi.org/10.5281/zenodo.25519865)

An open, machine-readable export of **83 Amazon US market research reports** published by
Skincraftlab (export brand of Zhongshan Kailei Personal Care Supplies Co., Ltd.) between
**2026-05-31 and 2026-06-08**, plus the **423 keyword rows** that back them.

We publish this because MOQ, price-band and demand figures in contract manufacturing are
usually "contact us" — and because a buyer comparing categories should be able to check the
numbers behind our claims instead of taking a supplier's word for it.

- Human-readable study with the same medians: https://www.skincraftlab.com/market-data-study
- Per-report pages: https://www.skincraftlab.com/market-research

## Files

| File | Rows | What it is |
|---|---|---|
| `data/skincraftlab-amazon-us-market-reports.csv` | 83 | One row per product report: published market stats per category/product |
| `data/skincraftlab-amazon-us-keywords.csv` | 423 | Keyword rows behind the reports (369 distinct search terms) |
| `build_dataset.py` | — | The exact script that produced both CSVs from our source file |
| `METHODOLOGY.md` | — | Sources, parsing rules, exclusions, limitations |
| `CITATION.cff` | — | Machine-readable citation |

## Columns

`skincraftlab-amazon-us-market-reports.csv`

| Column | Meaning |
|---|---|
| `slug`, `product`, `category`, `amazon_category` | report identifier, product name, our category label, Amazon browse node as recorded |
| `report_date` | date the underlying report was compiled |
| `data_source` | which third-party tools the report drew on (SellerSprite, Helium10, Jungle Scout, Google Trends, Grand View Research, old-site archive) |
| `price_usd`, `monthly_units`, `monthly_revenue_usd`, `rating`, `gross_margin_pct`, `new_entrant_units` | numeric value **only where the published figure parses unambiguously** |
| `*_raw` | the value exactly as published, including ranges (`60-75%`), estimates (`~45%`) and `TBD` |

If a `*_raw` cell holds a range or `TBD`, the matching numeric cell is **empty on purpose** — see
METHODOLOGY.md. Nothing is imputed.

## Headline medians (not averages)

Medians across the US set, with the sample size that actually carries a number:

| Metric | n of 83 | Median |
|---|---|---|
| Report price (USD) | 81 | 18.99 |
| Monthly units | 81 | 3,200 |
| Monthly revenue (USD) | 81 | 57,942 |
| Rating | 82 | 4.3 |
| Gross margin | 71 | 60% |
| New-entrant monthly units | 80 | 520 |
| Keyword monthly search (423 rows) | 420 | 14,200 |
| Keyword PPC (USD) | — | 1.55 (median of parseable rows) |

We report medians because a handful of bulk/multi-pack listings pull the arithmetic mean far
above what a typical single-SKU listing does.

## What this data is and is not

It is **third-party marketplace estimates** (rank/price/category models), useful for direction and
for setting up your own category check. It is **not** audited market data, not our clients' sales
figures, and no single row should be read as a category law. See METHODOLOGY.md.

## Cite this

Archived with a DOI: **10.5281/zenodo.25519865** (concept DOI 10.5281/zenodo.25519864, so later
snapshots keep resolving to the newest version) — https://doi.org/10.5281/zenodo.25519865

```
Skincraftlab (2026). Amazon US skincare market reports — aggregated dataset (83 reports,
keyword layer 423 rows), snapshot 2026-05-31 to 2026-06-08. Zhongshan Kailei Personal Care
Supplies Co., Ltd. https://doi.org/10.5281/zenodo.25519865
```
Or use `CITATION.cff`.

## License

Data: CC BY 4.0 (attribute Skincraftlab / Zhongshan Kailei Personal Care Supplies Co., Ltd.).
Script: MIT. Commercial reuse is fine, including by competing manufacturers; attribution is
the only condition.
