# Auction.com: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../auction.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, estimatedValue, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, financingAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, venueType, photo, marketingTags[], photos[]}`, `detail.auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `detail.event.{eventCode, trusteeSale}`, `detail.estimatedValueRange.{estimated, low, high}`, `detail.sellingMethod.{type, startingBidAmount, currentHighestBid, bidCount, reserveStatus, segmentStatus, currentIncrementAmount, winningBidAmount, startDate, initialEndDate}`, `detail.foreclosureFinancials.{itemNumber, redemptionExpirationDate}`, `detail.sellerTerms.inspection_terms.{is_option_contingency, is_contingency}`, `detail.sellerTerms.leaseback_terms.{leaseback_period_in_days, leaseback_period_rent}`, `detail.sellerTerms.finance_terms.{finance_preference, is_contingency}`, `detail.sellerTerms.intent`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, estimatedValue, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, financingAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, venueType, photo, marketingTags[], photos[]}`, `detail.auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `detail.event.{eventCode, trusteeSale}`, `detail.estimatedValueRange.{estimated, low, high}`, `detail.sellingMethod.{type, startingBidAmount, currentHighestBid, bidCount, reserveStatus, segmentStatus, currentIncrementAmount, winningBidAmount, startDate, initialEndDate}`, `detail.foreclosureFinancials.itemNumber`, `detail.sellerTerms.inspection_terms.{is_option_contingency, is_contingency}`, `detail.sellerTerms.leaseback_terms.{leaseback_period_in_days, leaseback_period_rent}`, `detail.sellerTerms.finance_terms.{finance_preference, is_contingency}`, `detail.sellerTerms.intent`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{value, type, city, county, state, urn, latitude, longitude}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, photo, photoCount, marketingTags[], estimatedValue}`, `searchResults[].auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `searchResults[].event.{eventCode, trusteeSale}`, `searchResults[].estimatedValueRange.{estimated, low, high}`, `searchResults[].sellingMethod.{type, startingBidAmount, bidCount, reserveStatus, segmentStatus, currentIncrementAmount, startDate, initialEndDate}`.

### `/search/byzip`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, isReserveDisplayed, buyerPremiumAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, venueType, photo, photoCount, marketingTags[]}`, `searchResults[].auction.{startDate, auctionStartDateTime, isOnline}`, `searchResults[].event.{eventCode, trusteeSale}`, `searchResults[].estimatedValueRange.{estimated, low, high}`, `searchResults[].sellingMethod.type`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[]`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[]`.

### `/calendar`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `calendar[].{venueId, eventCode, eventName, venueName, date, venueType, assetType, totalAssets, state, county, city, zipCode, status, auctioncomAuctioneer, venueUrl}`.

### `/calendar/event`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `event.{venueId, eventCode, eventName, venueName, date, startTime, venueType, assetType, totalAssets, status}`, `counts.{all, available, removed}`, `searchResults[].{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, interiorAccessAllowed, isDirectOfferEnabled, venueType, photo, photoCount, marketingTags[]}`, `searchResults[].auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `searchResults[].event.{eventCode, trusteeSale}`, `searchResults[].sellingMethod.{type, startingBidAmount, currentHighestBid, bidCount, reserveStatus, segmentStatus}`.

### `/states`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `states[].{name, abbreviation, stateId}`.

### `/enums`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `enums.{availability[], buyingType[], assetType[], propertyType[], occupancyStatus[], sort[], productType[], venueType[]}`.

### `/sell`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `info.{summary, sellerTypes[], howToSell[], sellerUrl, note}`.
