# Immobiliare.it (`immobiliare.realtyapi.io`)

Data from immobiliare.it. Region: Italy. 8 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py immobiliare <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full detail for one listing by its immobiliare.it property id.

- `id` (required): Numeric property id, taken from a search result (searchResults[].id). Example: 116128813. e.g. `116128813`

Answer fields seen in live calls (11 Dec 2026), first 70 of 71: `message`, `source`, `detail.{id, uuid, url, title, contract, category, propertyType, price, priceFormatted, currency, surface, surfaceUnit, rooms, isLuxury, isNew, isNewConstruction, photos[], creationDate, lastModified, unitsAvailable, description, descriptionCaption, reference, features[]}`, `detail.location.{region, zipcode, street, latitude, longitude}`, `detail.location.province.{id, name}`, `detail.location.municipality.{id, name}`, `detail.location.macrozone.{id, name}`, `detail.location.microzone.{id, name}`, `detail.agency.{id, name, type, logo, phones[]}`, `detail.mainData.{Tipologia, Contratto, Stato, Unità, Data inizio e fine lavori, Superficie, Giardino, Piani edificio, Accesso disabili, Riscaldamento, Climatizzazione}`, `detail.energyClass.consumptions[].{icon, label, value, color, description}`, `detail.energyClass.features[].{type, value, label}`, `detail.newConstructionDetails.{workProgress, documents}`, `detail.referencePerson.{displayName, label, isPrivate, avatar, responseTime}`.

Full field list: `references/fields/immobiliare.md`.

### `/details/byurl`

Same full detail, resolved from an immobiliare.it listing URL.

- `url` (required): An immobiliare.it listing URL, e.g. https://www.immobiliare.it/annunci/116128813/. e.g. `https://www.immobiliare.it/annunci/116128813/`

Answer fields seen in live calls (11 Dec 2026), first 70 of 71: `message`, `source`, `detail.{id, uuid, url, title, contract, category, propertyType, price, priceFormatted, currency, surface, surfaceUnit, rooms, isLuxury, isNew, isNewConstruction, photos[], creationDate, lastModified, unitsAvailable, description, descriptionCaption, reference, features[]}`, `detail.location.{region, zipcode, street, latitude, longitude}`, `detail.location.province.{id, name}`, `detail.location.municipality.{id, name}`, `detail.location.macrozone.{id, name}`, `detail.location.microzone.{id, name}`, `detail.agency.{id, name, type, logo, phones[]}`, `detail.mainData.{Tipologia, Contratto, Stato, Unità, Data inizio e fine lavori, Superficie, Giardino, Piani edificio, Accesso disabili, Riscaldamento, Climatizzazione}`, `detail.energyClass.consumptions[].{icon, label, value, color, description}`, `detail.energyClass.features[].{type, value, label}`, `detail.newConstructionDetails.{workProgress, documents}`, `detail.referencePerson.{displayName, label, isPrivate, avatar, responseTime}`.

Full field list: `references/fields/immobiliare.md`.

## Search

### `/autocomplete`

Location typeahead. Resolves free text to comune / province / region / zone ids you can feed into /search/bylocation.

- `query` (required): Partial location text to resolve. Example: Mil or Milano. e.g. `Milano`
- `limit`: Maximum number of suggestions to return. Default: 20. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{id, type, label}`, `searchResults[].parents[].{id, type, label}`.

### `/search/bylocation`

Search listings by free-text location (city, province, region or zone), or pass comuneId/provinceCode/regionId directly.

- `location` (required): Free-text location, resolved to a place automatically. Accepts a city, province, region or zone — e.g. Milano, Roma, Firenze. - Or pass an explicit id instead: comuneId, provinceCode, or regionId. e.g. `Milano`
- `page`: 1-based page number. Immobiliare serves 20 listings per page upstream. Default: 1. e.g. `1`
- `resultCount`: Listings to return per page, 1–20 (upstream page size is fixed at 20). Default: 20. e.g. `20`
- `searchType`: one of `For_Sale`, `For_Rent`. Contract type. Default: For_Sale. - For_Sale — vendita - For_Rent — affitto
- `propertyCategory`: one of `residential`, `rooms`, `buildings`, `garage`, `offices`, `land`, `industrial`, `shops`. Top-level property category. Default: residential. - residential — homes (case) - rooms — shared rooms - buildings — whole buildings - garage — garages / parking - offices — offices - land — land / plots - industrial —
- `propertyType`: one of `apartment`, `villa`, `townhouse`, `detached`, `loft`, `penthouse`, `farmhouse`. Residential typology (applies when propertyCategory = residential). For multiple, separate with a comma. Leave empty for all types. - Values: apartment, villa, townhouse, detached, loft, penthouse, farmhouse
- `priceRange`: Price in EUR (€). Possible Inputs: - For Minimum Price: min:200000 - For Maximum Price: max:500000 - For a Price Range: min:200000, max:500000
- `surfaceRange`: Surface area in m². Possible Inputs: - For Minimum Surface: min:80 - For Maximum Surface: max:150 - For a Surface Range: min:80, max:150
- `roomsRange`: Number of rooms (locali). Possible Inputs: - For Minimum Rooms: min:3 - For Maximum Rooms: max:5 - For a Rooms Range: min:3, max:5
- `bathrooms`: Minimum number of bathrooms. Upstream buckets to 1–4 (e.g. 4 means 4+). Example: 2
- `condition`: one of `new`, `excellent`, `good`, `to_renovate`. Property state / condition. Leave empty for any. - new — newly built - excellent — excellent / renovated - good — good condition - to_renovate — needs renovation
- `features`: Amenities filter. For multiple, separate with a comma. Leave empty for any. - Values: balcony, terrace, garden, elevator, garage, pool, cellar, furnished
- `excludeAuctions`: Set to true to exclude auction (asta) listings. Default: false (auctions included)
- `sortOrder`: one of `relevance`, `Price_Low_to_High`, `Price_High_to_Low`, `Newest`, `surface_largest`. Result ordering. Default: relevance. - relevance — Immobiliare's default ordering - Price_Low_to_High - Price_High_to_Low - Newest — most recently listed - surface_largest — largest surface first

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchName`, `searchResults[].{id, uuid, url, title, contract, category, propertyType, price, priceFormatted, currency, surface, surfaceUnit, rooms, isLuxury, isNew, isNewConstruction, photos[], creationDate, lastModified, unitsAvailable}`, `searchResults[].location.{region, zipcode, street, latitude, longitude}`, `searchResults[].location.province.{id, name}`, `searchResults[].location.municipality.{id, name}`, `searchResults[].location.macrozone.{id, name}`, `searchResults[].location.microzone.{id, name}`, `searchResults[].agency.{id, name, type, logo, phones[]}`.

### `/search/byurl`

Search by pasting an immobiliare.it results URL; its location, contract and filters are applied automatically.

- `url` (required): An immobiliare.it search-results URL. Example: https://www.immobiliare.it/vendita-case/milano/. e.g. `https://www.immobiliare.it/vendita-case/milano/`
- `page`: 1-based page number (20 listings per page upstream). Default: 1. e.g. `1`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchName`, `searchResults[].{id, uuid, url, title, contract, category, propertyType, price, priceFormatted, currency, surface, surfaceUnit, rooms, isLuxury, isNew, isNewConstruction, photos[], creationDate, lastModified, unitsAvailable}`, `searchResults[].location.{region, zipcode, street, latitude, longitude}`, `searchResults[].location.province.{id, name}`, `searchResults[].location.municipality.{id, name}`, `searchResults[].location.macrozone.{id, name}`, `searchResults[].location.microzone.{id, name}`, `searchResults[].agency.{id, name, type, logo, phones[]}`.

## Locations & Agencies

### `/agent/search`

Real-estate agencies operating in a municipality. Pass a comune id or free-text location.

- `location` (required): City / comune to find agencies in, e.g. Milano. A comune id is also accepted. e.g. `Milano`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{id, uuid, name, url, logo, isConstructor}`, `searchResults[].location.{region, province, municipality, macrozone, microzone, zipcode, street, latitude, longitude}`.

### `/agent/details`

Full profile for one agency by its agency id.

- `id` (required): Numeric agency id, from /agent/search or a listing's agency.id. Example: 439495. e.g. `439495`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, uuid, name, type, url, webUrl, externalUrl, logo, phones[], listingsCount, soldCount, isConstructor}`, `detail.location.{region, macrozone, microzone, zipcode, street, latitude, longitude}`, `detail.location.province.{id, name}`, `detail.location.municipality.{id, name}`.

### `/agent/listings`

Active listings published by an agency.

- `id` (required): Numeric agency id. Example: 439495. e.g. `439495`
- `page`: 1-based page number. Default: 1. e.g. `1`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, uuid, url, title, contract, category, propertyType, price, priceFormatted, currency, surface, surfaceUnit, rooms, isLuxury, isNew, isNewConstruction, photos[], creationDate, lastModified, unitsAvailable}`, `searchResults[].location.{region, zipcode, street, latitude, longitude}`, `searchResults[].location.province.{id, name}`, `searchResults[].location.municipality.{id, name}`, `searchResults[].location.macrozone.{id, name}`, `searchResults[].location.microzone.{id, name}`, `searchResults[].agency.{id, name, type, logo, phones[]}`.
