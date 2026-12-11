# Trulia: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../trulia.md`) shows the most useful ones.

### `/details/byaddress`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingId, listingType, url, address, city, state, zipCode, county, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, bathroomSummary, floorSpace, description, isOffMarket, heroImage, photos[], photoCount, floorPlans[], hasStreetView, tags[], homeHighlightsSummary, openHouses[], nearbyHomes[], isSaveable, isShareable}`, `detail.neighborhood.{name, locationId, attribution, homesForSaleCount, homesForRentCount, ratings[]}`, `detail.neighborhood.forSalePriceRange.{min, max}`, `detail.neighborhood.forRentPriceRange.{min, max}`, `detail.priceChange.priceChangeValue.price`, `detail.priceChange.previousPrice.formattedPrice`, `detail.priceChange.priceChangeDirection`, `detail.homeHighlights[].{name, value, icon}`, `detail.homeFacts[].{category, attributes[]}`, `detail.priceHistory[].{date, event, source, price, priceChange}`, `detail.taxes.lastUpdated`, `detail.taxes.currentAssessment.{year, taxPaid, totalAssessment, breakdown[]}`, `detail.taxes.history[].{year, taxPaid, totalAssessment, breakdown[]}`, `detail.hoaFee.{amount, period}`, `detail.listingProvidedBy.{summary[], attribution, logoUrl, lastChecked}`, `detail.listingProvidedBy.items[].{name, value, url}`, `detail.schools.assigned[].{id, name, rating, grades, type, category[], studentCount, address, city, state, zipCode, latitude, longitude, url}`, `detail.schools.nearby[].{id, name, rating, grades, type, category[], studentCount, address, city, state, zipCode, latitude, longitude, url}`, `detail.schools.categories[].{displayName, name, count}`, `detail.localAmenities.categories[]`, `detail.localAmenities.items[].{name, category, subcategory, rating, reviewCount, address, city, state, latitude, longitude, image, url}`, `detail.demographics.zipCode`, `detail.demographics.stats[].{category, title, value}`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingId, listingType, url, address, city, state, zipCode, county, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, bathroomSummary, floorSpace, description, isOffMarket, heroImage, photos[], photoCount, floorPlans[], hasStreetView, tags[], homeHighlightsSummary, openHouses[], nearbyHomes[], isSaveable, isShareable}`, `detail.neighborhood.{name, locationId, attribution, homesForSaleCount, homesForRentCount, ratings[]}`, `detail.neighborhood.forSalePriceRange.{min, max}`, `detail.neighborhood.forRentPriceRange.{min, max}`, `detail.priceChange.priceChangeValue.price`, `detail.priceChange.previousPrice.formattedPrice`, `detail.priceChange.priceChangeDirection`, `detail.homeHighlights[].{name, value, icon}`, `detail.homeFacts[].{category, attributes[]}`, `detail.priceHistory[].{date, event, source, price}`, `detail.taxes.lastUpdated`, `detail.taxes.currentAssessment.{year, taxPaid, totalAssessment, breakdown[]}`, `detail.taxes.history[].{year, taxPaid, totalAssessment, breakdown[]}`, `detail.hoaFee.{amount, period}`, `detail.listingProvidedBy.{summary[], attribution, logoUrl, lastChecked}`, `detail.listingProvidedBy.items[].{name, value, url}`, `detail.schools.assigned[].{id, name, rating, grades, type, category[], studentCount, address, city, state, zipCode, latitude, longitude, url}`, `detail.schools.nearby[].{id, name, rating, grades, type, category[], studentCount, address, city, state, zipCode, latitude, longitude, url}`, `detail.schools.categories[].{displayName, name, count}`, `detail.localAmenities.categories[]`, `detail.localAmenities.items[].{name, category, subcategory, rating, reviewCount, address, city, state, latitude, longitude, image, url}`, `detail.demographics.zipCode`, `detail.demographics.stats[].{category, title, value}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `results[].{title, details, searchEncodedHash, type}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

### `/search/byzip`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

### `/amenities`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{categories[], count}`, `detail.items[].{name, category, subcategory, rating, reviewCount, address, city, state, latitude, longitude, image, url}`.

### `/similar`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.
