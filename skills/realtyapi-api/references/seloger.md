# SeLoger (`seloger.realtyapi.io`)

Data from seloger.com. Region: France. 11 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py seloger <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full detail for one listing by its SeLoger classified id. Returns price, areas, rooms, energy/DPE, features, photos and the agency contact.

- `id` (required): Classified id from a search result (searchResults[].id). Also accepts the numeric legacyId. e.g. `263KK19CF4XA`

### `/details/byurl`

Same full detail, resolved from a seloger.com listing URL.

- `url` (required): A seloger.com listing URL (the trailing id is extracted). e.g. `https://www.seloger.com/annonces/achat/appartement/bordeaux-33000/270267807.htm`

### `/details/similar`

Listings similar to a given classified.

- `id` (required): Classified id to find similar listings for. e.g. `263KK19CF4XA`
- `resultCount`: How many similar listings to return. e.g. `8`

## Search

### `/search/bylocation`

Search listings by free-text location (city, neighbourhood, region or postal code). Resolves the text to a place automatically.

- `location` (required): Location text, e.g. Bordeaux, Lyon 3e, 33000. e.g. `Bordeaux`
- `page`: Page number (1-based). e.g. `1`
- `resultCount`: Results per page (max 100). e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Buy or rent
- `propertyType`: one of `House or Apartment`, `House`, `Apartment`, `Building`, `Land`, `Parking`, `Miscellaneous`. Property type (comma-separate for multiple)
- `priceRange`: Price filter, e.g. min:150000,max:500000 (€)
- `rooms`: Room count, e.g. min:3
- `bedrooms`: Bedroom count, e.g. min:2
- `areaRange`: Living area m², e.g. min:50,max:120
- `sortOrder`: one of `Recommended`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`. Result ordering

### `/search/byplaceid`

Search by one or more SeLoger place ids (comma-separated). Discover ids via /autocomplete.

- `placeIds` (required): Place id(s), e.g. AD08FR13100 (Bordeaux). e.g. `AD08FR13100`
- `page`: Page number (1-based). e.g. `1`
- `resultCount`: Results per page (max 100). e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Buy or rent
- `propertyType`: one of `House or Apartment`, `House`, `Apartment`, `Building`, `Land`, `Parking`, `Miscellaneous`. Property type
- `priceRange`: Price filter, e.g. min:150000,max:500000 (€)

### `/search/byzip`

Search by French postal code.

- `zipCode` (required): French postal code, e.g. 33000. e.g. `33000`
- `page`: Page number (1-based). e.g. `1`
- `resultCount`: Results per page (max 100). e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Buy or rent
- `propertyType`: one of `House or Apartment`, `House`, `Apartment`, `Building`, `Land`, `Parking`, `Miscellaneous`. Property type

### `/search/byradius`

Listings within a radius (km) of a place. Pass a placeId centre (or a location text) plus radius.

- `placeId`: Centre place id (or use location). e.g. `AD08FR13100`
- `location`: Centre as free text instead of a placeId
- `radius`: Radius in kilometres. e.g. `10`
- `page`: Page number (1-based). e.g. `1`
- `resultCount`: Results per page (max 100). e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Buy or rent

### `/search/byurl`

Search from a seloger.com search-results URL (location + deal/property hints are parsed out).

- `url` (required): A seloger.com search URL. e.g. `https://www.seloger.com/immobilier/achat/immo-bordeaux-33/`
- `resultCount`: Results per page (max 100). e.g. `20`

### `/search/count`

Total number of listings matching a place + filters, without fetching results.

- `placeIds` (required): Place id(s) to count, e.g. AD08FR13100. e.g. `AD08FR13100`
- `searchType`: one of `For_Sale`, `For_Rent`. Buy or rent
- `propertyType`: one of `House or Apartment`, `House`, `Apartment`, `Building`, `Land`, `Parking`, `Miscellaneous`. Property type

## Locations

### `/autocomplete`

Autocomplete French locations (regions, departments, cities, boroughs, postcodes) to place ids for searching.

- `query` (required): Search text, e.g. Bordeaux or 33000. e.g. `Bordeaux`
- `resultCount`: How many suggestions to return. e.g. `10`

### `/places/byid`

Resolve place id(s) to name, type and coordinates.

- `placeIds` (required): Place id(s), comma-separated. e.g. `AD08FR13100`
