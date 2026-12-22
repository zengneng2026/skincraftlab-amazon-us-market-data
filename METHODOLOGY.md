# Methodology

## Source

Each row comes from a market research report published on skincraftlab.com. The reports were
compiled from third-party marketplace estimation tools and public trend data. The
`data_source` column records, per report, which combination was used — most commonly
SellerSprite, with Google Trends for demand direction, and in some reports Helium10,
Jungle Scout, Grand View Research or an archive of our earlier site.

## Scope and exclusions

- **Only reports whose title contains "Amazon US"** are included: **83 of 111**.
- The other 28 reports cover Brazil, Japan, Australia, Mexico, Canada, the UK, Germany, France,
  Italy and the UAE. They are excluded because their figures are quoted in BRL, JPY, AUD, MXN,
  EUR and AED — mixing currencies and tax-inclusive pricing would make any cross-report median
  meaningless.
- One report in the US set was published with all six market-stat fields as `TBD`; it is kept
  (so the sample size is honest) with empty numeric cells.

## Parsing rules (no imputation)

Every published value is preserved verbatim in a `*_raw` column. A numeric column is filled only
when the string parses unambiguously after stripping a currency symbol, thousands separators,
a `★` glyph, and units of the form `units/ASIN`, `units/month`, `units/mo` or `%`.

Left **empty** in the numeric column, still visible in `*_raw`:

- ranges: `60-75%`, `$12.99 - $19.99`, `$2.82-5.12`
- "K" shorthand: `$250K/ASIN` is parsed to 250000; unambiguous, so filled
- estimates marked with a tilde: `~45%`
- `TBD`, `—`
- multi-part strings, e.g. `~45% (PLANTIFIQUE + Dr. Scholl's + Freeman)`

Keyword `supply_demand` was published in two shapes across reports — a numeric ratio (`32.8`) and a
qualitative label (`High Demand, Low Supply`). Both stay intact: `supply_demand_raw` is the original
string, and `supply_demand_numeric` is filled **only** for the numeric shape. A qualitative label is
never converted into a number.

## Statistics

- We report **medians**, not means. A small number of bulk or multi-pack listings sit far above
  the typical single-SKU price, so the arithmetic mean overstates the typical listing.
- Every median is printed with the sample size that actually carries a parseable number
  (e.g. gross margin: 71 of 83).
- No weighting, no time-series interpolation, no cross-category pooling.

## Known limitations

1. **Estimates, not audited sales.** Third-party tools model sales from rank, price and category
   behaviour. Individually imprecise.
2. **One snapshot window.** All 83 US reports were compiled 2026-05-31 to 2026-06-08. This is a
   cross-section, not a trend.
3. **Category labels are ours**, the Amazon browse node is recorded separately
   (`amazon_category`) and does not always match our label.
4. **`new_entrant` fields** were recorded under slightly different names in a few reports
   (`newEntryMonthlySales`, `avgMonthlySalesPerAsin`); those report-level variants are not
   merged into the CSV — the report page remains the primary source.
5. **Currency and VAT**: US prices as recorded; no tax adjustment applied.

## Reproduce

```
python3 build_dataset.py            # reads src/data/market-research.json from the site repo
SRC_JSON=/path/to/market-research.json python3 build_dataset.py
```
