# Immowelt (`immowelt.realtyapi.io`)

Data from immowelt.de. Region: Germany. 8 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py immowelt <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full detail for one listing by its Immowelt id. Returns type, address, price, size, energy class, description and photos.

- `id` (required): Listing id from a search result (searchResults[].id). Also accepts the legacyId UUID. e.g. `256Q14GY2JL7`

### `/details/byurl`

Same full listing detail, resolved from an immowelt.de listing (expose) URL.

- `url` (required): An immowelt.de /expose/ listing URL. e.g. `https://www.immowelt.de/expose/1215b46c-9e03-4081-bc72-67209544ff9f`

### `/details/similar`

Listings similar to a given one (same area / type / price band).

- `id` (required): Listing id to find similar listings for. e.g. `256Q14GY2JL7`
- `resultCount`: How many similar listings to return. Default: 8. e.g. `8`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{id, legacyId, url, title, searchType, propertyType, price, priceLabel, prices[], rooms, livingSpace, floor, availability, keyFacts[], energyClass, createdDate, updatedDate}`, `searchResults[].address.{street, district, city, zipCode, country}`, `searchResults[].description.{headline, description}`, `searchResults[].description.metadata.language`, `searchResults[].agent.{name, type, logo, contact}`, `searchResults[].photos[].{url, caption}`, `searchResults[].floorPlans[].{url, caption}`.

## Search

### `/search/bylocation`

Search listings by free-text location (city, district or postal code). The text is resolved to an Immowelt place automatically.

- `location` (required): Free-text location — a city, district or postal code, resolved to an Immowelt place automatically. Also accepts an Immowelt placeId. e.g. Berlin, München, Hamburg. e.g. `Berlin`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 100; upstream serves ~30/page). Default: 20. e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Contract type. Default: For_Sale. - For_Sale — kaufen (buy) - For_Rent — mieten (rent)
- `propertyType`: one of `Apartment`, `House`, `Land`, `Office`, `Garage`, `Parking`, `Investment`. Property type. For multiple, separate with a comma. Default: Apartment. - Values: Apartment, House, Land, Office, Garage, Parking, Investment
- `priceRange`: Price in EUR (€). Possible Inputs: - For Minimum: min:200000 - For Maximum: max:600000 - For a Range: min:200000, max:600000
- `rooms`: Number of rooms. Possible Inputs: - For Minimum: min:3 - For Maximum: max:5 - For a Range: min:3, max:5
- `bedrooms`: Number of bedrooms. Possible Inputs: - For Minimum: min:2 - For Maximum: max:4 - For a Range: min:2, max:4
- `areaRange`: Living area in m². Possible Inputs: - For Minimum: min:60 - For Maximum: max:140 - For a Range: min:60, max:140
- `plotRange`: Plot / land area in m² (houses & land). Possible Inputs: - For Minimum: min:300 - For Maximum: max:800 - For a Range: min:300, max:800
- `yearBuilt`: Construction year. Possible Inputs: - For Minimum: min:2010 - For Maximum: max:2024 - For a Range: min:2010, max:2024
- `sortOrder`: one of `Recommended`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Largest_Area`. Result ordering. Default: Recommended. - Recommended — Immowelt's default ordering - Newest — most recently listed - Price_Low_to_High - Price_High_to_Low - Largest_Area — largest living area first

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, legacyId, url, title, searchType, propertyType, price, priceLabel, prices[], rooms, livingSpace, floor, availability, keyFacts[], energyClass, createdDate, updatedDate}`, `searchResults[].address.{street, district, city, zipCode, country}`, `searchResults[].description.{headline, description}`, `searchResults[].description.metadata.language`, `searchResults[].agent.{name, type, logo, contact}`, `searchResults[].photos[].{url, caption}`, `searchResults[].floorPlans[].{url, caption}`.

### `/search/byurl`

Search from an immowelt.de results URL (a /suche or /classified-search link); we parse and replicate it.

- `url` (required): An immowelt.de search results URL. e.g. `https://www.immowelt.de/suche/berlin/wohnungen/mieten`
- `resultCount`: Listings per page (max 100). Default: 20. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, legacyId, url, title, searchType, propertyType, price, priceLabel, rooms, livingSpace, floor, availability, keyFacts[], energyClass, createdDate, updatedDate}`, `searchResults[].prices[].{label, value}`, `searchResults[].address.{street, district, city, zipCode, country}`, `searchResults[].description.{headline, description}`, `searchResults[].description.metadata.language`, `searchResults[].agent.{name, type, logo, contact}`, `searchResults[].photos[].{url, caption}`, `searchResults[].floorPlans[].{url, caption}`.

### `/autocomplete`

Resolve a German city / district / postcode to the Immowelt placeId used by /search/bylocation.

- `query` (required): Search text — a German city, district or postcode, e.g. Berlin or München. e.g. `Berlin`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{id, type, name, zipCode, placeId, label, postalCodes[]}`, `searchResults[].parents[].{id, type, name}`, `searchResults[].coordinates.{lat, lon}`.

## Agents

### `/agent/search`

Agencies currently advertising in a location, each with its listing count and logo.

- `location` (required): Location text, e.g. Berlin. e.g. `Berlin`
- `searchType`: one of `For_Sale`, `For_Rent`. Which listings to sample agencies from. Default: For_Sale. - For_Sale — kaufen - For_Rent — mieten

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{name, type, logo, listingCount, sampleListingId}`.

### `/agent/listings`

Listings held by a named agency in a location. Discover agency names via /agent/search.

- `location` (required): Location text, e.g. Berlin. e.g. `Berlin`
- `agent` (required): Agency name (case-insensitive, partial match). e.g. `BSK Immobilien GmbH`
- `searchType`: one of `For_Sale`, `For_Rent`. Contract type. Default: For_Sale. - For_Sale — kaufen - For_Rent — mieten
