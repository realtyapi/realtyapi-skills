# Domain: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../domain.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingType, lifecycleStatus, searchType, headline, description, price, propertyType, bedrooms, bathrooms, landArea, features[], photos[], floorplans[], hasVideo, photoCount, daysOnMarket, isAuction, seoUrl, listingUrl}`, `detail.address.{full, streetNumber, street, suburb, postcode, state, region, area, suburbId}`, `detail.geoLocation.{latitude, longitude}`, `detail.agency.{id, name, type, address, logo, banner, colorHex, profileSlug}`, `detail.agency.agents[].{name, agentId, email, photo, phones[], profileSlug}`, `detail.schools[].{id, name, address, yearRange, educationLevel, gender, system, websiteUrl}`, `detail.schools[].geoLocation.{latitude, longitude}`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingType, lifecycleStatus, searchType, headline, description, price, propertyType, bedrooms, bathrooms, landArea, features[], photos[], floorplans[], hasVideo, photoCount, daysOnMarket, isAuction, seoUrl, listingUrl}`, `detail.address.{full, streetNumber, street, suburb, postcode, state, region, area, suburbId}`, `detail.geoLocation.{latitude, longitude}`, `detail.agency.{id, name, type, address, logo, banner, colorHex, profileSlug}`, `detail.agency.agents[].{name, agentId, email, photo, phones[], profileSlug}`, `detail.schools[].{id, name, address, yearRange, educationLevel, gender, system, websiteUrl}`, `detail.schools[].geoLocation.{latitude, longitude}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingType, headline, price, propertyType, bedrooms, bathrooms, dateListed, features[], photos[], hasVideo, photoCount, listingUrl, lifecycleStatus}`, `searchResults[].address.{full, unitNumber, streetNumber, street, suburb, postcode, state}`, `searchResults[].geoLocation.{latitude, longitude}`, `searchResults[].agency.{id, name, logo, colorHex, agents[]}`, `searchResults[].inspections[].{open, close}`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingType, lifecycleStatus, headline, price, propertyType, bedrooms, bathrooms, carspaces, dateListed, features[], photos[], hasVideo, photoCount, listingUrl}`, `searchResults[].address.{full, unitNumber, streetNumber, street, suburb, postcode, state}`, `searchResults[].geoLocation.{latitude, longitude}`, `searchResults[].agency.{id, name, logo, colorHex, agents[]}`, `searchResults[].inspections[].{open, close}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingType, headline, price, propertyType, bedrooms, bathrooms, dateListed, features[], photos[], hasVideo, photoCount, listingUrl}`, `searchResults[].address.{full, unitNumber, streetNumber, street, suburb, postcode, state}`, `searchResults[].geoLocation.{latitude, longitude}`, `searchResults[].agency.{id, name, logo, colorHex, agents[]}`, `searchResults[].inspections[].{open, close}`.

### `/agent/search`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `type`, `total`, `nextPage`, `resultCount`, `page`, `searchResults[].{id, agentId, name, jobTitle, phone, mobile, hasEmail, photo, profileSlug, profileUrl}`, `searchResults[].stats.{forSale, sold, forRent, leased}`, `searchResults[].agency.{id, name, logo, colorHex}`.

### `/agent/details`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, agentId, type, name, jobTitle, phone, mobile, hasEmail, photo, address, profileTier, profileSlug, profileUrl}`, `agent.social.{linkedin, instagram}`, `agent.stats.{forSale, sold, forRent, leased}`, `agent.rating.{reviews, stars}`, `agent.agency.{id, name, logo, website}`.

### `/agent/listings`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `page`, `counts.{sale, sold, lease, leased}`, `listings[].{id, saleType, price, bedrooms, bathrooms, carspaces, isRural, photos[], listingUrl}`, `listings[].address.{full, suburb, suburbId, state, postcode}`, `listings[].geoLocation.{latitude, longitude}`.

### `/agent/reviews`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `page`, `rating.{reviews, stars}`, `reviews[].{title, description, reviewerName, date, rating, type, isRecommended, url, propertyType, bedrooms, bathrooms, carspaces, address, suburb, state, postcode}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `suggestions[].{type, displayName, name, slug, state, postcode, area, region}`.
