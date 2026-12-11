# Property Finder: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../propertyfinder.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url, description, availableFrom, amenities[], floorPlans[], videoUrl, paymentMethod[], isPfExclusive}`, `detail.coordinates.{lat, lon}`, `detail.agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `detail.broker.{id, name, logo}`, `detail.regulatory.{Reference, Listed, Agency name, Zone name, Broker License, Agent License}`, `detail.additionalDetails.{Property Type, Bedrooms, Bathrooms, Property Size, Price per area, Furnishings, Available from}`, `detail.contactOptions[].{type, value, link, is_did}`, `detail.locationTree[].{id, name, level}`, `detail.insights.priceTrends.data.{attributes, id, type}`, `detail.insights.priceComparisons.data.{attributes, id, type}`, `detail.similarProperties[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `detail.similarProperties[].coordinates.{lat, lon}`, `detail.similarProperties[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `detail.similarProperties[].broker.{id, name, logo}`.

### `/details/project`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, name, slug, description, startingPrice, priceRange, propertyTypes[], location, coordinates, ownershipType, constructionPhase, deliveryDate, salesStartDate, completionDate, numberOfBuildings, hasPaymentPlan, governmentFees, amenities[], images[], masterPlan[]}`, `detail.developer.{id, name, slug, logo}`, `detail.paymentPlans[].{type, milestones[]}`, `detail.contactOptions[].{type, link}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`, `resolvedLocation.{id, name, fullName}`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.

### `/search/newprojects`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, name, slug, location, bedrooms[], priceFrom, downPaymentPercentage, deliveryDate, images[]}`, `searchResults[].developer.{id, name, logo}`, `resolvedLocation.{id, name, fullName}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, fullName, slug, type, level, childrenCount, path}`, `searchResults[].coordinates.{lat, lon}`.

### `/agent/search`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, slug, name, image, isSuperAgent, isVerified, position, bio, experienceSince, licenseNumber, totalProperties, averageRating, reviewCount, transactionsCount, avgWhatsappResponseTime, brokerId, superAgentAwardImageUrl}`, `searchResults[].nationality.{code, name}`, `searchResults[].languages[].{id, name}`, `searchResults[].propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`, `searchResults[].ratingDistribution.{score1, score2, score3, score4, score5}`, `searchResults[].topLocations[].{id, name}`.

### `/agent/details`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, slug, name, image, isSuperAgent, isVerified, position, bio, experienceSince, licenseNumber, totalProperties, averageRating, reviewCount, transactionsCount, avgWhatsappResponseTime, brokerId, superAgentAwardImageUrl, email, phone, whatsappPhone, linkedin}`, `agent.nationality.{code, name}`, `agent.languages[].{id, name}`, `agent.propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`, `agent.ratingDistribution.{score1, score2, score3, score4, score5}`, `agent.topLocations[].{id, name}`, `agent.transactions.{sale, rent, dealVolume, saleAvgAmount, rentAvgAmount, saleTotalAmount, rentTotalAmount}`.

### `/agent/listings`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.

### `/agency/search`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, slug, name, logo, phone, email, isVerified, clientType, licenseNumber, licenseLabel, address, location, locationId, totalProperties, totalAgents, totalSuperAgents, transactionsCount, ranking, parentId, isMainBranch, totalBranches, awards[]}`, `searchResults[].propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`.

### `/agency/details`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agency.{id, slug, name, logo, phone, email, isVerified, clientType, licenseNumber, licenseLabel, address, location, locationId, totalProperties, totalAgents, totalSuperAgents, transactionsCount, ranking, parentId, isMainBranch, totalBranches, awards[], description}`, `agency.propertyCounts.{residentialSale, residentialRent, commercialSale, commercialRent}`.

### `/agency/listings`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{type, id, listingId, title, propertyType, dealType, price, currency, rentFrequency, bedrooms, bathrooms, size, sizeUnit, pricePerArea, plotSize, builtUpArea, location, locationId, images[], isVerified, isFeatured, isNewConstruction, isPriceDrop, reference, listedDate, deliveryDate, url}`, `searchResults[].coordinates.{lat, lon}`, `searchResults[].agent.{id, name, image, isSuperAgent, rating, reviewCount, languages[]}`, `searchResults[].broker.{id, name, logo}`.
