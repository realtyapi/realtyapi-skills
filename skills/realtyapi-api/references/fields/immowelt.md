# Immowelt: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../immowelt.md`) shows the most useful ones.

### `/details/similar`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{id, legacyId, url, title, searchType, propertyType, price, priceLabel, prices[], rooms, livingSpace, floor, availability, keyFacts[], energyClass, createdDate, updatedDate}`, `searchResults[].address.{street, district, city, zipCode, country}`, `searchResults[].description.{headline, description}`, `searchResults[].description.metadata.language`, `searchResults[].agent.{name, type, logo, contact}`, `searchResults[].photos[].{url, caption}`, `searchResults[].floorPlans[].{url, caption}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, legacyId, url, title, searchType, propertyType, price, priceLabel, prices[], rooms, livingSpace, floor, availability, keyFacts[], energyClass, createdDate, updatedDate}`, `searchResults[].address.{street, district, city, zipCode, country}`, `searchResults[].description.{headline, description}`, `searchResults[].description.metadata.language`, `searchResults[].agent.{name, type, logo, contact}`, `searchResults[].photos[].{url, caption}`, `searchResults[].floorPlans[].{url, caption}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, legacyId, url, title, searchType, propertyType, price, priceLabel, rooms, livingSpace, floor, availability, keyFacts[], energyClass, createdDate, updatedDate}`, `searchResults[].prices[].{label, value}`, `searchResults[].address.{street, district, city, zipCode, country}`, `searchResults[].description.{headline, description}`, `searchResults[].description.metadata.language`, `searchResults[].agent.{name, type, logo, contact}`, `searchResults[].photos[].{url, caption}`, `searchResults[].floorPlans[].{url, caption}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{id, type, name, zipCode, placeId, label, postalCodes[]}`, `searchResults[].parents[].{id, type, name}`, `searchResults[].coordinates.{lat, lon}`.

### `/agent/search`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{name, type, logo, listingCount, sampleListingId}`.
