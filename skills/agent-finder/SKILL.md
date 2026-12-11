---
name: agent-finder
description: Use when the user wants to find, compare or vet real estate agents - the top-producing agents in an area, an agent's recent sales, price range, reviews and licence as the portals show them, who sells the most homes like theirs, or a recruiting or partnership list for a brokerage, lender or vendor. Works for the US (Zillow, Realtor.com, Homes.com), UK (Rightmove, Zoopla), UAE (Property Finder, Bayut, Dubizzle) and Australia (Domain). Produces a ranked agent table with links.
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
      - agents
      - realtors
      - recruiting
      - zillow
      - realtor
      - domain
      - property-finder
---

# Agent Finder

## Overview

Rank agents by what they've actually done: homes sold in the last year, sales in the user's price range and neighbourhood, reviews, and active listings. Then vet a shortlist with recent sales and what clients say. Sellers use it to pick a listing agent; brokerages, lenders and vendors use it to build outreach lists.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters are in `../realtyapi-api/references/<site>.md`.

## When to use

- "Who are the best listing agents in Scottsdale for homes around $800k?"
- "Vet this agent before I sign: Jane Smith, Keller Williams Austin."
- "Build a list of 50 active agents in Tampa for outreach."
- "Top agents in Dubai Marina" / "Best-reviewed agents in Bondi Beach."

## Data sources

| Region | Search | Vet | Notes |
|---|---|---|---|
| US | Realtor.com `/agent/search` (`location`, `agentName`, `limit` up to 100) | Realtor.com `/agent/details`, `/agent/sold`, `/agent/reviews`, `/agent/for_sale` | Free tier. Search rows have `listing_stats.{for_sale_count, sold_last_year}`, `ratings.{average_rating, reviews_count, recommendations_count}`, `license_number`, `served_areas`, `office.name`, `profile_url` |
| US | Zillow `/agent/search` (`location`, `agentName`, `isTopAgent`, `priceRange`, `specialties`) | Zillow `/agent/details` (`username`), `/agent/sold_properties` (`encodedZuid`), `/agent/reviews` (`encodedZuid`) | Plan needed. Search rows have `name`, `username`, `encodedZuid`, `profileData[]` (price range, sales last 12 months, sales in the city), `reviewInformation`. Details add `salesLastTwelveMonths`, `totalSales`, `priceRange`, `averagePrice`, `agentLicenses[]` (number, state, status, expiration), `ratings.{average, count}`, phone, email, brokerage. Sold properties have `sold_date`, `price`, `represented` (Buyer or Seller), address |
| US | Homes.com `/agent/search`, `/agent/details` | | 2 credits a call |
| UK | Rightmove `/agent/details` (`branchId` from any listing) | | Branch `saleCount`, `rentCount`, phone. Zoopla `/agent/search` when Zoopla is answering |
| UAE | Property Finder `/agent/search` (`location`, `sortOrder` = `Rating` or `Most_Properties`, `isSuperAgent`) | `/agent/details` (`id`) | `averageRating`, `reviewCount`, `transactionsCount`, `totalProperties`, `licenseNumber`, `experienceSince`, `languages`, `topLocations`; details add phone, WhatsApp and transaction totals. Bayut `/truBroker/agent` (plan) |
| Australia | Domain `/agent/search` (`location`) | `/agent/details`, `/agent/listings`, `/agent/reviews` (`id`) | `stats.{forSale, sold, forRent, leased}`, `rating.{reviews, stars}`, reviews with `date`, `rating`, `title`, `description` |

## Workflow

1. **Know the goal.** Hiring for a sale needs sales near the user's price and area, plus reviews. Outreach needs volume and contact details. Vetting one agent needs their recent sales and reviews.
2. **Search the area.** One call per site. For outreach, page until you have the count the user asked for (one call per page; tell them the count first if it's over 20).
3. **Rank by production:** sales in the last 12 months first, then reviews (average and count together: 4.9 from 8 reviews is weaker than 4.8 from 300), then active listings.
4. **Vet the top 3 to 5.** Pull recent sales (Zillow `/agent/sold_properties` in the US) and check: how many were near the user's price, in their area, on the seller side vs buyer side, and how recent. Pull 10 to 20 recent reviews and summarise what clients praise and complain about.
5. **Check the licence where shown.** Zillow lists licence numbers with a status and expiry; Property Finder and Realtor.com show licence numbers. An expired or missing licence on the portal is a reason to check the state or national regulator, not proof of a problem.
6. **Write it up** with a short reason for each pick.

Typical cost: 1 to 2 searches, plus 2 to 3 calls per agent vetted.

## Output format

```markdown
# Top agents: {area}{, around ${price}}

| # | Agent | Brokerage | Sold (12 mo) | Price range | Rating (reviews) | Active listings | Why | Link |
|---|---|---|---|---|---|---|---|---|

## Vetting: {agent}
- Recent sales: {n} in the last 12 months, {k} within ±20% of ${price}, {s} as seller's agent
- Clients praise: ... · Complaints: ...
- Licence: {number}, {state}, {status as shown on the site}
```

## Common pitfalls

- **Teams vs individuals.** Zillow often lists a team's combined sales. Say "team" when the name or label shows it.
- **Paid placement.** Realtor.com marks paid profiles (`is_paid`); Zillow and Property Finder feature some agents. Rank by the numbers, not by position in the results.
- **Buyer and seller sides.** An agent with 200 sales may have mostly represented buyers. For a listing agent, count seller-side sales.
- **Contact details are for the user's own use.** Don't bulk-export phone numbers or emails for spam; respect do-not-call rules for outreach lists.
- **Never rank agents by personal traits** (race, religion, national origin, age, gender). Use production, reviews, specialties and languages the agent lists.
