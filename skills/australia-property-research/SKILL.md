---
name: australia-property-research
description: Use for property in Australia - what homes sell for in a suburb, recent sold results, weekly rents and gross yield, a single Domain or realestate.com.au listing, auction listings and inspection times, room and share-house rents on Flatmates, or finding and vetting local agents. Produces a suburb brief or listing table with links. Not for the US, UK or UAE.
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
      - australia
      - sydney
      - melbourne
      - domain
      - realestate-com-au
      - flatmates
      - rental-yield
      - auctions
---

# Australia Property Research

## Overview

Suburb-level answers for Australian buyers, renters and investors: recent sold prices, what's on the market, weekly rents, gross yield, auction and inspection times, room rents in share houses, and who the active agents are. Data comes live from Domain, realestate.com.au and Flatmates, with a link for every property.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/domain.md`, `realestateau.md` and `flatmates.md`.

## When to use

- "What have 3-bed houses in Marrickville sold for lately?"
- "What would a 2-bed unit in Bondi Beach rent for? What's the yield?"
- "Show me auctions in Carlton this Saturday."
- "How much is a room in Newtown?"
- "Who are the top-selling agents in Paddington NSW?"

## Data sources

| Need | Call | Notes |
|---|---|---|
| For sale, for rent, sold | Domain `/search/bylocation` (`location` like `Bondi Beach NSW`, `searchType` = `For_Sale`, `For_Rent` or `Sold`, `propertyType`, `bedrooms=min:2,max:2`, `resultCount` up to 100) | Free tier. Results have `price` (display text), `lifecycleStatus`, `propertyType`, `bedrooms`, `bathrooms`, `carspaces`, `dateListed`, `address.{full, suburb, postcode, state}`, `listingUrl`, `agency`; some have `inspections[]`. Sold results carry the sold price as text but **no sale date** |
| One Domain listing | Domain `/details/byid` (`id`) or `/details/byurl` | Adds `lifecycleStatus` (e.g. `Sold`), `daysOnMarket`, `isAuction`, `landArea`, `features[]`, `schools[]` (name, `educationLevel`, `system`, `yearRange`), `agency.agents[]` |
| Second source, sold window | realestate.com.au `/search/bylocation` (`location` like `Bondi Beach, NSW 2026`, `searchType=Sold`, `maxSoldAge=6:months`, `sortOrder=Most_Recently_Sold`, `bedsRange=min:2,max:2` (Domain calls it `bedrooms`), `propertyType=Apartment,Unit`, `surroundingSuburbs=false`, `resultCount` up to 200) | Needs a plan. Results have `price` and `price_raw` (both display text), `sold_date`, `property_type` (lowercase), `beds`, `baths`, `parking`, `land_size.{value, unit}`, `address.{street, suburb, postcode}`, `auction_time`, `inspections[]`, `url`. `excludeNoDisplayPrice=true` drops "Contact agent" rows |
| Room rents | Flatmates `/search/bylocation` (`location`, `searchType=rooms`) then `/details/byid` | Free tier. Search `rent` is display text such as `$500`; detail `rooms[]` has numeric `rent`, `deposit`, `bills`, `roomType`, `bathroomType`, `furnishings`, `minStay` |
| Agents | Domain `/agent/search` (`location`) then `/agent/details`, `/agent/listings`, `/agent/reviews` | Search rows have `stats.{forSale, sold, forRent, leased}`. Details add `rating.{reviews, stars}`. Reviews have `rating`, `date`, `reviewerName`, `title`, `description` |

Start with Domain, which works on the free plan. Use realestate.com.au as a second source when the key has a plan or the user asks for it.

## Workflow

1. **Name the suburb properly.** Add the state and, if needed, the postcode (`Carlton VIC`, `Bondi, NSW 2026`). Domain's `message` says which suburb it matched ("matched 'Bondi Beach, NSW, 2026'"); check it before using the results.
2. **Sold results.** Domain `/search/bylocation` with `searchType=Sold`, the property type and bedroom range, `resultCount=100`. Domain doesn't give sale dates, so call them "recent sales" and use `dateListed` only as a rough guide. Its `total` counts the suburb's whole sold history, not a recent window. On a plan, use realestate.com.au with `maxSoldAge=6:months` for dated results (`sold_date`).
3. **Read the prices.** `price` is text: "$1,450,000", "Auction Guide $6,850,000", "Contact agent", "Price withheld". Parse only plain dollar amounts. For sold rows, count withheld prices separately and say how many there were. A "guide" is not a sold price.
4. **Asking prices and rents.** The same search with `For_Sale` and `For_Rent`. Australian rents are weekly ("$850 per week"). Annual rent = weekly × 52. Drop furnished, "executive" and short-term lets (check `headline` and `features`) or report them separately; they inflate the top of the range.
5. **Summarise.** Count, median and middle-half range for sold, asking and rent. Flag when fewer than 8 sold prices are visible; a suburb median from 5 sales is weak.
6. **Gross yield.** Median weekly rent × 52 ÷ median sold price for the same type and size. Call it gross: strata, council rates, management fees, vacancy and land tax aren't in it.
7. **Extras when asked:** upcoming auctions and inspections (`inspections[]`, `auction_time`), schools from one listing's detail (label them "schools near {address}", not the whole suburb), room rents from Flatmates, agents from Domain.
8. **Write it up** in the format below.

Typical cost: 3 calls for sold, asking and rent in one suburb; 1 per listing detail.

## Output format

```markdown
# {Suburb} {STATE} {postcode}: {beds}-bed {type}

Sources: Domain{, realestate.com.au}, {date}.

| | Count | Median | Middle half |
|---|---|---|---|
| Sold (visible prices) | {n} of {total} | ${x} | ${a} to ${b} |
| For sale (asking) | {n} | ${x} | ${a} to ${b} |
| For rent (weekly) | {n} | ${x} pw | ${a} to ${b} pw |

**Gross yield:** {x}% (rent ${w} pw × 52 ÷ ${price}), before strata, rates and fees.

## Recent sales
| Address | Sold | Price | Beds | Land | Link |
|---|---|---|---|---|---|

## Notes
- {price-withheld count, suburb matched, sites used}
```

## Common pitfalls

- **Prices are text.** Many listings say "Contact agent", "Auction" or "Price withheld". Never treat a guide or a range as a sale price, and never guess the hidden ones.
- **Weekly rents.** Multiply by 52, not 4 × 12, for annual figures. Room rents on Flatmates are weekly too.
- **Surrounding suburbs.** realestate.com.au includes neighbouring suburbs by default (`surroundingSuburbs=true`); Domain excludes them. Set it to match when comparing the two.
- **Plan-only site.** realestate.com.au answers HTTP 402 without a plan. Use Domain and say so.
- **Same home on both sites.** Most listings appear on Domain and realestate.com.au. Don't add the two counts together.
- **Areas, not people.** Describe suburbs by prices, rents, schools and transport. Never by who lives there.
