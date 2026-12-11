# Centris (`centris.realtyapi.io`)

Data from centris.ca. Region: Canada (Quebec). 9 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py centris <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full enriched details for one listing by Centris number (id) — price, address, geocoordinates, the complete photo gallery, description, all characteristics, units & financials, taxes, nearby amenities and the listing broker(s), in one call.

- `id` (required): Centris listing number from any /search/ result. e.g. `13441060`

### `/details/byurl`

Same enriched details as /details/byid, but from a Centris listing URL (the listing number is parsed from the URL).

- `url` (required): Centris listing URL. e.g. `https://www.centris.ca/en/condos~for-sale~montreal/13441060`

## Search

### `/search/bylocation`

Search active listings by free-text location (city / borough / region, resolved via /autocomplete). Supports the full Centris filter set.

- `location` (required): City, borough, region or neighbourhood, e.g. Montreal. e.g. `Montreal`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–60). e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default For_Sale. Centris has no sold data
- `category`: one of `Residential`, `Commercial`. Property category. Default Residential
- `propertyType`: Comma-separated types. Residential: House, Condo, Loft, Plex, Duplex, Triplex, Quadruplex, Quintuplex, Intergenerational, Mobile Home, Cottage, Lot, Multi-Family. Commercial: Office, Industrial, Commercial, Business,
- `priceRange`: Price band as a min:X,max:Y string (CAD). Use min:300000, max:600000, or min:300000,max:600000
- `bedrooms`: Bedrooms: exact 3 or 3+ (3 or more)
- `bathrooms`: Bath/powder rooms, N or more: 2+
- `parking`: Parking spaces, N or more: 1+
- `garage`: Garages, N or more: 1+
- `livingArea`: Living area as min:X,max:Y (see livingAreaUnit)
- `livingAreaUnit`: one of `sqft`, `sqm`. Unit for livingArea. Default sqft
- `landArea`: Lot/land area as min:X,max:Y (see landAreaUnit)
- `landAreaUnit`: one of `sqft`, `sqm`, `acre`, `arpent`, `hectare`. Unit for landArea. Default sqft
- `pool`: Set true to require a pool
- `waterfront`: Set true for waterfront / near-water listings
- `elevator`: Set true to require an elevator
- `openHouse`: Set true for listings with an upcoming open house
- `furnished`: Set true for furnished listings
- `petsAllowed`: Set true for pet-friendly rentals
- `foreclosure`: Set true for repossession / foreclosed listings

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listingId, url, category, price, priceCurrency, priceText, address, bedrooms, bathrooms, photo}`.

### `/search/bycoordinates`

Search listings within a radius of a lat/lon point. Same filters as /search/bylocation.

- `latitude` (required): Latitude of the centre point. e.g. `45.5017`
- `longitude` (required): Longitude of the centre point. e.g. `-73.5673`
- `radius`: Search radius in km. Default 3. e.g. `3`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–60). e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default For_Sale. Centris has no sold data
- `category`: one of `Residential`, `Commercial`. Property category. Default Residential
- `propertyType`: Comma-separated types. Residential: House, Condo, Loft, Plex, Duplex, Triplex, Quadruplex, Quintuplex, Intergenerational, Mobile Home, Cottage, Lot, Multi-Family. Commercial: Office, Industrial, Commercial, Business,
- `priceRange`: Price band as a min:X,max:Y string (CAD). Use min:300000, max:600000, or min:300000,max:600000
- `bedrooms`: Bedrooms: exact 3 or 3+ (3 or more)
- `bathrooms`: Bath/powder rooms, N or more: 2+
- `parking`: Parking spaces, N or more: 1+
- `garage`: Garages, N or more: 1+
- `livingArea`: Living area as min:X,max:Y (see livingAreaUnit)
- `livingAreaUnit`: one of `sqft`, `sqm`. Unit for livingArea. Default sqft
- `landArea`: Lot/land area as min:X,max:Y (see landAreaUnit)
- `landAreaUnit`: one of `sqft`, `sqm`, `acre`, `arpent`, `hectare`. Unit for landArea. Default sqft
- `pool`: Set true to require a pool
- `waterfront`: Set true for waterfront / near-water listings
- `elevator`: Set true to require an elevator
- `openHouse`: Set true for listings with an upcoming open house
- `furnished`: Set true for furnished listings
- `petsAllowed`: Set true for pet-friendly rentals
- `foreclosure`: Set true for repossession / foreclosed listings

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listingId, url, category, price, priceCurrency, priceText, address, bedrooms, bathrooms, photo}`.

### `/search/bypolygon`

Search listings inside an arbitrary polygon. Same filters as /search/bylocation.

- `polygon` (required): Space-separated lat,lng points (≥3), e.g. 45.50,-73.58 45.52,-73.58 45.52,-73.55 45.50,-73.55. e.g. `45.50,-73.58 45.52,-73.58 45.52,-73.55 45.50,-73.55`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–60). e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default For_Sale. Centris has no sold data
- `category`: one of `Residential`, `Commercial`. Property category. Default Residential
- `propertyType`: Comma-separated types. Residential: House, Condo, Loft, Plex, Duplex, Triplex, Quadruplex, Quintuplex, Intergenerational, Mobile Home, Cottage, Lot, Multi-Family. Commercial: Office, Industrial, Commercial, Business,
- `priceRange`: Price band as a min:X,max:Y string (CAD). Use min:300000, max:600000, or min:300000,max:600000
- `bedrooms`: Bedrooms: exact 3 or 3+ (3 or more)
- `bathrooms`: Bath/powder rooms, N or more: 2+
- `parking`: Parking spaces, N or more: 1+
- `garage`: Garages, N or more: 1+
- `livingArea`: Living area as min:X,max:Y (see livingAreaUnit)
- `livingAreaUnit`: one of `sqft`, `sqm`. Unit for livingArea. Default sqft
- `landArea`: Lot/land area as min:X,max:Y (see landAreaUnit)
- `landAreaUnit`: one of `sqft`, `sqm`, `acre`, `arpent`, `hectare`. Unit for landArea. Default sqft
- `pool`: Set true to require a pool
- `waterfront`: Set true for waterfront / near-water listings
- `elevator`: Set true to require an elevator
- `openHouse`: Set true for listings with an upcoming open house
- `furnished`: Set true for furnished listings
- `petsAllowed`: Set true for pet-friendly rentals
- `foreclosure`: Set true for repossession / foreclosed listings

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listingId, url, category, price, priceCurrency, priceText, address, bedrooms, bathrooms, photo}`.

### `/search/byurl`

Run a search straight from a Centris search-results URL (the encoded query is decoded and executed).

- `url` (required): Centris search-results URL. e.g. `https://www.centris.ca/en/properties~for-sale~montreal`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–60). e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listingId, url, category, price, priceCurrency, priceText, address, bedrooms, bathrooms, photo}`.

### `/autocomplete`

Location suggestions (city / borough / region) for the search box. Each result returns the id + type you feed back into /search/bylocation.

- `query` (required): At least 3 characters, e.g. montreal. e.g. `Montreal`
- `limit`: Max suggestions (1–50). Default 20. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{label, type, id, level}`.

## Agents

### `/agent/search`

Search Centris real-estate brokers by name, agency, territory or language.

- `name`: Broker name, e.g. Tremblay. e.g. `Tremblay`
- `agency`: Agency / office name, e.g. RE/MAX
- `area`: Territory served, e.g. Montreal
- `language`: one of `english`, `french`, `spanish`. Broker language
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–60). e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{brokerId, name, title, phone, agency, photo, profileUrl, contactUrl}`.

### `/agent/details`

Full broker profile by broker id (from an /agent/search result) — name, title, agency, phone, photo and listing count.

- `id` (required): Centris broker code, e.g. h0138. e.g. `h0138`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{brokerId, name, title, agency, phones[], email, photo, languages, address, listingCount, profileUrl}`.
