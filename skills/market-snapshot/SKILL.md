---
name: market-snapshot
description: Use when the user wants to know how a US housing market is doing - a city, ZIP code or county - median sale price and its year-over-year change, homes sold, days on market, sale-to-list ratio, share of homes selling over asking, price drops, inventory, new listings, the Zillow Home Value Index, median rent and rent trend, market competitiveness, and how it compares with the national market. Produces a one-page market report with a buyer's or seller's market read.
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
      - market-report
      - housing-market
      - redfin
      - zillow
      - rent-trends
---

# Market Snapshot

## Overview

Give an agent, investor or mover a fast, sourced read on one market: where prices are, which way they're moving, how fast homes sell, how much negotiating room buyers have, and what rents look like. One page, numbers first, each number labeled with its source and month.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`.

## When to use

- "How's the Tampa market right now?"
- "Market report for 78704 for a listing presentation."
- "Is Boise a buyer's or seller's market?"
- "Are rents going up in Phoenix?"

For comparing several areas side by side, use `neighborhood-comparison`. For UK, UAE or Australian markets, use the regional skills.

## Data sources

| Need | Call | Fields seen in live answers |
|---|---|---|
| Sale prices, volume, speed, demand | Redfin `/housingMarketTrends` (`location` = ZIP, city or county; leave out `propertyType`, since `Houses` and the other type values currently return an error inside the answer) | `regionName`, `sections[]` with `section` (`overview`, `demand`, ...) and `metrics[]` of `label`, `value`, `aggregateData[]` (`date`, `value`, `yoy`). Labels include Median Sale Price, # of Homes Sold, Median Days on Market, Sale-to-List Price, Homes Sold Above List Price, Homes with Price Drops |
| Competitiveness | Redfin `/marketHotness` (`location`) | `competeScore.scoreAggs[]` (`score`, `saleToList`, `dom`), `nearbyCompeteScores.nearbyCompeteScores[]` (`regionName`, `scoreAggs`) |
| National comparison | Redfin `/usHousingMarketTrends` (`propertyType`) | Same `sections[]` layout, plus the national 30-year mortgage rate |
| Home values, inventory, new listings | Zillow `/housing_market` (`search_query` such as `Austin, TX`, `home_type`) | `market_overview` (`typical_home_values`, `for_sale_inventory`, `new_listings`, `median_sale_price`, `median_list_price`, `market_saletolist_ratio`, `percent_ofsales_over_list_price`, `median_days_to_pending`), `market_analytics` monthly series. Needs a Zillow plan |
| Rents | Zillow `/rental_market` (`search_query`, `bedrooom_type`, `home_type`) | `rental_market_trends.summary` (`medianRent`, `monthlyChange`, `yearlyChange`, `availableRentals`), `medianRentPriceOverTime`, `marketTemperature`, `nearbyAreaTrends[]`. Needs a Zillow plan |
| Climate risk for the area | Redfin `/climateRisk` (`location` = ZIP) | `data.flood`, `data.fire` and other hazards with `score`, `scoreText`, `percentagePropertiesAtRisk` |

Redfin answers are free-tier. The parameter `bedrooom_type` on Zillow `/rental_market` really has three o's.

## Workflow

1. **Pin down the area.** ZIP codes give the cleanest data. For a city, pass "City, ST". If the user names a neighborhood, try it; if the answer's `regionName` isn't what they meant, ask for a ZIP.
2. **Pull the core trends:** Redfin `/housingMarketTrends` and `/marketHotness` for the area, and `/usHousingMarketTrends` once for the national line. Check `regionName` in the answer matches the area.
3. **Add Zillow when the key has a plan:** `/housing_market` for inventory, new listings and the Zillow Home Value Index, `/rental_market` for rents. On HTTP 402, skip both and say the report uses Redfin only.
4. **Read the trend, not just the latest month.** From `aggregateData`, take the latest month, the same month last year (`yoy`), and the direction over the last 3 to 6 months.
5. **Call the market.** Use the numbers you have:
   - Seller-leaning: sale-to-list at or above 100%, a large share selling over list, days on market falling, inventory falling.
   - Buyer-leaning: sale-to-list under about 97%, many price drops, days on market rising, inventory rising.
   - Balanced: mixed signals. Say which signals point which way.
6. **Write the report.** Add climate risk only if the user cares about it or it is notable (score of moderate or higher).

Typical cost: 3 to 6 calls.

## Output format

```markdown
# {Area} housing market, {latest month}

**Read:** {Seller's / Buyer's / Balanced} market. {One sentence with the two numbers that decide it.}

| Metric | {Area} | YoY | United States |
|---|---:|---:|---:|
| Median sale price | | | |
| Homes sold | | | |
| Median days on market | | | |
| Sale-to-list | | | |
| Sold above list | | | |
| Homes with price drops | | | |
| Compete score (Redfin) | | | |
| Zillow Home Value Index | | | |
| For-sale inventory · new listings | | | |
| Median rent (Zillow) | | | |

**Trend:** {3 to 6 month direction for price, speed and inventory.}
**Nearby:** {2 to 3 nearby areas from nearbyCompeteScores or nearbyAreaTrends, if useful.}
**Risk:** {only if notable}

Sources: Redfin and Zillow market data via RealtyAPI, pulled {date}.
```

## Common pitfalls

- Redfin `value` strings mix formats ("$328,581", "97.9%", "80"); `aggregateData[].value` holds the raw number (sale-to-list as 0.979). Convert carefully.
- Small ZIPs have few sales; a 30% jump on 20 sales is noise. Say so when homes sold is under about 30.
- Zillow `/rental_market` `summary.monthlyChange` and `yearlyChange` aren't labeled as dollars or percent. Work out the year-over-year change yourself from `medianRentPriceOverTime` (`currentYear` vs `prevYear`, same month).
- Don't blend Redfin and Zillow medians into one number; they measure differently. Show both, labeled.
- Don't describe who lives in an area. Stick to market, school and risk data.
