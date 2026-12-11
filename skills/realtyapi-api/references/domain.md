# Domain (`domain.realtyapi.io`)

Data from domain.com.au. Region: Australia. 10 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py domain <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full detail for one Domain listing — price, description, photos & floor plans, agency and individual agent contacts (name, phone, email, photo), nearby schools, inspection & auction info, land area and market insights. Pass the numeric listing id from a search result.

- `id` (required): Domain listing id (the numeric id returned by any search endpoint). e.g. `2020755515`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingType, lifecycleStatus, searchType, headline, description, price, propertyType, bedrooms, bathrooms, landArea, features[], photos[], floorplans[], hasVideo, photoCount, daysOnMarket, isAuction, seoUrl, listingUrl}`, `detail.address.{full, streetNumber, street, suburb, postcode, state, region, area, suburbId}`, `detail.geoLocation.{latitude, longitude}`, `detail.agency.{id, name, type, address, logo, banner, colorHex, profileSlug}`, `detail.agency.agents[].{name, agentId, email, photo, phones[], profileSlug}`, `detail.schools[].{id, name, address, yearRange, educationLevel, gender, system, websiteUrl}`, `detail.schools[].geoLocation.{latitude, longitude}`.

### `/details/byurl`

Same full listing detail as /details/byid, resolved from a domain.com.au listing URL (or a bare numeric id).

- `url` (required): A domain.com.au listing URL, or a bare numeric listing id. e.g. `https://www.domain.com.au/9-cox-avenue-bondi-beach-nsw-2026-2020755515`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingType, lifecycleStatus, searchType, headline, description, price, propertyType, bedrooms, bathrooms, landArea, features[], photos[], floorplans[], hasVideo, photoCount, daysOnMarket, isAuction, seoUrl, listingUrl}`, `detail.address.{full, streetNumber, street, suburb, postcode, state, region, area, suburbId}`, `detail.geoLocation.{latitude, longitude}`, `detail.agency.{id, name, type, address, logo, banner, colorHex, profileSlug}`, `detail.agency.agents[].{name, agentId, email, photo, phones[], profileSlug}`, `detail.schools[].{id, name, address, yearRange, educationLevel, gender, system, websiteUrl}`, `detail.schools[].geoLocation.{latitude, longitude}`.

## Search

### `/search/bylocation`

Search listings by suburb, postcode, region or area. The location text is resolved through Domain's own typeahead, so Bondi Beach, Bondi Beach NSW, 2026 or Bondi Beach NSW 2026 all work (append the state to disambiguate same-named suburbs, e.g. Carlton VIC vs Carlton NSW). Combine with the filters below.

- `location` (required): Suburb, postcode, region or area. Append a state (NSW,VIC,QLD,SA,WA,TAS,NT,ACT) and/or 4-digit postcode to disambiguate, e.g. Carlton VIC. e.g. `Bondi Beach NSW`
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. For_Sale (buy), For_Rent (rent) or Sold. Default For_Sale
- `page`: Page number, 1-based. Use the nextPage flag in the response to know when more pages exist. e.g. `1`
- `resultCount`: Listings per page (1–100). Default 20. e.g. `20`
- `propertyType`: One or more property types, comma-separated. Standard: House, Apartment, Townhouse, Land, Rural, Retirement. Domain category shortcuts also work: House & Land and New Homes (umbrella for all new developments) — these
- `priceRange`: Price in AUD. min:750000, max:3000000, or min:750000,max:3000000
- `bedrooms`: Bedrooms. min:2, max:4, or min:2,max:4
- `bathrooms`: Bathrooms. min:2, max:3, or min:2,max:3
- `carspaces`: Car spaces. min:1, max:2, or min:1,max:2
- `landArea`: Land area in m². min:300, max:1000, or min:300,max:1000
- `keywords`: Comma-separated keywords matched against the listing (e.g. pool,study)
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Suburb`, `Inspection`. Result ordering. Default Featured
- `surroundingSuburbs`: Set true to include listings in surrounding suburbs (default excludes them)
- `suburbId`: Domain numeric suburb id. Optional alternative to location when you already know it (e.g. 5292 = Bondi Beach NSW)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingType, headline, price, propertyType, bedrooms, bathrooms, dateListed, features[], photos[], hasVideo, photoCount, listingUrl, lifecycleStatus}`, `searchResults[].address.{full, unitNumber, streetNumber, street, suburb, postcode, state}`, `searchResults[].geoLocation.{latitude, longitude}`, `searchResults[].agency.{id, name, logo, colorHex, agents[]}`, `searchResults[].inspections[].{open, close}`.

### `/search/bycoordinates`

Search listings within a radius of a latitude/longitude point. A square bounding box is built from the centre + radius and matched against Domain's map search.

- `latitude` (required): Centre latitude. e.g. `-33.89`
- `longitude` (required): Centre longitude. e.g. `151.274`
- `radius`: Search radius in kilometres (0.1–50). Default 2. e.g. `2`
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. For_Sale (buy), For_Rent (rent) or Sold. Default For_Sale
- `page`: Page number, 1-based. Use the nextPage flag in the response to know when more pages exist. e.g. `1`
- `resultCount`: Listings per page (1–100). Default 20. e.g. `20`
- `propertyType`: One or more property types, comma-separated. Standard: House, Apartment, Townhouse, Land, Rural, Retirement. Domain category shortcuts also work: House & Land and New Homes (umbrella for all new developments) — these
- `priceRange`: Price in AUD. min:750000, max:3000000, or min:750000,max:3000000
- `bedrooms`: Bedrooms. min:2, max:4, or min:2,max:4
- `bathrooms`: Bathrooms. min:2, max:3, or min:2,max:3
- `carspaces`: Car spaces. min:1, max:2, or min:1,max:2
- `landArea`: Land area in m². min:300, max:1000, or min:300,max:1000
- `keywords`: Comma-separated keywords matched against the listing (e.g. pool,study)
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Suburb`, `Inspection`. Result ordering. Default Featured

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingType, lifecycleStatus, headline, price, propertyType, bedrooms, bathrooms, carspaces, dateListed, features[], photos[], hasVideo, photoCount, listingUrl}`, `searchResults[].address.{full, unitNumber, streetNumber, street, suburb, postcode, state}`, `searchResults[].geoLocation.{latitude, longitude}`, `searchResults[].agency.{id, name, logo, colorHex, agents[]}`, `searchResults[].inspections[].{open, close}`.

### `/search/byurl`

Run a domain.com.au search-results URL. The URL's location and its own filters are resolved automatically; searchType, sortOrder, page and resultCount below override.

- `url` (required): A domain.com.au search URL, e.g. a /sale/<suburb>/ or /rent/<suburb>/ page. e.g. `https://www.domain.com.au/sale/bondi-beach-nsw-2026/`
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. For_Sale (buy), For_Rent (rent) or Sold. Default For_Sale
- `page`: Page number, 1-based. Use the nextPage flag in the response to know when more pages exist. e.g. `1`
- `resultCount`: Listings per page (1–100). Default 20. e.g. `20`
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Suburb`, `Inspection`. Result ordering. Default Featured

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingType, headline, price, propertyType, bedrooms, bathrooms, dateListed, features[], photos[], hasVideo, photoCount, listingUrl}`, `searchResults[].address.{full, unitNumber, streetNumber, street, suburb, postcode, state}`, `searchResults[].geoLocation.{latitude, longitude}`, `searchResults[].agency.{id, name, logo, colorHex, agents[]}`, `searchResults[].inspections[].{open, close}`.

## Agents

### `/agent/search`

Find real-estate agents (or agencies) active in a location, with their sale/sold/rent stats and review ratings. Set name to filter by agent/agency name within that location.

- `location` (required): Suburb, postcode or area to search agents in (e.g. Bondi Beach NSW). e.g. `Bondi Beach NSW`
- `name`: Filter to agents/agencies whose name matches this text (within the location)
- `type`: one of `agent`, `agency`. agent (individual) or agency. Defaults to agent; for /agent/details, /agent/listings and /agent/reviews it is auto-detected from the URL and only needed to disambiguate a bare id
- `page`: Page number, 1-based. e.g. `1`
- `resultCount`: Results per page (1–50). Default 20. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `type`, `total`, `nextPage`, `resultCount`, `page`, `searchResults[].{id, agentId, name, jobTitle, phone, mobile, hasEmail, photo, profileSlug, profileUrl}`, `searchResults[].stats.{forSale, sold, forRent, leased}`, `searchResults[].agency.{id, name, logo, colorHex}`.

### `/agent/details`

Full profile for one agent or agency — contact details, agency, social links, sale/sold/rent statistics and review rating. Takes an id or a profile URL.

- `id` (required): Agent or agency id, or a domain.com.au agent/agency profile URL. e.g. `1843243`
- `type`: one of `agent`, `agency`. agent (individual) or agency. Defaults to agent; for /agent/details, /agent/listings and /agent/reviews it is auto-detected from the URL and only needed to disambiguate a bare id

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, agentId, type, name, jobTitle, phone, mobile, hasEmail, photo, address, profileTier, profileSlug, profileUrl}`, `agent.social.{linkedin, instagram}`, `agent.stats.{forSale, sold, forRent, leased}`, `agent.rating.{reviews, stars}`, `agent.agency.{id, name, logo, website}`.

### `/agent/listings`

An agent's or agency's current and recently-sold listings (sale, sold, lease and leased), each tagged with its saleType.

- `id` (required): Agent or agency id, or a domain.com.au agent/agency profile URL. e.g. `1843243`
- `type`: one of `agent`, `agency`. agent (individual) or agency. Defaults to agent; for /agent/details, /agent/listings and /agent/reviews it is auto-detected from the URL and only needed to disambiguate a bare id
- `page`: Page number, 1-based. e.g. `1`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `page`, `counts.{sale, sold, lease, leased}`, `listings[].{id, saleType, price, bedrooms, bathrooms, carspaces, isRural, photos[], listingUrl}`, `listings[].address.{full, suburb, suburbId, state, postcode}`, `listings[].geoLocation.{latitude, longitude}`.

### `/agent/reviews`

Reviews and overall star rating for an agent or agency, including each reviewer's comments and the property they reviewed.

- `id` (required): Agent or agency id, or a domain.com.au agent/agency profile URL. e.g. `1843243`
- `type`: one of `agent`, `agency`. agent (individual) or agency. Defaults to agent; for /agent/details, /agent/listings and /agent/reviews it is auto-detected from the URL and only needed to disambiguate a bare id
- `page`: Page number, 1-based. e.g. `1`
- `resultCount`: Results per page (1–50). Default 20. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `page`, `rating.{reviews, stars}`, `reviews[].{title, description, reviewerName, date, rating, type, isRecommended, url, propertyType, bedrooms, bathrooms, carspaces, address, suburb, state, postcode}`.

## Locations

### `/autocomplete`

Location typeahead — suggests suburbs, postcodes, regions, areas, schools and projects for a text prefix. Use the results to drive /search/bylocation.

- `input` (required): Text prefix to suggest on (suburb / postcode / school name). e.g. `Bondi`
- `type`: one of `suburb`, `postcode`, `region`, `area`, `school`, `project`. Restrict to one suggestion type. Default returns all
- `limit`: Max suggestions (1–30). Default 10. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `suggestions[].{type, displayName, name, slug, state, postcode, area, region}`.
