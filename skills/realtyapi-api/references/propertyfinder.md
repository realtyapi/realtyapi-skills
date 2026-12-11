# Property Finder (`propertyfinder.realtyapi.io`)

Data from propertyfinder.ae. Region: UAE. 14 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py propertyfinder <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full enriched details for one property by id — price, beds/baths, size, full photo gallery, description, amenities, regulatory (permit/RERA), agent + agency, neighbourhood price insights and similar listings, merged from several upstream calls.

- `id` (required): Property id from any /search/ result. e.g. `88748417`

Answer fields seen in live calls (11 Dec 2026), first 70 of 113: `message`, `source`, `detail.{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url, description, availableFrom, amenities[], paymentMethod[], isPfExclusive}`, `detail.coordinates.{lat, lon}`, `detail.agent.{name, image, isSuperAgent, rating, reviewCount, languages[]}`, `detail.broker.name`, `detail.regulatory.Listed`, `detail.contactOptions[].{value, link}`, `detail.locationTree[].{name, level}`, `detail.similarProperties[].{listingId, title, propertyType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, location, isVerified, isPriceDrop, reference, listedDate, deliveryDate}`, `detail.similarProperties[].agent.{name, image, isSuperAgent, rating, reviewCount, languages[]}`, `detail.similarProperties[].broker.name`.

Full field list: `references/fields/propertyfinder.md`.

### `/details/byurl`

Same enriched details as /details/byid, but from a Property Finder listing URL (the id is parsed from the URL).

- `url` (required): Property Finder listing URL. e.g. `https://www.propertyfinder.ae/en/plp/buy/property-for-sale-88748417.html`

### `/details/project`

Full off-plan new-project details by slug — developer, payment plans, unit mix, amenities, handover/delivery dates, master plan and gallery. Get the slug from a /search/newprojects result.

- `slug` (required): Project slug (e.g. developer/project) or a project URL. e.g. `emaar-properties/creek-haven`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, name, slug, description, startingPrice, priceRange, propertyTypes[], location, coordinates, ownershipType, constructionPhase, deliveryDate, salesStartDate, completionDate, numberOfBuildings, hasPaymentPlan, governmentFees, amenities[], images[], masterPlan[]}`, `detail.developer.{id, name, slug, logo}`, `detail.paymentPlans[].{type, milestones[]}`, `detail.contactOptions[].{type, link}`.

## Search

### `/search/bylocation`

Search Buy / Rent listings by free-text location (resolved via /autocomplete). Supports the full Property Finder filter set.

- `location` (required): City / community / building / tower name, e.g. Dubai Marina. e.g. `Dubai Marina`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default For_Sale
- `commercial`: Set true to search commercial property instead of residential
- `propertyType`: Comma-separated types: Apartment, Villa, Townhouse, Penthouse, Compound, Duplex, Full Floor, Half Floor, Whole Building, Land, Bulk Sale Unit, Bungalow, Hotel Apartment
- `priceRange`: Price range in AED. min:1000000, max:5000000, or min:1000000,max:5000000
- `areaRange`: Area range in sqft. min:800, max:2500, or min:800,max:2500
- `bedrooms`: Bedroom count(s), comma-separated. 0 or studio = studio; 8 = 7+. e.g. 2,3
- `bathrooms`: Bathroom count(s), comma-separated. e.g. 2,3
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status
- `completionStatus`: one of `Any`, `Off_Plan`, `Ready`. Construction status: Ready (built) or Off_Plan
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rent period (only when searchType=For_Rent)
- `isVerified`: Only verified listings when true
- `amenities`: Comma-separated amenities, e.g. Shared Pool, Balcony, Covered Parking, Maids Room
- `keywords`: Free-text keyword filter (matches title / description)
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Beds_Least`, `Beds_Most`, `Delivery_Date_Earliest`, `Delivery_Date_Latest`. Result ordering. Default Featured

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`, `resolvedLocation.{id, name, fullName}`.

### `/search/bycoordinates`

Search listings within a radius of a lat/lon point. Same filters as /search/bylocation.

- `latitude` (required): Latitude of the centre point. e.g. `25.078`
- `longitude` (required): Longitude of the centre point. e.g. `55.14`
- `radius`: Search radius in km. Default 5. e.g. `3`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default For_Sale
- `commercial`: Set true to search commercial property instead of residential
- `propertyType`: Comma-separated types: Apartment, Villa, Townhouse, Penthouse, Compound, Duplex, Full Floor, Half Floor, Whole Building, Land, Bulk Sale Unit, Bungalow, Hotel Apartment
- `priceRange`: Price range in AED. min:1000000, max:5000000, or min:1000000,max:5000000
- `areaRange`: Area range in sqft. min:800, max:2500, or min:800,max:2500
- `bedrooms`: Bedroom count(s), comma-separated. 0 or studio = studio; 8 = 7+. e.g. 2,3
- `bathrooms`: Bathroom count(s), comma-separated. e.g. 2,3
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status
- `completionStatus`: one of `Any`, `Off_Plan`, `Ready`. Construction status: Ready (built) or Off_Plan
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rent period (only when searchType=For_Rent)
- `isVerified`: Only verified listings when true
- `amenities`: Comma-separated amenities, e.g. Shared Pool, Balcony, Covered Parking, Maids Room
- `keywords`: Free-text keyword filter (matches title / description)
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Beds_Least`, `Beds_Most`, `Delivery_Date_Earliest`, `Delivery_Date_Latest`. Result ordering. Default Featured

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.

### `/search/byurl`

Run the search encoded in a Property Finder search URL (category, location, price, beds, sort are parsed from the URL).

- `url` (required): Property Finder search-results URL. e.g. `https://www.propertyfinder.ae/en/search?c=1&l=50&t=1&pf=1000000&pt=5000000&ob=pa`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.

### `/search/newprojects`

Search off-plan new projects (developer / off-plan launches). Returns project cards (developer, price-from, delivery date); pass a result's slug to /details/project.

- `location`: City / community to scope the projects, e.g. Dubai. e.g. `Dubai`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`
- `propertyType`: Comma-separated types, e.g. Apartment, Villa, Townhouse
- `priceRange`: Price range in AED. min:1000000,max:5000000
- `bedrooms`: Bedroom count(s), comma-separated. e.g. 1,2,3
- `developerId`: Filter to one or more developer ids (comma-separated)
- `completionStatus`: one of `Any`, `Off_Plan`, `Ready`. Off-plan stage filter
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Delivery_Date_Earliest`, `Delivery_Date_Latest`. Result ordering. Default Featured

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, name, slug, location, bedrooms[], priceFrom, downPaymentPercentage, deliveryDate, images[]}`, `searchResults[].developer.{id, name, logo}`, `resolvedLocation.{id, name, fullName}`.

### `/autocomplete`

Location autocomplete — returns communities / towers / buildings with their numeric id and coordinates, used to scope searches.

- `query` (required): Partial place name, e.g. Dubai Marina. e.g. `Dubai Marina`
- `limit`: Max results (1–50). Default 20. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, fullName, slug, type, level, childrenCount, path}`, `searchResults[].coordinates.{lat, lon}`.

## Agents

### `/agent/search`

Search individual agents (brokers) by location, name, nationality or specialism. Returns profile + rating summary + property counts.

- `location`: Community / area the agent works in, e.g. Dubai Marina. e.g. `Dubai Marina`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`
- `text`: Agent name to search for, e.g. Rahul
- `nationality`: Filter by agent nationality, e.g. British
- `propertyType`: Agent's specialism, e.g. Apartment
- `isSuperAgent`: Only SuperAgents when true
- `sortOrder`: one of `Default`, `Name`, `Most_Properties`, `Rating`. Result ordering

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, slug, name, image, isSuperAgent, isVerified, position, bio, experienceSince, licenseNumber, totalProperties, averageRating, reviewCount, transactionsCount, avgWhatsappResponseTime, brokerId, superAgentAwardImageUrl}`, `searchResults[].nationality.{code, name}`, `searchResults[].languages[].{id, name}`, `searchResults[].propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`, `searchResults[].ratingDistribution.{score1, score2, score3, score4, score5}`, `searchResults[].topLocations[].{id, name}`.

### `/agent/details`

Full agent profile by id — contact, bio, languages, rating summary (average + review count + distribution) and claimed-transaction stats.

- `id` (required): Agent id from /agent/search or a listing's agent block. e.g. `257163`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, slug, name, image, isSuperAgent, isVerified, position, bio, experienceSince, licenseNumber, totalProperties, averageRating, reviewCount, transactionsCount, avgWhatsappResponseTime, brokerId, superAgentAwardImageUrl, email, phone, whatsappPhone, linkedin}`, `agent.nationality.{code, name}`, `agent.languages[].{id, name}`, `agent.propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`, `agent.ratingDistribution.{score1, score2, score3, score4, score5}`, `agent.topLocations[].{id, name}`, `agent.transactions.{sale, rent, dealVolume, saleAvgAmount, rentAvgAmount, saleTotalAmount, rentTotalAmount}`.

### `/agent/listings`

All listings posted by one agent (by agent id). Supports the same filters as /search/bylocation.

- `id` (required): Agent id (numeric). e.g. `257163`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default For_Sale
- `commercial`: Set true to search commercial property instead of residential
- `propertyType`: Comma-separated types: Apartment, Villa, Townhouse, Penthouse, Compound, Duplex, Full Floor, Half Floor, Whole Building, Land, Bulk Sale Unit, Bungalow, Hotel Apartment
- `priceRange`: Price range in AED. min:1000000, max:5000000, or min:1000000,max:5000000
- `areaRange`: Area range in sqft. min:800, max:2500, or min:800,max:2500
- `bedrooms`: Bedroom count(s), comma-separated. 0 or studio = studio; 8 = 7+. e.g. 2,3
- `bathrooms`: Bathroom count(s), comma-separated. e.g. 2,3
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status
- `completionStatus`: one of `Any`, `Off_Plan`, `Ready`. Construction status: Ready (built) or Off_Plan
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rent period (only when searchType=For_Rent)
- `isVerified`: Only verified listings when true
- `amenities`: Comma-separated amenities, e.g. Shared Pool, Balcony, Covered Parking, Maids Room
- `keywords`: Free-text keyword filter (matches title / description)
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Beds_Least`, `Beds_Most`, `Delivery_Date_Earliest`, `Delivery_Date_Latest`. Result ordering. Default Featured

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.

## Companies

### `/agency/search`

Search companies / brokerages by location or name. Returns RERA license, agent counts, property counts and contact.

- `location`: City / area, e.g. Dubai. e.g. `Dubai`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`
- `text`: Company name to search for
- `parentId`: Filter to branches of a parent company id
- `sortOrder`: one of `Default`, `Name`, `Most_Properties`. Result ordering

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, slug, name, logo, phone, email, isVerified, clientType, licenseNumber, licenseLabel, address, location, locationId, totalProperties, totalAgents, totalSuperAgents, transactionsCount, ranking, parentId, isMainBranch, totalBranches, awards[]}`, `searchResults[].propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`.

### `/agency/details`

Full company / brokerage profile by id — RERA license, description, agent + branch counts, property counts and contact.

- `id` (required): Company id from /agency/search. e.g. `4302`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agency.{id, slug, name, logo, phone, email, isVerified, clientType, licenseNumber, licenseLabel, address, location, locationId, totalProperties, totalAgents, totalSuperAgents, transactionsCount, ranking, parentId, isMainBranch, totalBranches, awards[], description}`, `agency.propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`.

### `/agency/listings`

All listings posted by one company / brokerage (by company id). Supports the same filters as /search/bylocation.

- `id` (required): Company id (numeric). e.g. `4302`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). e.g. `25`
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default For_Sale
- `commercial`: Set true to search commercial property instead of residential
- `propertyType`: Comma-separated types: Apartment, Villa, Townhouse, Penthouse, Compound, Duplex, Full Floor, Half Floor, Whole Building, Land, Bulk Sale Unit, Bungalow, Hotel Apartment
- `priceRange`: Price range in AED. min:1000000, max:5000000, or min:1000000,max:5000000
- `areaRange`: Area range in sqft. min:800, max:2500, or min:800,max:2500
- `bedrooms`: Bedroom count(s), comma-separated. 0 or studio = studio; 8 = 7+. e.g. 2,3
- `bathrooms`: Bathroom count(s), comma-separated. e.g. 2,3
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status
- `completionStatus`: one of `Any`, `Off_Plan`, `Ready`. Construction status: Ready (built) or Off_Plan
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rent period (only when searchType=For_Rent)
- `isVerified`: Only verified listings when true
- `amenities`: Comma-separated amenities, e.g. Shared Pool, Balcony, Covered Parking, Maids Room
- `keywords`: Free-text keyword filter (matches title / description)
- `sortOrder`: one of `Featured`, `Newest`, `Price_Low_to_High`, `Price_High_to_Low`, `Beds_Least`, `Beds_Most`, `Delivery_Date_Earliest`, `Delivery_Date_Latest`. Result ordering. Default Featured

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.
