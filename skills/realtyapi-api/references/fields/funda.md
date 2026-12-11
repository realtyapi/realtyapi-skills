# Funda: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../funda.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, tinyId, url, objectType, offeringType, isSoldOrRented, constructionType, publicationDate, salesHistory, labels[], description, photos[], videos[]}`, `detail.price.{display, value, rentDisplay, rentValue, isAuction}`, `detail.coordinates.{lat, lng}`, `detail.address.{title, subtitle, houseNumber, houseNumberExtension, neighbourhood, neighbourhoodIdentifier, city, province, country}`, `detail.fastView.{livingArea, plotArea, bedrooms, energyLabel}`, `detail.popularity.{views, saves, listedOnFunda}`, `detail.characteristics[].{title, id, items[]}`, `detail.agents[].{id, name, association, phone, logoUrl, bannerUrl, contactingEnabled}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, offeringType, objectType, type, status, bedrooms, rooms, floorArea, plotArea, energyLabel, constructionType, zoning, publishDate, availableMediaTypes[], photos[]}`, `searchResults[].price.{value, type, priceType, condition}`, `searchResults[].address.{street, houseNumber, houseNumberSuffix, postalCode, neighbourhood, wijk, city, municipality, province, country}`, `searchResults[].agents[].{id, officeId, name, association, isPrimary, logoUrl, url}`.

### `/search/byarea`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, offeringType, objectType, type, status, bedrooms, rooms, floorArea, plotArea, energyLabel, constructionType, zoning, publishDate, availableMediaTypes[], photos[]}`, `searchResults[].price.{value, type, priceType, condition}`, `searchResults[].address.{street, houseNumber, houseNumberSuffix, postalCode, neighbourhood, wijk, city, municipality, province, country}`, `searchResults[].agents[].{id, officeId, name, association, isPrimary, logoUrl, url}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, offeringType, objectType, type, status, bedrooms, rooms, floorArea, plotArea, energyLabel, constructionType, zoning, publishDate, availableMediaTypes[], photos[]}`, `searchResults[].price.{value, type, priceType, condition}`, `searchResults[].address.{street, houseNumber, houseNumberSuffix, postalCode, neighbourhood, wijk, city, municipality, province, country}`, `searchResults[].agents[].{id, officeId, name, association, isPrimary, logoUrl, url}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{id, name, type, synonyms[]}`, `searchResults[].centroid.{lat, lng}`, `searchResults[].parents[].{name, id, type}`.

### `/agent/details`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, uuid, name, affiliation, type, geoIdentifier, slogan, description, logoUrl, languages[], services[], hasListings, reviewsUrl}`, `agent.contact.{email, phone, website}`, `agent.contact.address.{street, number, addition, postcode, city}`, `agent.openingHours[].{day, byAppointment, times[]}`, `agent.socialMedia.{facebook, instagram, linkedin, twitter, whatsapp}`, `agent.certificates[].{value, description}`, `agent.employees[].{name, function, photoUrl}`, `agent.reviews.{average, count, selectivityPercentage}`, `agent.reviews.sample[].{date, average, transactionType, text}`.
