# ImmoScout24 (`immoscout.realtyapi.io`)

Data from immobilienscout24.de. Region: Germany. 6 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py immoscout <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full enriched detail for one listing by its ImmoScout24 expose id — price, size, rooms, energy certificate, features, photos, agency, cost breakdown, documents, other units in the same project, and similarListings. Takes an expose id only.

- `id` (required): Numeric ImmoScout24 expose id — from a search result's id, or the number in an immobilienscout24.de/expose/<id> URL. e.g. `167274972`

### `/details/byurl`

Same enriched listing detail, resolved from an immobilienscout24.de/expose/<id> URL.

- `url` (required): An immobilienscout24.de listing URL, e.g. https://www.immobilienscout24.de/expose/167274972. e.g. `https://www.immobilienscout24.de/expose/167274972`

## Search

### `/search/bylocation`

Search sale or rent listings by free-text location (city, district or postal code), auto-resolved to an ImmoScout24 geocode. Filter by type, price, rooms, living space and more.

- `location` (required): Free-text location — a city, district or postal code, resolved to an ImmoScout24 geocode automatically. Also accepts an explicit geocodes id. e.g. Berlin, München, Hamburg. e.g. `Berlin`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 100). Default: 20. e.g. `20`
- `sortOrder`: one of `Standard`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Largest`. Result ordering. Default: Standard. - Standard — ImmoScout24's default ordering - Newest — most recently listed first - Price_Low_to_High - Price_High_to_Low - Largest — largest living area first
- `searchType`: one of `For_Sale`, `For_Rent`. Contract type. Default: For_Sale. ImmoScout24 has no sold listings. - For_Sale — kaufen (buy) - For_Rent — mieten (rent)
- `propertyType`: one of `Apartment`, `House`, `Garage`, `Office`, `Store`, `Land`, `Flatshare`. Property type. Default: Apartment. - Values: Apartment, House, Garage, Office, Store, Land, Flatshare
- `priceRange`: Price in EUR (€). For rent searches this filters the total (warm) monthly rent. Possible Inputs: - For Minimum: min:200000 - For Maximum: max:600000 - For a Range: min:200000, max:600000
- `roomsRange`: Number of rooms (half-rooms allowed, e.g. 2.5). Possible Inputs: - For Minimum: min:3 - For Maximum: max:5 - For a Range: min:3, max:5
- `livingSpaceRange`: Living space in m². Possible Inputs: - For Minimum: min:60 - For Maximum: max:140 - For a Range: min:60, max:140
- `plotAreaRange`: Plot / land area in m² (houses & land). Possible Inputs: - For Minimum: min:300 - For Maximum: max:800 - For a Range: min:300, max:800
- `constructionYearRange`: Construction year. Possible Inputs: - For Minimum: min:2010 - For Maximum: max:2024 - For a Range: min:2010, max:2024
- `parkingSpaces`: Minimum number of parking spaces
- `newBuilding`: Set to true to return only new-build (Neubau) listings
- `noCommission`: Set to true to return only listings with no buyer's commission (provisionsfrei)
- `keyword`: Free-text keyword to match in the listing (e.g. balkon, garten)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, title, realEstateType, listingType, published, isPrivate, isProject, isNewObject, liveVideoTourAvailable, photos[], realtorLogo, price, priceFormatted, livingSpace, numberOfRooms}`, `searchResults[].address.{line, latitude, longitude}`.

### `/search/bycoordinates`

Radius search around a latitude/longitude point (in km). Same filter set as /search/bylocation.

- `latitude` (required): Latitude of the search center, e.g. 52.520008 (Berlin). e.g. `52.520008`
- `longitude` (required): Longitude of the search center, e.g. 13.404954 (Berlin). e.g. `13.404954`
- `radius`: Search radius in kilometres around the point (0.5–50). Default: 5. e.g. `5`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 100). Default: 20. e.g. `20`
- `sortOrder`: one of `Standard`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Largest`. Result ordering. Default: Standard. - Standard — ImmoScout24's default ordering - Newest — most recently listed first - Price_Low_to_High - Price_High_to_Low - Largest — largest living area first
- `searchType`: one of `For_Sale`, `For_Rent`. Contract type. Default: For_Sale. ImmoScout24 has no sold listings. - For_Sale — kaufen (buy) - For_Rent — mieten (rent)
- `propertyType`: one of `Apartment`, `House`, `Garage`, `Office`, `Store`, `Land`, `Flatshare`. Property type. Default: Apartment. - Values: Apartment, House, Garage, Office, Store, Land, Flatshare
- `priceRange`: Price in EUR (€). For rent searches this filters the total (warm) monthly rent. Possible Inputs: - For Minimum: min:200000 - For Maximum: max:600000 - For a Range: min:200000, max:600000
- `roomsRange`: Number of rooms (half-rooms allowed, e.g. 2.5). Possible Inputs: - For Minimum: min:3 - For Maximum: max:5 - For a Range: min:3, max:5
- `livingSpaceRange`: Living space in m². Possible Inputs: - For Minimum: min:60 - For Maximum: max:140 - For a Range: min:60, max:140
- `plotAreaRange`: Plot / land area in m² (houses & land). Possible Inputs: - For Minimum: min:300 - For Maximum: max:800 - For a Range: min:300, max:800
- `constructionYearRange`: Construction year. Possible Inputs: - For Minimum: min:2010 - For Maximum: max:2024 - For a Range: min:2010, max:2024
- `parkingSpaces`: Minimum number of parking spaces
- `newBuilding`: Set to true to return only new-build (Neubau) listings
- `noCommission`: Set to true to return only listings with no buyer's commission (provisionsfrei)
- `keyword`: Free-text keyword to match in the listing (e.g. balkon, garten)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, title, realEstateType, listingType, published, isPrivate, isProject, isNewObject, liveVideoTourAvailable, photos[], realtorLogo, price, priceFormatted, livingSpace, numberOfRooms}`, `searchResults[].address.{line, latitude, longitude}`.

### `/search/byurl`

Run a search from a pasted immobilienscout24.de search URL. Property type and buy/rent are parsed from the URL path.

- `url` (required): An immobilienscout24.de search (Suche) URL. The location, property type and buy/rent are parsed from the path; query-string filters are merged. e.g. `https://www.immobilienscout24.de/Suche/de/berlin/berlin/wohnung-kaufen`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 100). Default: 20. e.g. `20`
- `sortOrder`: one of `Standard`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Largest`. Result ordering. Default: Standard. - Standard — ImmoScout24's default ordering - Newest — most recently listed first - Price_Low_to_High - Price_High_to_Low - Largest — largest living area first

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, title, realEstateType, listingType, published, isPrivate, isProject, isNewObject, liveVideoTourAvailable, photos[], realtorLogo, price, priceFormatted, livingSpace, numberOfRooms}`, `searchResults[].address.{line, latitude, longitude}`.

## Locations

### `/autocomplete`

Resolve a German city, district or postal code to the ImmoScout24 geocode used by /search/bylocation.

- `query` (required): Search text — a city, district or postal code (e.g. Berlin, München). e.g. `Berlin`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, shapeId, type, label, geocodePath}`.
