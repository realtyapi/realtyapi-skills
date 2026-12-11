# Homes.com (`homes.realtyapi.io`)

Data from homes.com. Region: United States. 10 endpoints, all `GET`.

Credits: 2 per call on the endpoints marked below; 1 elsewhere.

Call: `python3 scripts/rapi.py homes <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid` (2 credits)

Full details for one property by its homes.com id (the id from a search result). Returns price, beds/baths, size, description, agents, all photos, engagement (totalViews / favorites / shares), days on market, and tax, price, purchase and mortgage history.

- `id` (required): Property id (key) from a search result's id field, or the last path segment of a homes.com property URL. e.g. `e32xcfbf23hss`

Answer fields seen in live calls (11 Dec 2026), first 70 of 147: `detail.address.{street, unit, city, state, zipCode, latitude, longitude, full}`, `detail.{price, pricePerSqFt, beds, baths, yearBuilt, description, photos[], highlights[], features[]}`, `detail.agents[].{name, phone, email, office, license}`, `detail.listing.{price, pricePerSqFt, status, listedDate}`, `detail.facts.{beds, baths, pricePerSqFt, yearBuilt, propertyType, propertySubType}`, `detail.publicRecords.{zoning, county, parcelNumber, lotSize, yearBuilt, propertyType, propertySubType}`, `detail.media.{photos[], count}`, `detail.location.{latitude, longitude, county}`, `detail.agentsDetail.listingAgents[].{name, phone, email, office, license}`, `detail.engagement.shares`, `detail.market.{daysOnMarket, lastSoldDate}`, `detail.taxHistory[].{year, taxPaid, assessment}`, `detail.priceHistory[].{date, event, price}`, `detail.purchaseHistory[].{date, buyers[]}`, `detail.mortgageHistory[].{date, status, amount, lender, rate}`, `detail.neighborhood.{name, about, key, latitude, longitude}`.

Full field list: `references/fields/homes.md`.

### `/details/byurl` (2 credits)

Full details for one property by its homes.com listing URL. Same rich response as /details/byid.

- `url` (required): A homes.com property URL, e.g. https://www.homes.com/property/<slug>/<id>/. e.g. `https://www.homes.com/property/4248-woodglen-ln-charlotte-nc/k3hx8dgz27xf3/`

Answer fields seen in live calls (11 Dec 2026), first 70 of 147: `detail.address.{street, unit, city, state, zipCode, latitude, longitude, full}`, `detail.{price, pricePerSqFt, beds, baths, yearBuilt, description, photos[], highlights[], features[]}`, `detail.agents[].{name, phone, email, office, license}`, `detail.listing.{price, pricePerSqFt, status, listedDate}`, `detail.facts.{beds, baths, pricePerSqFt, yearBuilt, propertyType, propertySubType}`, `detail.publicRecords.{zoning, county, parcelNumber, lotSize, yearBuilt, propertyType, propertySubType}`, `detail.media.{photos[], count}`, `detail.location.{latitude, longitude, county}`, `detail.agentsDetail.listingAgents[].{name, phone, email, office, license}`, `detail.engagement.shares`, `detail.market.{daysOnMarket, lastSoldDate}`, `detail.taxHistory[].{year, taxPaid, assessment}`, `detail.priceHistory[].{date, event, price}`, `detail.purchaseHistory[].{date, buyers[]}`, `detail.mortgageHistory[].{date, status, amount, lender, rate}`, `detail.neighborhood.{name, about, key, latitude, longitude}`.

Full field list: `references/fields/homes.md`.

### `/details/byaddress` (2 credits)

Full details for one property by its street address. The address is resolved to a homes.com property id via autocomplete, then looked up internally — same rich response as /details/byid. Include city + state (and ZIP if known) for the most precise match.

- `address` (required): A full street address, e.g. 4248 Woodglen Ln, Charlotte, NC. Include city + state (and ZIP if known) for the most precise match — homes.com's top-ranked property suggestion is used. e.g. `4248 Woodglen Ln, Charlotte, NC`

Answer fields seen in live calls (11 Dec 2026), first 70 of 147: `detail.address.{street, unit, city, state, zipCode, latitude, longitude, full}`, `detail.{price, pricePerSqFt, beds, baths, yearBuilt, description, photos[], highlights[], features[]}`, `detail.agents[].{name, phone, email, office, license}`, `detail.listing.{price, pricePerSqFt, status, listedDate}`, `detail.facts.{beds, baths, pricePerSqFt, yearBuilt, propertyType, propertySubType}`, `detail.publicRecords.{zoning, county, parcelNumber, lotSize, yearBuilt, propertyType, propertySubType}`, `detail.media.{photos[], count}`, `detail.location.{latitude, longitude, county}`, `detail.agentsDetail.listingAgents[].{name, phone, email, office, license}`, `detail.engagement.shares`, `detail.market.{daysOnMarket, lastSoldDate}`, `detail.taxHistory[].{year, taxPaid, assessment}`, `detail.priceHistory[].{date, event, price}`, `detail.purchaseHistory[].{date, buyers[]}`, `detail.mortgageHistory[].{date, status, amount, lender, rate}`, `detail.neighborhood.{name, about, key, latitude, longitude}`.

Full field list: `references/fields/homes.md`.

## Search

### `/search/bylocation` (2 credits)

Search listings by free-text location (city, neighborhood, ZIP or address), resolved automatically. The canonical search with the full filter set.

- `location` (required): Free-text location — city, neighborhood, ZIP, county or address. e.g. Charlotte, NC, Austin, TX, 90210. e.g. `Charlotte, NC`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 40, the homes.com page size). Default: 20. e.g. `20`
- `sortOrder`: one of `Recommended`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Reduced`, `Square_Feet`, `Price_per_Sq_Ft`, `Open_House`, `Bedrooms`, `Bathrooms`, `Year_Built`, `Lot_Size`. Result ordering. Default: Recommended. - Recommended, Newest, Price_Low_to_High, Price_High_to_Low, Price_Reduced, Square_Feet, Price_per_Sq_Ft, Open_House, Bedrooms, Bathrooms, Year_Built, Lot_Size - Open_House is
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale, For_Rent, Sold
- `propertyType`: one of `House`, `Townhouse`, `Condo`, `MultiFamily`, `Land`, `Mobile`, `Commercial`. Property type(s); comma-separate for multiple. Default: all types. - House, Townhouse, Condo, MultiFamily, Land, Mobile, Commercial
- `priceRange`: Listing price in USD. Possible Inputs: - For Minimum: min:300000 - For Maximum: max:700000 - For a Range: min:300000,max:700000
- `bedsRange`: Number of bedrooms. Possible Inputs: - For Minimum: min:3 - For Maximum: max:5 - For a Range: min:3,max:5
- `bathsRange`: Number of bathrooms. Possible Inputs: - For Minimum: min:2 - For Maximum: max:4 - For a Range: min:2,max:4

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyKey, listingKey, url, address, price, priceValue, status, searchType, beds, baths, squareFeet, lotAcres, latitude, longitude, primaryPhoto}`.

### `/search/byzip` (2 credits)

Search listings within a ZIP code. Same filters as /search/bylocation.

- `zipCode` (required): US ZIP code, e.g. 90210. e.g. `90210`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 40, the homes.com page size). Default: 20. e.g. `20`
- `sortOrder`: one of `Recommended`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Reduced`, `Square_Feet`, `Price_per_Sq_Ft`, `Open_House`, `Bedrooms`, `Bathrooms`, `Year_Built`, `Lot_Size`. Result ordering. Default: Recommended. - Recommended, Newest, Price_Low_to_High, Price_High_to_Low, Price_Reduced, Square_Feet, Price_per_Sq_Ft, Open_House, Bedrooms, Bathrooms, Year_Built, Lot_Size - Open_House is
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale, For_Rent, Sold
- `propertyType`: one of `House`, `Townhouse`, `Condo`, `MultiFamily`, `Land`, `Mobile`, `Commercial`. Property type(s); comma-separate for multiple. Default: all types. - House, Townhouse, Condo, MultiFamily, Land, Mobile, Commercial
- `priceRange`: Listing price in USD. Possible Inputs: - For Minimum: min:300000 - For Maximum: max:700000 - For a Range: min:300000,max:700000
- `bedsRange`: Number of bedrooms. Possible Inputs: - For Minimum: min:3 - For Maximum: max:5 - For a Range: min:3,max:5
- `bathsRange`: Number of bathrooms. Possible Inputs: - For Minimum: min:2 - For Maximum: max:4 - For a Range: min:2,max:4

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyKey, listingKey, url, address, price, priceValue, status, searchType, beds, baths, squareFeet, lotAcres, latitude, longitude, primaryPhoto}`.

### `/search/bycoordinates` (2 credits)

Search listings within a radius of a latitude/longitude point. Same filters as /search/bylocation.

- `latitude` (required): Center latitude, e.g. 40.7128. e.g. `40.7128`
- `longitude` (required): Center longitude, e.g. -74.0060. e.g. `-74.0060`
- `radius`: Search radius in miles. Default: 5. e.g. `5`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 40, the homes.com page size). Default: 20. e.g. `20`
- `sortOrder`: one of `Recommended`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Reduced`, `Square_Feet`, `Price_per_Sq_Ft`, `Open_House`, `Bedrooms`, `Bathrooms`, `Year_Built`, `Lot_Size`. Result ordering. Default: Recommended. - Recommended, Newest, Price_Low_to_High, Price_High_to_Low, Price_Reduced, Square_Feet, Price_per_Sq_Ft, Open_House, Bedrooms, Bathrooms, Year_Built, Lot_Size - Open_House is
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale, For_Rent, Sold
- `propertyType`: one of `House`, `Townhouse`, `Condo`, `MultiFamily`, `Land`, `Mobile`, `Commercial`. Property type(s); comma-separate for multiple. Default: all types. - House, Townhouse, Condo, MultiFamily, Land, Mobile, Commercial
- `priceRange`: Listing price in USD. Possible Inputs: - For Minimum: min:300000 - For Maximum: max:700000 - For a Range: min:300000,max:700000
- `bedsRange`: Number of bedrooms. Possible Inputs: - For Minimum: min:3 - For Maximum: max:5 - For a Range: min:3,max:5
- `bathsRange`: Number of bathrooms. Possible Inputs: - For Minimum: min:2 - For Maximum: max:4 - For a Range: min:2,max:4

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyKey, listingKey, url, address, price, priceValue, status, searchType, beds, baths, squareFeet, lotAcres, latitude, longitude, primaryPhoto}`.

### `/search/byurl` (2 credits)

Replicate a homes.com search-results page by pasting its URL; filters are parsed from the URL. Use page/resultCount to paginate.

- `url` (required): A homes.com search URL, e.g. https://www.homes.com/charlotte-nc/ or https://www.homes.com/charlotte-nc/for-rent/. e.g. `https://www.homes.com/charlotte-nc/`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 40). Default: 20. e.g. `20`
- `sortOrder`: one of `Recommended`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Reduced`, `Square_Feet`, `Price_per_Sq_Ft`, `Open_House`, `Bedrooms`, `Bathrooms`, `Year_Built`, `Lot_Size`. Result ordering. Overrides the sort in the pasted URL. Default: the URL's own sort. - Recommended, Newest, Price_Low_to_High, Price_High_to_Low, Price_Reduced, Square_Feet, Price_per_Sq_Ft, Open_House, Bedrooms,

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyKey, listingKey, url, address, price, priceValue, status, searchType, beds, baths, squareFeet, lotAcres, latitude, longitude, primaryPhoto}`.

### `/autocomplete`

Type-ahead location suggestions (cities, neighborhoods, ZIPs) for the search endpoints. Returns each place's display name and coordinates.

- `input` (required): Partial location text, e.g. Charlotte. e.g. `Charlotte, NC`
- `limit`: Max suggestions to return. Default: 10. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{name, url, geoKey, type, city, state, county, latitude, longitude}`.

## Agents

### `/agent/search` (2 credits)

Search homes.com real-estate agents by name. Returns each agent's name and profile URL.

- `name` (required): Agent name to search, e.g. John Smith. e.g. `John Smith`
- `limit`: Max agents to return. Default: 10. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{name, url, key, company}`.

### `/agent/details` (2 credits)

Get a homes.com agent's full profile by their id (the agent key from an /agent/search result) or profile url. Returns name, office/brokerage, contact, license, bio, photo, active listings and sold count.

- `id`: Provide id or url. The agent key — the last path segment of an /agent/search result's url (e.g. w9enbmj from .../john-smith/w9enbmj/). e.g. `w9enbmj`
- `url`: Alternative to id: the full homes.com agent profile URL, e.g. https://www.homes.com/real-estate-agents/john-smith/w9enbmj/

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{name, office, city, state, phone, email, license, bio, photo, activeListings[], activeListingCount, soldCount, totalValue, priceRange, averagePrice, rating, reviewCount, id, brokeragePhone, url}`.
