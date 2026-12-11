---
name: comparative-market-analysis
description: Use when the user wants to know what a US home is worth or should list or sell for, backed by comparable sales - "run a CMA", "pull the comps", "what should I offer", "is this priced right", "what will my house sell for". Combines recent sold comps, active competition, each site's value estimate and the local market's pace into a value range with reasoning and links. For UK, UAE or Australian homes use the regional skills.
allowed-tools: Bash, Read, Write, WebFetch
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
      - cma
      - comps
      - valuation
      - pricing
      - redfin
      - zillow
      - realtor
---

# Comparative Market Analysis

## Overview

A value range for one home, built the way agents build one: recent sales of similar homes nearby, adjusted to the subject's size, checked against what's competing on the market now, the automated estimates, and how fast the local market is moving. Every comp links to its listing so the user can check it.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/<site>.md`.

## When to use

- "Run a CMA on 2050 Garry Ct, Creedmoor NC."
- "What should we list at?" / "What should I offer on this Redfin listing?"
- "Pull 5 good sold comps for this house."
- "The Zestimate says $450k. Is that right?"

## Data sources

| Need | Call | Notes |
|---|---|---|
| Subject facts | Zillow `/pro/byaddress` (plan) or Realtor.com `/details/byaddress`, Redfin `/detailsbyaddress` | Beds, baths, square feet, lot, year built, type, last sale |
| Sold comps (main source) | Redfin `/search/bylocation` (`searchType=Sold`, `soldWithin=Last_6_Months`, `locationName` = ZIP, `minBeds`/`maxBeds` as words, `homeType`, `minSquareFeet`, `maxSquareFeet`, `resultCount=100`) | Free tier, and it carries sale prices even in most non-disclosure states. Each `searchResults[].homeData` has `priceInfo.amount` (sold price, a string), `sqftInfo.amount`, `beds`, `baths`, `yearBuilt.yearBuilt`, `lotSize.amount`, `lastSaleData.lastSoldDate` (ISO date), `daysOnMarket.listingAddedDate`, `addressInfo.{formattedStreetLine, zip}`, `addressInfo.centroid.centroid.{latitude, longitude}`, `url` (prefix `https://www.redfin.com`) |
| Second sold source | Realtor.com `/search/bylocation` (`searchType=Sold`, `location` = ZIP or neighbourhood, `propertyType`, `bedsRange`, `sqftRange`, `yearBuiltRange`, `sortOrder=Most_Recently_Sold`, `resultCount` up to 200) | Free tier. Results have `last_sold_price`, `last_sold_date`, `beds`, `baths`, `sqft`, `lot_sqft`, `year_built`, `address`, `href` |
| Zillow's own comp picks | Zillow `/comparable_homes` (`byzpid`) | Plan needed. `comparable_homes[].property` has `price`, `homeStatus`, `livingArea`, `bedrooms`, `address`, `hdpUrl`, but **no sale date**. Use as a cross-check only |
| Active competition | Realtor.com `/search/bylocation` with `searchType=For_Sale` and the same filters | `list_price`, `list_date`, `price_reduced_amount` |
| Automated estimates | Zillow detail `zestimate` (+ range percents); Realtor.com detail `estimates.current_values[]`; Redfin `/avm` (`property_id`, `listing_id`) | Redfin's answer is in a compressed layout; save it with `--out` and search it for `predictedValue` |
| Market pace | Redfin `/housingMarketTrends` (`location` = ZIP; leave out `propertyType`, which currently returns an error) | `sections[].metrics[]` (headline `value` is formatted text such as "$862,056" or "96.4%"; `aggregateData` is newest first, with raw numbers) includes Median Sale Price, # of Homes Sold, Median Days on Market, Sale-to-List Price, Homes Sold Above List Price, Homes with Price Drops |

## Workflow

1. **Subject.** Get beds, baths, square feet, lot, year built and type. If the sites disagree, use the most common figure and note the disagreement.
2. **Pull sales.** Redfin Sold search for the ZIP with beds ±1, square feet ±20% and the same home type. Add Realtor.com Sold search as a second source only outside non-disclosure states (see pitfalls), and check its `last_sold_date` values are recent before using them. Remove duplicates by address, and drop the subject itself if it appears.
3. **Pick comps.** Same type; square feet within ±20%; beds within ±1; sold in the last 6 months (extend to 12 only if you have fewer than 4, and say so); closest first, using the distance from the subject's latitude and longitude (Zillow detail) to each comp's `addressInfo.centroid`. Days on market = `lastSoldDate` minus `listingAddedDate`. Drop distressed-looking sales (far below the rest, "cash only", auction) and new construction unless the subject is new. Keep 4 to 8. State how many you started with and why each drop happened.
4. **Value from comps.** Median sold $/sqft × subject square feet, and the median sold price of the closest-size comps. Bracket: the subject should sit between comps that are a bit smaller and a bit larger. Note but don't price features you can't see (condition, renovation, view); tell the user those move the number.
5. **Check against the market now.** Active listings with the same filters: where the subject's likely price falls among them, and how many have cut prices. Read `/housingMarketTrends` for sale-to-list and days on market: a market selling at 102% of list in 10 days supports the top of the range; one at 96% after 80 days supports the bottom.
6. **Cross-check estimates.** Put the Zestimate and at least one other estimate (Realtor.com detail or Redfin `/avm`) next to your comp value. If they differ from your range by more than about 10%, say which comps explain the gap.
7. **Give the range.** Low, likely, high, rounded to $5,000 (or $1,000 under $200k). For a seller, suggest a list price; for a buyer, an offer range with the reasoning.

Typical cost: 6 to 8 calls.

## Output format

```markdown
# CMA: {address}

Subject: {beds} bd · {baths} ba · {sqft} sqft · {lot} lot · built {year} · {type}

## Value
**Likely ${x}** (range ${low} to ${high})
- Comps: median ${ppsf}/sqft × {sqft} sqft = ${x}, from {n} sales since {month year}
- Market: {sale-to-list}% of list, {dom} median days on market in {ZIP} (Redfin)
- Estimates: Zestimate ${x} · Redfin Estimate ${x} · Realtor.com ${x}

## Sold comps
| Address | Sold | Price | Beds / baths | Sqft | $/sqft | Days on market | Link |
|---|---|---|---|---|---|---|---|

## Competing listings
| Address | List price | Sqft | $/sqft | Listed | Price cut | Link |
|---|---|---|---|---|---|---|

## Confidence
{High / medium / low}: {comp count, how recent, how tight the $/sqft spread is, any data gaps}

Research from public listing data, not an appraisal.
```

## Common pitfalls

- **List price is not sale price.** Use sold prices for value; active listings only show competition.
- **Undisclosed sale prices.** In some states sold prices aren't public. In Redfin search they show as a missing `priceInfo.amount` with `priceInfo.homePrice.displayLevel` 3. Say the comps are thin rather than filling them in.
- **The subject shows up in its own data.** It can appear as a sold comp or, with a stale price, as active competition. Drop it by address.
- **Non-disclosure states** (Texas, Utah, New Mexico, Idaho, Wyoming, North Dakota, Kansas, Louisiana, Mississippi, Montana, Alaska and parts of Missouri): Zillow's sold search returns an empty `price`, and Realtor.com sold results may have no prices and only old sales. Redfin's sold results usually still carry the price; use them, and say when prices are missing.
- **Zillow comps lack dates.** Don't treat `/comparable_homes` as recent sales without checking each one.
- **Square-foot sources differ.** Use one site's figure for the subject and the comps where you can.
- **No protected traits.** Never adjust value or describe the area by who lives there.
