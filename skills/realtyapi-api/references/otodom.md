# Otodom (`otodom.realtyapi.io`)

Data from otodom.pl. Region: Poland. 8 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py otodom <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Get the full listing for an otodom.pl numeric id: price, area, rooms, characteristics, description, photos, and agency/owner contacts. Ids come from any search result.

- `id` (required): otodom.pl numeric listing id (the id field from a search result). Note: listings expire when sold/removed, so an old id may 404. e.g. `68104795`

Answer fields seen in live calls (11 Dec 2026), first 70 of 83: `message`, `source`, `detail.{id, title, slug, url, description, advertType, advertiserType, market, status, createdAt, modifiedAt, agency}`, `detail.price.{value, currency, label}`, `detail.characteristics.price.{value, label, currency}`, `detail.characteristics.price_per_m.{value, label, currency}`, `detail.characteristics.m.{value, label, currency}`, `detail.characteristics.market.{value, label, currency}`, `detail.characteristics.building_type.{value, label, currency}`, `detail.characteristics.floor_no.{value, label, currency}`, `detail.characteristics.construction_status.{value, label, currency}`, `detail.characteristics.building_ownership.{value, label, currency}`, `detail.characteristics.rooms_num.{value, label, currency}`, `detail.characteristics.build_year.{value, label, currency}`, `detail.characteristics.building_floors_num.{value, label, currency}`, `detail.characteristics.free_from.{value, label, currency}`, `detail.topInformation[].{label, values[], unit}`, `detail.additionalInformation[].{label, values[], unit}`, `detail.location.{latitude, longitude, street, district, city, county, province, postalCode}`, `detail.owner.name`, `detail.owner.contacts[].{name, phone}`.

Full field list: `references/fields/otodom.md`.

### `/details/byurl`

Get the full listing for an otodom.pl offer URL (/pl/oferta/<slug>). Same rich response as /details/byid.

- `url` (required): An otodom.pl listing URL, e.g. https://www.otodom.pl/pl/oferta/<slug>. Note: listings expire when sold/removed. e.g. `https://www.otodom.pl/pl/oferta/mieszkanie-2-pokojowe-z-balkonem-na-mokotowie-nowe-do-wykonczenia-ID4BLar`

Answer fields seen in live calls (11 Dec 2026), first 70 of 83: `message`, `source`, `detail.{id, title, slug, url, description, advertType, advertiserType, market, status, createdAt, modifiedAt, agency}`, `detail.price.{value, currency, label}`, `detail.characteristics.price.{value, label, currency}`, `detail.characteristics.price_per_m.{value, label, currency}`, `detail.characteristics.m.{value, label, currency}`, `detail.characteristics.market.{value, label, currency}`, `detail.characteristics.building_type.{value, label, currency}`, `detail.characteristics.floor_no.{value, label, currency}`, `detail.characteristics.construction_status.{value, label, currency}`, `detail.characteristics.building_ownership.{value, label, currency}`, `detail.characteristics.rooms_num.{value, label, currency}`, `detail.characteristics.build_year.{value, label, currency}`, `detail.characteristics.building_floors_num.{value, label, currency}`, `detail.characteristics.free_from.{value, label, currency}`, `detail.topInformation[].{label, values[], unit}`, `detail.additionalInformation[].{label, values[], unit}`, `detail.location.{latitude, longitude, street, district, city, county, province, postalCode}`, `detail.owner.name`, `detail.owner.contacts[].{name, phone}`.

Full field list: `references/fields/otodom.md`.

## Search Otodom

### `/search/bylocation`

Search otodom.pl listings by free-text location with the full filter set (price, area, rooms, type, and more). Accepts a city, district, region, address, or an otodom domainId path.

- `location` (required): Free-text location: city, district, region, or address (e.g. Warszawa, Kraków, Mokotów Warszawa). Resolved to an otodom area; you can also pass an otodom domainId path like mazowieckie/warszawa/warszawa/warszawa. e.g. `Warszawa`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Listings per page (1-72). Default: 20. e.g. `20`
- `sortOrder`: one of `Relevance`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Per_Meter_Low`, `Area_Large_to_Small`. Result ordering. Default: Relevance
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. (otodom.pl has no sold-listings dataset, so Sold is not offered.)
- `propertyType`: one of `Flat`, `House`, `Land`, `Commercial`, `Warehouse`, `Garage`, `Room`, `Investment`. Property category (single-select). Default: Flat
- `market`: one of `All`, `Primary`, `Secondary`. Market segment. Primary = new from developers, Secondary = resale. Default: All
- `ownerType`: one of `All`, `Agency`, `Private`, `Developer`. Who posted the listing. Default: All
- `priceRange`: Total price as a min:X,max:Y string (PLN). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `areaRange`: Usable floor area as a min:X,max:Y string (m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `pricePerMeterRange`: Price per square metre as a min:X,max:Y string (PLN/m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `plotAreaRange`: Land / plot area as a min:X,max:Y string (m² — for houses & land). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `roomsRange`: Number of rooms as a min:X,max:Y string (1-10; 10 = 10+). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `yearBuiltRange`: Year built as a min:X,max:Y string (e.g. min:2000,max:2024). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `buildingType`: Building type, comma-separated for multiple. Values: block, tenement, house, infill, ribbon, apartment, loft
- `floors`: Floor the unit sits on, comma-separated for multiple. Values: cellar, ground, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, above_ten, garret
- `buildingMaterial`: Construction material, comma-separated. Common values: brick, concrete, breezeblock, cellular_concrete, reinforced_concrete, silikat, wood, other
- `heating`: Heating type, comma-separated. Common values: urban, gas, electrical, boiler_room, tiled_stove, heat_pump, other
- `extras`: Listing features/amenities, comma-separated. Common values: balcony, terrace, garden, garage, basement, separate_kitchen, air_conditioning, two_storey, lift, usable_room
- `media`: Available media/utilities, comma-separated. Common values: internet, cable_tv, phone
- `daysSinceCreated`: Only listings added within the last N days (e.g. 1, 3, 7, 14)
- `hasPhotos`: Set to true to return only listings that have photos
- `hasVideo`: Set to true to return only listings that have a video
- `has3DView`: Set to true to return only listings with a 3D walkaround
- `openDay`: Set to true to return only listings with an open day
- `exclusiveOffer`: Set to true to return only exclusive offers

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/autocomplete`

Location type-ahead for Polish cities, districts, streets, and regions. Returns suggestions with names and coordinates to feed into /search/bylocation.

- `input` (required): Partial location text to autocomplete (e.g. Warsz, Kraków, Mokotów). e.g. `Warszawa`
- `limit`: Maximum number of suggestions to return (1-50). Default: 10. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, type, latitude, longitude, cityId, regionId}`.

### `/search/byzip`

Search otodom.pl listings near a Polish postal code, with the full filter set. Postal resolution is approximate (otodom indexes codes loosely).

- `zipCode` (required): Polish postal code, format NN-NNN (e.g. 01-001). Resolved via otodom's location lookup; matching is approximate, so nearby results may be returned. Default: 01-001 (Żoliborz, Warszawa). e.g. `01-001`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Listings per page (1-72). Default: 20. e.g. `20`
- `sortOrder`: one of `Relevance`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Per_Meter_Low`, `Area_Large_to_Small`. Result ordering. Default: Relevance
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. (otodom.pl has no sold-listings dataset, so Sold is not offered.)
- `propertyType`: one of `Flat`, `House`, `Land`, `Commercial`, `Warehouse`, `Garage`, `Room`, `Investment`. Property category (single-select). Default: Flat
- `market`: one of `All`, `Primary`, `Secondary`. Market segment. Primary = new from developers, Secondary = resale. Default: All
- `ownerType`: one of `All`, `Agency`, `Private`, `Developer`. Who posted the listing. Default: All
- `priceRange`: Total price as a min:X,max:Y string (PLN). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `areaRange`: Usable floor area as a min:X,max:Y string (m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `pricePerMeterRange`: Price per square metre as a min:X,max:Y string (PLN/m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `plotAreaRange`: Land / plot area as a min:X,max:Y string (m² — for houses & land). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `roomsRange`: Number of rooms as a min:X,max:Y string (1-10; 10 = 10+). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `yearBuiltRange`: Year built as a min:X,max:Y string (e.g. min:2000,max:2024). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `buildingType`: Building type, comma-separated for multiple. Values: block, tenement, house, infill, ribbon, apartment, loft
- `floors`: Floor the unit sits on, comma-separated for multiple. Values: cellar, ground, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, above_ten, garret
- `buildingMaterial`: Construction material, comma-separated. Common values: brick, concrete, breezeblock, cellular_concrete, reinforced_concrete, silikat, wood, other
- `heating`: Heating type, comma-separated. Common values: urban, gas, electrical, boiler_room, tiled_stove, heat_pump, other
- `extras`: Listing features/amenities, comma-separated. Common values: balcony, terrace, garden, garage, basement, separate_kitchen, air_conditioning, two_storey, lift, usable_room
- `media`: Available media/utilities, comma-separated. Common values: internet, cable_tv, phone
- `daysSinceCreated`: Only listings added within the last N days (e.g. 1, 3, 7, 14)
- `hasPhotos`: Set to true to return only listings that have photos
- `hasVideo`: Set to true to return only listings that have a video
- `has3DView`: Set to true to return only listings with a 3D walkaround
- `openDay`: Set to true to return only listings with an open day
- `exclusiveOffer`: Set to true to return only exclusive offers

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, rentPrice, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/search/bycoordinates`

Search otodom.pl listings within a radius (km) of a latitude/longitude point, with the full filter set.

- `latitude` (required): Centre latitude (WGS84). Default: 52.2297 (Warszawa). e.g. `52.2297`
- `longitude` (required): Centre longitude (WGS84). Default: 21.0122 (Warszawa). e.g. `21.0122`
- `radius`: Search radius in kilometres around the point. Default: 2. e.g. `2`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Listings per page (1-72). Default: 20. e.g. `20`
- `sortOrder`: one of `Relevance`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Per_Meter_Low`, `Area_Large_to_Small`. Result ordering. Default: Relevance
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. (otodom.pl has no sold-listings dataset, so Sold is not offered.)
- `propertyType`: one of `Flat`, `House`, `Land`, `Commercial`, `Warehouse`, `Garage`, `Room`, `Investment`. Property category (single-select). Default: Flat
- `market`: one of `All`, `Primary`, `Secondary`. Market segment. Primary = new from developers, Secondary = resale. Default: All
- `ownerType`: one of `All`, `Agency`, `Private`, `Developer`. Who posted the listing. Default: All
- `priceRange`: Total price as a min:X,max:Y string (PLN). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `areaRange`: Usable floor area as a min:X,max:Y string (m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `pricePerMeterRange`: Price per square metre as a min:X,max:Y string (PLN/m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `plotAreaRange`: Land / plot area as a min:X,max:Y string (m² — for houses & land). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `roomsRange`: Number of rooms as a min:X,max:Y string (1-10; 10 = 10+). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `yearBuiltRange`: Year built as a min:X,max:Y string (e.g. min:2000,max:2024). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `buildingType`: Building type, comma-separated for multiple. Values: block, tenement, house, infill, ribbon, apartment, loft
- `floors`: Floor the unit sits on, comma-separated for multiple. Values: cellar, ground, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, above_ten, garret
- `buildingMaterial`: Construction material, comma-separated. Common values: brick, concrete, breezeblock, cellular_concrete, reinforced_concrete, silikat, wood, other
- `heating`: Heating type, comma-separated. Common values: urban, gas, electrical, boiler_room, tiled_stove, heat_pump, other
- `extras`: Listing features/amenities, comma-separated. Common values: balcony, terrace, garden, garage, basement, separate_kitchen, air_conditioning, two_storey, lift, usable_room
- `media`: Available media/utilities, comma-separated. Common values: internet, cable_tv, phone
- `daysSinceCreated`: Only listings added within the last N days (e.g. 1, 3, 7, 14)
- `hasPhotos`: Set to true to return only listings that have photos
- `hasVideo`: Set to true to return only listings that have a video
- `has3DView`: Set to true to return only listings with a 3D walkaround
- `openDay`: Set to true to return only listings with an open day
- `exclusiveOffer`: Set to true to return only exclusive offers

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/search/bypolygon`

Search otodom.pl listings inside an arbitrary map polygon, with the full filter set. Pass the ring as lon lat,... or a GeoJSON coordinate list.

- `polygon` (required): Polygon ring as lon lat,lon lat,... (longitude first, GeoJSON convention) or a JSON [[lon,lat],...] list. The ring is auto-closed. e.g. `20.9 52.16,21.12 52.16,21.12 52.32,20.9 52.32,20.9 52.16`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Listings per page (1-72). Default: 20. e.g. `20`
- `sortOrder`: one of `Relevance`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Price_Per_Meter_Low`, `Area_Large_to_Small`. Result ordering. Default: Relevance
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. (otodom.pl has no sold-listings dataset, so Sold is not offered.)
- `propertyType`: one of `Flat`, `House`, `Land`, `Commercial`, `Warehouse`, `Garage`, `Room`, `Investment`. Property category (single-select). Default: Flat
- `market`: one of `All`, `Primary`, `Secondary`. Market segment. Primary = new from developers, Secondary = resale. Default: All
- `ownerType`: one of `All`, `Agency`, `Private`, `Developer`. Who posted the listing. Default: All
- `priceRange`: Total price as a min:X,max:Y string (PLN). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `areaRange`: Usable floor area as a min:X,max:Y string (m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `pricePerMeterRange`: Price per square metre as a min:X,max:Y string (PLN/m²). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `plotAreaRange`: Land / plot area as a min:X,max:Y string (m² — for houses & land). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `roomsRange`: Number of rooms as a min:X,max:Y string (1-10; 10 = 10+). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `yearBuiltRange`: Year built as a min:X,max:Y string (e.g. min:2000,max:2024). Use one or both halves: - For Minimum: min:X - For Maximum: max:Y - For a Range: min:X,max:Y
- `buildingType`: Building type, comma-separated for multiple. Values: block, tenement, house, infill, ribbon, apartment, loft
- `floors`: Floor the unit sits on, comma-separated for multiple. Values: cellar, ground, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, above_ten, garret
- `buildingMaterial`: Construction material, comma-separated. Common values: brick, concrete, breezeblock, cellular_concrete, reinforced_concrete, silikat, wood, other
- `heating`: Heating type, comma-separated. Common values: urban, gas, electrical, boiler_room, tiled_stove, heat_pump, other
- `extras`: Listing features/amenities, comma-separated. Common values: balcony, terrace, garden, garage, basement, separate_kitchen, air_conditioning, two_storey, lift, usable_room
- `media`: Available media/utilities, comma-separated. Common values: internet, cable_tv, phone
- `daysSinceCreated`: Only listings added within the last N days (e.g. 1, 3, 7, 14)
- `hasPhotos`: Set to true to return only listings that have photos
- `hasVideo`: Set to true to return only listings that have a video
- `has3DView`: Set to true to return only listings with a 3D walkaround
- `openDay`: Set to true to return only listings with an open day
- `exclusiveOffer`: Set to true to return only exclusive offers

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/search/byurl`

Paste an otodom.pl search-results URL and get the same listings back. Transaction, property type, location, and all filters are parsed from the URL.

- `url` (required): An otodom.pl /pl/wyniki/... (or /pl/oferty/...) search URL, including its query-string filters. e.g. `https://www.otodom.pl/pl/wyniki/sprzedaz/mieszkanie/mazowieckie/warszawa/warszawa/warszawa`
- `page`: Override the page number from the URL (1-based). Default: 1. e.g. `1`
- `resultCount`: Override listings per page (1-72). Default: 20. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.
