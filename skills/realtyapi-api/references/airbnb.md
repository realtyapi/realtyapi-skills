# Airbnb (`airbnb.realtyapi.io`)

Data from airbnb.com. Region: Worldwide (short stays). 26 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py airbnb <path> name=value ...` (from the realtyapi-api skill folder).

## Search Airbnb

### `/autocomplete`

Get autocomplete results just like on Airbnb.

- `keyword` (required): Enter any keyword/location to get the auto-completion. e.g. `paris`
- `language_code`: All supported language codes can be found on the /language_codes endpoint. e.g. `en-US`

Answer fields seen in live calls (11 Dec 2026): `message`, `keyword`, `language_code`, `autocomplete_terms[].{place_id, query, suggestion_type, vertical_type, display_name}`, `autocomplete_terms[].location.{offset_start, offset_end, location_name, google_place_id, types[], terms[], country_code, countryCode}`, `autocomplete_terms[].location.bounding_box.{sw_lat, sw_lng, ne_lat, ne_lng}`.

### `/search/homes/bydestination`

Search Airbnb website via destination/location input.

- `searchDestinations` (required): Enter any destination/location to search. e.g. `toronto, canada`
- `checkIn`: - Pick any check‑in date from today onward (sorry, no time travel). - If used, flexibleStayPeriod or months parameters will be ignored
- `checkOut`: - Choose a check‑in date from today onward and a check‑out date after that. - If used, flexibleStayPeriod or months parameters will be ignored
- `flexibleDateFilters`: one of `Exact_dates`, `plusminus_1day`, `plusminus_2days`, `plusminus_3days`, `plusminus_7days`, `plusminus_14days`. Set the flexible days limit
- `months`: one of `None`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`. - Select the number of months for stay - It will automatically select the 1st date of next month to the 1st of last month selected
- `flexibleStayPeriod`: one of `Weekend`, `Week`, `Month`
- `goAnytimeMonths`: - Type the month's name in lowercase, separated with a comma. - Lists that are available anytime within the selected months will show. e.g. `january,february,march`
- `adults`: Ages 13 or above. e.g. `2`
- `children`: Ages 2-12
- `infants`: Ages 2 or below
- `pets`
- `nextPageCursor`: Enter the value found from the last page's response. Ex. eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNiwidmVyc2lvbiI6MX0=
- `imFlexibleOfDestination`: Search for any random places/destination
- `resultsType`: one of `search_results`, `map_results`, `map_plus_search_results`. What do you want to get as output: - search_results: the list of places. - map_results: results from the map. - Both: Combine both types. ----------------- Search Result Filters -----------------
- `typeOfPlace`: one of `Any_type`, `Room`, `Entire_home`
- `currency`: e.g. `USD`
- `priceRangeMin`: e.g. `20`
- `priceRangeMax`: e.g. `5000`
- `bedrooms`: e.g. `2`
- `beds`: e.g. `2`
- `bathrooms`: e.g. `2`
- `amenities`: Put amenities numbers separated with a comma. Ex. 4, 8, 33 - You can find the list of amenities in the /filter/amenities endpoint
- `bookingOptions`: Separate with a comma: - Available Filters: instant book, self checkin, allow pets, free cancellation - You can set one or more
- `guestFavorite`
- `luxuryHomes`
- `superhost`
- `propertyType`: Separate with a comma: - Available Options: House, Flat, Guest house, Hotel - You can set one or more
- `accessibilityFeatures`: Separate with a comma: - Available values can be found at the /filter/accessibility endpoint. - Example: 110, 111, 291
- `hostLanguages`: Separate with a comma: - Available values can be found at the /filter/host_language endpoint. - Example: zh, de

Answer fields seen in live calls (11 Dec 2026): `message`, `nextPageCursor`, `previousPageCursor`, `resultsFound`, `searchResults[].{stayListingId, listingParamOverrides, avgRatingLocalized, avgRatingA11yLabel, paymentMessages, pricingQuote, passportData, title, subtitle, propertyId}`, `searchResults[].structuredDisplayPrice.primaryLine.{price, qualifier, accessibilityLabel, trailing, concatQualifierLeft}`, `searchResults[].structuredDisplayPrice.{secondaryLine, explanationDataDisplayPosition, displayPriceStyle}`, `searchResults[].structuredDisplayPrice.explanationData.{title, subtitle, priceDetails[]}`, `searchResults[].structuredDisplayPrice.loggingMetadata.loggingCorrelationId`, `searchResults[].badges[].{textColor, text, borderColor, backgroundColor, style, loggingContext, icon, textAccessibilityLabel}`, `searchResults[].contextualPictures[].{id, picture, caption}`, `searchResults[].demandStayListing.location.{localizedCityName, coordinate}`, `searchResults[].demandStayListing.description.name`, `searchResults[].demandStayListing.{isAutoTranslated, id, availabilityDescription}`, `searchResults[].structuredContent.{mapPrimaryLine[], mapSecondaryLine[], mapCategoryInfo, primaryLine[], secondaryLine[], distance[], reviewSnippet, mapCategoryInfo[]}`, `searchResults[].nameLocalized.localizedStringWithTranslationPreference`, `searchResults[].listingParamOverrides.{adults, children, infants, checkin, checkout, causeId, relaxedAmenityIds[], categoryTag, pets, splitStaysUuid, highlightType, photoId, amenities}`.

### `/search/homes/byplaceid`

Search the Airbnb website via placeId input.

- `placeId` (required): Enter place_id for any location. - Ex. ChIJpTvG15DL1IkRd8S0KlBVNTI. e.g. `ChIJpTvG15DL1IkRd8S0KlBVNTI`
- `checkIn`: - Pick any check‑in date from today onward (sorry, no time travel). - If used, flexibleStayPeriod or months parameters will be ignored
- `checkOut`: - Choose a check‑in date from today onward and a check‑out date after that. - If used, flexibleStayPeriod or months parameters will be ignored
- `flexibleDateFilters`: one of `Exact_dates`, `plusminus_1day`, `plusminus_2days`, `plusminus_3days`, `plusminus_7days`, `plusminus_14days`. Set the flexible days limit
- `months`: one of `None`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`. - Select the number of months for stay - It will automatically select the 1st date of next month to the 1st of last month selected
- `flexibleStayPeriod`: one of `Weekend`, `Week`, `Month`
- `goAnytimeMonths`: - Type the month's name in lowercase, separated with a comma. - Lists that are available anytime within the selected months will show. e.g. `january,february,march`
- `adults`: Ages 13 or above. e.g. `2`
- `children`: Ages 2-12
- `infants`: Ages 2 or below
- `pets`
- `nextPageCursor`: Enter the value found from the last page's response. Ex. eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNiwidmVyc2lvbiI6MX0=
- `imFlexibleOfDestination`: Search for any random places/destination
- `resultsType`: one of `search_results`, `map_results`, `map_plus_search_results`. What do you want to get as output: - search_results: the list of places. - map_results: results from the map. - Both: Combine both types. ----------------- Search Result Filters -----------------
- `typeOfPlace`: one of `Any_type`, `Room`, `Entire_home`
- `currency`: e.g. `USD`
- `priceRangeMin`: e.g. `20`
- `priceRangeMax`: e.g. `5000`
- `bedrooms`: e.g. `2`
- `beds`: e.g. `2`
- `bathrooms`: e.g. `2`
- `amenities`: Put amenities numbers separated with a comma. Ex. 4, 8, 33 - You can find the list of amenities in the /filter/amenities endpoint
- `bookingOptions`: Separate with a comma: - Available Filters: instant book, self checkin, allow pets, free cancellation - You can set one or more
- `guestFavorite`
- `luxuryHomes`
- `superhost`
- `propertyType`: Separate with a comma: - Available Options: House, Flat, Guest house, Hotel - You can set one or more
- `accessibilityFeatures`: Separate with a comma: - Available values can be found at the /filter/accessibility endpoint. - Example: 110, 111, 291
- `hostLanguages`: Separate with a comma: - Available values can be found at the /filter/host_language endpoint. - Example: zh, de

### `/search/homes/bycategory`

Search the Airbnb website via category input.

- `category_tag` (required): Search via category. Find the available list on the /categories endpoint. For example, Tag:4104 is the Countryside category. e.g. `Tag:4104`
- `checkIn`: - Pick any check‑in date from today onward (sorry, no time travel). - If used, flexibleStayPeriod or months parameters will be ignored
- `checkOut`: - Choose a check‑in date from today onward and a check‑out date after that. - If used, flexibleStayPeriod or months parameters will be ignored
- `flexibleDateFilters`: one of `Exact_dates`, `plusminus_1day`, `plusminus_2days`, `plusminus_3days`, `plusminus_7days`, `plusminus_14days`. Set the flexible days limit
- `months`: one of `None`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`. - Select the number of months for stay - It will automatically select the 1st date of next month to the 1st of last month selected
- `flexibleStayPeriod`: one of `Weekend`, `Week`, `Month`
- `goAnytimeMonths`: - Type the month's name in lowercase, separated with a comma. - Lists that are available anytime within the selected months will show. e.g. `january,february,march`
- `adults`: Ages 13 or above. e.g. `2`
- `children`: Ages 2-12
- `infants`: Ages 2 or below
- `pets`
- `nextPageCursor`: Enter the value found from the last page's response. Ex. eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNiwidmVyc2lvbiI6MX0=
- `imFlexibleOfDestination`: Search for any random places/destination
- `resultsType`: one of `search_results`, `map_results`, `map_plus_search_results`. What do you want to get as output: - search_results: the list of places. - map_results: results from the map. - Both: Combine both types. ----------------- Search Result Filters -----------------
- `typeOfPlace`: one of `Any_type`, `Room`, `Entire_home`
- `currency`: e.g. `USD`
- `priceRangeMin`: e.g. `20`
- `priceRangeMax`: e.g. `5000`
- `bedrooms`: e.g. `2`
- `beds`: e.g. `2`
- `bathrooms`: e.g. `2`
- `amenities`: Put amenities numbers separated with a comma. Ex. 4, 8, 33 - You can find the list of amenities in the /filter/amenities endpoint
- `bookingOptions`: Separate with a comma: - Available Filters: instant book, self checkin, allow pets, free cancellation - You can set one or more
- `guestFavorite`
- `luxuryHomes`
- `superhost`
- `propertyType`: Separate with a comma: - Available Options: House, Flat, Guest house, Hotel - You can set one or more
- `accessibilityFeatures`: Separate with a comma: - Available values can be found at the /filter/accessibility endpoint. - Example: 110, 111, 291
- `hostLanguages`: Separate with a comma: - Available values can be found at the /filter/host_language endpoint. - Example: zh, de

### `/search/homes/bycoordinates`

Search the Airbnb website via coordinates input.

- `ne_lat` (required): ne_lat = NorthEast Latitude (top-right corner) - Example Value: 43.8555. e.g. `44.02943332291518`
- `ne_lng` (required): ne_lng = NorthEast Longitude - Example Value: -79.1169. e.g. `-79.31739214807749`
- `sw_lat` (required): sw_lat = SouthWest Latitude (bottom-left corner) - Example Value: 43.5810. e.g. `43.824096854497604`
- `sw_lng` (required): sw_lng = SouthWest Longitude - Example Value: -79.6393. e.g. `-79.49830144643784`
- `checkIn`: - Pick any check‑in date from today onward (sorry, no time travel). - If used, flexibleStayPeriod or months parameters will be ignored
- `checkOut`: - Choose a check‑in date from today onward and a check‑out date after that. - If used, flexibleStayPeriod or months parameters will be ignored
- `flexibleDateFilters`: one of `Exact_dates`, `plusminus_1day`, `plusminus_2days`, `plusminus_3days`, `plusminus_7days`, `plusminus_14days`. Set the flexible days limit
- `months`: one of `None`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`. - Select the number of months for stay - It will automatically select the 1st date of next month to the 1st of last month selected
- `flexibleStayPeriod`: one of `Weekend`, `Week`, `Month`
- `goAnytimeMonths`: - Type the month's name in lowercase, separated with a comma. - Lists that are available anytime within the selected months will show. e.g. `january,february,march`
- `adults`: Ages 13 or above. e.g. `2`
- `children`: Ages 2-12
- `infants`: Ages 2 or below
- `pets`
- `nextPageCursor`: Enter the value found from the last page's response. Ex. eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNiwidmVyc2lvbiI6MX0=
- `imFlexibleOfDestination`: Search for any random places/destination
- `resultsType`: one of `search_results`, `map_results`, `map_plus_search_results`. What do you want to get as output: - search_results: the list of places. - map_results: results from the map. - Both: Combine both types. ----------------- Search Result Filters -----------------
- `typeOfPlace`: one of `Any_type`, `Room`, `Entire_home`
- `currency`: e.g. `USD`
- `priceRangeMin`: e.g. `20`
- `priceRangeMax`: e.g. `5000`
- `bedrooms`: e.g. `2`
- `beds`: e.g. `2`
- `bathrooms`: e.g. `2`
- `amenities`: Put amenities numbers separated with a comma. Ex. 4, 8, 33 - You can find the list of amenities in the /filter/amenities endpoint
- `bookingOptions`: Separate with a comma: - Available Filters: instant book, self checkin, allow pets, free cancellation - You can set one or more
- `guestFavorite`
- `luxuryHomes`
- `superhost`
- `propertyType`: Separate with a comma: - Available Options: House, Flat, Guest house, Hotel - You can set one or more
- `accessibilityFeatures`: Separate with a comma: - Available values can be found at the /filter/accessibility endpoint. - Example: 110, 111, 291
- `hostLanguages`: Separate with a comma: - Available values can be found at the /filter/host_language endpoint. - Example: zh, de

### `/search/homes/byurl`

What url you are searching?

- `url` (required): e.g. `https://www.airbnb.com/s/Austin--Texas--United-States/homes?refinement_paths%5B%5D=%2Fhomes&place_id=ChIJLwPMoJm1RIYR...`
- `nextPageCursor`: e.g. `eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxOCwidmVyc2lvbiI6MX0=`

Answer fields seen in live calls (11 Dec 2026), first 70 of 74: `message`, `nextPageCursor`, `previousPageCursor`, `resultsFound`, `searchResults[].{stayListingId, avgRatingA11yLabel, avgRatingLocalized, title, subtitle, propertyId, passportData, priceBreakdownMessages[]}`, `searchResults[].listingParamOverrides.{adults, categoryTag, checkin, checkout, children, distanceInKm, highlightType, infants, pets, relaxedAmenityIds[], splitStaysLocationPrecisions[], splitStaysLocationsAcpIds[], splitStaysUuid, amenities}`, `searchResults[].structuredDisplayPrice.primaryLine.{accessibilityLabel, discountedPrice, originalPrice, qualifier, concatQualifierLeft, trailing}`, `searchResults[].structuredDisplayPrice.{secondaryLine, explanationDataDisplayPosition, displayPriceStyle}`, `searchResults[].structuredDisplayPrice.explanationData.{title, subtitle, priceDetails[]}`, `searchResults[].badges[].{icon, style, text, textAccessibilityLabel, textColor}`, `searchResults[].contextualPictures[].{caption, dominantSaturatedColor, id, largeRo, originalPicture, picture, previewEncodedPng, saturatedA11yDarkColor, scrimColor, xlPicture}`, `searchResults[].paymentMessages[].{text, type, displayType}`, `searchResults[].nameLocalized.localizedStringWithTranslationPreference`, `searchResults[].structuredContent.{distance[], mapCategoryInfo[], mapPrimaryLine[], mapSecondaryLine[], primaryLine[], secondaryLine[], tertiaryLine[], reviewSnippet, explanation[]}`, `searchResults[].demandStayListing.{id, nameLocale}`, `searchResults[].demandStayListing.location.coordinate`, `searchResults[].demandStayListing.description.name`.

Full field list: `references/fields/airbnb.md`.

### `/search/exp/bydestination` experience/bydestination

Search Airbnb website via destination/location input.

- `searchDestinations` (required): Enter any destination/location to search. e.g. `toronto, canada`
- `checkIn`: - Pick any check‑in date from today onward (sorry, no time travel)
- `checkOut`: - Choose a check‑in date from today onward and a check‑out date after that
- `adults`: Ages 13 or above. e.g. `2`
- `children`: Ages 2-12
- `infants`: Ages 2 or below
- `nextPageCursor`: Enter the value found from the last page's response. Ex. eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNiwidmVyc2lvbiI6MX0=
- `experienceType`: Type all the experienceType filters separated by commas. Ex. architecture,art,beauty - All available Filters: architecture,art,beauty,cooking,cultural,dining,flying,food,galleries,. e.g. `art, beauty`
- `travelerType`: Put values separated with a comma. list of values: Kids, Big Groups, Solo Travellers, Date Night. e.g. `Big Groups`
- `pricePerGuest_min`: e.g. `20`
- `pricePerGuest_max`: e.g. `5000`
- `minDuration`: Minimum tour duration in minutes. Available values: 30, 45, 60, 90, 120, 180. e.g. `30`
- `maxDuration`: Maximum tour duration in minutes. Available values: 45, 60, 90, 120, 180. e.g. `180`
- `timeOfDay`: Enter the time of day of the experience: - 'morning': Starts before 12 PM - 'afternoon': Starts after 12 PM - 'evening': Starts after 5 PM. e.g. `morning, afternoon, evening`
- `hostLanguages`: Select multiple, separated with a comma:
- `accessibilityFeatures`: Separate with a comma: - Available values: Step-free access, Sign language options, Designated sighted guide, No extreme sensory stimuli

Answer fields seen in live calls (11 Dec 2026): `message`, `nextPageCursor`, `previousPageCursor`, `resultsFound`, `searchResults[].{avgRatingA11yLabel, avgRatingLocalized, carouselCollectionMultimedia[], host, id, kickerText, lat, lng, mapIconId, mapIconA11yText, showAllPricesButton, title, overlayText, personalizedExperienceReview, primaryThemeFormatted, timeLeftToBook, contextualDateTime, activityLocation, loggingCorrelationId}`, `searchResults[].displayPrice.primaryLine.{accessibilityLabel, orderedComponents[], trailing}`, `searchResults[].displayPrice.{secondaryLine, explanationDataDisplayPosition, loggingMetadata}`, `searchResults[].displayPrice.explanationData.{title, subtitle, priceDetails[]}`, `searchResults[].picture.{id, poster, previewEncodedPng}`, `searchResults[].posterPictures[].{id, poster, previewEncodedPng}`, `searchResults[].listing.{id, businessMessages}`, `searchResults[].listing.offerings.publishedOfferings`, `searchResults[].listing.descriptions.{name, byline}`, `searchResults[].listing.listingRatingStats.overallRatingStats`, `searchResults[].exploreListing.{id, businessMessages}`, `searchResults[].exploreListing.offerings.publishedOfferings`, `searchResults[].exploreListing.descriptions.{name, byline}`, `searchResults[].exploreListing.listingRatingStats.overallRatingStats`, `searchResults[].searchBadges[].{type, texts[]}`, `searchResults[].listingParamOverrides.{checkin, checkout, adults, children, infants, pets}`.

### `/search/exp/byplaceid` experience/byplaceid

Search experiences via byplaceid input.

- `placeId` (required): e.g. `ChIJpTvG15DL1IkRd8S0KlBVNTI`
- `checkIn`: - Pick any check‑in date from today onward (sorry, no time travel)
- `checkOut`: - Choose a check‑in date from today onward and a check‑out date after that
- `adults`: Ages 13 or above. e.g. `2`
- `children`: Ages 2-12
- `infants`: Ages 2 or below
- `nextPageCursor`: Enter the value found from the last page's response. Ex. eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNiwidmVyc2lvbiI6MX0=
- `experienceType`: Type all the experienceType filters separated by commas. Ex. architecture,art,beauty All available Filters:. e.g. `art, beauty`
- `travelerType`: Put values separated with a comma. list of values: Kids, Big Groups, Solo Travellers, Date Night. e.g. `Big Groups`
- `pricePerGuest_min`: e.g. `20`
- `pricePerGuest_max`: e.g. `5000`
- `minDuration`: Minimum tour duration in minutes. Available values: 30, 45, 60, 90, 120, 180. e.g. `30`
- `maxDuration`: Maximum tour duration in minutes. Available values: 45, 60, 90, 120, 180. e.g. `180`
- `timeOfDay`: Enter the time of day of the experience: - 'morning': Starts before 12 PM - 'afternoon': Starts after 12 PM - 'evening': Starts after 5 PM. e.g. `morning, afternoon, evening`
- `hostLanguages`: Select multiple, separated with a comma:
- `accessibilityFeatures`: Separate with a comma: - Available values: Step-free access, Sign language options, Designated sighted guide, No extreme sensory stimuli

Answer fields seen in live calls (11 Dec 2026): `message`, `nextPageCursor`, `previousPageCursor`, `resultsFound`, `searchResults[].{avgRatingA11yLabel, avgRatingLocalized, carouselCollectionMultimedia[], host, id, kickerText, lat, lng, mapIconId, mapIconA11yText, showAllPricesButton, title, overlayText, personalizedExperienceReview, primaryThemeFormatted, timeLeftToBook, contextualDateTime, activityLocation, loggingCorrelationId}`, `searchResults[].displayPrice.primaryLine.{accessibilityLabel, orderedComponents[], trailing}`, `searchResults[].displayPrice.{secondaryLine, explanationDataDisplayPosition, loggingMetadata}`, `searchResults[].displayPrice.explanationData.{title, subtitle, priceDetails[]}`, `searchResults[].picture.{id, poster, previewEncodedPng}`, `searchResults[].posterPictures[].{id, poster, previewEncodedPng}`, `searchResults[].listing.{id, businessMessages}`, `searchResults[].listing.offerings.publishedOfferings`, `searchResults[].listing.descriptions.{name, byline}`, `searchResults[].listing.listingRatingStats.overallRatingStats`, `searchResults[].exploreListing.{id, businessMessages}`, `searchResults[].exploreListing.offerings.publishedOfferings`, `searchResults[].exploreListing.descriptions.{name, byline}`, `searchResults[].exploreListing.listingRatingStats.overallRatingStats`, `searchResults[].searchBadges[].{type, texts[]}`, `searchResults[].listingParamOverrides.{checkin, checkout, adults, children, infants, pets}`.

### `/search/services/bydestination`

Search the Airbnb website for services via destination/location input.

- `searchDestinations` (required): Enter any destination/location to search. e.g. `toronto, canada`
- `checkIn` (required): - Pick any check‑in date from today onward (sorry, no time travel)
- `checkOut` (required): - Choose a check‑in date from today onward and a check‑out date after that
- `typeOfService` (required): one of `Photography`, `Prepared_Meals`, `Training`, `Makeup`, `Hair`, `Spa_Treatment`, `Catering`, `Nails`, `Chefs`. Select any type
- `nextPageCursor`: Enter the value found from the last page's response. Ex. eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNiwidmVyc2lvbiI6MX0=
- `pricePerGuest_min`: e.g. `20`
- `pricePerGuest_max`: e.g. `5000`
- `minDuration`: Minimum tour duration in minutes. Available values: 30, 45, 60, 90, 120, 180. e.g. `30`
- `maxDuration`: Maximum tour duration in minutes. Available values: 45, 60, 90, 120, 180. e.g. `180`
- `timeOfDay`: Enter the time of day of the experience. For multiple inputs, separate by comma: - 'morning': Starts before 12 PM - 'afternoon': Starts after 12 PM - 'evening': Starts after 5 PM. e.g. `morning, afternoon, evening`
- `hostLanguages`: Select multiple, separated with a comma: -
- `accessibilityFeatures`: Separate with a comma: - Available values: Step-free access, Sign language options, Designated sighted guide, No extreme sensory stimuli

Answer fields seen in live calls (11 Dec 2026): `message`, `nextPageCursor`, `previousPageCursor`, `resultsFound`, `searchResults[].{serviceId, serviceListingId, displayLocation, offeringTypeHighlight, searchBadges[]}`, `searchResults[].displayPrice.primaryLine.{accessibilityLabel, orderedComponents[], trailing}`, `searchResults[].displayPrice.{secondaryLine, explanationDataDisplayPosition, displayPriceStyle}`, `searchResults[].displayPrice.explanationData.{title, subtitle, priceDetails[]}`, `searchResults[].listing.{id, businessMessages, wishlistItems[]}`, `searchResults[].listing.descriptions.{name, byline}`, `searchResults[].listing.listingRatingStats.overallRatingStats`, `searchResults[].listing.themes.primaryTheme`, `searchResults[].picture.{id, picture}`, `searchResults[].listingParamOverrides.{checkin, checkout}`.

## Get Details

### `/home/details`

Get home details.

- `stayListingId` (required): You can find the ID from the experiences search endpoint output > searchResults > listing > id. e.g. `RGVtYW5kU3RheUxpc3Rpbmc6MTI1NTc2NzAzNTg2MDMzMTgxOQ==`
- `checkIn` (required): Format: YYYY-MM-DD Choose a check‑in date from today onward and a check‑out date after that
- `checkOut` (required): Format: YYYY-MM-DD

Answer fields seen in live calls (11 Dec 2026), first 70 of 127: `stayListingId`, `baseData.sectionContainer[].{id, sectionContentStatus, errors, sectionDependencies[], disableDependencies, enableDependencies, mutationMetadata, sectionComponentType, disabledDependencies}`, `baseData.sectionContainer[].loggingData.{section, component, eventData, eventDataSchema, eventDataSchemaName}`, `baseData.sectionContainer[].section.title`, `baseData.metadata.{pageTitle, theme, errorData, pdpType, productCountry, isElvisListing}`, `baseData.metadata.sharingConfig.{title, propertyType, location, personCapacity}`, `baseData.metadata.loggingContext.eventDataLogging.{listingId, page, roomType, amenities[], propertyId}`, `baseData.metadata.clientLoggingContext.pdpType`, `baseData.metadata.bookingPrefetchData.{hostName, isHotelRatePlanEnabled, canInstantBook}`, `baseData.sbuiData.sectionConfiguration.root.sections[]`, `baseData.sbuiData.sectionConfiguration.aircover`, `reviewsList.pdpReviews[].{id, collectionTag, comments, disclaimer, localizedDate, createdAt, reviewHighlight, reviewHighlightString, highlightType, localizedReviewerLocation, localizedReview, language, response, ratingAccessibilityLabel, localizedRespondedDate, respondedAt, isHostHighlightedReview, roomTypeListingTitle, highlightReviewMentioned, channel, rating}`, `reviewsList.pdpReviews[].showMoreButton.{title, subtitle, image, anchor}`, `reviewsList.metadata.{reviewsCount, shouldShowReviewTranslations, isAutoTranslateOn, endCursor, experiments[]}`, `reviewsList.metadata.reviewSortSelect.accessibilityLabel`, `reviewsList.metadata.reviewTags[].{count, name}`.

Full field list: `references/fields/airbnb.md`.

### `/home/availability`

Airbnb home availability

- `listingId` (required): You can find listingId from /home details endpoint output > baseData > metadata > clientLoggingContext > productId. e.g. `868126372367701281`

Answer fields seen in live calls (11 Dec 2026): `[].{month, year, listing_id, listing_id_str}`, `[].days[].{date, available, max_nights, min_nights, price, available_for_checkin, available_for_checkout}`, `[].condition_ranges[].conditions.{closed_to_arrival, closed_to_departure, max_nights, min_nights}`, `[].condition_ranges[].{start_date, end_date}`.

### `/home/reviews`

Get airbnb home review details

- `stayListingId` (required): You can find the ID from the experiences search endpoint output > searchResults > listing > id. e.g. `U3RheUxpc3Rpbmc6MTExNjA4Mjc3OTc0NDI3OTM4Nw==`
- `offset`: Offset is the start index. The default is 0. e.g. `0`
- `reviewLimit`: Number of reviews to return. e.g. `20`
- `sortingPreference`: one of `most_relevant`, `highest_rated`, `lowest_rated`, `most_recent`

Answer fields seen in live calls (11 Dec 2026): `stayListingId`, `reviewsList[]`, `reviewsList.pdpReviews[].{id, collectionTag, comments, disclaimer, localizedDate, createdAt, reviewHighlight, reviewHighlightString, highlightType, localizedReviewerLocation, localizedReview, language, response, ratingAccessibilityLabel, localizedRespondedDate, respondedAt, isHostHighlightedReview, roomTypeListingId, roomTypeListingTitle, highlightReviewMentioned, highlightedReviewSentence[], channel, rating, reviewPhotoUrls[]}`, `reviewsList.pdpReviews[].reviewee.{firstName, id, contextualUserId, pictureUrl, userProfilePicture}`, `reviewsList.pdpReviews[].reviewer.{firstName, id, contextualUserId, pictureUrl, userProfilePicture}`, `reviewsList.pdpReviews[].showMoreButton.{title, titleStyle, subtitle, subtitleStyle, icon, image, anchor, accessibilityLabel, html, loggingEventData, screenNavigation, action, media, button, kicker, kickerStyle, earhartIcon, shortTitle, animatedIcon}`, `reviewsList.metadata.{reviewsCount, shouldShowReviewTranslations, isAutoTranslateOn, endCursor, experiments[]}`, `reviewsList.metadata.reviewSortSelect.{accessibilityLabel, loggingId, options[]}`, `reviewsList.metadata.reviewTags[].{count, localizedName, name, icon}`.

### `/experience/details`

Get experience details.

- `experienceListingId` (required): You can find the ID from the experiences search endpoint output > searchResults > listing > id. e.g. `QWN0aXZpdHlMaXN0aW5nOjMxMDk1ODQ=`

Answer fields seen in live calls (11 Dec 2026), first 70 of 95: `overviewDisplayPrice.primaryLine.accessibilityLabel`, `overviewDisplayPrice.{secondaryLine, explanationDataDisplayPosition}`, `overviewDisplayPrice.explanationData.{title, subtitle}`, `overviewDisplayPrice.explanationData.priceDetails[].items[]`, `tipPlacements.pdpAboveFooter.{animatedIcon, description, icon, name, type}`, `tipPlacements.pdpInsideFooter.{name, type}`, `tipPlacements.offerSelectionTopAnnouncement`, `themeLocation.pdpFormattedAddress`, `themeLocation.localizedAddress.locality`, `descriptions.name.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `descriptions.byline.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `descriptions.hostHighlight.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `descriptions.meetingPoint.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `listingRatingStats.hasRating`, `listingRatingStats.overallRatingStats.{ratingAverage, ratingCount}`, `location.userSuppliedCoordinate.{latitude, longitude}`, `hostDescriptions.aboutHost.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `productType`, `statusInfo.upgradeInfo.isUpgraded`, `pdpPresentation.{localizedHostLocationTitle, showOfferingDuration, hostingTypeDialog, hostedDurationDescription, hostQualifications[], mediaGalleryTitle, servicesLocationContext}`, `pdpPresentation.thingsToKnow[].{title, icon, type}`, `pdpPresentation.vetting.{title, subtitle}`, `pdpPresentation.agendaPreamble.content.{source, localizedString, localizedStringWithTranslationPreference}`, `media.id`, `media.coverImageEntity.uri`, `media.activeMediaCollection.id`, `media.activeMediaCollection.media[].tags[]`, `pdpHighlights[].type`, `pdpHighlights[].localizedName.text`, `reviewsList[].{highlightedComment, highlightedResponse}`, `reviewsList[].review.{id, localizedCreatedAtDate, localizedPaidPromotionDisclaimer, localizedComment, rating}`, `reviewsList[].review.contextualReviewer.location`, `reviewListingRatingStats.overallRatingStats.{ratingCount, ratingAverage}`, `reviewListingRatingStats.hasRating`.

Full field list: `references/fields/airbnb.md`.

### `/experience/availability`

Airbnb experience availability.

- `experienceListingId`: e.g. `QWN0aXZpdHlMaXN0aW5nOjMxMDk1ODQ=`
- `startDate` (required): Format: YYYY-MM-DD - Choose a startDate from today onward and an endDate after that
- `endDate` (required): Format: YYYY-MM-DD

### `/experience/reviews`

Get airbnb experience review details

- `experienceListingId` (required): You can find the ID from the experiences search endpoint output > searchResults > listing > id. e.g. `U3RheUxpc3Rpbmc6OTQxOTg1NTQyMTc4NDcxMjA0`
- `offset`: Offset is the start index. The default is 0. e.g. `0`
- `reviewLimit`: Number of reviews to return. e.g. `20`
- `sortingPreference`: one of `most_relevant`, `highest_rated`, `lowest_rated`, `most_recent`

Answer fields seen in live calls (11 Dec 2026): `experienceListingId`, `reviewsList.pdpReviews[].{id, collectionTag, comments, disclaimer, localizedDate, createdAt, reviewHighlight, reviewHighlightString, highlightType, localizedReviewerLocation, localizedReview, language, response, ratingAccessibilityLabel, localizedRespondedDate, respondedAt, isHostHighlightedReview, roomTypeListingId, roomTypeListingTitle, highlightReviewMentioned, highlightedReviewSentence[], channel, rating, reviewPhotoUrls[]}`, `reviewsList.pdpReviews[].reviewee.{firstName, id, contextualUserId, pictureUrl, userProfilePicture}`, `reviewsList.pdpReviews[].reviewer.{firstName, id, contextualUserId, pictureUrl, userProfilePicture}`, `reviewsList.pdpReviews[].showMoreButton.{title, titleStyle, subtitle, subtitleStyle, icon, image, anchor, accessibilityLabel, html, loggingEventData, screenNavigation, action, media, button, kicker, kickerStyle, earhartIcon, shortTitle, animatedIcon}`, `reviewsList.metadata.{reviewsCount, shouldShowReviewTranslations, isAutoTranslateOn, endCursor, experiments[]}`, `reviewsList.metadata.reviewSortSelect.{accessibilityLabel, loggingId, options[]}`, `reviewsList.metadata.reviewTags[].{count, localizedName, name, icon}`.

### `/service/details`

Get service details.

- `serviceListingId` (required): You can find \"serviceListingId\" from the /Services/bydestination endpoint results. e.g. `QWN0aXZpdHlMaXN0aW5nOjYwNjcyNzE=`

Answer fields seen in live calls (11 Dec 2026), first 70 of 91: `activitiesList.location.{userSuppliedCoordinate, localizedAddress, pdpFormattedAddress}`, `activitiesList.serviceArea.description`, `activitiesList.serviceArea.fusionArea.envelope.{northEastPoint, southWestPoint}`, `activitiesList.serviceArea.fusionArea.geoJson`, `activitiesList.pdpPresentation.{localizedHostLocationTitle, showOfferingDuration, hostingTypeDialog, hostedDurationDescription, mediaGalleryTitle, vetting, agendaPreamble}`, `activitiesList.pdpPresentation.thingsToKnow[].{title, icon, localizedDescription, type}`, `activitiesList.pdpPresentation.hostQualifications[].{description, localizedTitle, icon}`, `activitiesList.pdpPresentation.servicesLocationContext.text`, `activitiesList.accessibilityFeatures.edges[]`, `activitiesList.{meetingTypes[], productType, id}`, `activitiesList.statusInfo.upgradeInfo.isUpgraded`, `activitiesList.descriptions.aboutHost.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `activitiesList.descriptions.name.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `activitiesList.descriptions.byline.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `activitiesList.descriptions.meetingPoint.localizedValue.{source, localizedString, localizedStringWithTranslationPreference}`, `activitiesList.owner.displayFirstName`, `activitiesList.media.id`, `activitiesList.media.coverImageEntity.uri`, `activitiesList.media.activeMediaCollection.{id, media[]}`, `activitiesList.listingManagers.primaryHost.id`, `activitiesList.listingRatingStats.overallRatingStats.{ratingCount, ratingAverage}`, `activitiesList.listingRatingStats.hasRating`, `overviewDisplayPrice.primaryLine.accessibilityLabel`, `overviewDisplayPrice.{secondaryLine, explanationData, explanationDataDisplayPosition}`, `tipPlacements.pdpAboveFooter.{animatedIcon, description, icon, name, type}`, `tipPlacements.pdpInsideFooter.{name, type}`, `tipPlacements.offerSelectionTopAnnouncement`, `reviewsList[].{highlightedComment, highlightedResponse}`, `reviewsList[].review.{id, localizedCreatedAtDate, localizedPaidPromotionDisclaimer, rating}`, `reviewsList[].review.contextualReviewer.location`, `reviewListingRatingStats.overallRatingStats.{ratingCount, ratingAverage}`, `reviewListingRatingStats.hasRating`.

Full field list: `references/fields/airbnb.md`.

### `/service/reviews`

Get airbnb service review details.

- `serviceListingId` (required): You can find \"serviceListingId\" from the /Services/bydestination endpoint results. e.g. `QWN0aXZpdHlMaXN0aW5nOjYwNjcyNzE=`
- `offset`: Offset is the start index. The default is 0. e.g. `0`
- `reviewLimit`: Number of reviews to return. e.g. `20`
- `sortingPreference`: one of `most_recent`, `highest_rated`, `lowest_rated`

Answer fields seen in live calls (11 Dec 2026): `serviceListingId`, `reviewListingRatingStats`, `reviewsList[].{highlightedComment, highlightedResponse}`, `reviewsList[].review.{localizedOfferingTitle, localizedPaidPromotionDisclaimer, id, comment, localizedCreatedAtDate, rating, publicResponse, localizedPublicResponse, localizedRespondedAtDate}`, `reviewsList[].review.localizedComment.{detectedSourceLocales[], localizedString, localizedStringLocale, localizedStringWithTranslationPreference, source, sourceLocale}`, `reviewsList[].review.contextualReviewer.{id, displayFirstName, profilePictureUrl, location}`, `reviewsList[].review.contextualReviewee.{id, displayFirstName, profilePictureUrl, location}`.

### `/host/details`

Get host details

- `contextualUserId` (required): e.g. `Q29udGV4dHVhbFVzZXI6MTQ2MjcwODYwNzUxNDU2NDAzNQ==`

Answer fields seen in live calls (11 Dec 2026), first 70 of 85: `message`, `hostProfile.aggregatedPastLocations.edges[]`, `hostProfile.experienceListings.edges[]`, `hostProfile.interests[].{isFeatured, title, typeV2}`, `hostProfile.allInterestsList[].{isFeatured, title, typeV2}`, `hostProfile.rankedInterests[].{isFeatured, title, typeV2}`, `hostProfile.staySupplyListings.edges[].node`, `hostProfile.staySupplyListings.pageInfo.{hasNextPage, endCursor, totalCount}`, `hostProfile.profileVisibility.{profileViewMode, profileDisclaimerHtml, profileDisclaimerIcon}`, `hostProfile.prompts.displayProfilePrompts[].{title, subtitle}`, `hostProfile.prompts.editProfilePrompts.flexForm.values[]`, `hostProfile.{recognitions, canViewProfilePicture, displayFirstName, location, pastTripsCount, isSuperHost, about, fieldRankings, flaggedByViewer, id, identityVerificationTypes[], contextType, localizedAbout, showBusinessLabel}`, `hostProfile.reputationStats[].{description, highlightedDescription, key, labelTitle, labelValue, linkCtaText}`, `hostProfile.serviceListings.edges[]`, `hostProfile.userRepresentationUrl.hasProfilePicture`, `hostProfile.guestRatingStats.pageInfo.totalCount`, `hostProfile.timeAsUser.{years, months}`, `hostProfile.verificationInfo.{hasVerificationBadge, verifiedSinceText, verificationExplanationHtml}`, `hostProfile.hostRatingStats.ratingStats.{ratingAverage, ratingCount}`, `hostProfile.timeAsHost.{years, months}`, `hostProfile.preference.{showBirthDecade, showPastTrips}`, `hostProfile.reviewHighlightsFromGuests[].{id, createdAt, commentV2, isHostHighlight, photos[], localizedPaidPromotionDisclaimer, displayRating, response, contextualReviewee, translation, respondedAt}`, `hostProfile.reviewHighlightsFromGuests[].contextualReviewer.location`, `hostProfile.reviewsReceivedFromGuests.pageInfo.totalCount`, `hostProfile.reviewsReceivedFromHosts.pageInfo.totalCount`.

Full field list: `references/fields/airbnb.md`.

### `/home/extract` Extended Property Details

get extended property details

- `stayListingId` (required): e.g. `RGVtYW5kU3RheUxpc3Rpbmc6MTI1NTc2NzAzNTg2MDMzMTgxOQ==`
- `checkIn` (required): e.g. `2026-05-01  `
- `checkOut` (required): e.g. `2026-05-01  `
- `contextualUserId`

Answer fields seen in live calls (11 Dec 2026): `message`, `homeDetails.{stayListingId, reviewsList}`, `homeDetails.baseData.{sectionContainer[], sbuiData}`, `homeDetails.baseData.metadata.{pageTitle, theme, pdpType, sharingConfig, loggingContext, clientLoggingContext, bookingPrefetchData, productCountry, isElvisListing}`, `homeDetails.baseData.metadata.errorData.{action, ctaCopy, errorMessage, gpAction, redirectUrl}`, `hostDetails.{message, hostProfile}`, `homeAvailability[].{month, year, listing_id, listing_id_str}`, `homeAvailability[].days[].{date, available, max_nights, min_nights, price, available_for_checkin, available_for_checkout}`, `homeAvailability[].condition_ranges[].{conditions, start_date, end_date}`.

## Filters (stays)

### `/filter/accessibility`

accessibilities filter list.

- `language_code`: All supported language codes can be found on the /language_codes endpoint. e.g. `en-US`

Answer fields seen in live calls (11 Dec 2026): `message`, `accessibility[].{accessibility_title, accessibility_value}`.

### `/filter/amenities`

Amenities filter list.

- `language_code`: All supported language codes can be found on the /language_codes endpoint. e.g. `en-US`

Answer fields seen in live calls (11 Dec 2026): `message`, `amenities[].{amenity_title, amenity_value}`.

### `/filter/host_language`

host languages filter list.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `message`, `host_languages[].{host_language, host_language_code}`.

### `/filter/property_types`

property_types filter list.

- `language_code`: All supported language codes can be found on the /language_codes endpoint. e.g. `en-US`

Answer fields seen in live calls (11 Dec 2026): `message`, `property_types_filter.{House, Flat, Guest house, Hotel}`.

## Tools

### `/categories`

Get the list of categories just like on Airbnb.

- `language_code`: All supported language codes can be found on the /language_codes endpoint. e.g. `en-US`

Answer fields seen in live calls (11 Dec 2026): `message`, `category_ids[].{cat_title, cat_id, cat_icon_img}`.

### `/currencies`

Get the list of currencies available.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `message`, `currencies[].{code, id, localized_full_name, name, symbol, unicode_symbol, is_eligible_for_guest, is_eligible_for_lys}`.

### `/language_codes`

Get all the language codes available.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `message`, `data[].{language, language_code, country_name}`.
