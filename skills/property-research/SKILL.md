---
name: property-research
description: Use when the user gives one property (a street address or a Zillow, Redfin, Realtor.com, Homes.com or Trulia link) and wants to know about it - facts, listing status, price and tax history, what Zillow, Redfin and Realtor.com each think it's worth, rent estimate, HOA, schools, flood and climate risk, walkability, days on market, the listing agent. Produces a one-page property brief with sources. For a value range from sold comps use comparative-market-analysis; for UK, UAE or Australian homes use the regional skills.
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
      - property-research
      - zillow
      - redfin
      - realtor
      - due-diligence
---

# Property Research

## Overview

Turn one address or listing link into a brief a buyer, investor or agent can act on: what the home is, what's happened to it, what each site thinks it's worth, what it costs to hold, and what to check before an offer.

The value of this skill is the side-by-side. Zillow, Redfin and Realtor.com often disagree on value, beds, square feet and status. Show where they agree and where they don't, with a link for each.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`. Parameters for every endpoint are in `../realtyapi-api/references/<site>.md`.

## When to use

- "Tell me about 123 Main St, Austin TX."
- "Here's a Zillow link, what's the story with this house?"
- "Is anything off about this listing?" / "What's the history on this property?"
- Pre-offer or pre-showing homework, or a quick look at a lead.

Not for: a full value opinion (use `comparative-market-analysis`), rent-only questions (`rent-estimate`), deal math (`rental-property-analyzer`).

## Data sources

| Need | Call | Notes |
|---|---|---|
| Core facts, Zestimate, Rent Zestimate, price and tax history, schools, HOA, tax rate, insurance estimate | Zillow `/pro/byaddress` (`propertyaddress`), `/pro/byurl` (`url`) or `/pro/byzpid` (`zpid`) | Needs a Zillow plan. One call returns most of the brief under `propertyDetails` |
| Second opinion on facts and value, estimates from several providers | Realtor.com `/details/byaddress` (`address`) or `/details/byurl` | Free tier. `detail.estimates.current_values` lists each provider's estimate |
| Redfin Estimate, Redfin facts | Redfin `/detailsbyaddress` (`property_address`) or `/detailsbyurl` (`property_url`) | Free tier. Large answer; save with `--out` and read what you need |
| Flood, fire, heat and wind risk for the home | Zillow `/climate` (`byzpid`, `byurl` or `byaddress`) | Needs a Zillow plan |
| Climate risk for the ZIP (free tier) | Redfin `/climateRisk` (`location` = ZIP) | Area-level, not this house: label it that way |
| Walk, transit and bike scores | Zillow `/walk_transit_bike` (`byzpid`) or Redfin `/walkScore` (`property_id`, `listing_id` from the Redfin detail) | |
| Value history | Zillow `/graph_charts` with `which=zestimate_history` and `byzpid` | Only if the user asks how value has moved |

Fields confirmed in Zillow `/pro/*` answers (under `propertyDetails`): `price`, `homeStatus`, `zestimate`, `zestimateLowPercent`, `zestimateHighPercent`, `rentZestimate`, `bedrooms`, `bathrooms`, `livingArea`, `lotSize`, `yearBuilt`, `homeType`, `daysOnZillow`, `datePostedString`, `priceHistory[]` (`date`, `event`, `price`, `pricePerSquareFoot`, `source`), `taxHistory[]` (`time`, `taxPaid`, `value`), `schools[]` (`name`, `rating`, `distance`, `level`, `grades`, `link`), `monthlyHoaFee`, `propertyTaxRate`, `annualHomeownersInsurance`, `lastSoldPrice`, `pageViewCount`, `favoriteCount`, `foreclosureTypes`, `attributionInfo` (listing agent and broker), `resoFacts` (parking, heating, cooling, `taxAnnualAmount`, `taxAssessedValue`, `parcelNumber`, `zoning` and more), `hdpUrl`.

Realtor.com `/details/*` (under `detail`): `list_price`, `status`, `list_date`, `last_sold_date`, `last_sold_price`, `hoa_fee`, `price_per_sqft`, `property_history[]`, `tax_history[]`, `schools[]`, `estimates.current_values[]` (`estimate`, `source.name`), `estimates.forecast_values`, `advertisers[]`, `href`.

## Workflow

1. **Resolve the property.** A pasted link decides the first site (Zillow link: Zillow `/pro/byurl`; Redfin link: Redfin `/detailsbyurl`; Realtor.com link: Realtor.com `/details/byurl`). An address goes to Zillow `/pro/byaddress` first. If Zillow answers HTTP 402 (no plan), start with Realtor.com `/details/byaddress` and Redfin `/detailsbyaddress` instead, and say so in the brief.
2. **Get the second opinion.** Pull the same home from one other site (Realtor.com is the cheapest to read). Check the address matches before comparing: same street number, street and ZIP.
3. **Add risk and location** only when the first answer doesn't already carry it. Realtor.com detail `local.flood` already gives a flood factor, FEMA zone and insurance quote range; use Zillow `/climate` (with the `zpid`) for fire, heat, wind and air, or Redfin `/climateRisk` for the ZIP on the free tier. Walkability as listed above. Pass the `zpid` from step 1 (`byzpid=`) so Zillow doesn't have to resolve the address again. Skip anything the user didn't ask for if they asked a narrow question.
4. **Build the history.** Merge Zillow `priceHistory` and Realtor.com `property_history` (each has events the other lacks) and label the source of each row. Read off the list date, price cuts (count and total %), prior sales and time on market. For a sold home, work out days on market from the history (listed to pending or sold); `daysOnZillow` keeps counting after a sale. From `taxHistory`: latest `taxPaid` and `value` by year, and the trend. Prefer `taxHistory` over `resoFacts.taxAnnualAmount`, which can lag a year.
5. **Compare values.** Put every estimate the sites returned in one table, with the Zestimate range (`zestimate` ± the low/high percents; they come as strings such as "11", so convert them first). Note the spread between the highest and lowest estimate as a percent.
6. **Flag what deserves a closer look.** Examples, only when the data shows them: list price far above or below the estimates, repeated price cuts, relisted after a pending, long days on market for the area, large tax jump, flood zone, HOA over $500 a month, foreclosure flags, non-owner-occupied, sites disagreeing on beds, baths or square feet.
7. **Write the brief** in the format below. Keep it to one screen when possible.

Typical cost: 2 to 5 calls.

## Output format

```markdown
# {street address}, {city}, {state} {zip}

{Status} · {beds} bd · {baths} ba · {sqft} sqft · {lot} lot · built {year} · {home type}
Listed {date} at {price} ({days} days on market) · [Zillow]({url}) · [Realtor.com]({url})

## Value
| Source | Estimate | Range |
|---|---:|---|
| Zestimate | $X | $low to $high |
| Realtor.com ({provider}) | $X | |
| Redfin Estimate | $X | |
| List price | $X | {above/below} estimates by N% |

Rent Zestimate: $X/month

## History
| Date | Event | Price | Source |
|---|---|---:|---|

Taxes: ${tax} in {year} on an assessed ${value} ({change} vs {prior year}).

## Costs to hold (as listed)
HOA ${x}/month · property tax rate {r}% · insurance estimate ${y}/year

## Location
Schools: {name} ({rating}/10, {distance} mi) ... · Walk {w} · Transit {t} · Flood: {flood summary}

## Worth a closer look
- {flag with the numbers behind it}

## Listing
{agent} · {brokerage} · {phone if shown}

Sources: {links}. Data pulled {date} via RealtyAPI.
```

## Common pitfalls

- Don't mix two different homes. Check the resolved address on every site before putting numbers side by side, especially for condos and units.
- Don't present an estimate as a fact or an appraisal. Say whose estimate it is.
- Don't fill blanks. If Zillow returns no `rentZestimate` or Realtor.com has no school list, write "not shown".
- Dates: `priceHistory[].date` is already `YYYY-MM-DD`. `taxHistory[].time` is not a real date (it's today's date counted back by years); show only the year.
- Realtor.com `list_date` can be newer than a home's last sale and match no history event. Don't use it when `status` is `sold`. Its `details` baths can be text such as "7.5+".
- Sold homes keep a `price` equal to the last sale. Read `homeStatus` before calling something "for sale".
- Redfin detail answers are large and nested. Save them with `--out` and read the parts you need instead of printing the whole thing.
