---
name: neighborhood-comparison
description: Use when the user wants to compare two to five US neighborhoods, ZIP codes or cities for a move, a home purchase or a rental investment - home prices and their trend, days on market, competitiveness, rents and gross rent yield, school ratings, walk and transit scores, and flood, fire, heat and wind risk - side by side. Produces a comparison table with a short read on which area fits the user's goal.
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
      - neighborhoods
      - relocation
      - schools
      - climate-risk
      - investing
---

# Neighborhood Comparison

## Overview

Put areas side by side on the things that drive a decision: what homes cost, which way prices are going, how competitive buying is, what rent a home earns, how the schools rate, how walkable it is, and what natural hazards it faces. Then say which area fits the user's stated goal and why.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`.

## When to use

- "Compare 78704, 78745 and 78759 for a family with two kids."
- "Where should I buy a rental in Cleveland: Lakewood or Parma?"
- "We're moving to Denver. Compare Highlands, Wash Park and Stapleton."

For a single market, use `market-snapshot`. For a single home, `property-research`.

## Data sources (per area)

| Column | Call | Notes |
|---|---|---|
| Median sale price, YoY, days on market, sale-to-list, price drops | Redfin `/housingMarketTrends` (`location`) | Free tier |
| Competitiveness | Redfin `/marketHotness` (`location`) | `competeScore.scoreAggs[].score` (0 to 100) |
| Schools | Redfin `/schools` (`location`) | `data.elementarySchools[]`, middle and high lists with `name`, `greatSchoolsRating`, `parentRating`, `numberOfStudents`, `studentToTeacherRatio`, `greatSchoolOverviewUrl` |
| Flood, fire, heat, wind | Redfin `/climateRisk` (`location` = ZIP) | `data.<hazard>.score`, `scoreText`, `percentagePropertiesAtRisk` |
| Median rent | Zillow `/rental_market` (`search_query`) | Needs a Zillow plan; otherwise the median of Realtor.com `/search/bylocation` `searchType=For_Rent` results (`list_price`, filter by `beds`), or Redfin `searchType=For_Rent` (rent under `rentalExtension.rentPriceRange`), labeled as a sample |
| Walk, transit, bike | Zillow `/walk_transit_bike` (`byaddress` of a central listing) or Redfin `/walkScore` (`property_id`, `listing_id` of a listing in the area) | Scores belong to one address. Label them "sample address" |

ZIP codes work best for every Redfin area endpoint. For a named neighborhood, check that the answer's `regionName` is the place the user meant.

## Workflow

1. **Get the user's goal** if it isn't stated (buying to live, renting out, schools, commute) and the areas. Two to five areas.
2. **Estimate the cost and confirm.** About 4 calls per area, plus 1 to 2 for rents with a Zillow plan. Five areas is about 25 calls: say so before starting.
3. **Pull each area** with the calls above. Keep every answer's `regionName` and month.
4. **Compute** gross rent yield per area: median rent × 12 / median sale price. Mark it as a rough area-level figure.
5. **Summarize schools** per area as: number of schools listed, average GreatSchools rating, and the top-rated school with its rating. Link each school.
6. **Read the table for the user's goal.** Family: weight schools and hazards. Investor: weight yield, days on market and price trend. Buyer on a budget: price, price drops, sale-to-list.
7. **Write the comparison.**

## Output format

```markdown
# {Area A} vs {Area B} vs {Area C}

**Best fit for {goal}:** {area}, because {two concrete numbers}. {Runner-up and the trade-off.}

| | {A} | {B} | {C} |
|---|---:|---:|---:|
| Median sale price (YoY) | | | |
| Days on market | | | |
| Sale-to-list · price drops | | | |
| Compete score | | | |
| Median rent | | | |
| Gross yield | | | |
| Schools: avg rating (count) | | | |
| Top school | | | |
| Walk / transit (sample address) | | | |
| Flood · fire · heat · wind | | | |

Notes: {data month, small-sample warnings, missing data}.
Sources: Redfin and Zillow via RealtyAPI, pulled {date}.
```

## Common pitfalls

- **Fair Housing:** compare places by prices, schools, transit and hazards only. Never describe, rank or recommend areas by the race, religion, national origin, family status, disability or other protected traits of the people who live there, and don't use words like "safe", "family neighborhood" or "up-and-coming" as stand-ins for those.
- School ratings come from GreatSchools through Redfin. Show them as listed and link them; don't invent attendance zones.
- Walk scores are for one sample address, not the whole area.
- Don't average across areas with very different sizes without saying so.
