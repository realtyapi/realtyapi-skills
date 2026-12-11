---
name: bulk-property-lookup
description: Use when the user has a list or spreadsheet (CSV) of addresses, listing URLs or property ids and wants each row filled in with live data - status, list price, last sale, Zestimate or other estimates, rent estimate, beds, baths, square feet, year built, HOA, links. Runs one lookup per row, resumes if interrupted, and never fills a blank from another source. Good for lead lists, portfolios and CRM exports.
allowed-tools: Bash, Read, Write
version: 2.0.0
author: RealtyAPI
license: MIT
homepage: https://www.realtyapi.io
repository: https://github.com/realtyapi/real-estate-research-skills
metadata:
  openclaw:
    requires:
      env:
        - REALTYAPI_API_KEY
    primaryEnv: REALTYAPI_API_KEY
    homepage: https://www.realtyapi.io
    tags:
      - real-estate
      - bulk
      - csv
      - enrichment
      - lead-lists
      - portfolio
---

# Bulk Property Lookup

## Overview

Take a CSV of addresses (or listing URLs, or ids) and add columns of live property data, one API call per row, through `scripts/bulk_lookup.py`. The script caches and logs every call, skips rows already done if it's re-run, and stops on HTTP 402 (no plan or out of credits) instead of burning through a list.

## When to use

- "Here's a CSV of 300 addresses. Add status, price, Zestimate and rent estimate."
- "Which of these leads are listed for sale right now?"
- "Update my portfolio sheet with current estimates."
- "Fill in beds, baths and square feet for these Rightmove links."

## Data sources

Pick one endpoint per run. These recipes use field paths seen in live answers:

**Zillow, by address** (plan needed; best coverage of estimates):

```bash
python3 scripts/bulk_lookup.py --input leads.csv --column address --out leads_zillow.csv \
  --site zillow --path /pro/byaddress --param propertyaddress \
  --fields "zpid=propertyDetails.zpid,status=propertyDetails.homeStatus,price=propertyDetails.price,zestimate=propertyDetails.zestimate,rent_zestimate=propertyDetails.rentZestimate,beds=propertyDetails.bedrooms,baths=propertyDetails.bathrooms,sqft=propertyDetails.livingArea,year_built=propertyDetails.yearBuilt,last_sold_price=propertyDetails.lastSoldPrice,hoa=propertyDetails.monthlyHoaFee,url=zillowURL"
```

**Realtor.com, by address** (free tier):

```bash
python3 scripts/bulk_lookup.py --input leads.csv --column address --out leads_realtor.csv \
  --site realtor --path /details/byaddress --param address \
  --fields "status=detail.status,list_price=detail.list_price,list_date=detail.list_date,last_sold_price=detail.last_sold_price,last_sold_date=detail.last_sold_date,estimate=detail.estimates.current_values.0.estimate,estimate_source=detail.estimates.current_values.0.source.name,price_per_sqft=detail.price_per_sqft,hoa=detail.hoa_fee,url=detail.href"
```

**Rightmove, by listing URL** (UK, free tier):

```bash
python3 scripts/bulk_lookup.py --input uk.csv --column url --out uk_enriched.csv \
  --site rightmove --path /details/byurl --param url \
  --fields "price=detail.price.numericValue,qualifier=detail.price.qualifier,beds=detail.bedrooms,baths=detail.bathrooms,tenure=detail.salesInfo.tenureType,lease_years=detail.salesInfo.lengthOfLease,service_charge=detail.salesInfo.annualServiceCharge,council_tax=detail.councilTax.band,first_listed=detail.firstVisibleDate"
```

For any other site, read the endpoint's block in `../realtyapi-api/references/<site>.md`, make one call with `--shape`, and build `--fields` from the paths you see. `a.b.0.c` reads the first item of a list.

## Workflow

1. **Look at the file.** Find the address or URL column, count the rows, and check addresses include city and state (or postcode in the UK). Rows without them resolve badly.
2. **Choose the site** from the user's needs and plan (Zillow for Zestimates, Realtor.com on the free tier).
3. **Count and confirm.** `--dry-run` prints the number of calls. Tell the user the count and the credit cost (1 per row on most sites, 2 on Homes.com and Realtor.ca) and get a yes before running more than about 20 rows.
4. **Test on 3 rows** with `--limit 3`. Open the output and check every column filled the way you expected. Fix field paths now, not after 500 calls.
5. **Run the rest.** Re-running the same command resumes where it stopped. Use `--delay` to slow down if the site starts returning errors.
6. **Summarise:** rows filled, rows not found (still charged), rows with errors, and a few totals the user cares about (how many are for sale, median estimate). Return the file.

## Output format

The enriched CSV, plus a short note:

```markdown
Filled {n} of {total} rows from {site} ({date}). {k} addresses weren't found; {e} errors.
- {x} are listed for sale, {y} sold in the last 12 months.
- Columns added: {list}
File: {path}
```

## Common pitfalls

- **Blanks stay blank.** If a site doesn't return a field for a home, leave the cell empty. Don't fill it from another site or a guess.
- **Not found is still charged.** Bad addresses cost credits. Clean the list first (drop empties and duplicates).
- **Big lists take time.** Roughly 1 to 3 seconds a row. For thousands of rows, run in the background and resume as needed.
- **Plan-only sites** stop the run with HTTP 402. Switch to a free site or ask the user to upgrade.
