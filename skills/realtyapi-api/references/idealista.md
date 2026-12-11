# Idealista (`idealista.realtyapi.io`)

Data from idealista.com. Region: Spain, Italy, Portugal. 11 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py idealista <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Get full Idealista property details by propertyCode — the digit-only id you find on every listing URL (idealista.com/inmueble/<propertyCode>/). Returns price, currency, address (when shown), photos, agent / agency contact, energy certification, more-characteristics block, year of construction, community costs, lift,...

- `propertyCode` (required): Idealista property id (digits only, e.g. 106387165). Aliases accepted: propertyId, adId, id. e.g. `106387165`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `locale`: Response locale for description translations. Default: en. Common: en, es, it, pt, fr, de. e.g. `en`

Answer fields seen in live calls (11 Dec 2026), first 70 of 90: `message`, `source`, `detail.{adid, url, operation, propertyType, homeType, state, price, title, description, size, rooms, bathrooms, floor, lift, newDevelopment, newConstruction, yearOfConstruction, communityCosts, features, photos[], multimediaTags[], publicationDate, publishedSince, visibility, favouriteInfo, highlights, uiInfo}`, `detail.priceInfo.{amount, currencySuffix}`, `detail.translatedTexts.{floorNumberDescription, layoutDescription}`, `detail.translatedTexts.characteristicsDescriptions[].{key, title}`, `detail.address.{latitude, longitude, hasHiddenAddress, buildingName, administrativeAreaLevel4, administrativeAreaLevel3, administrativeAreaLevel2, administrativeAreaLevel1, locationName}`, `detail.moreCharacteristics.{communityCosts, roomNumber, bathNumber, isAuction, exterior, housingFurnitures, agencyIsABank, energyPerformance, isPenthouse, energyCertificationType, swimmingPool, flatLocation, modificationDate, constructedArea, lift, garden, boxroom, floor, status}`, `detail.energyCertification.title`, `detail.energyCertification.energyConsumption.{prefix, value}`, `detail.energyCertification.emissions.{prefix, value}`, `detail.tags[].name`, `detail.lastUpdated.value`.

Full field list: `references/fields/idealista.md`.

### `/details/byurl`

Get full property details from any Idealista listing URL — Spain /inmueble/<id>/, Italy /immobile/<id>/, Portugal /imovel/<id>/, plus new-development URLs /obra-nueva/<id>/. The country is auto-detected from the host (idealista.com/.es → Spain, .it → Italy, .pt → Portugal); the same fields are returned as...

- `url` (required): Full Idealista listing URL. Examples: - https://www.idealista.com/inmueble/106387165/ - https://www.idealista.it/immobile/<id>/ - https://www.idealista.pt/imovel/<id>/. e.g. `https://www.idealista.com/inmueble/106387165/`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. Auto-detected from the URL host (.com/.es → es, .it → it, .pt → pt); pass to override. Values: es / it / pt
- `locale`: Response locale for description translations. Default: en. Common: en, es, it, pt, fr, de. e.g. `en`

Answer fields seen in live calls (11 Dec 2026), first 70 of 90: `message`, `source`, `detail.{adid, url, operation, propertyType, homeType, state, price, title, description, size, rooms, bathrooms, floor, lift, newDevelopment, newConstruction, yearOfConstruction, communityCosts, features, photos[], multimediaTags[], publicationDate, publishedSince, visibility, favouriteInfo, highlights, uiInfo}`, `detail.priceInfo.{amount, currencySuffix}`, `detail.translatedTexts.{floorNumberDescription, layoutDescription}`, `detail.translatedTexts.characteristicsDescriptions[].{key, title}`, `detail.address.{latitude, longitude, hasHiddenAddress, buildingName, administrativeAreaLevel4, administrativeAreaLevel3, administrativeAreaLevel2, administrativeAreaLevel1, locationName}`, `detail.moreCharacteristics.{communityCosts, roomNumber, bathNumber, isAuction, exterior, housingFurnitures, agencyIsABank, energyPerformance, isPenthouse, energyCertificationType, swimmingPool, flatLocation, modificationDate, constructedArea, lift, garden, boxroom, floor, status}`, `detail.energyCertification.title`, `detail.energyCertification.energyConsumption.{prefix, value}`, `detail.energyCertification.emissions.{prefix, value}`, `detail.tags[].name`, `detail.lastUpdated.value`.

Full field list: `references/fields/idealista.md`.

## Search Idealista

### `/autocomplete`

Idealista location typeahead. Returns matching cities, provinces, districts, neighborhoods, metro stops and addresses with their locationId (e.g. 0-EU-ES-28-07-001-079 = Madrid municipality), parent breadcrumbs and result-count hints. Use the returned locationId as input to /search/bylocation for an exact-area search.

- `input` (required): Search query — city, neighborhood, postcode, address, station, or any free text. Aliases accepted: prefix, query, term. e.g. `Madrid`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `searchType`: one of `For_Sale`, `For_Rent`, `For_Share`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — long-term rentals - For_Share — room-share / shared-flat listings
- `propertyType`: Property type filter. Same vocabulary as on /search/bylocation. Default: homes. e.g. `homes`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{name, locationId, type, subTypeText, total, divisible, suggestedLocationId, latitude, longitude, polygon}`.

### `/search/bylocation`

Search Idealista listings by free-text city / neighborhood / district name. The query is resolved through /autocomplete to a locationId and the search runs against that. If you already have a locationId from a prior /autocomplete call, pass it directly via the locationId parameter to skip the resolution step. Supports...

- `location` (required): Free-text location: city, neighborhood, district, postcode, station. Required unless locationId is provided. Examples: Madrid, Barcelona, Roma, Lisboa, Salamanca, Madrid. e.g. `Madrid`
- `locationId`: Idealista locationId from /autocomplete (e.g. 0-EU-ES-28-07-001-079 for the Madrid municipality). When set, bypasses the free-text resolution step
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Idealista hard-caps at 50 per page. e.g. `30`
- `sortOrder`: one of `Default`, `Price_Low_to_High`, `Price_High_to_Low`, `Newest`, `Oldest`, `Size_High_to_Low`, `Size_Low_to_High`. Sort order for the result list. Default: Default (Idealista's relevance ranking). - Default — relevance / weighted ranking - Price_Low_to_High - Price_High_to_Low - Newest — most recently published first - Oldest —
- `searchType`: one of `For_Sale`, `For_Rent`, `For_Share`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — long-term rentals - For_Share — room-share / shared-flat listings
- `propertyType`: Comma-separated property types. Default: homes. Top-level: Home, Office, Garage, Land, Storage, Premise, Building, NewDevelopment. For homes you can narrow with a sub-type: flat, chalet, duplex, penthouse, studio,. e.g. `homes`
- `priceRange`: Price range in EUR. Possible Inputs: - For Minimum: min:200000 - For Maximum: max:800000 - For a Range: min:200000,max:800000
- `sizeRange`: Living area range in m² (square metres). Possible Inputs: - For Minimum: min:60 - For Maximum: max:200 - For a Range: min:60,max:200
- `bedrooms`: Bedroom counts as a CSV. Idealista codes: 0 = studio, 1, 2, 3, 4 = 4+. Example: 2,3 (2 or 3 bedroom)
- `ownerType`: one of `private`, `professional`, `bank`. Filter by who is publishing the ad
- `micrositeShortName`: Restrict results to a single agency / professional micro-site. Use the agency's micrositeShortName from any listing's contact.micrositeShortName field
- `elevator`: Set to true to return only listings with a lift / elevator
- `garage`: Set to true to return only listings with a garage / parking space
- `garden`: Set to true to return only listings with a garden
- `swimmingPool`: Set to true to return only listings with a swimming pool
- `terrace`: Set to true to return only listings with a terrace
- `airConditioning`: Set to true to return only listings with air conditioning
- `furnishedKitchen`: Set to true to return only listings with a furnished / equipped kitchen
- `exterior`: Set to true to return only listings facing outwards (street-facing rather than interior patio)
- `luxury`: Set to true to return only premium / luxury listings (Idealista's own classification)
- `auction`: Filter auction-format listings (typically bank-repossessed). true = only auction listings, false = exclude auction listings. Omit to include both
- `accessible`: Set to true to return only listings flagged as wheelchair-accessible
- `seaViews`: Set to true to return only listings with sea views
- `petsAllowed`: Rentals only — true to return only listings where the landlord allows pets
- `virtualTour`: Set to true to return only listings with a 3D / virtual tour
- `hasPlan`: Set to true to return only listings with a floor plan attached
- `newDevelopment`: Set to true to return only new-construction / off-plan developments
- `storeRoom`: Set to true to return only listings with a store room / trastero
- `builtinWardrobes`: Set to true to return only listings with built-in wardrobes
- `independentHotWater`: Set to true to return only listings with independent (per-unit) hot-water systems
- `onlyFlats`: Set to true to restrict to flats / apartments only (excludes houses, duplexes, etc.)
- `showRuledOuts`: Set to true to include listings the user has previously hidden / ruled out
- `freeText`: Free-text amenity keywords matched against the listing description (Spanish/Italian/Portuguese). Example: piscina,terraza
- `fromDate`: Short-term-rental check-in date (yyyy-MM-dd). Pair with toDate
- `toDate`: Short-term-rental check-out date (yyyy-MM-dd)
- `guests`: Short-term-rental guest count
- `floorHeights`: Filter by floor — CSV of Idealista floor codes. Examples: topFloor, intermediateFloor, groundFloor,bajoExterior
- `preservations`: Property condition CSV. Allowed: good, almost_new, newly_built, needs_renovation, to_restore
- `locale`: Response locale for description translations. Default: en. Common: en, es, it, pt, fr, de. e.g. `en`
- `promotionId`: Restrict results to a specific Idealista promotion (typically a new-construction development project). Pulled from a listing's promotionId field; pair with parentPromotionId if you have only the parent campaign id
- `parentPromotionId`: Restrict results to a parent promotion (umbrella campaign covering multiple sub-promotions)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/byzip`

Search Idealista listings by postal code (Spain / Italy / Portugal). The ZIP is resolved through /autocomplete to find the matching district locationId, then the same search pipeline as /search/bylocation is executed.

- `zipCode` (required): Postal code or city name to resolve. Spanish ZIPs are 5 digits (e.g. 28013 = Madrid centro). Aliases accepted: postalCode, postcode. e.g. `Madrid`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Idealista hard-caps at 50 per page. e.g. `30`
- `searchType`: one of `For_Sale`, `For_Rent`, `For_Share`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — long-term rentals - For_Share — room-share / shared-flat listings
- `propertyType`: Property type filter. Same vocabulary as on /search/bylocation. Default: homes. e.g. `homes`
- `priceRange`: Price range in EUR. Possible Inputs: - For Minimum: min:200000 - For Maximum: max:800000 - For a Range: min:200000,max:800000
- `sizeRange`: Living area range in m² (square metres). Possible Inputs: - For Minimum: min:60 - For Maximum: max:200 - For a Range: min:60,max:200
- `bedrooms`: Bedroom counts as a CSV. Idealista codes: 0 = studio, 1, 2, 3, 4 = 4+. Example: 2,3 (2 or 3 bedroom)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/bycoordinates`

Search Idealista listings inside a circular area defined by lat / lon + radius (km). The circle is converted to a bounding-box GeoJSON polygon and passed to Idealista's shape filter.

- `latitude` (required): Center latitude in decimal degrees. Example for Puerta del Sol, Madrid: 40.4168. e.g. `40.4168`
- `longitude` (required): Center longitude in decimal degrees. Example: -3.7038 (Madrid). e.g. `-3.7038`
- `radius`: Radius in kilometers. Default: 3. e.g. `3`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Idealista hard-caps at 50 per page. e.g. `30`
- `searchType`: one of `For_Sale`, `For_Rent`, `For_Share`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — long-term rentals - For_Share — room-share / shared-flat listings
- `propertyType`: Property type filter. Same vocabulary as on /search/bylocation. Default: homes. e.g. `homes`
- `priceRange`: Price range in EUR. Possible Inputs: - For Minimum: min:200000 - For Maximum: max:800000 - For a Range: min:200000,max:800000
- `sizeRange`: Living area range in m² (square metres). Possible Inputs: - For Minimum: min:60 - For Maximum: max:200 - For a Range: min:60,max:200
- `bedrooms`: Bedroom counts as a CSV. Idealista codes: 0 = studio, 1, 2, 3, 4 = 4+. Example: 2,3 (2 or 3 bedroom)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/bypolygon`

Search Idealista listings inside an arbitrary polygon — useful for hand-drawn map searches. Accepts either a 'lon lat,lon lat,...' string OR a JSON list of [lon, lat] pairs OR a complete GeoJSON {"type":"Polygon","coordinates":[...]}. Coordinates are GeoJSON-style [longitude, latitude].

- `polygon` (required): Polygon ring as lon lat,lon lat,... (closed loop optional) — or a JSON list [[lon,lat],...] / GeoJSON object. Coordinates are longitude first, then latitude (GeoJSON convention). The default covers central Madrid. e.g. `-3.72 40.40,-3.69 40.40,-3.69 40.43,-3.72 40.43,-3.72 40.40`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Idealista hard-caps at 50 per page. e.g. `30`
- `searchType`: one of `For_Sale`, `For_Rent`, `For_Share`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — long-term rentals - For_Share — room-share / shared-flat listings
- `propertyType`: Property type filter. Same vocabulary as on /search/bylocation. Default: homes. e.g. `homes`
- `priceRange`: Price range in EUR. Possible Inputs: - For Minimum: min:200000 - For Maximum: max:800000 - For a Range: min:200000,max:800000
- `sizeRange`: Living area range in m² (square metres). Possible Inputs: - For Minimum: min:60 - For Maximum: max:200 - For a Range: min:60,max:200
- `bedrooms`: Bedroom counts as a CSV. Idealista codes: 0 = studio, 1, 2, 3, 4 = 4+. Example: 2,3 (2 or 3 bedroom)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, labels, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/byurl`

Run the search that an Idealista search URL represents — paste any browser URL like https://www.idealista.com/en/venta-viviendas/madrid-madrid/ and the same listings come back. The URL is parsed via Idealista's shorturis/by-locations endpoint to extract the locationId + filters; country and operation...

- `url` (required): Idealista search URL (any country, any operation). Examples: - https://www.idealista.com/en/venta-viviendas/madrid-madrid/ - https://www.idealista.it/affitto-case/roma-roma/ -. e.g. `https://www.idealista.com/en/venta-viviendas/madrid-madrid/`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. Auto-detected from the URL host (.com/.es → es, .it → it, .pt → pt); pass to override. Values: es / it / pt
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Idealista hard-caps at 50 per page. e.g. `30`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/locations/sublocations`

Drill down from a parent locationId to its direct child zones (province → comarcas → municipalities → districts → neighborhoods). Useful for building a location-picker UI without hitting the typeahead. Example: locationId=0-EU-ES-28 (Madrid province) returns the comarcas inside it; pass any of those back to drill...

- `locationId` (required): Parent location id. Get one from /autocomplete. Aliases accepted: parentLocationId, parentId. e.g. `0-EU-ES-28`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `searchType`: one of `For_Sale`, `For_Rent`, `For_Share`. Scope sublocation result counts to listings active for sale, rent, or room-share. Default: For_Sale
- `propertyType`: Property category to scope counts to. Same vocabulary as /search/bylocation. Default: homes. e.g. `homes`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{name, locationId, type, subTypeText, total, divisible, suggestedLocationId, latitude, longitude, polygon}`.

## Agents

### `/agent/details`

Get a real-estate agency's full microsite profile by micrositeShortName — commercial name, contact info (phone, email, address, logo), website URL, default operation/typology, supported languages, total active listings, year active since. Find the micrositeShortName on any listing's contact.micrositeShortName field.

- `micrositeShortName` (required): Idealista agency slug (e.g. walterhauschamberi). Aliases accepted: shortName, agencyShortName, slug. e.g. `walterhauschamberi`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{shortName, commercialName, agencyWebUrl, activeSinceYear, defaultOperation, defaultTypology, languages[], totalListings, hasChatEnabled, micrositeLeadAllowed, commercialDataId, photos[]}`, `agent.contact.{name, phone, email, logoUrl, userType, agencyName}`, `agent.contact.address.{streetName, streetNumber, locationName, postalCode, latitude, longitude}`.

### `/agent/locations`

Get the geographies (provinces, municipalities, districts) where an agency has active listings, with per-location listing counts. Each result has name, locationId, level (province / municipality / district / neighborhood), and total.

- `micrositeShortName` (required): Idealista agency slug. Get one from any listing's contact.micrositeShortName. e.g. `walterhauschamberi`
- `country`: one of `es`, `it`, `pt`. Idealista country backend. es = Spain, it = Italy, pt = Portugal. Default: es
- `searchType`: one of `For_Sale`, `For_Rent`, `For_Share`. Scope locations to listings active for sale, rent, or room-share. Default: For_Sale
- `propertyType`: Property category to scope counts to. Same vocabulary as /search/bylocation. Default: homes. e.g. `homes`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{name, locationId, level, total, divisible}`.
