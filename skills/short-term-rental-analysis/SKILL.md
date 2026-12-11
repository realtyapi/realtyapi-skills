---
name: short-term-rental-analysis
description: Use when the user asks what an Airbnb or Vrbo would earn in a market - nightly rates for comparable vacation rentals, how booked the competition looks, a revenue range for a given number of bedrooms, how a specific listing compares, guest review themes, or whether a home would work as a short-term rental. Produces a market table with a clearly labelled revenue range. For long-term rents use rent-estimate.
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
      - short-term-rental
      - airbnb
      - vrbo
      - vacation-rental
      - str
      - occupancy
      - revenue
---

# Short-Term Rental Analysis

## Overview

Estimate what a vacation rental could earn from what comparable listings charge and how full their calendars are, using live Airbnb and Vrbo data. The result is a range with its assumptions shown, not a promise.

Calendars can't tell a booked night from a night the host blocked, so the "unavailable" share is an upper bound on occupancy. Say that in every answer.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/airbnb.md` and `vrbo.md`.

## When to use

- "What would a 3-bed cabin in Gatlinburg make on Airbnb?"
- "What do 2-beds in Scottsdale charge per night in March?"
- "How does my listing compare with the ones around it?"
- "What do guests complain about in this area's rentals?"
- "Would this house work better as an Airbnb or a long-term rental?"

## Data sources

| Need | Call | Notes |
|---|---|---|
| Comparable Airbnb listings with prices for set dates | Airbnb `/search/homes/bydestination` (`searchDestinations`, `checkIn`, `checkOut`, `adults`, `typeOfPlace=Entire_home`, `bedrooms`, `currency=USD`, `resultsType=search_results`) | Results have `stayListingId`, `title` ("Cabin in Sevierville"), `subtitle`, `avgRatingLocalized` ("4.88 (147)" = rating and review count), `structuredContent.primaryLine[]` (bedrooms, beds, baths), and `structuredDisplayPrice.primaryLine.{price, qualifier}` ("$557", "for 3 nights"; `discountedPrice` and `originalPrice` when discounted) with the nightly rate in `explanationData.priceDetails[].items[].description` ("3 nights x $185.67"). `resultsFound` is the count; page with `nextPageCursor`. `/search/homes/byurl` replays an Airbnb search link |
| Airbnb calendar (about 3 months) | Airbnb `/home/availability` (`listingId`) | `listingId` is the number inside `stayListingId`: base64-decode it ("DemandStayListing:1784830989710479009"). Each day has `available` and `min_nights` |
| Airbnb listing detail and reviews | `/home/details` (`stayListingId`, `checkIn`, `checkOut`), `/home/reviews` (`stayListingId`, `reviewLimit`, `sortingPreference=most_recent`) | Reviews have `comments`, `rating`, `createdAt`, `response` |
| Vrbo listings | Vrbo `/search_bylocation` (`location`, `checkIn`, `checkOut`, `adults`, `bedrooms=min:3`, `resultCount` up to 200) | Results have `id`, `name`, `summary` ("Cabin · 3 bedrooms · 4 beds"), `price.current` (the nightly rate with the default `pricingType=nightly`), `price.strikeout`, `url`. `rating` is often empty in search; take it from the detail |
| Vrbo calendar (up to 2 years) and detail | Vrbo `/availability_byid` (`propertyId`, `startDate`, `endDate`), `/details_byid`, `/reviews_byid` | Calendar days have `available` and sometimes `displayPrice`. Detail has `rooms.{bedrooms, sleeps}`, `reviews.{average, totalCount}` (average out of 10), `policies`, `amenities` |
| Calendar maths | `scripts/calendar_stats.py` | Share of unavailable nights over the next 30, 60, 90, 180 and 365 days, per listing and as a median and middle half |

## Workflow

1. **Set the comp profile:** location, bedrooms, sleeps, entire home, and any must-have that drives price there (hot tub, pool, view, ski-in).
2. **Price two stays.** Search Airbnb for a weekend stay (Fri to Sun) and a midweek stay (Mon to Thu) 4 to 8 weeks out, plus a peak-season week if the market is seasonal and the user cares about the year. Nightly rate = stay total ÷ nights (what the guest pays; the "N nights x $rate" line is the pre-discount rate). The two searches return mostly different listings, so treat them as two samples. Use the same dates on Vrbo for a second view.
3. **Pick 10 to 15 true comps** from one search: same bedrooms (the `bedrooms` filter is a minimum, so check `structuredContent.primaryLine` for "3 bedrooms"), similar sleeps, similar rating. Note how many results you dropped and why.
4. **Pull their calendars.** Save each with `--out cal/<id>.json`, then run `python3 scripts/calendar_stats.py cal/*.json`. It prints how many nights each calendar covers; Airbnb's runs only to the end of the month after next (about 80 nights). Vrbo calendars run up to 2 years.
5. **Revenue range.** Annual revenue ≈ nightly rate × 365 × unavailable share. Compute low, mid and high from the 25th, 50th and 75th percentiles of both rate and share, and round. The window is one season: show the next-30-day and the full-window figures side by side and name the dates (a holiday month and a quiet month can differ by 2×). For a year-round view, add a peak-season price search and Vrbo calendars. Say it is gross booking revenue before platform fees, cleaning, supplies, utilities, management and taxes, and that the share overstates occupancy where hosts block dates.
6. **Reviews, if asked:** pull 20 recent reviews for 3 to 5 top comps. Summarise what guests praise and complain about, quoting short phrases.
7. **Check the rules.** Many cities restrict or license short-term rentals. Tell the user to confirm the local rules; don't assert what they are unless you fetched the city's own page.
8. **Compare with long-term rent** if they're deciding: run `rent-estimate` for the same home, or pass the numbers to `rental-property-analyzer`.

Cost: about 3 searches plus 1 call per calendar, so 15 to 20 calls. Tell the user the count before starting.

## Output format

```markdown
# {beds}-bed short-term rental in {market}

Sources: Airbnb and Vrbo, {date}. {n} comparable listings.

| | Low | Mid | High |
|---|---|---|---|
| Nightly rate (weekend) | ${a} | ${b} | ${c} |
| Nightly rate (midweek) | ${a} | ${b} | ${c} |
| Nights unavailable, next 90 days | {x}% | {y}% | {z}% |
| Gross revenue, annualised | ${a} | ${b} | ${c} |

Unavailable nights include nights the host blocked, so real occupancy is likely lower. One season's prices; peak and off-peak can differ a lot.

## Comps
| Listing | Beds / sleeps | Rating (reviews) | Weekend rate | Next 90 days unavailable | Link |
|---|---|---|---|---|---|

## What guests say (if asked)
- Praise: ...
- Complaints: ...

## Before you buy for this
- Check {city}'s short-term rental rules and permits.
- Costs not in the revenue: ...
```

## Common pitfalls

- **Booked vs blocked.** Never call the unavailable share "occupancy" without the caveat.
- **Totals vs nightly.** Airbnb shows stay totals in many markets. Divide by nights, and check whether the total includes cleaning and service fees before comparing with Vrbo.
- **Calendars have no prices.** Airbnb `/home/availability` days carry an empty `price`; rates come from searches only.
- **Vrbo filters and links.** Vrbo's `bedrooms=min:N` isn't always enforced; check `summary`. Link listings as `https://www.vrbo.com/{id}`, not the long `url`.
- **Minimum stays.** A 2-night minimum hides single open nights. Note `min_nights` when calendars look full.
- **Dates in the past or too far out** return little. Use dates 2 to 8 weeks ahead for pricing.
- **Nearby towns.** A Gatlinburg search also returns Sevierville and Pigeon Forge cabins (see `title`). Keep or drop them on purpose and say which.
- **Listing ids differ by endpoint.** Airbnb search gives the base64 `stayListingId`; the calendar needs the decoded number.
