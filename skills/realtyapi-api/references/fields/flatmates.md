# Flatmates: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../flatmates.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingKind, type, link, status, memberId, listerName, title, subheading, address, propertyType, bedroomCount, bathroomCount, occupantCount, description, occupantsDescription, internetConnection, parking, parkingDescription, preferences[], images[], activatedAt, earlyBird, disasterRelief}`, `detail.rooms[].{id, status, name, rent, deposit, bills, roomType, bathroomType, furnishings, bedSize, genderPreference, dateAvailable, minStay, maxStay, features[]}`, `detail.location.{suburb, city, state, postcode, country, key, latitude, longitude}`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingKind, type, link, status, memberId, listerName, title, subheading, address, propertyType, bedroomCount, bathroomCount, occupantCount, description, occupantsDescription, internetConnection, parking, parkingDescription, preferences[], images[], activatedAt, earlyBird, disasterRelief}`, `detail.rooms[].{id, status, name, rent, deposit, bills, roomType, bathroomType, furnishings, bedSize, genderPreference, dateAvailable, minStay, maxStay, features[]}`, `detail.location.{suburb, city, state, postcode, country, key, latitude, longitude}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchUrl`, `searchPath`, `searchResults[].{id, link, listingKind, type, heading, label, rent, availability, idVerified, badge, images[], address, bedroomCount, bathroomCount, occupantCount}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchUrl`, `searchPath`, `searchResults[].{id, link, listingKind, type, heading, label, rent, availability, idVerified, badge, images[], address, bedroomCount, bathroomCount, occupantCount}`.

### `/search/surrounding`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{id, link, listingKind, type, heading, label, rent, availability, idVerified, badge, images[], address, bedroomCount, bathroomCount, occupantCount}`.

### `/member/listings`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `memberId`, `resultCount`, `listings[].{id, listingKind, path, rent, availability, images[], heading, address}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{key, locationType, title, shortTitle}`.

### `/filters`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `filters.{searchType[], sort[], propertyType[], roomType[], bathroomType[], furnishingType[], parkingType[], billsIncluded[], propertyAcceptGenderType[], propertyAcceptTypes[], flatmateGenderType[], personProfessionTypes[], flatmatePreferenceTypes[], lengthOfStay[], locationType[]}`, `ranges.{budgetRange, ageRange, stayRange, numberOfBedroom, page, dateAvailable, keywords}`.
