---
name: listing-search
description: Use when the user wants a shortlist of homes - for sale, for rent or recently sold - that match their criteria in a US city, ZIP or neighbourhood (price, beds, baths, type, square feet, HOA, pool, garage, school rating, new listings, open houses, pets), or pastes a Zillow, Redfin or Realtor.com search link. Turns the brief into site filters, pages through results, removes duplicates and ranks a table with links. For the UK, UAE, Australia and other countries use the regional skills or realtyapi-api.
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
      - home-search
      - listings
      - zillow
      - redfin
      - realtor
      - homes-for-sale
      - rentals
---

# Listing Search

## Overview

Turn "3 beds under $450k in north Austin with a garage and good schools" into a clean shortlist: the right filters on the right site, every page that matters, duplicates removed, and a table ranked by what the user cares about, each row linking to the listing.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/<site>.md`; filter names and formats differ by site, so read the block before the first call.

## When to use

- "Find 3-bed homes under $450k in 78758 with a garage."
- "What's come on the market in Decatur GA this week?"
- "Show me pet-friendly 2-bed rentals in Denver under $2,500."
- "What sold on my street this year?"
- "Here's my Zillow search link. Give me the list with price per square foot."

## Data sources

| Site | Call | Good for |
|---|---|---|
| Realtor.com | `/search/bylocation` (`location`, `searchType` = `For_Sale`, `For_Rent` or `Sold`, `priceRange=min:a,max:b`, `bedsRange`, `bathsRange`, `sqftRange`, `propertyType`, `hoaFeeMax`, `daysOnMarketMax`, `priceReducedDays`, `openHouse`, `petsAllowed`, `keywords`, `resultCount` up to 200) | Free tier, simple range filters. Results: `list_price`, `beds`, `baths`, `sqft`, `lot_sqft`, `year_built`, `property_type`, `list_date`, `price_reduced_amount`, `estimate`, `address`, `href` |
| Redfin | `/search/bylocation` (`locationName`, `searchType`, `minPrice`, `maxPrice`, `minBeds` / `maxBeds` as words, `baths`, `homeType`, `garageSpots`, `poolTypes`, `greatSchoolsRating`, `walkScore`, `timeOnRedfin`, `priceReduced`, `resultCount` up to 1000) | Free tier. School, walk score and pool filters the others lack. Fields are nested under `searchResults[].homeData`: `priceInfo.amount`, `sqftInfo.amount`, `beds`, `baths`, `daysOnMarket.listingAddedDate`, `addressInfo.formattedStreetLine`, `url` (prefix `https://www.redfin.com`); rentals carry rent under `rentalExtension.rentPriceRange` |
| Zillow | `/search/byaddress` (`location`, `listingStatus`, `listPriceRange`, `bed_min`, `bed_max`, `bathrooms`, `homeType`, `maxHOA`, `daysOnZillow`, `soldInLast`, `keywords`; 200 results a page, up to 5 pages) | Plan needed. Up to 5 locations at once separated by `;`. Results: `searchResults[].property.{zpid, price.value, price.pricePerSquareFoot, bedrooms, bathrooms, livingArea, daysOnZillow, estimates.zestimate, address}`; link as `https://www.zillow.com/homedetails/{zpid}_zpid/` (the `hdpUrl` given is an app link) |
| Any site's search link | `/search/byurl` on Zillow, Redfin, Realtor.com, Homes.com, Apartments.com | Replays the user's own saved filters exactly |
| Apartments | Apartments.com `/search/bylocation` (`bedRange`, `priceRange`, `petPolicy`, `amenities`) | Large buildings and complexes |
| NYC | StreetEasy `/search/buy`, `/search/rent` | Plan needed |

Default: Realtor.com, then Redfin for filters Realtor.com lacks. Use Zillow when the key has a plan or the user asks for Zillow.

## Workflow

1. **Turn the brief into filters.** Location, status, price, beds, baths, type, and any must-haves. Ask only if location or status is missing; otherwise assume For_Sale and say so.
2. **Use the site's filters,** not your own post-filtering, so each page returns matches. Map words to the site's format: Realtor.com `bedsRange=min:3`, Redfin `minBeds=Three`, Zillow `bed_min=3`.
3. **Check the count.** Read `total` on the first page. Over 200: tighten filters or ask which to tighten before paging. Each page is one call.
4. **Page only as far as needed,** using `nextPage`. A shortlist of 10 to 25 rarely needs more than one or two pages if the sort is right (`Newest`, `Price_Low_to_High`).
5. **Merge and de-duplicate** across sites by normalised street address and unit. Keep the row with more data and note both links.
6. **Add useful columns:** $/sqft, days on market (from `list_date`), price cut amount, estimate vs list price when the site returned an estimate.
7. **Rank** by what the user asked for (cheapest, newest, best value per square foot, biggest price cut). Show 10 to 25 rows and say how many matched in total.

Typical cost: 1 to 3 calls.

## Output format

```markdown
# {n} homes {for sale / for rent / sold} in {area}

Filters: {price} · {beds}+ bd · {baths}+ ba · {type} · {must-haves}
{total} matched on {site} ({date}); showing {shown}, ranked by {rank}.

| # | Address | Price | Bd / Ba | Sqft | $/sqft | Days listed | Notes | Link |
|---|---|---|---|---|---|---|---|---|

Notes: {duplicates merged, filters that had to be loosened, sites used}
```

## Common pitfalls

- **One value per enum parameter.** Send `searchType=For_Sale`, never a comma list, unless the reference says multi-value is supported.
- **Bed filters differ:** words on Redfin (`Three`), numbers on Zillow (`3`), ranges on Realtor.com (`min:3`).
- **Rent searches return monthly rents** in the price field. Don't mix them with sale prices.
- **Sold searches** on Realtor.com return `last_sold_price` and `last_sold_date`; use those, not `list_price`.
- **Plan-only sites** (Zillow, Trulia, HotPads, StreetEasy) answer HTTP 402 without a plan. Switch to Realtor.com or Redfin and say so.
- **Fair Housing.** Filter by the home's features. Never filter or describe areas by who lives there.
