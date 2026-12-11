# Realtor.ca (`realtorca.realtyapi.io`)

Data from realtor.ca. Region: Canada. 11 endpoints, all `GET`.

Credits: 2 per call on the endpoints marked below; 1 elsewhere.

Call: `python3 scripts/rapi.py realtorca <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byaddress` (2 credits)

Get full Realtor.ca property details by a Canadian address. The address is resolved to a propertyId internally via Realtor.ca's autocomplete, then disambiguated by city / province / postalCode when multiple matches come back. Returns the same rich detail shape as /details/byid: address, price, building, agent, photos,...

- `address` (required): Street address and city of a Canadian listing. Format: street city (no commas — Realtor.ca's autocomplete matches a single space-separated phrase) - Example 1: Yonge Street Toronto - Example 2: 36 - 384 Yonge Street. e.g. `Yonge Street Toronto`
- `city`: Optional city to disambiguate when multiple listings share the same street line. Example: Toronto
- `province`: Optional 2-letter province code to disambiguate. Send it here, not inside address. Examples: ON, BC, QC, AB, NS
- `postalCode`: Optional Canadian postal code to disambiguate. Send it here, not inside address. Examples: M8V0G3, M8V 0G3

Answer fields seen in live calls (11 Dec 2026), first 70 of 115: `message`, `source`, `detail.{id, mlsNumber, url, urlFr, publicRemarks, isNew, timeOnRealtor, insertedDateUTC, lastUpdated, tags[], price, priceUnformatted, type, ownershipType, transactionType, zoning, parking, parkingSpaceTotal, photos[], photoCount, history[], isPublicOffersListing, uploadedBy, uploadedByWebsite, openHouse}`, `detail.address.{full, longitude, latitude, permitShowAddress, postalCode, province}`, `detail.property.{amenitiesNearby, features, locationDescription, structure, taxAmount, utilitiesAvailable, utilityType, ownershipTypeGroupIds, parkingType, priceChangeTagDateUTC, priceChangeTimeOnRealtor, shortValue}`, `detail.building.{type, bedrooms, bathroomTotal, halfBaths, sizeInterior, sizeExterior, storiesTotal, constructedDate, amenities, age, appliances, basementDevelopment, basementType, room[]}`, `detail.building.floorAreaMeasurements[].{Area, Type, Source}`, `detail.photoSet[].{high, low}`, `detail.agents[].{name, title, languages, emails[]}`, `detail.agents[].organization.{name, address}`.

Full field list: `references/fields/realtorca.md`.

### `/details/byid` (2 credits)

Get full property details by Realtor.ca propertyId (numeric) or mlsNumber. The propertyId is the id field returned in any /search/ response. The mlsNumber (e.g. C12635200) is resolved to a propertyId server-side via autocomplete first. Either propertyId or mlsNumber is required — pass one or the other.

- `propertyId`: Realtor.ca property id (digits only). Example: 29188287. Either propertyId or mlsNumber is required. e.g. `29188287`
- `mlsNumber`: MLS reference number (e.g. C12635200, 10383333). Resolved to a propertyId server-side. Either propertyId or mlsNumber is required. MLS numbers are only unique within one real estate board. If two boards use the same

### `/details/byurl` (2 credits)

Get full property details from a Realtor.ca listing URL. Both English (/real-estate/<id>/<slug>) and French (/immobilier/<id>/<slug>) URL forms are supported. The propertyId is parsed out of the URL path and forwarded to /details/byid.

- `url` (required): Realtor.ca listing URL. Examples: - https://www.realtor.ca/real-estate/29188287/36-384-yonge-street-toronto-bay-street-corridor - https://www.realtor.ca/immobilier/29188287/36-384-yonge-street-toronto-bay-street-corridor. e.g. `https://www.realtor.ca/real-estate/29188287/36-384-yonge-street-toronto-bay-street-corridor`

## Search Realtor.ca

### `/autocomplete` (2 credits)

Realtor.ca search-box autocomplete (/Autocomplete.svc/GetAutocompleteResults). Autocomplete a free-text query (city, address, MLS#, postal code) against Realtor.ca's location/listing index. Returns up to 5 ranked suggestions with addresses, listing ids, and (where applicable) postal codes — ready to feed into a...

- `input` (required): Search term — partial address, city, MLS number, or Canadian postal code. Examples: Toronto, Vancouver, M5V 0J6, C12635200, 384 Yonge Street Toronto. e.g. `Toronto`
- `propertyTypeGroup`: one of `1`, `2`. Property bucket filter. - 1 — Residential (default) - 2 — Commercial

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, listingId, referenceNumber, address, addressFr, city, province, postalCode, url, urlFr, isReferenceMatch, isPostalCodeMatch, geo}`.

### `/search/bylocation` (2 credits)

Search Realtor.ca listings by free-text location — city, neighborhood, region, or address. The location is resolved to a bounding box via /Location.svc/SubAreaSearch, and the listings inside that box are returned. Supports the full filter set below (status, price/beds/baths/sqft ranges, property type, ownership,...

- `location` (required): Canadian city, neighborhood, region, or address. Examples: - Toronto - Vancouver - Calgary - Mimico, Toronto - 1008 - 65 Annie Craig Drive, Toronto Resolved internally via Realtor.ca's SubAreaSearch endpoint. e.g. `Toronto`
- `page`: 1-based page index. Default: 1. Response includes nextPage — keep paging until it's false. e.g. `1`
- `resultCount`: Records per page. Default: 50. Min 1, max 200. e.g. `50`
- `sortOrder`: one of `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Open_Houses_First`, `More_Photos_First`, `Virtual_Tour_First`. Result sorting. Default: Newest. - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High - Price_High_to_Low - Open_Houses_First - More_Photos_First - Virtual_Tour_First
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — active listings - For_Rent — rental listings (price filters interpret as monthly rent) - Sold — historical sold listings (use soldWithinDays to scope recency)
- `propertyType`: one of `Residential`, `Recreational`, `Condo`, `Agriculture`, `Parking`, `VacantLand`, `Business`, `MultiFamily`, `Retail`, `Industrial`, `Office`, `Hospitality`, `Institutional`. Property category. Realtor.ca accepts a single value at a time — passing multiple uses the first. Allowed: Residential, Recreational, Condo, Agriculture, Parking, VacantLand, Business, MultiFamily, Retail, Industrial,
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000 When searchType=For_Rent, the same range is interpreted as monthly rent
- `beds`: Bedroom count or range. Possible Inputs: - Open-ended minimum: 3+ - Min only: min:2 - Range: min:2,max:5 or 2-5
- `baths`: Bathroom count or range. Possible Inputs: - Open-ended minimum: 2+ - Min only: min:1 - Range: min:2,max:4
- `squareFeetRange`: Interior floor area range, in square feet. Possible Inputs: - For Minimum: min:1000 - For Maximum: max:3000 - For a Range: min:1000,max:3000
- `lotSizeRange`: Lot size range, in acres. Possible Inputs: - For Minimum: min:0.25 - For Maximum: max:5 - For a Range: min:0.25,max:5
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum: min:2000 - For Maximum: max:2024 - For a Range: min:2000,max:2024
- `ownership`: one of `Freehold`, `CondoStrata`, `TimeShareFractional`, `Leasehold`. Ownership type filter. - Freehold — full ownership of land + building - CondoStrata — condo / strata title - TimeShareFractional — fractional / time-share ownership - Leasehold — leasehold / land-lease
- `soldWithinDays`: Cutoff for sold-listing recency, in days. Only effective when searchType=Sold. Common values: 30, 90, 180, 365
- `openHouseOnly`: Set to true to return only listings with an upcoming open house
- `publicOffersOnly`: Set to true to return only listings with public offers (Realtor.ca offer-management feature)
- `hasGarage`: Set to true to return only listings with a garage
- `hasPool`: Set to true to return only listings with a pool
- `hasFireplace`: Set to true to return only listings with a fireplace
- `hasAirConditioning`: Set to true to return only listings with air conditioning
- `liveStreamsOnly`: Set to true to return only listings with a virtual tour or live stream
- `keywords`: Free-text keyword search across the listing description. Examples: pool, fireplace, lakefront, granite countertops

Answer fields seen in live calls (11 Dec 2026), first 70 of 98: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, mlsNumber, url, urlFr, publicRemarks, isNew, timeOnRealtor, insertedDateUTC, lastUpdated, price, priceUnformatted, type, ownershipType, transactionType, zoning, parkingSpaceTotal, photos[], photoCount}`, `searchResults[].tags[].Label`, `searchResults[].address.{full, longitude, latitude, permitShowAddress, postalCode, province}`, `searchResults[].parking[].Name`, `searchResults[].property.{amenitiesNearby, features, locationDescription, structure, taxAmount, utilitiesAvailable, utilityType, parkingType, priceChangeTagDateUTC, priceChangeTimeOnRealtor, shortValue}`, `searchResults[].building.{type, bedrooms, bathroomTotal, halfBaths, sizeInterior, sizeExterior, storiesTotal, constructedDate, amenities, age, appliances, basementDevelopment, basementType, bedroomsAboveGround, constructionStyleAttachment, coolingType, displayAsYears, exteriorFinish, fireProtection, fireplacePresent, fireplaceTotal, room[]}`, `searchResults[].photoSet[].{high, low}`, `searchResults[].agents[].{name, title, languages, emails[]}`.

Full field list: `references/fields/realtorca.md`.

### `/search/byzip` (2 credits)

Search Realtor.ca listings near a Canadian postal code. Use the zipCode parameter for platform consistency — postalCode is also accepted as a silent alias. Six-character codes (M5V 0J6) and three-character forward sortation areas (M5V) both work. Supports the full filter set from /search/bylocation.

- `zipCode` (required): Canadian postal code. Examples: M5V, M5V 0J6, H3A1B1, V6B. postalCode is accepted as a silent alias. e.g. `M5V`
- `page`: 1-based page index. Default: 1. Response includes nextPage — keep paging until it's false. e.g. `1`
- `resultCount`: Records per page. Default: 50. Min 1, max 200. e.g. `50`
- `sortOrder`: one of `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Open_Houses_First`, `More_Photos_First`, `Virtual_Tour_First`. Result sorting. Default: Newest. - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High - Price_High_to_Low - Open_Houses_First - More_Photos_First - Virtual_Tour_First
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — active listings - For_Rent — rental listings (price filters interpret as monthly rent) - Sold — historical sold listings (use soldWithinDays to scope recency)
- `propertyType`: one of `Residential`, `Recreational`, `Condo`, `Agriculture`, `Parking`, `VacantLand`, `Business`, `MultiFamily`, `Retail`, `Industrial`, `Office`, `Hospitality`, `Institutional`. Property category. Realtor.ca accepts a single value at a time — passing multiple uses the first. Allowed: Residential, Recreational, Condo, Agriculture, Parking, VacantLand, Business, MultiFamily, Retail, Industrial,
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000 When searchType=For_Rent, the same range is interpreted as monthly rent
- `beds`: Bedroom count or range. Possible Inputs: - Open-ended minimum: 3+ - Min only: min:2 - Range: min:2,max:5 or 2-5
- `baths`: Bathroom count or range. Possible Inputs: - Open-ended minimum: 2+ - Min only: min:1 - Range: min:2,max:4
- `squareFeetRange`: Interior floor area range, in square feet. Possible Inputs: - For Minimum: min:1000 - For Maximum: max:3000 - For a Range: min:1000,max:3000
- `lotSizeRange`: Lot size range, in acres. Possible Inputs: - For Minimum: min:0.25 - For Maximum: max:5 - For a Range: min:0.25,max:5
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum: min:2000 - For Maximum: max:2024 - For a Range: min:2000,max:2024
- `ownership`: one of `Freehold`, `CondoStrata`, `TimeShareFractional`, `Leasehold`. Ownership type filter. - Freehold — full ownership of land + building - CondoStrata — condo / strata title - TimeShareFractional — fractional / time-share ownership - Leasehold — leasehold / land-lease
- `soldWithinDays`: Cutoff for sold-listing recency, in days. Only effective when searchType=Sold. Common values: 30, 90, 180, 365
- `openHouseOnly`: Set to true to return only listings with an upcoming open house
- `publicOffersOnly`: Set to true to return only listings with public offers (Realtor.ca offer-management feature)
- `hasGarage`: Set to true to return only listings with a garage
- `hasPool`: Set to true to return only listings with a pool
- `hasFireplace`: Set to true to return only listings with a fireplace
- `hasAirConditioning`: Set to true to return only listings with air conditioning
- `liveStreamsOnly`: Set to true to return only listings with a virtual tour or live stream
- `keywords`: Free-text keyword search across the listing description. Examples: pool, fireplace, lakefront, granite countertops

Answer fields seen in live calls (11 Dec 2026), first 70 of 98: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, mlsNumber, url, urlFr, publicRemarks, isNew, timeOnRealtor, insertedDateUTC, lastUpdated, price, priceUnformatted, type, ownershipType, transactionType, zoning, parkingSpaceTotal, photos[], photoCount}`, `searchResults[].tags[].Label`, `searchResults[].address.{full, longitude, latitude, permitShowAddress, postalCode, province}`, `searchResults[].parking[].Name`, `searchResults[].property.{amenitiesNearby, features, locationDescription, structure, taxAmount, utilitiesAvailable, utilityType, parkingType, priceChangeTagDateUTC, priceChangeTimeOnRealtor, shortValue}`, `searchResults[].building.{type, bedrooms, bathroomTotal, halfBaths, sizeInterior, sizeExterior, storiesTotal, constructedDate, amenities, age, appliances, basementDevelopment, basementType, bedroomsAboveGround, constructionStyleAttachment, coolingType, displayAsYears, exteriorFinish, fireProtection, fireplacePresent, fireplaceTotal, room[]}`, `searchResults[].photoSet[].{high, low}`, `searchResults[].agents[].{name, title, languages, emails[]}`.

Full field list: `references/fields/realtorca.md`.

### `/search/bycoordinates` (2 credits)

Search Realtor.ca listings within a circular radius around a lat/lon point. The circle is approximated with an axis-aligned bounding box server-side. Accepts the same full filter set as /search/bylocation.

- `latitude` (required): Center point latitude (degrees, WGS84). Example: 43.65 (downtown Toronto). e.g. `43.65`
- `longitude` (required): Center point longitude (degrees, WGS84). Example: -79.38 (downtown Toronto). e.g. `-79.38`
- `radius`: Search radius in miles (clamped to 0.1–50). Default: 5. e.g. `5`
- `page`: 1-based page index. Default: 1. Response includes nextPage — keep paging until it's false. e.g. `1`
- `resultCount`: Records per page. Default: 50. Min 1, max 200. e.g. `50`
- `sortOrder`: one of `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Open_Houses_First`, `More_Photos_First`, `Virtual_Tour_First`. Result sorting. Default: Newest. - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High - Price_High_to_Low - Open_Houses_First - More_Photos_First - Virtual_Tour_First
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — active listings - For_Rent — rental listings (price filters interpret as monthly rent) - Sold — historical sold listings (use soldWithinDays to scope recency)
- `propertyType`: one of `Residential`, `Recreational`, `Condo`, `Agriculture`, `Parking`, `VacantLand`, `Business`, `MultiFamily`, `Retail`, `Industrial`, `Office`, `Hospitality`, `Institutional`. Property category. Realtor.ca accepts a single value at a time — passing multiple uses the first. Allowed: Residential, Recreational, Condo, Agriculture, Parking, VacantLand, Business, MultiFamily, Retail, Industrial,
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000 When searchType=For_Rent, the same range is interpreted as monthly rent
- `beds`: Bedroom count or range. Possible Inputs: - Open-ended minimum: 3+ - Min only: min:2 - Range: min:2,max:5 or 2-5
- `baths`: Bathroom count or range. Possible Inputs: - Open-ended minimum: 2+ - Min only: min:1 - Range: min:2,max:4
- `squareFeetRange`: Interior floor area range, in square feet. Possible Inputs: - For Minimum: min:1000 - For Maximum: max:3000 - For a Range: min:1000,max:3000
- `lotSizeRange`: Lot size range, in acres. Possible Inputs: - For Minimum: min:0.25 - For Maximum: max:5 - For a Range: min:0.25,max:5
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum: min:2000 - For Maximum: max:2024 - For a Range: min:2000,max:2024
- `ownership`: one of `Freehold`, `CondoStrata`, `TimeShareFractional`, `Leasehold`. Ownership type filter. - Freehold — full ownership of land + building - CondoStrata — condo / strata title - TimeShareFractional — fractional / time-share ownership - Leasehold — leasehold / land-lease
- `soldWithinDays`: Cutoff for sold-listing recency, in days. Only effective when searchType=Sold. Common values: 30, 90, 180, 365
- `openHouseOnly`: Set to true to return only listings with an upcoming open house
- `publicOffersOnly`: Set to true to return only listings with public offers (Realtor.ca offer-management feature)
- `hasGarage`: Set to true to return only listings with a garage
- `hasPool`: Set to true to return only listings with a pool
- `hasFireplace`: Set to true to return only listings with a fireplace
- `hasAirConditioning`: Set to true to return only listings with air conditioning
- `liveStreamsOnly`: Set to true to return only listings with a virtual tour or live stream
- `keywords`: Free-text keyword search across the listing description. Examples: pool, fireplace, lakefront, granite countertops

Answer fields seen in live calls (11 Dec 2026), first 70 of 98: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, mlsNumber, url, urlFr, publicRemarks, isNew, timeOnRealtor, insertedDateUTC, lastUpdated, price, priceUnformatted, type, ownershipType, transactionType, zoning, parkingSpaceTotal, photos[], photoCount}`, `searchResults[].tags[].Label`, `searchResults[].address.{full, longitude, latitude, permitShowAddress, postalCode, province}`, `searchResults[].parking[].Name`, `searchResults[].property.{amenitiesNearby, features, locationDescription, structure, taxAmount, utilitiesAvailable, utilityType, parkingType, priceChangeTagDateUTC, priceChangeTimeOnRealtor, shortValue}`, `searchResults[].building.{type, bedrooms, bathroomTotal, halfBaths, sizeInterior, sizeExterior, storiesTotal, constructedDate, amenities, age, appliances, basementDevelopment, basementType, bedroomsAboveGround, constructionStyleAttachment, coolingType, displayAsYears, exteriorFinish, fireProtection, fireplacePresent, fireplaceTotal, room[]}`, `searchResults[].photoSet[].{high, low}`, `searchResults[].agents[].{name, title, languages, emails[]}`.

Full field list: `references/fields/realtorca.md`.

### `/search/bypolygon` (2 credits)

Search Realtor.ca listings inside an arbitrary polygon. Accepts a "lon lat,lon lat,..." string or a GeoJSON Polygon JSON. The polygon's bounding box is used as the search envelope. Supports the full filter set from /search/bylocation.

- `polygon` (required): Polygon vertices. Two formats accepted: - String: "lon lat,lon lat,lon lat,..." (longitude first, then latitude — GeoJSON convention) - GeoJSON: {"type":"Polygon","coordinates":[[[lon,lat],[lon,lat],...]]} The ring. e.g. `-79.6 43.55,-79.6 43.85,-79.0 43.85,-79.0 43.55,-79.6 43.55`
- `page`: 1-based page index. Default: 1. Response includes nextPage — keep paging until it's false. e.g. `1`
- `resultCount`: Records per page. Default: 50. Min 1, max 200. e.g. `50`
- `sortOrder`: one of `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Open_Houses_First`, `More_Photos_First`, `Virtual_Tour_First`. Result sorting. Default: Newest. - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High - Price_High_to_Low - Open_Houses_First - More_Photos_First - Virtual_Tour_First
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — active listings - For_Rent — rental listings (price filters interpret as monthly rent) - Sold — historical sold listings (use soldWithinDays to scope recency)
- `propertyType`: one of `Residential`, `Recreational`, `Condo`, `Agriculture`, `Parking`, `VacantLand`, `Business`, `MultiFamily`, `Retail`, `Industrial`, `Office`, `Hospitality`, `Institutional`. Property category. Realtor.ca accepts a single value at a time — passing multiple uses the first. Allowed: Residential, Recreational, Condo, Agriculture, Parking, VacantLand, Business, MultiFamily, Retail, Industrial,
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000 When searchType=For_Rent, the same range is interpreted as monthly rent
- `beds`: Bedroom count or range. Possible Inputs: - Open-ended minimum: 3+ - Min only: min:2 - Range: min:2,max:5 or 2-5
- `baths`: Bathroom count or range. Possible Inputs: - Open-ended minimum: 2+ - Min only: min:1 - Range: min:2,max:4
- `squareFeetRange`: Interior floor area range, in square feet. Possible Inputs: - For Minimum: min:1000 - For Maximum: max:3000 - For a Range: min:1000,max:3000
- `lotSizeRange`: Lot size range, in acres. Possible Inputs: - For Minimum: min:0.25 - For Maximum: max:5 - For a Range: min:0.25,max:5
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum: min:2000 - For Maximum: max:2024 - For a Range: min:2000,max:2024
- `ownership`: one of `Freehold`, `CondoStrata`, `TimeShareFractional`, `Leasehold`. Ownership type filter. - Freehold — full ownership of land + building - CondoStrata — condo / strata title - TimeShareFractional — fractional / time-share ownership - Leasehold — leasehold / land-lease
- `soldWithinDays`: Cutoff for sold-listing recency, in days. Only effective when searchType=Sold. Common values: 30, 90, 180, 365
- `openHouseOnly`: Set to true to return only listings with an upcoming open house
- `publicOffersOnly`: Set to true to return only listings with public offers (Realtor.ca offer-management feature)
- `hasGarage`: Set to true to return only listings with a garage
- `hasPool`: Set to true to return only listings with a pool
- `hasFireplace`: Set to true to return only listings with a fireplace
- `hasAirConditioning`: Set to true to return only listings with air conditioning
- `liveStreamsOnly`: Set to true to return only listings with a virtual tour or live stream
- `keywords`: Free-text keyword search across the listing description. Examples: pool, fireplace, lakefront, granite countertops

Answer fields seen in live calls (11 Dec 2026), first 70 of 98: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, mlsNumber, url, urlFr, publicRemarks, isNew, timeOnRealtor, insertedDateUTC, lastUpdated, price, priceUnformatted, type, ownershipType, transactionType, zoning, parkingSpaceTotal, photos[], photoCount}`, `searchResults[].tags[].Label`, `searchResults[].address.{full, longitude, latitude, permitShowAddress, postalCode, province}`, `searchResults[].parking[].Name`, `searchResults[].property.{amenitiesNearby, features, locationDescription, structure, taxAmount, utilitiesAvailable, utilityType, parkingType, priceChangeTagDateUTC, priceChangeTimeOnRealtor, shortValue}`, `searchResults[].building.{type, bedrooms, bathroomTotal, halfBaths, sizeInterior, sizeExterior, storiesTotal, constructedDate, amenities, age, appliances, basementDevelopment, basementType, bedroomsAboveGround, constructionStyleAttachment, coolingType, displayAsYears, exteriorFinish, fireProtection, fireplacePresent, fireplaceTotal, room[]}`, `searchResults[].photoSet[].{high, low}`, `searchResults[].agents[].{name, title, languages, emails[]}`.

Full field list: `references/fields/realtorca.md`.

### `/search/byurl` (2 credits)

Replicate a Realtor.ca search URL. Supports the /map#ZoomLevel=...&LatitudeMax=... form, ?Place=..., ?PolygonString=..., and slug-based location URLs. Filter params on the URL are parsed and replicated server-side.

- `url` (required): Realtor.ca search URL. Examples: - https://www.realtor.ca/map#ZoomLevel=11&LatitudeMax=43.85&LongitudeMax=-79.0&LatitudeMin=43.55&LongitudeMin=-79.6 - https://www.realtor.ca/on/toronto/real-estate. e.g. `https://www.realtor.ca/map#ZoomLevel=11&LatitudeMax=43.85&LongitudeMax=-79.0&LatitudeMin=43.55&LongitudeMin=-79.6`

Answer fields seen in live calls (11 Dec 2026), first 70 of 98: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, mlsNumber, url, urlFr, publicRemarks, isNew, timeOnRealtor, insertedDateUTC, lastUpdated, price, priceUnformatted, type, ownershipType, transactionType, zoning, parkingSpaceTotal, photos[], photoCount}`, `searchResults[].tags[].Label`, `searchResults[].address.{full, longitude, latitude, permitShowAddress, postalCode, province}`, `searchResults[].parking[].Name`, `searchResults[].property.{amenitiesNearby, features, locationDescription, structure, taxAmount, utilitiesAvailable, utilityType, parkingType, priceChangeTagDateUTC, priceChangeTimeOnRealtor, shortValue}`, `searchResults[].building.{type, bedrooms, bathroomTotal, halfBaths, sizeInterior, sizeExterior, storiesTotal, constructedDate, amenities, age, appliances, basementDevelopment, basementType, bedroomsAboveGround, constructionStyleAttachment, coolingType, displayAsYears, exteriorFinish, fireProtection, fireplacePresent, fireplaceTotal, room[]}`, `searchResults[].photoSet[].{high, low}`, `searchResults[].agents[].{name, title, languages, emails[]}`.

Full field list: `references/fields/realtorca.md`.

## Find an Agent

### `/agent/search` (2 credits)

Search REALTORS® on Realtor.ca by name or location (/Individual.svc/IndividualSearch). Returns paginated agent results with names, organizations, phones, websites, and photo URLs. Use the returned agentId with /agent/details for the full bio + active listings.

- `query` (required): Agent name or city. Examples: Toronto, Vancouver, John Smith, Brad Lamb. e.g. `Toronto`
- `page`: 1-based page index. Default: 1. e.g. `1`
- `resultCount`: Records per page. Default: 25. Min 1, max 100. e.g. `25`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, title, websites[], photo, languages, emails[], relativeDetailsUrl, rankMyAgentKey, realSatisfiedKey, testimonialTreeKey, corporationDisplayTypeId, permitFreetextEmail, permitShowListingLink}`, `searchResults[].phones[].{type, areaCode, number}`, `searchResults[].organization.{id, name, logo, address, type, designation, phones[], websites[]}`.

### `/agent/details` (2 credits)

Get full details for one REALTOR® by agentId (/Individual.svc/IndividualDetails). Returns bio, specialties, languages, areas served, organization, phones, websites, and the agent's currently active listings.

- `agentId` (required): Realtor.ca individual id. Source from any /agent/search result. Example: 1633952. e.g. `1633952`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, name, title, websites[], photo, languages, emails[], relativeDetailsUrl, rankMyAgentKey, realSatisfiedKey, testimonialTreeKey, corporationDisplayTypeId, permitFreetextEmail, permitShowListingLink, bio, specialties, areasServed, listings[]}`, `agent.phones[].{type, areaCode, number}`, `agent.organization.{id, name, logo, address, type, designation, websites[]}`, `agent.organization.phones[].{type, areaCode, number}`.
