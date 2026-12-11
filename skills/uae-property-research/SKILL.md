---
name: uae-property-research
description: Use for property in the UAE (Dubai, Abu Dhabi, Sharjah and the other emirates) - asking prices and rents in a community or building, price per sqft, gross rental yield, off-plan projects with payment plans, a single Property Finder, Bayut or Dubizzle listing, or finding agents and agencies there. Produces a community brief or yield table with links. Not for the US, UK or Australia.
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
      - uae
      - dubai
      - abu-dhabi
      - property-finder
      - bayut
      - dubizzle
      - rental-yield
      - off-plan
---

# UAE Property Research

## Overview

Answer the questions people actually ask about UAE property: what a 2-bed costs in Dubai Marina, what it rents for, what the gross yield is, which off-plan projects deliver when and on what payment plan, and who the active agents are. Every figure comes from live listings on Property Finder, Bayut or Dubizzle and links back to them.

These are asking prices and asking rents, not transaction prices. Say so in every answer.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/propertyfinder.md`, `bayut.md` and `dubizzle.md`.

## When to use

- "What do 2-beds in JVC sell and rent for? What's the yield?"
- "Compare Dubai Marina, JLT and Business Bay for a 1-bed investment."
- "Show me off-plan projects in Dubai handing over in 2027 with a post-handover plan."
- "Is this Bayut listing priced well for the building?"
- "Find top agents in Palm Jumeirah."

## Data sources

| Need | Call | Notes |
|---|---|---|
| Listings for sale or rent | Property Finder `/search/bylocation` (`location`, `searchType` = `For_Sale` or `For_Rent`, `bedrooms`, `propertyType`, `completionStatus`, `rentFrequency=Yearly`, `resultCount` up to 50) | Free tier. Each result has `price`, `currency`, `rentFrequency`, `bedrooms` (a string), `bathrooms`, `size` + `sizeUnit` (sqft), `pricePerArea`, `location`, `listedDate`, `isVerified`, `isPriceDrop`, `url`, `agent`, `broker`. `total` is the full count; check `resolvedLocation.name` (not `fullName`, which shows only the emirate) and the results' `location`. Rentals have no `pricePerArea`: compute `price / size` |
| One listing, with area price trends | Property Finder `/details/byid` or `/details/byurl` | Adds `regulatory` (permit reference, broker and agent licence numbers), `availableFrom`, `paymentMethod`, and `insights`: `priceTrends` (AED per sqft for the community and the tower by bedroom count, over `1Y`, `2Y` and `5Y`) and `priceComparisons` (average price and size of similar units in the community). Listings expire fast; a `404:` usually means it's gone |
| Off-plan projects | Property Finder `/search/newprojects` (`location`, `completionStatus=Off_Plan`, `sortOrder=Delivery_Date_Earliest`) then `/details/project` (`slug`) | Search gives `priceFrom`, `downPaymentPercentage`, `deliveryDate`, `developer`. Detail adds `paymentPlans[].milestones[]`, `constructionPhase`, `startingPrice`, `priceRange`, `amenities` |
| Second source for listings | Bayut `/autocomplete` (`query`) for the `externalID`, (take the hit whose `name` matches, at the lowest `level`), then `/search/property` (`location_external_id`, `purpose` = `for-sale` or `for-rent`, `category=residential`, `category_external_id=4` for apartments, `rooms`, `rent_frequency`, `furnishingStatus`, `hitsPerPage` up to 50) | Needs a plan. Results are in `datan.hits[]` (spelled that way). `area` is in **square metres** and `pricePerArea` is per sqm. `createdAt` is a Unix time in seconds |
| Dubizzle listings and Dubai Land Department info | Dubizzle `/search/bylocation` (`locationName`, `searchType`, `category=Residential`), `/details/byurl` (pass the result's `url.en`), `/details/dld` | Needs a plan. Search results have `price`, `rent_frequency.en`, `area_sqft`, `bedrooms`, `added_at` (Unix seconds), `url.{en, ar}`, `agent`. Detail has `area_sqft`, `property_age`, `has_dld_history`, `rera_details`. `/details/dld` returns a DLD validation link and off-plan info only when Dubizzle shows them; many listings have none |
| Agents and agencies | Property Finder `/agent/search` (`location`, `sortOrder=Rating` or `Most_Properties`), `/agent/details`, `/agency/search` | Agent rows have `averageRating`, `reviewCount`, `transactionsCount`, `totalProperties`, `licenseNumber`, `experienceSince`, `topLocations`. Bayut `/truBroker/agent` lists TruBroker agents for a location |

Start with Property Finder: it works on the free plan. Add Bayut or Dubizzle as a second source when the key has a plan, or when the user names those sites.

## Workflow

1. **Pin down the area and unit.** Community or building name, bedrooms (0 = studio), apartment or villa, ready or off-plan. A yield question needs the same unit type on both sides.
2. **Pull asking prices.** Property Finder `/search/bylocation` with `searchType=For_Sale`, `bedrooms=<n>`, `propertyType=Apartment` (or Villa), `sortOrder=Newest` (the default order favours paid, featured listings), `resultCount=50`. Check `resolvedLocation.name`: if it resolved somewhere else, try the full name ("Jumeirah Village Circle" instead of "JVC") or a building name. Say the medians come from "the first 50 of {total}".
3. **Pull asking rents.** Same search with `searchType=For_Rent`, `rentFrequency=Yearly` and, for a like-for-like yield, `furnishing=Unfurnished`. Dubai rents are quoted per year; convert monthly listings by ×12 only if you have to mix them, and say so. Some rental results come back with `rentFrequency` empty; with `rentFrequency=Yearly` in the search, treat those as yearly.
4. **Trend, if asked.** Open one typical listing with `/details/byid` and read `insights.priceTrends` for the community's AED/sqft over 1, 2 or 5 years. It's the site's own series; label it as such.
5. **Summarise.** For each side: listing count (`total`), median and middle-half range of `price`, median `pricePerArea` (AED per sqft). Drop obvious outliers (a 2-bed at 10× the median, rent-to-own or "bulk sale" units) and say how many you dropped.
6. **Gross yield.** Median yearly rent ÷ median sale price. Show a range from matched quartiles (lower-quartile rent ÷ lower-quartile price, upper ÷ upper); crossed quartiles give a meaninglessly wide range. Call it gross: service charges, vacancy, agency fees and DLD fees (4% of price, paid on purchase) are not in it. If the user gives a service charge per sqft, compute a net figure as well.
7. **Off-plan, if asked.** `/search/newprojects` with `completionStatus=Off_Plan`, then `/details/project` for the 3 to 5 that fit. Lay out the payment plan milestones as the site lists them, the delivery date and the starting price. Don't predict handover delays or capital growth.
8. **Second source** (optional, plan needed): the same search on Bayut. Report both medians side by side; don't merge the two lists, since many units are listed on both sites.
9. **Write it up** in the format below.

Typical cost: 2 calls for one area's price and rent, 1 per extra area, 1 per project detail.

## Output format

```markdown
# {Community}, {Emirate}: {beds}-bed {type}

Source: Property Finder, {date}. Asking prices and rents, not transaction prices.

| | Listings | Median | Middle half | Median AED/sqft |
|---|---|---|---|---|
| For sale | {total} | AED {x} | AED {a} to {b} | {y} |
| For rent (yearly) | {total} | AED {x} | AED {a} to {b} | {y} |

**Gross yield:** {x}% (range {a}% to {b}%), before service charges, vacancy and fees.

## Sample listings
| Listing | Price | Size | AED/sqft | Listed | Link |
|---|---|---|---|---|---|

## Off-plan projects (if asked)
| Project | Developer | From | Down payment | Delivery | Plan |
|---|---|---|---|---|---|

## Notes
- {resolved location, outliers dropped, sites used}
```

## Common pitfalls

- **Units differ by site.** Property Finder and Dubizzle use sqft; Bayut uses square metres (1 sqm = 10.764 sqft). Convert before comparing price per area.
- **Rent frequency.** Check `rentFrequency` on every rental. Mixing yearly and monthly rents is the most common mistake.
- **Bayut's results key is `datan`,** not `data`.
- **Duplicates.** The same unit is often listed by several agents. When counts matter, note that listing counts are not unit counts.
- **Asking is not sold.** These sites show what's advertised. For transaction prices the user needs Dubai Land Department records; say that rather than presenting asking prices as sales.
- **Plan-only sites.** Bayut and Dubizzle answer HTTP 402 without a plan. Fall back to Property Finder and say so.
- **No forecasts.** Report payment plans and delivery dates as listed. Don't promise rental guarantees, handover dates or price growth.
