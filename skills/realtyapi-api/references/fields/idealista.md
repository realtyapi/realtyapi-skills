# Idealista: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../idealista.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{adid, url, operation, propertyType, homeType, state, price, title, description, size, rooms, bathrooms, floor, lift, newDevelopment, newConstruction, yearOfConstruction, communityCosts, features, photos[], multimediaTags[], videoUrls[], virtualTourUrls[], plansUrls[], publicationDate, publishedSince, visibility, favouriteInfo, highlights, shareUrl, deeplinkUrl, uiInfo}`, `detail.priceInfo.{amount, currencySuffix}`, `detail.translatedTexts.{floorNumberDescription, layoutDescription}`, `detail.translatedTexts.characteristicsDescriptions[].{key, title, detailFeatures[]}`, `detail.address.{latitude, longitude, hasHiddenAddress, buildingName, administrativeAreaLevel4, administrativeAreaLevel3, administrativeAreaLevel2, administrativeAreaLevel1, locationId, administrativeAreaLevel1Id, locationName}`, `detail.moreCharacteristics.{communityCosts, roomNumber, bathNumber, isAuction, exterior, housingFurnitures, agencyIsABank, energyPerformance, isPenthouse, energyCertificationType, swimmingPool, flatLocation, modificationDate, constructedArea, lift, garden, boxroom, floor, status}`, `detail.energyCertification.title`, `detail.energyCertification.energyConsumption.{prefix, suffix, value, type}`, `detail.energyCertification.emissions.{prefix, suffix, value, type}`, `detail.tags[].{name, text}`, `detail.contact.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `detail.lastUpdated.{value, text}`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{adid, url, operation, propertyType, homeType, state, price, title, description, size, rooms, bathrooms, floor, lift, newDevelopment, newConstruction, yearOfConstruction, communityCosts, features, photos[], multimediaTags[], videoUrls[], virtualTourUrls[], plansUrls[], publicationDate, publishedSince, visibility, favouriteInfo, highlights, shareUrl, deeplinkUrl, uiInfo}`, `detail.priceInfo.{amount, currencySuffix}`, `detail.translatedTexts.{floorNumberDescription, layoutDescription}`, `detail.translatedTexts.characteristicsDescriptions[].{key, title, detailFeatures[]}`, `detail.address.{latitude, longitude, hasHiddenAddress, buildingName, administrativeAreaLevel4, administrativeAreaLevel3, administrativeAreaLevel2, administrativeAreaLevel1, locationId, administrativeAreaLevel1Id, locationName}`, `detail.moreCharacteristics.{communityCosts, roomNumber, bathNumber, isAuction, exterior, housingFurnitures, agencyIsABank, energyPerformance, isPenthouse, energyCertificationType, swimmingPool, flatLocation, modificationDate, constructedArea, lift, garden, boxroom, floor, status}`, `detail.energyCertification.title`, `detail.energyCertification.energyConsumption.{prefix, suffix, value, type}`, `detail.energyCertification.emissions.{prefix, suffix, value, type}`, `detail.tags[].{name, text}`, `detail.contact.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `detail.lastUpdated.{value, text}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{name, locationId, type, subTypeText, total, divisible, suggestedLocationId, latitude, longitude, polygon}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/byzip`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/bypolygon`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, labels, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `page`, `totalPages`, `summary[]`, `searchResults[].{propertyCode, url, thumbnail, numPhotos, price, currency, operation, propertyType, extendedPropertyType, size, rooms, bathrooms, floor, exterior, address, country, province, municipality, district, neighborhood, locationId, latitude, longitude, showAddress, description, newDevelopment, hasVideo, has3DTour, hasPlan, hasLift, status, topPlus, topNewDevelopment, tags, energyCertification, parkingSpace, priceDropValue, priceDropPercent, ribbon, favouriteInfo}`, `searchResults[].labels[].{name, text}`, `searchResults[].contactInfo.{contactName, agencyName, userType, phone1, logoUrl, micrositeShortName}`, `searchResults[].features.{hasSwimmingPool, hasTerrace, hasAirConditioning, hasBoxRoom, hasGarden}`, `searchResults[].highlight.groupDescription`.

### `/locations/sublocations`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{name, locationId, type, subTypeText, total, divisible, suggestedLocationId, latitude, longitude, polygon}`.

### `/agent/details`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{shortName, commercialName, agencyWebUrl, activeSinceYear, defaultOperation, defaultTypology, languages[], totalListings, hasChatEnabled, micrositeLeadAllowed, commercialDataId, photos[]}`, `agent.contact.{name, phone, email, logoUrl, userType, agencyName}`, `agent.contact.address.{streetName, streetNumber, locationName, postalCode, latitude, longitude}`.

### `/agent/locations`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{name, locationId, level, total, divisible}`.
