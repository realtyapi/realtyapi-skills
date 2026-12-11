# Otodom: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../otodom.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, title, slug, url, description, advertType, advertiserType, market, status, referenceId, externalId, createdAt, modifiedAt, images[], floorPlans[], agency}`, `detail.price.{value, currency, label}`, `detail.characteristics.price.{value, label, currency}`, `detail.characteristics.price_per_m.{value, label, currency}`, `detail.characteristics.m.{value, label, currency}`, `detail.characteristics.market.{value, label, currency}`, `detail.characteristics.building_type.{value, label, currency}`, `detail.characteristics.floor_no.{value, label, currency}`, `detail.characteristics.construction_status.{value, label, currency}`, `detail.characteristics.building_ownership.{value, label, currency}`, `detail.characteristics.rooms_num.{value, label, currency}`, `detail.characteristics.build_year.{value, label, currency}`, `detail.characteristics.building_floors_num.{value, label, currency}`, `detail.characteristics.free_from.{value, label, currency}`, `detail.topInformation[].{label, values[], unit}`, `detail.additionalInformation[].{label, values[], unit}`, `detail.location.{domainId, latitude, longitude, street, district, city, county, province, postalCode, hierarchy[]}`, `detail.links.{localPlanUrl, walkaroundUrl, videoUrl, view3dUrl}`, `detail.owner.{id, name, type, phones[]}`, `detail.owner.contacts[].{name, phone}`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, title, slug, url, description, advertType, advertiserType, market, status, referenceId, externalId, createdAt, modifiedAt, images[], floorPlans[], agency}`, `detail.price.{value, currency, label}`, `detail.characteristics.price.{value, label, currency}`, `detail.characteristics.price_per_m.{value, label, currency}`, `detail.characteristics.m.{value, label, currency}`, `detail.characteristics.market.{value, label, currency}`, `detail.characteristics.building_type.{value, label, currency}`, `detail.characteristics.floor_no.{value, label, currency}`, `detail.characteristics.construction_status.{value, label, currency}`, `detail.characteristics.building_ownership.{value, label, currency}`, `detail.characteristics.rooms_num.{value, label, currency}`, `detail.characteristics.build_year.{value, label, currency}`, `detail.characteristics.building_floors_num.{value, label, currency}`, `detail.characteristics.free_from.{value, label, currency}`, `detail.topInformation[].{label, values[], unit}`, `detail.additionalInformation[].{label, values[], unit}`, `detail.location.{domainId, latitude, longitude, street, district, city, county, province, postalCode, hierarchy[]}`, `detail.links.{localPlanUrl, walkaroundUrl, videoUrl, view3dUrl}`, `detail.owner.{id, name, type, phones[]}`, `detail.owner.contacts[].{name, phone}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, type, latitude, longitude, cityId, regionId}`.

### `/search/byzip`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, rentPrice, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/search/bypolygon`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, title, slug, url, propertyType, transaction, areaInSquareMeters, terrainAreaInSquareMeters, rooms, floor, hidePrice, isPrivateOwner, isExclusiveOffer, isPromoted, dateCreated, shortDescription, images[], totalImages}`, `searchResults[].price.{value, currency}`, `searchResults[].rentPrice.{value, currency}`, `searchResults[].pricePerSquareMeter.{value, currency}`, `searchResults[].location.{city, province, street, hierarchy[]}`, `searchResults[].agency.{id, name, imageUrl, type}`.
