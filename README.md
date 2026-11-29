# CMS DMEPOS Market Saturation and Utilization

Complete exact Durable Medical Equipment category from the current official State/County and CBSA distributions, released 2025-12-01 and revised 2026-06. 58,202 DME records in two tables. CBSA has annual periods 2015–2025; State/County has source-specific annual and overlapping rolling periods 2020–2025.

Original Medicare fee-for-service aggregates only; not Medicare Advantage. This is broad DME market data, not supplier/referrer/HCPCS detail for 2025. Never sum overlapping annual/rolling periods or national/state/county/CBSA levels. The two geography universes have distinct national totals. CMS suppression colors and descriptions, blanks and source precision are retained; blanks are not zero. CP1252 CBSA source is reversibly decoded; State/County is UTF-8. One State/County column has a leading tab, retained exactly. API comparison alone permits documented exact Decimal equality for trailing-zero formatting; database values stay source text.

[Official CMS source](https://data.cms.gov/summary-statistics-on-provider-enrollment/medicare-provider-type-reports/market-saturation-utilization). Source-lock records immutable raw/compressed checksums, source URLs and retrieved metadata. Complete source files are retained under sources/; for market, these provenance archives also include non-DME categories, while the database contains DME only. Every ingested cell was compared with independent Python CSV parsing. CMS API counts and three middle-file records were independently checked. Metadata tables are excluded from catalog counts.

```python
import datapond
con = datapond.connect('cms-dmepos-market')
try:
    con.execute("SET threads=1; SET memory_limit='128MiB'; SET max_temp_directory_size='0B'")
    print(con.execute("SELECT reference_period, aggregation_level, number_of_providers FROM market_state_county LIMIT 5").fetchall())
finally:
    con.close()
```

```r
library(datapond)
con <- dp_connect('cms-dmepos-market')
tryCatch({
  DBI::dbExecute(con, "SET threads=1")
  DBI::dbExecute(con, "SET memory_limit='128MiB'")
  DBI::dbExecute(con, "SET max_temp_directory_size='0B'")
  print(DBI::dbGetQuery(con, "SELECT reference_period, aggregation_level, number_of_providers FROM market_state_county LIMIT 5"))
}, finally=dp_disconnect(con))
```

Public-client verification is recorded separately at publication. Small results can still require remote scans; DuckDB memory bounds do not bound all process memory. Preserve CMS attribution and any third-party notices; no blanket CC0 claim. No restricted claims or employer data are included. Other CMS families are separately scoped in the registry and BACKLOG.json.

Immutable release: https://huggingface.co/datasets/Nason/cms-dmepos-market-database/tree/cabac4370d0638632c8061d0bf6b48274c3e2b79


### Standalone source checkout

Install requirements.txt and run the family-specific build_*.py script from this checkout. Frozen source inventories resolve beside the script. build.py supplies shared helpers; its utilization plan is required only when running utilization builds. Program archives are built by build_program.py followed by build_program_archive.py. Builders refresh from the inventoried official URLs; for exact past releases use the retained immutable source archives and verify source-lock hashes. The published database and original source archives are unchanged by this source-layout repair.
