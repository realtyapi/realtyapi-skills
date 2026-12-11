---
name: investment-deal-finder
description: Use when an investor wants motivated-seller leads or possible deals in a US market - recent price cuts, listings that have sat for months, homes listed below their Zestimate or other estimates, fixer-uppers, foreclosures, bank-owned and auction properties, or off-market homes - and wants them screened and ranked by discount and rough rent cash flow. Produces a ranked lead list with links. For the full numbers on one deal use rental-property-analyzer.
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
      - investing
      - deal-finder
      - price-cuts
      - foreclosures
      - auctions
      - off-market
      - motivated-sellers
---

# Investment Deal Finder

## Overview

Find homes where the seller may take less or the price already sits under what the market says it's worth, then rank them so an investor can call the best ten first. Signals come straight from the listings: price cuts with dates and amounts, long days on market, list price under the site's own estimate, auction starting bids under the estimated value, and off-market homes.

A signal is a lead, not a deal. Every row still needs a look at condition, title and the comps.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/<site>.md`.

## When to use

- "Find price drops under $200k in Cleveland."
- "What's been sitting on the market for 90+ days in Memphis?"
- "Show homes listed below their Zestimate in 30310."
- "Any foreclosure auctions in Dallas County this month?"
- "Find off-market homes in 85032 I could send letters to."

## Data sources

| Signal | Call | Notes |
|---|---|---|
| Recent price cuts | Realtor.com `/search/bylocation` (`searchType=For_Sale`, `location`, `priceReducedDays=30`, `priceRange`, `propertyType`, `resultCount` up to 200) | Free tier. `price_reduced_amount` and `price_reduced_date` give the size and date of the cut; `list_price`, `list_date`, `estimate`, `beds`, `baths`, `sqft`, `year_built`, `href` |
| Long time on market | Realtor.com or Redfin search with `sortOrder=Oldest` | Read days on market from Realtor.com `list_date` or Redfin `homeData.daysOnMarket`. Check the count yourself; don't rely on a "more than N days" filter alone |
| Below the estimate | Realtor.com results' `estimate`; Zillow `/search/byaddress` results' `estimates.zestimate` (plan) | Discount = 1 − list price ÷ estimate. Estimates are model outputs; treat a big gap as a reason to look, not proof |
| Fixer-uppers | Redfin `/search/bylocation` (`hasFixerUpper=true`), or `keywords` such as "TLC", "investor special", "as-is", "cash only" on Realtor.com or Zillow | |
| Foreclosures and bank-owned auctions | Auction.com `/search/bylocation` (`location`, `buyingType` = `Foreclosure Homes` or `REO Bank Owned`, `occupancy=VACANT`, `sort=auction_date`), `/details/byid` (`listingId`), `/calendar` (`state`, `dateFrom`, `dateTo`) | Free tier. Results have `auction.{startDate, startingBid, isOnline}`, `estimatedValueRange.{estimated, low, high}`, `occupancyStatus`, `assetType`, `statusLabel`, `beds`, `squareFootage`, `yearBuilt`, `url`. Detail adds `sellingMethod.{reserveStatus, bidCount, currentHighestBid}` and `interiorAccessAllowed` |
| Off-market homes | Zillow `/search/offmarket` (`zipCode`, or `latitude` + `longitude` + `radius` 0.25 to 1 mile) | Plan needed. `offMarketResults[]` with `zpid`, `address`, `bedrooms`, `livingArea`, `yearBuilt`, `estimates.rentZestimate`. Small circles return far more homes than a whole ZIP |
| Quick rent check | Zillow detail `rentZestimate`, or the `rent-estimate` skill | For the cash-flow screen |

## Workflow

1. **Set the box:** market (city or ZIPs), price ceiling, property type, beds, and strategy (buy-and-hold, flip, BRRRR). Strategy decides which signals matter: flippers want fixers and auctions; landlords want price cuts in rentable areas.
2. **Pull 2 or 3 signals,** one call each, with the price ceiling applied in the search.
3. **Merge by address** and count signals per home. A home with a cut, 120 days on market and a list price 12% under its estimate is a better lead than one with a single signal.
4. **Score and rank.** Simple and visible: discount to estimate (%), total cut (% of original price), days on market, number of signals. Show the inputs, not just a score.
5. **Screen the top 10 for cash flow** (buy-and-hold only): rent estimate vs price. Flag homes passing the 1% rule (monthly rent ≥ 1% of price) as a rough first filter, then hand the best 2 or 3 to `rental-property-analyzer`.
6. **For auctions,** list date, starting bid, estimated value range, occupancy and whether interior access is allowed. Occupied foreclosures mean eviction risk and cost; say so.
7. **Report** in the format below, with what to check next for each lead.

Typical cost: 2 to 4 searches, plus 1 call per home you open. Off-market sweeps of several ZIPs add 1 call each.

## Output format

```markdown
# Deal leads: {market}, under ${max}

{n} homes found across {signals}; {k} with two or more signals. Data from {sites}, {date}.

| # | Address | Price | Estimate | Under estimate | Cut | Days listed | Signals | Rent est. | 1% rule | Link |
|---|---|---|---|---|---|---|---|---|---|---|

## Auctions (if any)
| Address | Auction date | Starting bid | Est. value range | Occupancy | Type | Link |
|---|---|---|---|---|---|---|

## Next steps
- Run comps (`comparative-market-analysis`) and deal numbers (`rental-property-analyzer`) on #1 to #3.
- Check condition, title and taxes before any offer.
```

## Common pitfalls

- **Old cuts.** A cut 9 months ago says less than one last week. Show the date.
- **Estimates miss condition.** A home listed 25% under its Zestimate often needs work the model can't see.
- **Auction starting bids aren't prices.** Sales can close well above the starting bid, and bank-owned auctions often have a reserve (`reserveStatus`).
- **Off-market isn't for sale.** These owners haven't listed. Present them as outreach targets and respect do-not-contact rules.
- **Don't promise returns.** Rank leads; leave the deal math to `rental-property-analyzer` and say the numbers are estimates.
