---
name: rent-estimate
description: Use when the user asks what a US home or apartment would rent for - a market rent range for one address, rental comps nearby, the Rent Zestimate and how far to trust it, median rents for a ZIP or city by bedroom count, rent trends, or what rent to list at. Produces a rent range with comps and links. For UK, UAE or Australian rents use the regional skills; for nightly vacation rental rates use short-term-rental-analysis.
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
      - rent-estimate
      - rental-comps
      - rent-zestimate
      - landlord
      - zillow
      - redfin
      - apartments
---

# Rent Estimate

## Overview

Give a landlord, investor or renter a defensible monthly rent range for one home, built three ways: the automated estimate (Rent Zestimate), the area's median rent for that bedroom count, and the homes like it that are listed for rent right now. When the three agree, the range is tight; when they don't, say why.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/<site>.md`.

## When to use

- "What could I rent 412 Oak St, Tampa FL for?"
- "Is $2,400 too high for my 3-bed in 78745?"
- "Pull rental comps for this house."
- "What do 2-bed apartments rent for in Denver, and is rent going up?"

## Data sources

| Need | Call | Notes |
|---|---|---|
| Subject facts and Rent Zestimate | Zillow `/pro/byaddress` (`propertyaddress`) | Needs a Zillow plan. `propertyDetails.rentZestimate` with `restimateLowPercent` / `restimateHighPercent`, plus `bedrooms`, `bathrooms`, `livingArea`, `homeType`, `zpid` |
| Subject facts without a Zillow plan | Realtor.com `/details/byaddress` or Redfin `/detailsbyaddress` | Beds, baths, square feet and type for matching comps. Neither gives a rent estimate |
| Rent Zestimate history | Zillow `/graph_charts` (`which=rent_zestimate_history`, `byzpid`, `recent_first=True`) | `DataPoints.Current_Rent_Zestimate` and monthly points |
| Area median rent by bedrooms | Zillow `/rental_market` (`search_query` = ZIP or city, `bedrooom_type` = `Studio`, `1_Bedroom`, `2_Bedroom`, `3_Bedroom` or `4_Bedroom_Plus`, `home_type`) | The parameter really is spelled `bedrooom_type`. Everything sits under `rental_market_trends`: `.summary.{medianRent, availableRentals}`, `.rentHistogram`, `.medianRentPriceOverTime.{currentYear[], prevYear[]}`. `summary.monthlyChange` and `yearlyChange` have no units; work out the yearly change from `medianRentPriceOverTime` (same month, this year vs last) |
| Homes listed for rent now | Redfin `/search/bylocation` (`searchType=For_Rent`, `locationName` = ZIP, `minBeds` / `maxBeds` as words like `Three`; rent data is under `searchResults[].rentalExtension.{rentPriceRange, bedRange, bathRange, sqftRange, propertyName, lastUpdated}`, link from `homeData.url`) and Realtor.com `/search/bylocation` (`searchType=For_Rent`, `location`, `bedsRange=min:3,max:3`) | Free tier. Realtor.com results have `list_price` (monthly rent; `list_price_min`/`list_price_max` for buildings), `beds`, `baths`, `sqft`, `property_type`, `list_date`, `address`, `pet_policy`, `href` |
| Zillow rentals | Zillow `/search/byaddress` (`listingStatus=For_Rent`, `homeType=Houses` for single-family) | Plan needed. Without `homeType`, most results are apartment buildings (`resultType=propertyGroup`) with `unitsGroup[].{bedrooms, minPrice}`; single homes have `price.value`, `bedrooms`, `livingArea`, `estimates.rentZestimate`, `daysOnZillow` |
| Apartment buildings | Apartments.com `/search/bylocation` (`location`, `bedRange=min:2,max:2`, `propertyType`) | `rentRange` is a range across the building's units; open `/details/byid` for unit-level pricing |

## Workflow

1. **Pin down the subject:** beds, baths, square feet, type (house, townhouse, condo, apartment), ZIP. Get them from Zillow if the key has a plan, otherwise Realtor.com or Redfin. If the user gave the facts, use theirs.
2. **Automated estimate.** Rent Zestimate and its range: `rentZestimate × (1 − restimateLowPercent/100)` to `rentZestimate × (1 + restimateHighPercent/100)` (the percents come as strings). It can be `null`, often for listed homes; then build the range from comps and `/rental_market` and say there was no Rent Zestimate.
3. **Area benchmark.** Zillow `/rental_market` for the ZIP and bedroom count. Note `medianRent`, `yearlyChange` and `availableRentals` (a high count means more competition for tenants).
4. **Live comps.** Search Redfin and Realtor.com for rentals in the ZIP with the same bedroom count, same type. Keep listings within about ±25% of the subject's square feet. Aim for 6 to 12; widen to neighbouring ZIPs or ±1 bed only if you have fewer than 5, and say you did.
5. **Adjust simply.** Median rent of the comps, and median rent per square foot × the subject's square feet. Note obvious differences (garage, pool, furnished, utilities included) but don't invent dollar adjustments for them.
6. **Set the range.** Skip rental rows with no rent (`rentalExtension.rentPriceRange` null on Redfin). Weigh live comps most, then the area median, then the Rent Zestimate. Give a low, likely and high monthly rent, rounded to $25, and explain any big gap between the three sources.
7. **Listing advice, if asked:** price near the likely figure to rent within the usual time on market; above the high end expect longer vacancy.

Typical cost: 3 to 5 calls.

## Output format

```markdown
# Rent estimate: {address}

{beds} bd · {baths} ba · {sqft} sqft · {type} · {ZIP}

**Likely rent: ${x}/month** (range ${low} to ${high})

| Source | Figure |
|---|---|
| Rent Zestimate | ${x} (${low} to ${high}) |
| Zillow median rent, {beds}-bed in {ZIP} | ${x}, {yearlyChange}% vs last year, {availableRentals} listed |
| Median of {n} live comps | ${x} (${per_sqft}/sqft) |

## Rental comps
| Address | Beds / baths | Sqft | Rent | $/sqft | Listed | Link |
|---|---|---|---|---|---|---|

## Notes
- {how comps were chosen, anything that widened the search, big disagreements}
```

## Common pitfalls

- **Listed rent is asking rent.** Leased rents can come in lower, especially when `availableRentals` is high.
- **Apartment complexes skew results.** One building can contribute many listings at similar prices. Count it once for a house estimate.
- **Match the type.** A 3-bed condo and a 3-bed house rent differently. Filter by type before taking medians.
- **Redfin bed filters use words** (`Two`, `Three`), not numbers. Check the reference.
- **Plan-only Zillow.** Without a Zillow plan there is no Rent Zestimate or `/rental_market`. Use live comps only and say the range rests on them.
- **Fair Housing.** Describe the area by rents, supply and amenities, never by who lives there.
