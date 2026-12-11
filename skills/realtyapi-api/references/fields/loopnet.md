# LoopNet: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../loopnet.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, url, name, listingType, status, propertyType, exposure, price, priceCurrency, availableSpace, buildingClass, spaceCount, size, buildingInfo, description, highlights[], availableSpacesCount, photos[], photoCount, contactPhone, company, provider, dataPoints[], source, owner}`, `detail.address.{street, city, state, zipCode, country, cityState}`, `detail.location.{latitude, longitude}`, `detail.availableSpaces[].{spaceId, space, spaceUse, size, rentalRate, rentalRateOptions[], term, buildOut, available, rentType, spaceCondition, privateOffices, conferenceRooms, description, photos[], condoUse, unitSize, price, saleType}`, `detail.facts.{Building Type, LoopNet Rating, Building Height, Building Size, Building Class, Typical Floor Size, Unfinished Ceiling Height, Parking, Amenities[], Walk Score, Total Building Size, Property Type, Property Subtype, Floors, Year Built, Lot Size, Parking Ratio, Zoning}`, `detail.brokers[].{name, title, phone, photo, company, profileUrl, bio, contactId, companyLogo}`, `detail.amenities.{Building Features & Infrastructure[], Business Support[], Parking & Transportation[]}`, `detail.scores.walk.{score, description}`, `detail.scores.transit.{score, description}`, `detail.scores.bike.{score, description}`, `detail.scores.drive.{score, description}`, `detail.scores.source`, `detail.transportation.transit[].{name, time, distance}`, `detail.transportation.buses[].{name, time, distance}`, `detail.transportation.airport[].{name, time, distance}`, `detail.owner.{name, logo, description}`, `detail.trafficCounts[].{location, crossStreet, volume, year, distance}`, `detail.transportation.commuterRail[].{name, time, distance}`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, url, name, listingType, status, propertyType, exposure, price, priceCurrency, availableSpace, buildingClass, spaceCount, size, buildingInfo, description, highlights[], availableSpacesCount, photos[], photoCount, contactPhone, company, provider, dataPoints[], source}`, `detail.address.{street, city, state, zipCode, country, cityState}`, `detail.location.{latitude, longitude}`, `detail.availableSpaces[].{spaceId, space, spaceUse, size, rentalRate, rentalRateOptions[], term, buildOut, available, rentType, spaceCondition, privateOffices, conferenceRooms, description, photos[]}`, `detail.facts.{Building Type, LoopNet Rating, Building Height, Building Size, Building Class, Typical Floor Size, Unfinished Ceiling Height, Parking, Amenities[], Walk Score}`, `detail.brokers[].{name, title, phone, photo, company, profileUrl, bio, contactId, companyLogo}`, `detail.amenities.{Building Features & Infrastructure[], Business Support[], Parking & Transportation[]}`, `detail.scores.walk.{score, description}`, `detail.scores.transit.{score, description}`, `detail.scores.bike.{score, description}`, `detail.scores.drive.{score, description}`, `detail.scores.source`, `detail.transportation.transit[].{name, time, distance}`, `detail.transportation.buses[].{name, time, distance}`, `detail.transportation.airport[].{name, time, distance}`, `detail.owner.{name, logo, description}`, `detail.trafficCounts[].{location, crossStreet, volume, year, distance}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/bypolygon`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/byzip`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, propertyId, url, address, cityState, city, state, zipCode, county, price, availableSpace, propertyType, buildingClass, spaces, sizeLabel, buildingInfo, description, searchType, exposure, photo, latitude, longitude}`, `searchResults[].brokers[].{name, contactId, company, companyLogo, photo}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, geographyType, city, state, country, latitude, longitude}`.

### `/propertytypes`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `country`, `propertyTypes.forSale[].{id, name, subTypes[]}`, `propertyTypes.forLease[].{id, name, subTypes[]}`.

### `/biz/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, title, tagline, description, listingType, secondaryIndustry, askingPrice, cashFlow, grossRevenue, ebitda, priceToCashFlowMultiple, priceToEbitdaMultiple, inventory, inventoryIncludedInPrice, ffe, realEstate, realEstateValue, realEstateIncludedInPrice, buildingSquareFeet, rent, leaseExpiration, yearEstablished, employees, sellerFinancing, financingDetails, sbaPrequalification, homeBased, relocatable, absenteeOwner, isFranchise, franchiseBrand, facilities, competition, growthAndExpansion, supportAndTraining, reasonForSelling, website, photos[], documents[], videos[], recentlyAdded, recentlyUpdated, priceReduced, lastUpdated, views}`, `searchResults[].industry.{id, name, parent}`, `searchResults[].location.{address, city, county, state, zip, country, latitude, longitude, display}`, `searchResults[].contact.{name, phone, brokerCompany, brokerProfileUrl}`, `searchResults[].rent.{amount, period}`, `searchResults[].employees.{fullTime, partTime, notes}`.

### `/biz/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, title, tagline, description, listingType, secondaryIndustry, askingPrice, cashFlow, grossRevenue, ebitda, priceToCashFlowMultiple, priceToEbitdaMultiple, inventory, inventoryIncludedInPrice, ffe, realEstate, realEstateValue, realEstateIncludedInPrice, buildingSquareFeet, rent, leaseExpiration, yearEstablished, employees, sellerFinancing, financingDetails, sbaPrequalification, homeBased, relocatable, absenteeOwner, isFranchise, franchiseBrand, facilities, competition, growthAndExpansion, supportAndTraining, reasonForSelling, website, photos[], documents[], videos[], recentlyAdded, recentlyUpdated, priceReduced, lastUpdated, views}`, `searchResults[].industry.{id, name, parent}`, `searchResults[].location.{address, city, county, state, zip, country, latitude, longitude, display}`, `searchResults[].contact.{name, phone, brokerCompany, brokerProfileUrl}`.

### `/biz/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, url, title, tagline, description, listingType, secondaryIndustry, askingPrice, cashFlow, grossRevenue, ebitda, priceToCashFlowMultiple, priceToEbitdaMultiple, inventory, inventoryIncludedInPrice, ffe, realEstate, realEstateValue, realEstateIncludedInPrice, buildingSquareFeet, leaseExpiration, yearEstablished, sellerFinancing, financingDetails, sbaPrequalification, homeBased, relocatable, absenteeOwner, isFranchise, franchiseBrand, facilities, competition, growthAndExpansion, supportAndTraining, reasonForSelling, website, photos[], documents[], videos[], recentlyAdded, recentlyUpdated, priceReduced, lastUpdated, views}`, `detail.industry.{id, name, parent}`, `detail.rent.{amount, period}`, `detail.employees.{fullTime, partTime, notes}`, `detail.location.{address, city, county, state, zip, country, latitude, longitude, display}`, `detail.contact.{name, phone, brokerCompany, brokerProfileUrl}`.

### `/biz/industries`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `industries[].{id, name, slug, parentId, parentName}`.
