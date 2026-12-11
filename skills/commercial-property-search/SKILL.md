---
name: commercial-property-search
description: Use for commercial real estate and small businesses for sale - office, retail, industrial, warehouse, flex, medical, land or multifamily space for lease or for sale on LoopNet, asking rent per square foot, cap rates on investment listings, auctions, UK commercial property on Rightmove, or businesses for sale with asking price, cash flow, revenue and multiples. Produces a shortlist with comparable rates and links.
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
      - commercial-real-estate
      - loopnet
      - office-space
      - industrial
      - retail
      - business-for-sale
      - cap-rate
---

# Commercial Property Search

## Overview

Find commercial space and buildings, put asking rents on one basis so they can be compared, and screen investment listings and businesses for sale by the numbers. Data comes live from LoopNet (US) and Rightmove Commercial (UK).

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/loopnet.md` and `rightmove.md` (Commercial section).

## When to use

- "Find 2,000 to 4,000 SF of office space in Austin under $40/SF/yr."
- "What do warehouses lease for in Dallas? Give me a range."
- "Show NNN retail investments in Florida with a cap rate above 7%."
- "Find laundromats for sale in Texas under $500k with seller financing."
- "Commercial units to let in Manchester."

## Data sources

| Need | Call | Notes |
|---|---|---|
| Space for lease, buildings for sale, auctions | LoopNet `/search/bylocation` (`location`, `searchType` = `For_Lease`, `For_Sale` or `Auctions`, `propertyType`, `propertySubType`, `spaceSizeRange`, `leaseRateRange` in $/SF/yr, `priceRange`, `capRateRange`, `netLeased`, `sortOrder`) | Free tier. Max 25 per page. Results have `price` (text such as "$3.45 /SF/MO"), `availableSpace`, `sizeLabel`, `propertyType`, `buildingClass`, `buildingInfo`, `spaces`, `url`, `brokers[]` |
| One listing | LoopNet `/details/byid` (`id`) or `/details/byurl` | `availableSpaces[]` (`space`, `size`, `rentalRate`, `rentType`, `term`, `spaceUse`, `buildOut`, `available`), `facts` (building size, class, year, parking, Walk Score and, on sale listings, the figures the broker shares), `highlights[]`, `brokers[]` with phone |
| Valid property types and subtypes | LoopNet `/propertytypes` | Use exact names |
| Businesses for sale | LoopNet `/biz/search/bylocation` (`location`, `industry`, `priceRange`, `cashFlowRange`, `revenueRange`, `sellerFinancing`, `sbaEligible`, `absenteeOwner`, `realEstateIncluded`, `resultCount` up to 100) | Results have `askingPrice`, `cashFlow`, `grossRevenue`, `ebitda`, `priceToCashFlowMultiple`, `rent`, `leaseExpiration`, `yearEstablished`, `employees`, `sellerFinancing`, `url`. Industries from `/biz/industries` |
| One business | LoopNet `/biz/details/byid` | Sold or withdrawn listings answer `404:` |
| UK commercial | Rightmove `/commercial/search/bylocation` (`locationName`, `channel` = `buy` or `rent`, `propertyType`, `minSize`, `maxSize`), `/commercial/details/byid` | Detail has `prices.{primaryPrice, pricePerSqFt}`, `sizings[]`, `tenure`, `commercialUseClasses[]`, `nearestStations[]`, `epcGraphs[]` |

## Workflow

1. **Get the brief:** use (office, industrial, retail...), size range, lease or buy, budget, area, and must-haves (dock doors, parking, NNN, drive-thru).
2. **Search.** Use LoopNet's own filters rather than filtering by hand: `spaceSizeRange`, `leaseRateRange`, `capRateRange`. Check the `message` for the matched location.
3. **Normalise rents.** LoopNet shows rents as $/SF/MO, $/SF/YR or a monthly total. Convert all to $/SF/yr (monthly × 12) and note the `rentType` (NNN, Full Service, Modified Gross, IG). A NNN rate and a full-service rate aren't comparable; group them separately.
4. **Open the best 5 to 10** with `/details/byid` to get every available suite, terms and broker contact.
5. **For investment sales,** report price, $/SF, and the cap rate and NOI only where the listing states them. Don't compute a cap rate from guessed income.
6. **For businesses,** rank by `priceToCashFlowMultiple` and show cash flow, revenue, rent and lease expiry side by side. Flag missing cash flow (many sellers hide it) and leases that end within 3 years.
7. **Summarise the market** from what you pulled: count, median and range of $/SF/yr by use type. Label it "asking rents from {n} LoopNet listings", not market rent.

Typical cost: 1 to 2 search calls, plus 1 per listing opened.

## Output format

```markdown
# {Use} {lease/sale} in {area}, {size range}

{n} matches on LoopNet ({date}). Asking rents shown as $/SF/yr.

| Property | Suite / size | Rate ($/SF/yr) | Type | Class | Available | Broker | Link |
|---|---|---|---|---|---|---|---|

**Asking rent range:** ${a} to ${b} /SF/yr (median ${m}, {n} listings, {rent type})

## Next steps
- {questions to ask the broker: CAM/NNN charges, TI allowance, term flexibility}
```

For businesses:

```markdown
| Business | Location | Asking | Cash flow | Multiple | Revenue | Rent | Lease ends | Seller finance | Link |
```

## Common pitfalls

- **Rent units vary.** Always say which unit you converted from. A $3.45/SF/MO office is $41.40/SF/yr.
- **"Price not disclosed"** and "Call for rate" are common. List those listings but leave them out of medians.
- **Gross vs net.** Full-service rents include operating costs; NNN rents don't. Never average them together.
- **Business numbers are seller-stated.** Cash flow (SDE) and revenue are unaudited claims from the listing. Say so.
- **Listings move.** A `404:` on a detail usually means the space leased or the business sold.
