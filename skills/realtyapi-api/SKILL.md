---
name: realtyapi-api
description: >-
  Fetch live real estate data from 31 property sites through the RealtyAPI REST
  API: Zillow, Redfin, Realtor.com, Trulia, Homes.com, Apartments.com, HotPads,
  StreetEasy, Auction.com, LoopNet (US), Realtor.ca, Centris (Canada), Rightmove,
  Zoopla (UK), Idealista, Immobiliare, SeLoger, Funda, ImmoScout24, Immowelt,
  Otodom, Cian (Europe), Bayut, Dubizzle, Property Finder (UAE), Domain,
  realestate.com.au, Flatmates (Australia), 99.co (Singapore), Airbnb and Vrbo.
  Use when the user asks to look up, search or pull listings, property details,
  price or tax history, Zestimates and other value estimates, rent estimates,
  sold prices, comparables, market trends, mortgage rates, schools, climate risk,
  agents, auctions or vacation rentals, or mentions RealtyAPI, a real estate API
  or one of these sites. The other real estate skills use this one as their data
  layer.
allowed-tools: Bash, Read, Write, WebFetch
homepage: https://www.realtyapi.io
repository: https://github.com/realtyapi/real-estate-research-skills
license: MIT
metadata:
  openclaw:
    emoji: "🏠"
    requires:
      env:
        - REALTYAPI_API_KEY
    primaryEnv: REALTYAPI_API_KEY
    homepage: https://www.realtyapi.io
    tags:
      - real-estate
      - property-data
      - zillow
      - redfin
      - realtor
      - rightmove
      - zoopla
      - bayut
      - domain
      - airbnb
      - listings
      - realtyapi
---

# RealtyAPI

One key, 31 property sites, about 400 endpoints. Each site has its own host, `https://<site>.realtyapi.io`, and every endpoint is a `GET` with query parameters and the key in the `x-realtyapi-key` header.

Get a key at https://www.realtyapi.io (250 free calls) and set `REALTYAPI_API_KEY`.

## How to call

Use the bundled script. It reads the key, catches errors that come back inside a normal answer, and caches successful answers for 24 hours so a repeat call costs nothing:

```bash
python3 scripts/rapi.py redfin /detailsbyurl "property_url=https://www.redfin.com/TX/Austin/..."
python3 scripts/rapi.py zillow /pro/byaddress "propertyaddress=1875 Avondale Cir, Jacksonville, FL 32205" --shape
python3 scripts/rapi.py rightmove /search/bylocation location=Bristol searchType=BUY --out /tmp/bristol.json
python3 scripts/rapi.py --spent
```

`scripts/` is inside this skill's folder. From another skill, use `../realtyapi-api/scripts/rapi.py`.

- `--shape` prints the answer's structure (keys, types, list sizes) instead of the full JSON. Detail answers can run to 200 KB, so look at the shape first, then save with `--out` and read only the fields you need.
- Exit code 3 means the site answered with an error or "not found". The call was still charged; don't retry it unchanged.
- Exit code 4 with HTTP 402 means the key has no plan for that site or is out of credits. Stop and tell the user.

Without the script, use curl:

```bash
curl -sG "https://redfin.realtyapi.io/detailsbyurl" \
  -H "x-realtyapi-key: $REALTYAPI_API_KEY" \
  --data-urlencode "property_url=https://www.redfin.com/..."
```

## Find the endpoint and its parameters

1. Pick the site and endpoint from the tables below.
2. Read that endpoint's block in `references/<site>.md`. Each file lists every endpoint with its parameters, allowed values and a working example value. Read only the block you need: `grep -n -A30 '^### \`/search/bylocation\`' references/redfin.md`. Each block ends with the answer fields seen in live calls; when a field you need isn't there, check the full list in `references/fields/<site>.md`.
3. Make the call. Start with `--shape` if you don't know the answer's layout yet.

Parameter names differ between sites (`locationName` on Redfin, `location` on Realtor.com, `propertyaddress` on Zillow), so always check the reference instead of guessing.

## Sites

| Site | Host slug | Region | Plan needed |
|---|---|---|---|
| Zillow | `zillow` | US | Yes |
| Redfin | `redfin` | US | No |
| Realtor.com | `realtor` | US | No |
| Trulia | `trulia` | US | Yes |
| Homes.com | `homes` | US | No (2 credits a call on most endpoints) |
| Apartments.com | `apartments` | US rentals | No |
| HotPads | `hotpads` | US rentals | Yes |
| StreetEasy | `streeteasy` | New York City | Yes |
| Auction.com | `auction` | US foreclosures and auctions | No |
| LoopNet | `loopnet` | US commercial, businesses for sale | No |
| Realtor.ca | `realtorca` | Canada | No (2 credits a call) |
| Centris | `centris` | Quebec | No |
| Rightmove | `rightmove` | UK | No |
| Zoopla | `zoopla` | UK | No |
| Idealista | `idealista` | Spain, Italy, Portugal | No |
| Immobiliare.it | `immobiliare` | Italy | No |
| SeLoger | `seloger` | France | No |
| Funda | `funda` | Netherlands | No |
| ImmoScout24 | `immoscout` | Germany | No |
| Immowelt | `immowelt` | Germany | No |
| Otodom | `otodom` | Poland | No |
| Cian | `cian` | Russia | No |
| Bayut | `bayut` | UAE | Yes |
| Dubizzle | `dubizzle` | UAE | Yes |
| Property Finder | `propertyfinder` | UAE | No |
| Domain | `domain` | Australia | No |
| realestate.com.au | `realestateau` | Australia | Yes |
| Flatmates | `flatmates` | Australia share housing | No |
| 99.co | `99co` | Singapore | No |
| Airbnb | `airbnb` | Worldwide short stays | No |
| Vrbo | `vrbo` | Worldwide vacation rentals | No |

"Plan needed" sites answer HTTP 402 to a key without a monthly plan. When that happens, switch to a free site for the same job (Redfin or Realtor.com for US homes, Property Finder for the UAE, Domain for Australia) and tell the user which site the data came from.

## Intent routing

| The user wants | First choice | Also |
|---|---|---|
| Details for one US home | Zillow `/pro/byaddress`, `/pro/byurl`, `/pro/byzpid` | Redfin `/detailsbyaddress`, `/detailsbyurl`; Realtor.com `/details/byaddress`; Homes.com `/details/byaddress` |
| Value estimates | Zillow detail (`zestimate`, range percents); Zillow `/graph_charts` for history | Redfin `/avm`; Realtor.com detail `estimates` |
| Rent estimate | Zillow detail `rentZestimate`; Zillow `/graph_charts` rent history | Rental searches below |
| Price and tax history | Zillow `/pricehistory`, `/taxinfo` | Realtor.com detail `property_history`, `tax_history` |
| Sold comps | Redfin `/search/bylocation` with `searchType=Sold` and `soldWithin` | Realtor.com `/search/bylocation` sold (not in non-disclosure states such as Texas); Zillow `/comparable_homes` (no sale dates); Redfin `/recentlySold` (last few days only) |
| Homes for sale or rent in an area | Redfin `/search/bylocation`; Realtor.com `/search/bylocation`; Zillow `/search/byaddress` | Each site's `/search/byurl` takes a search page URL with its filters |
| Apartments and rentals | Apartments.com `/search/bylocation` + `/details/*` | Zillow, Redfin and Realtor.com rental searches; HotPads; StreetEasy `/search/rent` in NYC |
| Market trends | Redfin `/housingMarketTrends`, `/marketHotness`, `/usHousingMarketTrends`; Zillow `/housing_market`, `/rental_market` | Apartments.com `/rental/trends` |
| Mortgage rates | Zillow `/current_mortgage_rates` | Realtor.com `/mortgage` |
| Schools, walkability, climate | Redfin `/schools`, `/walkScore`, `/climateRisk`, `/floodInfo` | Zillow `/climate`, `/walk_transit_bike`; Zillow detail `schools` |
| Off-market, price cuts, stale listings | Zillow `/search/offmarket`; Redfin search filters `priceReduced`, `timeOnRedfin` | Redfin `/priceDropInfo` |
| Foreclosures and auctions | Auction.com `/search/bylocation`, `/calendar`, `/details/byid` | Zillow detail foreclosure fields |
| Agents | Zillow `/agent/search`, `/agent/details`, `/agent/sold_properties`, `/agent/reviews` | Realtor.com and Homes.com `/agent/*`; Domain, Zoopla, Property Finder, Bayut agent endpoints |
| Commercial property | LoopNet `/search/bylocation`, `/details/byid` | LoopNet `/biz/*` for businesses for sale; Rightmove `/commercial/*` in the UK |
| UK homes | Rightmove `/search/bylocation`, `/details/byid`, `/sold-prices` | Zoopla `/estimates`, `/history`, `/sold-prices`, `/pricehistory` |
| UAE homes | Property Finder `/search/bylocation`, `/search/newprojects` | Bayut `/search/property`; Dubizzle `/search/bylocation`, `/details/dld` |
| Australian homes | Domain `/search/bylocation` (sale, rent, sold) | realestate.com.au `/search/bylocation`; Flatmates for rooms |
| Europe | Idealista (ES, IT, PT), Immobiliare, SeLoger, Funda, ImmoScout24, Immowelt, Otodom | |
| Short-term rentals | Airbnb `/search/homes/bydestination`, `/home/details`, `/home/availability`, `/home/reviews` | Vrbo `/search_bylocation`, `/details_byid`, `/availability_byid` |

Many endpoints need a site's own id (a Zillow `zpid`, a Rightmove `propertyId`, an Airbnb listing id). Get it from a search result, from the listing URL, or from the site's `/autocomplete`.

## Answers and errors

- Most answers are HTTP 200 JSON with a `message` such as `"200: Success"`. Failures usually come back as HTTP 200 too, with `message` starting `400:`, `404:` or `500:`, or with `status: "error"`. `rapi.py` checks for both.
- Realtor.com answers a property it can't find with a `500:` message, not `404:`.
- A wrong or missing key gets HTTP 401. Plan-only sites answer HTTP 402.
- Listings go off the market. A "not found" for an old id or URL usually means the listing is gone, not that the call was wrong.

## Credits

- Most calls cost 1 credit. Homes.com and Realtor.ca calls cost 2. The reference files mark every endpoint that costs more than 1.
- Every call is charged, including empty results and "not found" answers.
- Before a job that needs more than about 20 calls, tell the user the count and get a yes. Use `--spent` to report what a session used.
- Paging costs one call per page. Ask for the largest page size the endpoint allows (`resultCount` and similar) instead of many small pages.

## Rules for using the data

- Report only fields the site returned. If a field is missing, write "not shown on <site>". Don't estimate it quietly and don't call other sites just to fill the gap.
- Name the source site next to every number that matters ("Zestimate $412,300", "Redfin Estimate $398,000") and link each listing.
- Present values and rents as estimates with a range, never as an appraisal.
- Describe areas by prices, schools, transit and risk data. Never describe or rank areas by who lives there (race, religion, national origin, familial status, disability or other protected traits).
