# Apartments.com: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../apartments.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listingKey, name, phone, oneLineAddress, latitude, longitude, description, rating, rentRange, priceRange, bedRange, propertyType, listingStyle, specialties[], specialtiesText, availabilityText, hasAvailabilities, isMultifamily, isFurnished, yearBuilt, unitCount, storyCount, amenityNames[], leaseTerms, propertyWebsiteUri, lastModifiedDate, primaryImage, photoCount}`, `detail.address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `detail.amenities[].{t, name, categoryId, groups[]}`, `detail.availabilities[].{name, details[], matchType}`, `detail.schools[].{t, n, schools[]}`, `detail.transits[].{t, n, stops[]}`, `detail.submarket.{i, name}`, `detail.officeHours[].{day, dayIso, timeRange}`, `detail.petPolicies[].{type, desc, monetaryUnitId}`, `detail.parkingPolicies[].{type, desc, areAssignedAvailable}`, `detail.specialOffer.{header, body, expires, expiresText}`, `detail.managementCompany.logo.{h, w, uri}`, `detail.managementCompany.{companyId, name}`, `detail.onetimeExpenses[].{amount, type}`, `detail.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`, `detail.reviews[].{key, title, text, isOwner, submissionDate, rating, comments[]}`, `detail.fees.{id, propertyID, key}`, `detail.fees.propertyFee.{entityId, fees[], parkingFees[], petPolicies[], parkingPolicies[], residentialProfileId, isVisitorParkingAvailableFlag, isPetNegotiableFlag, noParkingAvailableFlag, noPetsAllowedFlag, maxPetsAllowed, maxParkingSpacesAllowed, maxStorageUnitsAllowed, feeInheritanceEnabled}`, `detail.fees.modelFees[].entityId`, `detail.fees.unitFees[].{modelID, entityId}`, `detail.walkScore.{walk, walkDesc, transit, transitDesc, bike, bikeDesc}`, `detail.photos[].{url, caption, width, height, type}`, `detail.floorPlans[].{url, caption, width, height, type}`, `detail.raw.{name, oneLineAddress, adLevel, type, desc, freshText, leaseTerms, location[], bedRange, rentRange, petTolerance, phone, rating, preciseBlendedRating, communityRating, hasLeadEmail, hasEmail, isFromFeed, finderSiteUri, i, id, listingStyle, isFurnished, storyCount, unitCount, yearBuilt, listHubUri, propertyWebsiteUri, uiFlags, status, lastModifiedDate, isMultifamily, apartmentStyle, hasFeeTransparency, priceRange, hasText, key}`, `detail.raw.address.{cc, lineOne, lineTwo, l, s, pc}`, `detail.raw.specialOffer.{header, body, expires, expiresText}`, `detail.raw.onetimeExpenses[].{amount, type}`, `detail.raw.officeHours[].{day, dayIso, timeRange}`, `detail.raw.managementCompany.logo.{h, w, uri}`, `detail.raw.managementCompany.{companyId, name}`, `detail.raw.parkingPolicies[].{type, desc, areAssignedAvailable}`, `detail.raw.petPolicies[].{type, desc, monetaryUnitId}`, `detail.raw.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`, `detail.raw.schools[].{t, n, schools[]}`, `detail.raw.availabilities[].{name, details[], matchType}`, `detail.raw.transits[].{t, n, stops[]}`, `detail.raw.amenities[].{t, name, categoryId, groups[]}`, `detail.raw.submarket.{i, name}`, `detail.raw.review.{key, title, text, isOwner, submissionDate, rating, comments[]}`, `detail.raw.reviews[].{key, title, text, isOwner, submissionDate, rating, comments[]}`, `detail.raw.listingSetting.{carouselModelImagesOptOut, carouselUnitImagesOptOut, carouselModelFloorPlanOptOut, carouselUnitFloorPlanOptOut}`, `detail.raw.specialty.senior.minimumAge`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listingKey, name, phone, oneLineAddress, latitude, longitude, description, rating, rentRange, priceRange, bedRange, propertyType, listingStyle, specialties[], specialtiesText, availabilityText, hasAvailabilities, isMultifamily, isFurnished, yearBuilt, unitCount, storyCount, amenityNames[], parkingPolicies, leaseTerms, reviews, propertyWebsiteUri, lastModifiedDate, primaryImage, photoCount}`, `detail.address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `detail.amenities[].{t, name, categoryId, groups[]}`, `detail.availabilities[].{name, details[], matchType}`, `detail.schools[].{t, n, schools[]}`, `detail.transits[].{t, n, stops[]}`, `detail.submarket.{i, name}`, `detail.officeHours[].{day, dayIso, timeRange}`, `detail.petPolicies[].{type, desc, deposit, rent, fee, minFee, maxFee, petLimit, monetaryUnitId}`, `detail.specialOffer.{header, body, expires, expiresText}`, `detail.managementCompany.logo.{h, w, uri}`, `detail.managementCompany.{companyId, name}`, `detail.onetimeExpenses[].{amount, type}`, `detail.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`, `detail.fees.{id, propertyID, key}`, `detail.fees.propertyFee.{entityId, petFees[], petPolicies[], residentialProfileId, isVisitorParkingAvailableFlag, feeInheritanceEnabled}`, `detail.fees.modelFees[].entityId`, `detail.fees.unitFees[].{modelID, entityId}`, `detail.walkScore.{walk, walkDesc, transit, transitDesc, bike, bikeDesc}`, `detail.photos[].{url, caption, width, height, type}`, `detail.floorPlans[].{url, caption, width, height, type}`, `detail.raw.{name, oneLineAddress, adLevel, type, desc, freshText, leaseTerms, minLeaseTermMonths, maxLeaseTermMonths, location[], bedRange, rentRange, phone, rating, preciseBlendedRating, hasLeadEmail, hasEmail, isFromFeed, finderSiteUri, i, id, listingStyle, isFurnished, storyCount, unitCount, yearBuilt, propertyWebsiteUri, uiFlags, status, lastModifiedDate, isMultifamily,  isPlusAdLevel, apartmentStyle, hasFeeTransparency, priceRange, hasText, key}`, `detail.raw.address.{cc, lineOne, lineTwo, l, s, pc}`, `detail.raw.specialOffer.{header, body, expires, expiresText}`, `detail.raw.onetimeExpenses[].{amount, type}`, `detail.raw.officeHours[].{day, dayIso, timeRange}`, `detail.raw.managementCompany.logo.{h, w, uri}`, `detail.raw.managementCompany.{companyId, name}`, `detail.raw.petPolicies[].{type, desc, deposit, rent, fee, minFee, maxFee, petLimit, monetaryUnitId}`, `detail.raw.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`, `detail.raw.schools[].{t, n, schools[]}`, `detail.raw.colleges[].{collegeId, assignmentType}`, `detail.raw.availabilities[].{name, details[], matchType}`, `detail.raw.transits[].{t, n, stops[]}`, `detail.raw.amenities[].{t, name, categoryId, groups[]}`, `detail.raw.submarket.{i, name}`, `detail.raw.listingSetting.{carouselModelImagesOptOut, carouselUnitImagesOptOut, carouselModelFloorPlanOptOut, carouselUnitFloorPlanOptOut}`, `detail.raw.specialty.senior.minimumAge`.

### `/details/byaddress`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listingKey, name, phone, oneLineAddress, latitude, longitude, description, rating, rentRange, priceRange, bedRange, propertyType, listingStyle, specialties[], specialtiesText, availabilityText, hasAvailabilities, isMultifamily, isFurnished, yearBuilt, unitCount, storyCount, amenityNames[], parkingPolicies, leaseTerms, reviews, propertyWebsiteUri, lastModifiedDate, primaryImage, photoCount}`, `detail.address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `detail.amenities[].{t, name, categoryId, groups[]}`, `detail.availabilities[].{name, details[], matchType}`, `detail.schools[].{t, n, schools[]}`, `detail.transits[].{t, n, stops[]}`, `detail.submarket.{i, name}`, `detail.officeHours[].{day, dayIso, timeRange}`, `detail.petPolicies[].{type, desc, deposit, rent, fee, minFee, maxFee, petLimit, monetaryUnitId}`, `detail.specialOffer.{header, body, expires, expiresText}`, `detail.managementCompany.logo.{h, w, uri}`, `detail.managementCompany.{companyId, name}`, `detail.onetimeExpenses[].{amount, type}`, `detail.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`, `detail.fees.{id, propertyID, key}`, `detail.fees.propertyFee.{entityId, petFees[], petPolicies[], residentialProfileId, isVisitorParkingAvailableFlag, feeInheritanceEnabled}`, `detail.fees.modelFees[].entityId`, `detail.fees.unitFees[].{modelID, entityId}`, `detail.walkScore.{walk, walkDesc, transit, transitDesc, bike, bikeDesc}`, `detail.photos[].{url, caption, width, height, type}`, `detail.floorPlans[].{url, caption, width, height, type}`, `detail.raw.{name, oneLineAddress, adLevel, type, desc, freshText, leaseTerms, minLeaseTermMonths, maxLeaseTermMonths, location[], bedRange, rentRange, phone, rating, preciseBlendedRating, hasLeadEmail, hasEmail, isFromFeed, finderSiteUri, i, id, listingStyle, isFurnished, storyCount, unitCount, yearBuilt, propertyWebsiteUri, uiFlags, status, lastModifiedDate, isMultifamily,  isPlusAdLevel, apartmentStyle, hasFeeTransparency, priceRange, hasText, key}`, `detail.raw.address.{cc, lineOne, lineTwo, l, s, pc}`, `detail.raw.specialOffer.{header, body, expires, expiresText}`, `detail.raw.onetimeExpenses[].{amount, type}`, `detail.raw.officeHours[].{day, dayIso, timeRange}`, `detail.raw.managementCompany.logo.{h, w, uri}`, `detail.raw.managementCompany.{companyId, name}`, `detail.raw.petPolicies[].{type, desc, deposit, rent, fee, minFee, maxFee, petLimit, monetaryUnitId}`, `detail.raw.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`, `detail.raw.schools[].{t, n, schools[]}`, `detail.raw.colleges[].{collegeId, assignmentType}`, `detail.raw.availabilities[].{name, details[], matchType}`, `detail.raw.transits[].{t, n, stops[]}`, `detail.raw.amenities[].{t, name, categoryId, groups[]}`, `detail.raw.submarket.{i, name}`, `detail.raw.listingSetting.{carouselModelImagesOptOut, carouselUnitImagesOptOut, carouselModelFloorPlanOptOut, carouselUnitFloorPlanOptOut}`, `detail.raw.specialty.senior.minimumAge`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{id, displayText, type, typeCode, lat, lon, box[], placeId, externalId, isHospitality}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/byzip`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/bypolygon`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/byregionid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/details/info`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `info.{listingKey, id, name, phone, rating, preciseBlendedRating, communityRating, description, headline, freshText, oneLineAddress, location[], bedRange, rentRange, priceRange, yearBuilt, unitCount, storyCount, isFurnished, isMultifamily, apartmentStyle, specialties, specialtiesText, propertyWebsiteUri, finderSiteUri, lastModifiedDate, status}`, `info.address.{cc, lineOne, lineTwo, l, s, pc}`.

### `/details/amenities`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `amenities[].{category, categoryId}`, `amenities[].groups[].{id, name, items[]}`.

### `/details/availabilities`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `availabilities[].name`, `availabilities[].details[].{area, rentRange, mk, availabilityText, availabilityDate, modelName, beds, baths, bedNum, bathNum, rentPricingType, priceRange, floorPlanThumbnail}`.

### `/details/schools`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `schools[].category`, `schools[].schools[].{name, grades, rating, street, address, enrollment, phone, assigned, location[], districtId, districtName, levelDisplay}`.

### `/details/transits`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `transits[].category`, `transits[].stops[].{name, dist, drive, walk, location[], logoAttachments[]}`.

### `/details/officehours`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `officeHours[].{day, dayIso, timeRange}`.

### `/details/petpolicy`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `petPolicies[].{type, desc, monetaryUnitId}`.

### `/details/parkingpolicy`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `parkingPolicies[].{type, desc, areAssignedAvailable}`.

### `/details/leaseterms`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `leaseTerms.{leaseTerms, minLeaseTermMonths, maxLeaseTermMonths}`.

### `/details/management`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `management.{companyId, companyName, phone}`, `management.submarket.{i, name}`.

### `/details/expenses`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `expenses.onetimeExpenses[].{amount, type}`, `expenses.{customFees[], hasFeeTransparency}`, `expenses.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`.

### `/details/photos`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `photos[].{url, caption, width, height, type}`.

### `/details/attachments`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `attachments[].{k, ak, u, t, c, rs, w, h}`.

### `/details/walkscore`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `walkscore.{walk, walkDesc, transit, transitDesc, bike, bikeDesc}`.

### `/details/fees`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `fees.{id, propertyID, key}`, `fees.propertyFee.{entityId, residentialProfileId, isVisitorParkingAvailableFlag, isPetNegotiableFlag, noParkingAvailableFlag, noPetsAllowedFlag, maxPetsAllowed, maxParkingSpacesAllowed, maxStorageUnitsAllowed, feeInheritanceEnabled}`, `fees.propertyFee.fees[].{apartmentFeeType, id, apartmentFeeCategory, residentialProfileId, feeAmountType, feeDisplayName, feeFixedAmount, feeAmount, feeFrequency, feeDueAt, monetaryUnit, isFeeRequiredFlag, isEnabledFlag, feeMethodType}`, `fees.propertyFee.parkingFees[].{residentialPolicyType, residentialPolicyUnitType, policyEntityID, apartmentFeeType, id, apartmentFeeCategory, residentialProfileId, feeAmountType, feeDisplayName, feeFixedAmount, feeAmount, feeFrequency, monetaryUnit, isFeeRecurringFlag, isEnabledFlag, maxUnitsAllowed, feeMethodType}`, `fees.propertyFee.petPolicies[].petType`, `fees.propertyFee.parkingPolicies[].{assignedSpacesAvailableFlag, numSpaces, parkingType}`, `fees.modelFees[].entityId`, `fees.unitFees[].{modelID, entityId}`.

### `/details/rentalcosts`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `rentalCosts.rentals[].{minRent, maxRent, bedCount, bathCount, onetimeCosts[], area, rentRange, mk, availabilityText, availabilityDate, modelName, beds, baths, bedNum, bathNum, rentPricingType, priceRange}`, `rentalCosts.{currencySymbol, currencyCode}`.

### `/details/similar`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/details/reviews`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{key, title, text, isOwner, submissionDate, rating}`, `searchResults[].comments[].{text, createdDate}`.
