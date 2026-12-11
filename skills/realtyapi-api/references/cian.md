# Cian (`cian.realtyapi.io`)

Data from cian.ru. Region: Russia. 12 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py cian <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full listing detail by cian offer id — price, areas, rooms, building, metro, photos and agent/owner contacts. Deal type and property type are returned in the response, not taken as inputs.

- `id` (required): Cian offer id (the numeric tail of an offer URL). Aliases: offerId, cianId. e.g. `326123707`

### `/details/byurl`

Same full listing detail from a cian offer URL. The offer id, deal type, and category are parsed from the URL path.

- `url` (required): A cian offer URL of the form https://www.cian.ru/sale/flat/<id>/ — deal type and category are read from the path. e.g. `https://www.cian.ru/sale/flat/326123707/`

## Search Cian.ru

### `/search/bylocation`

Search listings by free-text location (city, district, metro, or street). The default vocabulary of filters (price, rooms, area, floor, material, sort…) applies here and on every other search endpoint.

- `location` (required): Free-text location: a city (Москва, Казань), district, metro station, or street. Cities resolve to a region; finer places resolve to a geo filter. e.g. `Москва`
- `searchType`: one of `For_Sale`, `For_Rent`. Deal type. For_Sale (default) or For_Rent. Cian has no Sold listings
- `propertyType`: one of `apartment`, `studio`, `room`, `newbuilding`, `secondary`, `house`, `townhouse`, `land`, `office`, `commercial`. Property kind (fuzzy-matched). Apartments: apartment, studio, room, newbuilding, secondary. Suburban: house, townhouse, land. Commercial: office, commercial. Default apartment
- `rooms`: Apartment room counts, comma-separated. Values 1–5, 6+, studio, free. Example: 1,2,studio
- `priceRange`: Price in RUB as a range string. For Minimum: min:5000000 · For Maximum: max:15000000 · For a Range: min:5000000,max:15000000
- `page`: 1-based page. Each page returns up to 28 listings (cian's fixed page size). Default 1
- `resultCount`: Listings to return from the page, 1–28. Default 28
- `totalAreaRange`: Total area in m² as a range string. For Minimum: min:40 · For Maximum: max:80 · For a Range: min:40,max:80
- `livingAreaRange`: Living area in m² as a range string. For Minimum: min:20 · For Maximum: max:50 · For a Range: min:20,max:50
- `kitchenAreaRange`: Kitchen area in m² as a range string. For Minimum: min:8 · For Maximum: max:20 · For a Range: min:8,max:20
- `floorRange`: Floor number as a range string. For Minimum: min:2 · For Maximum: max:15 · For a Range: min:2,max:15
- `yearBuiltRange`: Construction year as a range string. For Minimum: min:2000 · For Maximum: max:2024 · For a Range: min:2000,max:2024
- `buildingStatus`: one of `new`, `secondary`. Restrict apartments to new (newbuilding) or secondary (resale)
- `houseMaterial`: Building material, comma-separated: brick, monolith, panel, block, wood, stalin
- `notFirstFloor`: true excludes ground-floor listings
- `notLastFloor`: true excludes top-floor listings
- `withPhoto`: true returns only listings that have photos
- `sortOrder`: one of `Default`, `Price_Low_to_High`, `Price_per_sqm`, `Newest`, `Area`, `Metro_Distance`, `Street`. Result order. Default is cian's relevance

### `/search/byregionid`

Search listings within a cian numeric region id. Use /autocomplete to find region ids.

- `regionId` (required): Cian numeric region id (e.g. 1 = Moscow, 2 = Saint Petersburg). Discover ids via the /autocomplete endpoint. e.g. `1`
- `searchType`: one of `For_Sale`, `For_Rent`. Deal type. For_Sale (default) or For_Rent. Cian has no Sold listings
- `propertyType`: one of `apartment`, `studio`, `room`, `newbuilding`, `secondary`, `house`, `townhouse`, `land`, `office`, `commercial`. Property kind (fuzzy-matched). Apartments: apartment, studio, room, newbuilding, secondary. Suburban: house, townhouse, land. Commercial: office, commercial. Default apartment
- `rooms`: Apartment room counts, comma-separated. Values 1–5, 6+, studio, free. Example: 1,2,studio
- `priceRange`: Price in RUB as a range string. For Minimum: min:5000000 · For Maximum: max:15000000 · For a Range: min:5000000,max:15000000
- `page`: 1-based page. Each page returns up to 28 listings (cian's fixed page size). Default 1
- `resultCount`: Listings to return from the page, 1–28. Default 28
- `totalAreaRange`: Total area in m² as a range string. For Minimum: min:40 · For Maximum: max:80 · For a Range: min:40,max:80
- `livingAreaRange`: Living area in m² as a range string. For Minimum: min:20 · For Maximum: max:50 · For a Range: min:20,max:50
- `kitchenAreaRange`: Kitchen area in m² as a range string. For Minimum: min:8 · For Maximum: max:20 · For a Range: min:8,max:20
- `floorRange`: Floor number as a range string. For Minimum: min:2 · For Maximum: max:15 · For a Range: min:2,max:15
- `yearBuiltRange`: Construction year as a range string. For Minimum: min:2000 · For Maximum: max:2024 · For a Range: min:2000,max:2024
- `buildingStatus`: one of `new`, `secondary`. Restrict apartments to new (newbuilding) or secondary (resale)
- `houseMaterial`: Building material, comma-separated: brick, monolith, panel, block, wood, stalin
- `notFirstFloor`: true excludes ground-floor listings
- `notLastFloor`: true excludes top-floor listings
- `withPhoto`: true returns only listings that have photos
- `sortOrder`: one of `Default`, `Price_Low_to_High`, `Price_per_sqm`, `Newest`, `Area`, `Metro_Distance`, `Street`. Result order. Default is cian's relevance

### `/search/bycoordinates`

Search listings within a radius (km) of a latitude/longitude point. The area is searched as a bounding box.

- `latitude` (required): Center latitude. e.g. `55.75`
- `longitude` (required): Center longitude. e.g. `37.62`
- `radius`: Search radius in kilometres around the point. Default 2. e.g. `5`
- `searchType`: one of `For_Sale`, `For_Rent`. Deal type. For_Sale (default) or For_Rent. Cian has no Sold listings
- `propertyType`: one of `apartment`, `studio`, `room`, `newbuilding`, `secondary`, `house`, `townhouse`, `land`, `office`, `commercial`. Property kind (fuzzy-matched). Apartments: apartment, studio, room, newbuilding, secondary. Suburban: house, townhouse, land. Commercial: office, commercial. Default apartment
- `rooms`: Apartment room counts, comma-separated. Values 1–5, 6+, studio, free. Example: 1,2,studio
- `priceRange`: Price in RUB as a range string. For Minimum: min:5000000 · For Maximum: max:15000000 · For a Range: min:5000000,max:15000000
- `page`: 1-based page. Each page returns up to 28 listings (cian's fixed page size). Default 1
- `resultCount`: Listings to return from the page, 1–28. Default 28
- `totalAreaRange`: Total area in m² as a range string. For Minimum: min:40 · For Maximum: max:80 · For a Range: min:40,max:80
- `livingAreaRange`: Living area in m² as a range string. For Minimum: min:20 · For Maximum: max:50 · For a Range: min:20,max:50
- `kitchenAreaRange`: Kitchen area in m² as a range string. For Minimum: min:8 · For Maximum: max:20 · For a Range: min:8,max:20
- `floorRange`: Floor number as a range string. For Minimum: min:2 · For Maximum: max:15 · For a Range: min:2,max:15
- `yearBuiltRange`: Construction year as a range string. For Minimum: min:2000 · For Maximum: max:2024 · For a Range: min:2000,max:2024
- `buildingStatus`: one of `new`, `secondary`. Restrict apartments to new (newbuilding) or secondary (resale)
- `houseMaterial`: Building material, comma-separated: brick, monolith, panel, block, wood, stalin
- `notFirstFloor`: true excludes ground-floor listings
- `notLastFloor`: true excludes top-floor listings
- `withPhoto`: true returns only listings that have photos
- `sortOrder`: one of `Default`, `Price_Low_to_High`, `Price_per_sqm`, `Newest`, `Area`, `Metro_Distance`, `Street`. Result order. Default is cian's relevance

### `/search/bypolygon`

Search listings inside a polygon (searched as its bounding box). Supply the ring as lon lat,lon lat,....

- `polygon` (required): Polygon as lon lat,lon lat,... points. Searched as its bounding box. e.g. `37.5 55.7,37.7 55.7,37.7 55.8,37.5 55.8,37.5 55.7`
- `searchType`: one of `For_Sale`, `For_Rent`. Deal type. For_Sale (default) or For_Rent. Cian has no Sold listings
- `propertyType`: one of `apartment`, `studio`, `room`, `newbuilding`, `secondary`, `house`, `townhouse`, `land`, `office`, `commercial`. Property kind (fuzzy-matched). Apartments: apartment, studio, room, newbuilding, secondary. Suburban: house, townhouse, land. Commercial: office, commercial. Default apartment
- `rooms`: Apartment room counts, comma-separated. Values 1–5, 6+, studio, free. Example: 1,2,studio
- `priceRange`: Price in RUB as a range string. For Minimum: min:5000000 · For Maximum: max:15000000 · For a Range: min:5000000,max:15000000
- `page`: 1-based page. Each page returns up to 28 listings (cian's fixed page size). Default 1
- `resultCount`: Listings to return from the page, 1–28. Default 28
- `totalAreaRange`: Total area in m² as a range string. For Minimum: min:40 · For Maximum: max:80 · For a Range: min:40,max:80
- `livingAreaRange`: Living area in m² as a range string. For Minimum: min:20 · For Maximum: max:50 · For a Range: min:20,max:50
- `kitchenAreaRange`: Kitchen area in m² as a range string. For Minimum: min:8 · For Maximum: max:20 · For a Range: min:8,max:20
- `floorRange`: Floor number as a range string. For Minimum: min:2 · For Maximum: max:15 · For a Range: min:2,max:15
- `yearBuiltRange`: Construction year as a range string. For Minimum: min:2000 · For Maximum: max:2024 · For a Range: min:2000,max:2024
- `buildingStatus`: one of `new`, `secondary`. Restrict apartments to new (newbuilding) or secondary (resale)
- `houseMaterial`: Building material, comma-separated: brick, monolith, panel, block, wood, stalin
- `notFirstFloor`: true excludes ground-floor listings
- `notLastFloor`: true excludes top-floor listings
- `withPhoto`: true returns only listings that have photos
- `sortOrder`: one of `Default`, `Price_Low_to_High`, `Price_per_sqm`, `Newest`, `Area`, `Metro_Distance`, `Street`. Result order. Default is cian's relevance

### `/search/byurl`

Replay a cian.ru search URL — its query-string filters are parsed back into a live search.

- `url` (required): A cian.ru search URL — its filters (deal type, region, rooms, price, area…) are parsed and replayed. e.g. `https://www.cian.ru/cat.php?deal_type=sale&engine_version=2&offer_type=flat&region=1&room1=1&minprice=5000000`
- `page`: 1-based page. Each page returns up to 28 listings (cian's fixed page size). Default 1
- `resultCount`: Listings to return from the page, 1–28. Default 28

### `/autocomplete`

Resolve free text into cian geo objects (cities, districts, metro stations, streets) with their ids and region ids — feed these into /search/byregionid or /search/bylocation.

- `input` (required): Free text to resolve into cian geo objects (cities, districts, metro stations, streets). Alias: query. e.g. `Москва`
- `offerType`: one of `flat`, `suburban`, `commercial`. Bias suggestions to a category: flat, suburban, or commercial. Default flat
- `regionId`: Scope suggestions to a region id. Default -1 (search all of Russia)
- `limit`: Max suggestions to return. Default 15

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{id, type, regionId, name, fullName, address}`.

## Newbuildings & Similar

### `/newbuilding/byid`

Residential-complex (новостройка / ЖК) details by newbuilding id — class, completion year, materials, decoration and building count.

- `id` (required): Cian newbuilding id (the newbuilding.id field on any offer). e.g. `4652900`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, name, url, address, region, completionYear, status, class, materials[], totalArea, description, housesCount}`, `detail.decoration.formattedType`, `detail.ceilingHeightRange.{from, to}`, `detail.parking[].{type, levels}`, `detail.security[].{id, name}`, `detail.infrastructure[].{id, name}`, `detail.periods[].{queue, text}`, `detail.documents[].{url, name}`, `detail.videoUrls[].{url, type, previewUrl}`.

### `/similar/byid`

Listings cian considers comparable to a given offer. Pass the offer id; returns a compact list of similar properties.

- `id` (required): Cian offer id to find comparable listings for. Aliases: offerId, cianId. e.g. `330393692`
- `resultCount`: Similar listings to return, 1–50. Default 20

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[]`.

## Agents

### `/agent/details`

Public profile for a cian agent or agency by user id — name, company, regions, rating and listing count.

- `id` (required): Cian user id of the agent/agency (the agent.id field on any offer). e.g. `116011436`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, name, companyName, avatarUrl, email, isDeveloper, age, status, regions[], skills[], socialProfiles[], hasFairplay, hasRgrParticipation, reviewsCount, rating, offersCount}`, `agent.moderationInfo.{isUserIdentified, isUserIdentifiedByDocuments}`.

### `/agent/offers`

All active listings published by a cian agent or agency. Pass the agent's user id; paginate with page.

- `id` (required): Cian user id of the agent/agency (the agent.id field on any offer). e.g. `116011436`
- `page`: 1-based page. Each page returns up to 28 listings. Default 1
- `resultCount`: Listings to return from the page, 1–28. Default 28

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `group`, `total`, `nextPage`, `resultCount`, `searchResults[]`.
