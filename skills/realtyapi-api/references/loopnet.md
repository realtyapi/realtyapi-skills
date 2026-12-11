# LoopNet (`loopnet.realtyapi.io`)

Data from loopnet.com. Region: United States (commercial). 14 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py loopnet <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full details for one LoopNet listing by its numeric id (from a search result). Returns address, all available spaces, building attributes, photos and brokers.

- `id` (required): Listing id from a search result's id field, or the numeric id in a LoopNet listing URL. e.g. `29122043`

Answer fields seen in live calls (11 Dec 2026), first 70 of 113: `message`, `source`, `detail.{id, url, name, listingType, status, propertyType, exposure, price, priceCurrency, availableSpace, buildingClass, spaceCount, size, buildingInfo, description, highlights[], availableSpacesCount, photos[], photoCount, contactPhone, provider, owner}`, `detail.address.{street, city, state, zipCode}`, `detail.location.{latitude, longitude}`, `detail.availableSpaces[].{space, spaceUse, size, rentalRate, term, buildOut, available, rentType, description, photos[], price}`, `detail.brokers[].{name, title, phone}`, `detail.scores.walk.{score, description}`, `detail.scores.transit.{score, description}`, `detail.scores.bike.{score, description}`, `detail.scores.drive.{score, description}`, `detail.transportation.transit[].{name, time, distance}`, `detail.transportation.buses[].{name, time, distance}`, `detail.transportation.airport[].{name, time, distance}`, `detail.owner.{name, description}`, `detail.trafficCounts[].{location, volume, year, distance}`, `detail.transportation.commuterRail[].{name, time, distance}`.

Full field list: `references/fields/loopnet.md`.

### `/details/byurl`

Full details for one LoopNet listing by its URL. Same rich response as /details/byid.

- `url` (required): A LoopNet listing URL, e.g. https://www.loopnet.com/Listing/<slug>/<id>/. e.g. `https://www.loopnet.com/Listing/11340-W-Olympic-Blvd-Los-Angeles-CA/29122043/`

Answer fields seen in live calls (11 Dec 2026), first 70 of 97: `message`, `source`, `detail.{id, url, name, listingType, status, propertyType, exposure, price, priceCurrency, availableSpace, buildingClass, spaceCount, size, buildingInfo, description, highlights[], availableSpacesCount, photos[], photoCount, contactPhone, company, provider, source}`, `detail.address.{street, city, state, zipCode, country, cityState}`, `detail.location.{latitude, longitude}`, `detail.availableSpaces[].{space, spaceUse, size, rentalRate, term, buildOut, available, rentType, description, photos[]}`, `detail.facts.Building Type`, `detail.brokers[].{name, title, phone}`, `detail.scores.walk.{score, description}`, `detail.scores.transit.{score, description}`, `detail.scores.bike.{score, description}`, `detail.scores.drive.{score, description}`, `detail.transportation.transit[].{name, time, distance}`, `detail.transportation.buses[].{name, time, distance}`, `detail.transportation.airport[].{name, time, distance}`, `detail.owner.{name, description}`, `detail.trafficCounts[].{location, volume, year, distance}`.

Full field list: `references/fields/loopnet.md`.

## Search

### `/search/bylocation`

Search commercial listings by free-text location (city, county, ZIP or address). The canonical search with the full commercial filter set.

- `location` (required): Free-text location — city, county, ZIP or address. e.g. Los Angeles, CA, Austin, TX, 90064. e.g. `Los Angeles, CA`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 25, the LoopNet page size). Default: 25. e.g. `25`
- `searchType`: one of `For_Lease`, `For_Sale`, `Auctions`. Listing mode. Default: For_Lease. - For_Lease, For_Sale, Auctions
- `propertyType`: one of `Office`, `Industrial`, `Retail`, `Restaurant`, `Shopping_Center`, `Multifamily`, `Specialty`, `Health_Care`, `Hospitality`, `Sports_Entertainment`, `Lab`, `Land`, `Residential_Income`, `Flex`. Commercial property type(s); comma-separate for multiple. Default: all types. - Office, Industrial, Retail, Restaurant, Shopping_Center, Multifamily, Specialty, Health_Care, Hospitality, Sports_Entertainment, Lab, Land,
- `propertySubType`: Narrow to a subtype (e.g. warehouse, data_center, medical_office, strip_center). Resolves to its parent type and keyword-narrows
- `priceRange`: Sale price in USD (For_Sale / Auctions). - Minimum: min:1000000 - Maximum: max:10000000 - Range: min:1000000,max:10000000
- `leaseRateRange`: Asking lease rate, $ per SF (For_Lease). - Minimum: min:15 - Maximum: max:60 - Range: min:15,max:60
- `buildingSizeRange`: Building size in SF. - Minimum: min:5000 - Maximum: max:200000 - Range: min:5000,max:200000
- `spaceSizeRange`: Available space in SF. - Minimum: min:1000 - Maximum: max:50000 - Range: min:1000,max:50000
- `lotSizeRange`: Lot size in acres. - Minimum: min:0.5 - Maximum: max:10 - Range: min:0.5,max:10
- `capRateRange`: Cap rate, percent (For_Sale / investment). - Minimum: min:5 - Maximum: max:12 - Range: min:5,max:12
- `yearBuiltRange`: Year built. - Minimum: min:1990 - Maximum: max:2020 - Range: min:1990,max:2020
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Cap_Rate_Low_to_High`, `Cap_Rate_High_to_Low`, `Building_Size_Low_to_High`, `Building_Size_High_to_Low`. Result ordering. Default: Recommended. - Recommended, Newest, Oldest, Price_Low_to_High, Price_High_to_Low, Cap_Rate_Low_to_High, Cap_Rate_High_to_Low, Building_Size_Low_to_High, Building_Size_High_to_Low
- `keywords`: Free-text keyword filter (e.g. corner lot, drive-thru)
- `subLease`: Only sublease spaces when true
- `netLeased`: Only net-leased (NNN) investments when true
- `distressed`: Only distressed / value-add listings when true
- `opportunityZone`: Only listings in an Opportunity Zone when true

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/bycoordinates`

Search commercial listings within a radius of a lat/lng point. Supports the same filters as /search/bylocation.

- `latitude` (required): Center latitude, e.g. 34.0522. e.g. `34.0522`
- `longitude` (required): Center longitude, e.g. -118.2437. e.g. `-118.2437`
- `radius`: Search radius in miles. Default: 5. e.g. `5`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 25, the LoopNet page size). Default: 25. e.g. `25`
- `searchType`: one of `For_Lease`, `For_Sale`, `Auctions`. Listing mode. Default: For_Lease. - For_Lease, For_Sale, Auctions
- `propertyType`: one of `Office`, `Industrial`, `Retail`, `Restaurant`, `Shopping_Center`, `Multifamily`, `Specialty`, `Health_Care`, `Hospitality`, `Sports_Entertainment`, `Lab`, `Land`, `Residential_Income`, `Flex`. Commercial property type(s); comma-separate for multiple. Default: all types. - Office, Industrial, Retail, Restaurant, Shopping_Center, Multifamily, Specialty, Health_Care, Hospitality, Sports_Entertainment, Lab, Land,
- `propertySubType`: Narrow to a subtype (e.g. warehouse, data_center, medical_office, strip_center). Resolves to its parent type and keyword-narrows
- `priceRange`: Sale price in USD (For_Sale / Auctions). - Minimum: min:1000000 - Maximum: max:10000000 - Range: min:1000000,max:10000000
- `leaseRateRange`: Asking lease rate, $ per SF (For_Lease). - Minimum: min:15 - Maximum: max:60 - Range: min:15,max:60
- `buildingSizeRange`: Building size in SF. - Minimum: min:5000 - Maximum: max:200000 - Range: min:5000,max:200000
- `spaceSizeRange`: Available space in SF. - Minimum: min:1000 - Maximum: max:50000 - Range: min:1000,max:50000
- `lotSizeRange`: Lot size in acres. - Minimum: min:0.5 - Maximum: max:10 - Range: min:0.5,max:10
- `capRateRange`: Cap rate, percent (For_Sale / investment). - Minimum: min:5 - Maximum: max:12 - Range: min:5,max:12
- `yearBuiltRange`: Year built. - Minimum: min:1990 - Maximum: max:2020 - Range: min:1990,max:2020
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Cap_Rate_Low_to_High`, `Cap_Rate_High_to_Low`, `Building_Size_Low_to_High`, `Building_Size_High_to_Low`. Result ordering. Default: Recommended. - Recommended, Newest, Oldest, Price_Low_to_High, Price_High_to_Low, Cap_Rate_Low_to_High, Cap_Rate_High_to_Low, Building_Size_Low_to_High, Building_Size_High_to_Low
- `keywords`: Free-text keyword filter (e.g. corner lot, drive-thru)
- `subLease`: Only sublease spaces when true
- `netLeased`: Only net-leased (NNN) investments when true
- `distressed`: Only distressed / value-add listings when true
- `opportunityZone`: Only listings in an Opportunity Zone when true

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/bypolygon`

Search commercial listings within a drawn area (its bounding box). Supports the same filters as /search/bylocation.

- `polygon` (required): Polygon points as lon lat,lon lat,... (or a GeoJSON coordinate list). e.g. `-118.5 34.2,-118.5 33.9,-118.1 33.9,-118.1 34.2`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 25, the LoopNet page size). Default: 25. e.g. `25`
- `searchType`: one of `For_Lease`, `For_Sale`, `Auctions`. Listing mode. Default: For_Lease. - For_Lease, For_Sale, Auctions
- `propertyType`: one of `Office`, `Industrial`, `Retail`, `Restaurant`, `Shopping_Center`, `Multifamily`, `Specialty`, `Health_Care`, `Hospitality`, `Sports_Entertainment`, `Lab`, `Land`, `Residential_Income`, `Flex`. Commercial property type(s); comma-separate for multiple. Default: all types. - Office, Industrial, Retail, Restaurant, Shopping_Center, Multifamily, Specialty, Health_Care, Hospitality, Sports_Entertainment, Lab, Land,
- `propertySubType`: Narrow to a subtype (e.g. warehouse, data_center, medical_office, strip_center). Resolves to its parent type and keyword-narrows
- `priceRange`: Sale price in USD (For_Sale / Auctions). - Minimum: min:1000000 - Maximum: max:10000000 - Range: min:1000000,max:10000000
- `leaseRateRange`: Asking lease rate, $ per SF (For_Lease). - Minimum: min:15 - Maximum: max:60 - Range: min:15,max:60
- `buildingSizeRange`: Building size in SF. - Minimum: min:5000 - Maximum: max:200000 - Range: min:5000,max:200000
- `spaceSizeRange`: Available space in SF. - Minimum: min:1000 - Maximum: max:50000 - Range: min:1000,max:50000
- `lotSizeRange`: Lot size in acres. - Minimum: min:0.5 - Maximum: max:10 - Range: min:0.5,max:10
- `capRateRange`: Cap rate, percent (For_Sale / investment). - Minimum: min:5 - Maximum: max:12 - Range: min:5,max:12
- `yearBuiltRange`: Year built. - Minimum: min:1990 - Maximum: max:2020 - Range: min:1990,max:2020
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Cap_Rate_Low_to_High`, `Cap_Rate_High_to_Low`, `Building_Size_Low_to_High`, `Building_Size_High_to_Low`. Result ordering. Default: Recommended. - Recommended, Newest, Oldest, Price_Low_to_High, Price_High_to_Low, Cap_Rate_Low_to_High, Cap_Rate_High_to_Low, Building_Size_Low_to_High, Building_Size_High_to_Low
- `keywords`: Free-text keyword filter (e.g. corner lot, drive-thru)
- `subLease`: Only sublease spaces when true
- `netLeased`: Only net-leased (NNN) investments when true
- `distressed`: Only distressed / value-add listings when true
- `opportunityZone`: Only listings in an Opportunity Zone when true

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/byzip`

Search commercial listings within a ZIP code. Supports the same filters as /search/bylocation.

- `zipCode` (required): US ZIP code, e.g. 90064. e.g. `90064`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 25, the LoopNet page size). Default: 25. e.g. `25`
- `searchType`: one of `For_Lease`, `For_Sale`, `Auctions`. Listing mode. Default: For_Lease. - For_Lease, For_Sale, Auctions
- `propertyType`: one of `Office`, `Industrial`, `Retail`, `Restaurant`, `Shopping_Center`, `Multifamily`, `Specialty`, `Health_Care`, `Hospitality`, `Sports_Entertainment`, `Lab`, `Land`, `Residential_Income`, `Flex`. Commercial property type(s); comma-separate for multiple. Default: all types. - Office, Industrial, Retail, Restaurant, Shopping_Center, Multifamily, Specialty, Health_Care, Hospitality, Sports_Entertainment, Lab, Land,
- `propertySubType`: Narrow to a subtype (e.g. warehouse, data_center, medical_office, strip_center). Resolves to its parent type and keyword-narrows
- `priceRange`: Sale price in USD (For_Sale / Auctions). - Minimum: min:1000000 - Maximum: max:10000000 - Range: min:1000000,max:10000000
- `leaseRateRange`: Asking lease rate, $ per SF (For_Lease). - Minimum: min:15 - Maximum: max:60 - Range: min:15,max:60
- `buildingSizeRange`: Building size in SF. - Minimum: min:5000 - Maximum: max:200000 - Range: min:5000,max:200000
- `spaceSizeRange`: Available space in SF. - Minimum: min:1000 - Maximum: max:50000 - Range: min:1000,max:50000
- `lotSizeRange`: Lot size in acres. - Minimum: min:0.5 - Maximum: max:10 - Range: min:0.5,max:10
- `capRateRange`: Cap rate, percent (For_Sale / investment). - Minimum: min:5 - Maximum: max:12 - Range: min:5,max:12
- `yearBuiltRange`: Year built. - Minimum: min:1990 - Maximum: max:2020 - Range: min:1990,max:2020
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Cap_Rate_Low_to_High`, `Cap_Rate_High_to_Low`, `Building_Size_Low_to_High`, `Building_Size_High_to_Low`. Result ordering. Default: Recommended. - Recommended, Newest, Oldest, Price_Low_to_High, Price_High_to_Low, Cap_Rate_Low_to_High, Cap_Rate_High_to_Low, Building_Size_Low_to_High, Building_Size_High_to_Low
- `keywords`: Free-text keyword filter (e.g. corner lot, drive-thru)
- `subLease`: Only sublease spaces when true
- `netLeased`: Only net-leased (NNN) investments when true
- `distressed`: Only distressed / value-add listings when true
- `opportunityZone`: Only listings in an Opportunity Zone when true

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/byurl`

Replicate a LoopNet search-results page by pasting its URL; filters are parsed from the URL. Use page/resultCount to paginate.

- `url` (required): A LoopNet search URL, e.g. https://www.loopnet.com/search/office-space/los-angeles-ca/for-lease/. e.g. `https://www.loopnet.com/search/office-space/los-angeles-ca/for-lease/`
- `page`: 1-based page number. Default: 1. e.g. `1`
- `resultCount`: Listings per page (max 25, the LoopNet page size). Default: 25. e.g. `25`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

## Others

### `/autocomplete`

Type-ahead location suggestions (cities, counties, ZIPs, markets) for the search endpoints. Returns each place's name and coordinates.

- `term` (required): Partial location text, e.g. Los Angeles. e.g. `Los Angeles`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, geographyType, city, state, country, latitude, longitude}`.

### `/propertytypes`

The full LoopNet commercial property-type and subtype taxonomy for a country. Use it to discover valid propertyType / propertySubType values.

- `country`: one of `USA`, `CAN`, `GBR`, `FRA`, `ESP`, `AUS`. Country code. Default: USA. - USA, CAN, GBR, FRA, ESP, AUS

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `country`, `propertyTypes.forSale[].{id, name, subTypes[]}`, `propertyTypes.forLease[].{id, name, subTypes[]}`.

## Businesses For Sale

### `/biz/search/bylocation`

Search businesses for sale on LoopNet (loopnet.com/biz) by city, county, state, metro area or ZIP, with industry, financial and deal filters. Each result carries asking price, cash flow, revenue, EBITDA, location, seller contact, photos and the full listing write-up. Omit location to search nationwide.

- `location`: City, county, state, metro area or ZIP, e.g. Miami, FL, Texas, Los Angeles County, CA, 33157. A ZIP code searches its city. Leave empty to search nationwide. The resolved location is echoed in message. e.g. `Miami, FL`
- `page`: 1-based page number. Default: 1. LoopNet caps every search at 10,000 results, so narrow the search to reach listings past that. e.g. `1`
- `resultCount`: Listings per page, max 100. Default: 36 (the LoopNet page size). e.g. `36`
- `industry`: Industry name, slug or id from /biz/industries; comma-separate for several. A sector such as Restaurants & Food includes all of its categories. e.g. Restaurants & Food, car washes, 214
- `priceRange`: Asking price in USD. - Minimum: min:100000 - Maximum: max:500000 - Range: min:100000,max:500000
- `cashFlowRange`: Cash flow (SDE) in USD. Listings that don't disclose cash flow can still appear. - Minimum: min:100000 - Maximum: max:1000000 - Range: min:100000,max:1000000
- `revenueRange`: Gross revenue in USD. - Minimum: min:500000 - Maximum: max:5000000 - Range: min:500000,max:5000000
- `establishedAfter`: Only businesses established in or after this year, e.g. 2015
- `listedWithinDays`: Only listings added in the last N days, e.g. 7
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Cash_Flow_High_to_Low`, `Cash_Flow_Low_to_High`. Result ordering. Default: Recommended. - Recommended, Newest, Oldest, Price_Low_to_High, Price_High_to_Low, Cash_Flow_High_to_Low, Cash_Flow_Low_to_High
- `keywords`: Free-text keyword filter, e.g. laundromat, absentee
- `homeBased`: true = only home-based businesses, false = exclude them. Default: both
- `sellerFinancing`: true = only listings offering seller financing, false = exclude them. Default: both
- `realEstateIncluded`: true = only listings that include real estate in the sale, false = exclude them. Default: both
- `priceReduced`: true = only listings with a reduced price, false = exclude them. Default: both
- `franchiseResale`: true = only franchise resales, false = exclude them. Default: both
- `sbaEligible`: true = only SBA pre-qualified listings, false = exclude them. Default: both
- `absenteeOwner`: true = only absentee or semi-absentee owner businesses, false = exclude them. Default: both

Answer fields seen in live calls (11 Dec 2026), first 70 of 72: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, title, tagline, description, listingType, secondaryIndustry, askingPrice, cashFlow, grossRevenue, ebitda, priceToCashFlowMultiple, priceToEbitdaMultiple, inventory, inventoryIncludedInPrice, ffe, realEstate, realEstateValue, realEstateIncludedInPrice, buildingSquareFeet, rent, leaseExpiration, yearEstablished, employees, sellerFinancing, financingDetails, sbaPrequalification, homeBased, relocatable, absenteeOwner, isFranchise, franchiseBrand, facilities, competition, growthAndExpansion, supportAndTraining, reasonForSelling, website, photos[], documents[], videos[], recentlyAdded, recentlyUpdated, priceReduced, lastUpdated, views}`, `searchResults[].industry.{id, name, parent}`, `searchResults[].location.{address, city, county, state, zip, country, latitude, longitude, display}`, `searchResults[].contact.{name, phone, brokerCompany}`, `searchResults[].rent.{amount, period}`, `searchResults[].employees.{fullTime, partTime}`.

Full field list: `references/fields/loopnet.md`.

### `/biz/search/byurl`

Replicate a LoopNet businesses-for-sale search page by pasting its URL; location, industry and filters (the ?q= part) are read from the URL. BizBuySell search URLs work too. Use page/resultCount to paginate.

- `url` (required): A LoopNet businesses-for-sale search URL, e.g. https://www.loopnet.com/biz/florida/miami-businesses-for-sale/ or https://www.loopnet.com/biz/florida/restaurants-and-food-businesses-for-sale/. e.g. `https://www.loopnet.com/biz/florida/miami-businesses-for-sale/`
- `page`: 1-based page number. Default: 1. LoopNet caps every search at 10,000 results, so narrow the search to reach listings past that. e.g. `1`
- `resultCount`: Listings per page, max 100. Default: 36 (the LoopNet page size). e.g. `36`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, title, tagline, description, listingType, secondaryIndustry, askingPrice, cashFlow, grossRevenue, ebitda, priceToCashFlowMultiple, priceToEbitdaMultiple, inventory, inventoryIncludedInPrice, ffe, realEstate, realEstateValue, realEstateIncludedInPrice, buildingSquareFeet, rent, leaseExpiration, yearEstablished, employees, sellerFinancing, financingDetails, sbaPrequalification, homeBased, relocatable, absenteeOwner, isFranchise, franchiseBrand, facilities, competition, growthAndExpansion, supportAndTraining, reasonForSelling, website, photos[], documents[], videos[], recentlyAdded, recentlyUpdated, priceReduced, lastUpdated, views}`, `searchResults[].industry.{id, name, parent}`, `searchResults[].location.{address, city, county, state, zip, country, latitude, longitude, display}`, `searchResults[].contact.{name, phone, brokerCompany, brokerProfileUrl}`.

### `/biz/details/byid`

Full details for one business for sale by its id (from a search result, or the number at the end of a listing URL): financials, location, real estate and lease, employees, facilities, competition, growth, support, reason for selling, seller contact, photos and documents.

- `id` (required): Business listing id, e.g. 2559378 from https://www.loopnet.com/biz/business-opportunity/.../2559378/. e.g. `2559378`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, url, title, tagline, description, listingType, secondaryIndustry, askingPrice, cashFlow, grossRevenue, ebitda, priceToCashFlowMultiple, priceToEbitdaMultiple, inventory, inventoryIncludedInPrice, ffe, realEstate, realEstateValue, realEstateIncludedInPrice, buildingSquareFeet, leaseExpiration, yearEstablished, sellerFinancing, financingDetails, sbaPrequalification, homeBased, relocatable, absenteeOwner, isFranchise, franchiseBrand, facilities, competition, growthAndExpansion, supportAndTraining, reasonForSelling, website, photos[], documents[], videos[], recentlyAdded, recentlyUpdated, priceReduced, lastUpdated, views}`, `detail.industry.{id, name, parent}`, `detail.rent.{amount, period}`, `detail.employees.{fullTime, partTime, notes}`, `detail.location.{address, city, county, state, zip, country, latitude, longitude, display}`, `detail.contact.{name, phone, brokerCompany, brokerProfileUrl}`.

### `/biz/details/byurl`

Full details for one business for sale by its LoopNet (or BizBuySell) listing URL. Same response as /biz/details/byid.

- `url` (required): A LoopNet business listing URL, e.g. https://www.loopnet.com/biz/business-opportunity/three-brand-b2b-media-platform-national-industrial-readership/2559378/. e.g. `https://www.loopnet.com/biz/business-opportunity/three-brand-b2b-media-platform-national-industrial-readership/2559378/`

### `/biz/industries`

The businesses-for-sale industry list (21 sectors, 211 categories) with the id, name and slug values the industry filter accepts.

- `parent`: Optional sector to list only its categories, e.g. Restaurants & Food. Leave empty for the full list

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `industries[].{id, name, slug, parentId, parentName}`.
