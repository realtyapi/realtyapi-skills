---
name: uk-property-research
description: Use for property in the UK (England, Scotland, Wales, Northern Ireland) - Land Registry sold prices for a street, postcode or town, what's for sale or to rent, monthly rents and gross yield, one Rightmove or Zoopla listing (tenure, lease length, service charge, ground rent, council tax band, nearest stations), Zoopla estimates and a home's past sales, or local estate agents. Produces a property or area brief with links. Not for the US, UAE or Australia.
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
      - uk
      - london
      - rightmove
      - zoopla
      - land-registry
      - sold-prices
      - rental-yield
---

# UK Property Research

## Overview

UK buyers ask the same things every time: what did houses on this street actually sell for, is the asking price fair, is it leasehold and how long is the lease, what's the service charge, what would it rent for. This skill answers them from Rightmove and Zoopla live data, including Land Registry sold prices, with a link for every property.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/rightmove.md` and `zoopla.md`.

## When to use

- "What have flats in SE15 sold for in the last two years?"
- "Here's a Rightmove link. Is the price fair? Anything I should know?"
- "What do 2-beds in Bristol rent for, and what's the yield at £300k?"
- "What's this house worth?" (UK address with postcode)
- "Show me new listings under £400k in Manchester with a garden."

## Data sources

| Need | Call | Notes |
|---|---|---|
| For sale or to rent | Rightmove `/search/bylocation` (`location`, `searchType` = `BUY` or `RENT`, `propertyType`, `bedroomsRange=min:2,max:2`, `priceRange`, `mustHave`, `daysSinceAdded`, `sortOrder=newest`, `resultCount` up to 40) | Free tier. Results have `id`, `address`, `propertyType`, `bedrooms`, `price` (number), `displayPrice`, `priceQualifier`, `monthlyRent` (rentals, number), `status`, `photos[]`, `latitude`, `longitude`. Listing link: `https://www.rightmove.co.uk/properties/{id}`. `/search/byzip` takes a postcode or outcode |
| One listing | Rightmove `/details/byid` (`propertyId`) or `/details/byurl` | `price.{numericValue, qualifier}` (e.g. "Guide price", "Offers over"), `salesInfo.{tenureType, lengthOfLease, annualServiceCharge, groundRent, sharedOwnershipPercentage}`, `councilTax.band`, `stations[]` (name, distance in miles), `keyFeatures[]`, `firstVisibleDate`, `listingUpdateReason` ("Reduced on ..."), `size`, `floorplans[]`, `epcs[]` (an image of the EPC graph), `branch` |
| Sold prices (Land Registry) | Rightmove `/sold-prices` (`location` = town, outcode or full postcode, `propertyType`, `tenure`, `soldIn` years, `sortBy`, `sortOrder`) | Free tier. `total`, then `results[]` with `address`, `propertyType`, `tenure`, `bedrooms`, `dateSold` (text, "22 Aug 2024"), `displayPrice` ("£3,950,000"; `price` is often empty, so parse this), `detailUrl` and `transactionHistory[]` for earlier sales. Sorted by price, highest first, 25 records a page. `tenure` and `bedrooms` are often empty; tenure for one home comes from its listing (`salesInfo.tenureType`) |
| Estimates and a home's past | Zoopla `/estimates` and `/history` (`address` with a full postcode) | Sale and rent estimates; past listings and Land Registry sales for that address. Zoopla `/details/byaddress` returns all of it plus the `uprn` |
| Price cuts on one listing | Zoopla `/pricehistory` (`listingId`); Rightmove `listingUpdateReason` | |
| Agents | Rightmove `/agent/details` (`branchId` from any listing's `branch.id`); Zoopla `/agent/search` | Rightmove branch has `saleCount`, `rentCount`, `telephoneNumber` |
| Commercial | Rightmove `/commercial/search/bylocation`, `/commercial/details/byid` | See `commercial-property-search` |

Zoopla sometimes refuses requests. If a Zoopla call comes back with an error, say Zoopla was unavailable and carry on with Rightmove; don't retry it in a loop.

## Workflow

**One property** (link or address with postcode):

1. Get the listing: Rightmove `/details/byurl` for a link, `/details/byaddress` for an address (check `matchConfidence` and `resolvedAddress`). If it isn't listed, go to step 3.
2. Pull the facts buyers check: price and qualifier, tenure, lease years left, service charge, ground rent, council tax band, size, nearest stations, date first listed, any reduction.
3. Sold prices for the same postcode: `/sold-prices` with the full postcode, then the outcode if there are fewer than 5 sales. Match on property type and keep the last 3 to 5 years.
4. If Zoopla answers: `/estimates` and `/history` for the address.
5. Judge the asking price against the sold prices of similar homes nearby (same type, similar beds or size, recent). Give a range, not a single number.

**An area:**

1. `/sold-prices` for the outcode (prefer outcodes such as `BS8`; towns return too much and full postcodes resolve less reliably), filtered by `propertyType` and `soldIn=2`. Read `total`.
2. Read the median by rank instead of paging through everything: results are sorted by price, highest first, 25 a page, so the median is on page ⌈(total ÷ 2) ÷ 25⌉, and the quartiles on the pages for ranks total × 0.25 and total × 0.75. That's 3 calls. The first page alone is the 25 most expensive sales, not a sample.
3. Rightmove `BUY` and `RENT` searches for the same area, type and beds. Rental `propertyType` comes back as Flat, Apartment or Maisonette for a flat search.
4. Median sold price, median asking price, median monthly rent, count of each.
5. Gross yield = median monthly rent × 12 ÷ median sold price.

Typical cost: 2 to 4 calls for one property, 4 to 5 for an area.

## Output format

```markdown
# {address or area}

{type} · {beds} bed · {tenure}{, {n} years left on lease} · council tax band {X}
Asking {£price} ({qualifier}) · listed {date}{ · reduced on {date}} · [Rightmove]({url})
Service charge {£/yr} · ground rent {£/yr} · nearest station {name}, {miles} mi

## Sold nearby (Land Registry)
| Address | Date | Price | Type | Beds |
|---|---|---|---|---|

**Read:** asking price is {x}% above/below the median of {n} similar sales since {year}.

## Rent and yield (if asked)
Median rent £{x} pcm from {n} listings · gross yield {y}% at £{price}

## Before you offer
- {lease under 90 years, high service charge, flood or EPC checks, anything the data shows}
```

## Common pitfalls

- **Lease length matters.** Flag leases under 90 years: short leases are harder to mortgage and cost more to extend. Report the years the listing shows; if it's blank, say "lease length not stated".
- **Guide prices and "offers over"** are marketing, not valuations. Show the `qualifier` next to the price.
- **Big areas return too much.** A city has over 100,000 sold records. Narrow by postcode, `propertyType` and `soldIn` before reading prices, and parse `displayPrice` since `price` is often blank.
- **Sold prices lag.** Land Registry records appear weeks to months after completion, so the newest sales are missing. Say so when the area is moving fast.
- **EPC is an image.** Rightmove gives the EPC graph as a picture (`epcs[].url`), not a rating. Link it; don't read a rating off it unless you can see the image.
- **Stamp duty.** Rightmove returns the price and nation but no figure. If the user wants one, fetch the current rates from gov.uk for England and Northern Ireland, Revenue Scotland for Scotland or the Welsh Revenue Authority for Wales, and show the working. First-time buyers and second homes pay different rates.
- **Rents are monthly (pcm).** Some lets are quoted per week; convert with × 52 ÷ 12.
- **Areas, not people.** Describe areas by prices, transport, schools and risk. Never by who lives there.
