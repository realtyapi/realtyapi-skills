# Vrbo (`vrbo.realtyapi.io`)

Data from vrbo.com. Region: Worldwide (vacation rentals). 10 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py vrbo <path> name=value ...` (from the realtyapi-api skill folder).

## Listing Details

### `/details_byid`

Full property-detail-page (PDP) record for a Vrbo property — fans out 13 GraphQL ops concurrently (content, amenities, spaces, location, offers, policies, reviews overview, host). Returns one big detail object. For just the host card, call /host_details_byid. For paginated reviews call /reviews_byid. For the rate...

- `propertyId` (required): Vrbo property id (numeric string). Found in any Vrbo listing URL: https://www.vrbo.com/<propertyId>. e.g. `70477069`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, title, description}`, `detail.rooms.{bedrooms, sleeps, summary}`, `detail.location.{address, latitude, longitude}`, `detail.location.nearby[].{place, distance}`, `detail.amenities.popular[].{icon, label}`, `detail.amenities.categories[].{name, items[]}`, `detail.photos[].{url, description}`, `detail.host.{name, subtitle, badges[], isPremier}`, `detail.reviews.{average, scale, totalCount, superlative}`, `detail.reviews.categories[].{name, score}`, `detail.policies.{cancellation, checkIn, checkOut}`, `detail.policies.houseRules[].{topic, rule}`, `detail.policies.important[].{topic, text}`, `detail.price.{current, perNight, total, currency, availableOnDefaultDates}`.

### `/details_byurl`

Full PDP detail by Vrbo listing URL — parses the property ID from the URL and returns the same payload as /details_byid.

- `url` (required): Any Vrbo listing URL. Canonical form is https://www.vrbo.com/<listingId>?expediaPropertyId=<propertyId> (what Vrbo's web search emits — e.g. https://www.vrbo.com/2430840?expediaPropertyId=70477069). Bare. e.g. `https://www.vrbo.com/2430840?expediaPropertyId=70477069`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, title, description}`, `detail.rooms.{bedrooms, sleeps, summary}`, `detail.location.{address, latitude, longitude}`, `detail.location.nearby[].{place, distance}`, `detail.amenities.popular[].{icon, label}`, `detail.amenities.categories[].{name, items[]}`, `detail.photos[].{url, description}`, `detail.host.{name, subtitle, badges[], isPremier}`, `detail.reviews.{average, scale, totalCount, superlative}`, `detail.reviews.categories[].{name, score}`, `detail.policies.{cancellation, checkIn, checkOut}`, `detail.policies.houseRules[].{topic, rule}`, `detail.policies.important[].{topic, text}`, `detail.price.{current, perNight, total, currency, availableOnDefaultDates}`.

### `/reviews_byid`

Paginated guest reviews for a Vrbo property — author, rating, body, stay length, host reply. Returns up to 50 reviews per page; use page to walk the full history.

- `propertyId` (required): Vrbo property id (numeric string). e.g. `70477069`
- `page`: 1-based page number. Default 1. e.g. `1`
- `resultCount`: Reviews per page (1-50). Default 10. e.g. `10`
- `sortOrder`: one of `RECOMMENDED`, `NEWEST_TO_OLDEST`, `OLDEST_TO_NEWEST`, `HIGHEST_RATED`, `LOWEST_RATED`. Sort order. Default RECOMMENDED

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `reviews[].{id, title, author, date, rating, text, stay, liked[], hostReply[]}`.

### `/host_details_byid`

Vrbo host / owner profile for a property — display name, badges (Premier Host, Verified ID), average response time, hosting tenure, and the other listings under the same host account.

- `propertyId` (required): Vrbo property id (numeric string). The host record is fetched via the property's PDP and is shared across every listing the host owns. e.g. `70477069`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `host.aboutTheHost.hostContents[].{contentId, content[]}`, `host.aboutTheHost.hostSummary.{hostName, highlightScoreCard[], hostFeaturedInfo[], badges, action, hostActions[], fraudMessage, primaryHostFeaturedInfo[], scoreCardTheme}`, `host.aboutTheHost.hostSummary.hostHeader.header`, `host.aboutTheHost.hostSummary.hostGraphic.{avatar, mark}`, `host.aboutTheHost.hostSummary.header.{accessibility, text, subText, additionalText, icon, impressionAnalytics, image}`, `host.aboutTheHost.shoppingJoinListContainer.{actions[], overlays[]}`.

### `/availability_byid`

Day-by-day availability + nightly rate calendar for a Vrbo property. Returns a 12-month window by default; constrain with startDate / endDate to narrow. Each entry has {date, available, rate} — available: false means the date is already booked or blocked by the host.

- `propertyId` (required): Vrbo property id (numeric string). e.g. `70477069`
- `startDate`: ISO start date YYYY-MM-DD. Defaults to today
- `endDate`: ISO end date YYYY-MM-DD. Defaults to today + 2

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `availability.requestedRange.{checkIn, checkOut, nights, allNightsAvailable, totalAmount, currencySymbol, displayTotal, displayPerNight}`, `availability.requestedRange.nightly[].{date, available, displayPrice, amount}`, `availability.days[].date.{day, month, year}`, `availability.days[].{displayPrice, accessibilityLabel, theme, available, checkinValidity, checkoutValidity}`, `availability.days[].stayConstraints.{maximumStayInDays, minimumStayInDays, stayIncrementInDays}`, `availability.configuration.currentDate.{day, month, year}`, `availability.configuration.beginDate.{day, month, year}`, `availability.configuration.endDate.{day, month, year}`, `availability.configuration.stayConstraints.maximumStayInDays`, `availability.configuration.{calendarTemplateType, availableByDefault}`, `availability.disclaimer.value`, `availability.validationMessage`.

## Search

### `/search_bylocation`

Search Vrbo listings by free-text location. Resolves the location to a Vrbo regionId via /autocomplete before querying — pass anything Vrbo's own autocomplete accepts (city, neighborhood, region, or street address). Returns paginated searchResults[] with id, title, photos, price summary, guest rating, and host info....

- `location` (required): Destination — city, neighborhood, region, or address. Resolved internally to a Vrbo regionId via /autocomplete. Examples: Orlando, FL, Lake Tahoe, Brooklyn, New York, Miami Beach. e.g. `Orlando, FL`
- `checkIn`: ISO check-in date YYYY-MM-DD. Must be paired with checkOut
- `checkOut`: ISO check-out date YYYY-MM-DD. Must be paired with checkIn
- `adults`: Adult guests (ages 13+). Default 2. e.g. `2`
- `children`: Comma-separated child ages, e.g. 4,8. Ages 0-17
- `priceRange`: Nightly or total price (basis controlled by pricingType). Possible Inputs: - For Minimum: min:100 - For Maximum: max:600 - For a Range: min:100,max:600 Values are USD integers. e.g. `min:50,max:500`
- `pricingType`: one of `nightly`, `total`. Price-range basis. nightly (default) compares to the listing's per-night rate; total compares to the all-in total for the selected dates
- `bedrooms`: Minimum bedrooms. Format min:N (Vrbo only filters on a floor, not a range). Example: min:2
- `bathrooms`: Minimum bathrooms. Format min:N. Example: min:1
- `propertyType`: Comma-separated property types. Multi-select supported. Common values: house, villa, cabin, apartment, condo, townhouse, cottage, bungalow, studio, boat, chalet, treehouse, resort, bed_and_breakfast, farmhouse, hotel,. e.g. `House,Villa,Cabin`
- `amenities`: Comma-separated amenities. Common values: private_pool, hot_tub, pool, wifi, kitchen, air_conditioning, parking, washer, dryer, fireplace, gym, pet_friendly, balcony, bbq, sauna, electric_vehicle_charger, boat_rentals,. e.g. `private_pool,hot_tub`
- `commonSpaces`: Comma-separated indoor / outdoor common spaces. Values: kitchen, dining_room, living_room, outdoor_space, office, game_room
- `rating`: Guest-rating floor. Single value. Values: wonderful_9 (Wonderful 9+), very_good_8 (Very Good 8+), good_7 (Good 7+)
- `houseRules`: Comma-separated house-rule filters. Values: pets_allowed, no_pets_allowed, events_allowed, non_smoking
- `nearbyActivities`: Comma-separated nearby-activity filters. Values: theme_parks, fishing, golfing, skiing, cycling, hiking, snorkeling, surfing, boating, horseback_riding
- `accessibility`: Comma-separated accessibility filters. Values: wheelchair_accessible, single_level_property, accessible_pool, step_free_entrance, elevator
- `areaType`: Comma-separated area-type filters (UI: "Location" section). Values: lake, downtown, golf_course, beach, mountain, city_center, ski, rural, village, waterfront
- `beach`: Beach proximity. Comma-separated. Values: on_the_beach, near_the_beach
- `goodFor`: Properties highly rated for. Comma-separated. Values: cleanliness, families, location, value
- `discounts`: Discount filters. Comma-separated. Values: weekly_discount, monthly_discount, new_listing_discount, last_minute_booking
- `premierHost`: Set to true to return only Premier Host listings (Vrbo's vetted-host badge)
- `freeCancellation`: Set to true to return only listings offering free cancellation
- `instantConfirmation`: Set to true to return only listings with instant confirmation
- `onlyAvailable`: Set to true to hide listings not available on the requested checkIn / checkOut dates
- `neighborhoodId`: Numeric Vrbo neighborhood IDs (comma-separated). Discover via /autocomplete — each suggestion includes its regionId
- `sortOrder`: one of `Recommended`, `Price_Low_to_High`, `Price_High_to_Low`, `Distance`, `Review_Rating`, `Most_Reviewed`. Result sort order. Default Recommended
- `page`: 1-based page number. Default 1. e.g. `1`
- `resultCount`: Listings per page (1-200). Default 50. e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/search_bycoordinates`

Search Vrbo listings within a radius of a lat/lon point. The coordinates are reverse-geocoded to the nearest Vrbo region, then the same full filter set as /search_bylocation is applied. Use this when you have a precise point (a GPS pin, a delivery address geocoded to lat/lon) and want to anchor the search there rather...

- `latitude` (required): Decimal latitude (-90 to 90). Internally reverse-geocoded to the nearest Vrbo region. e.g. `25.77`
- `longitude` (required): Decimal longitude (-180 to 180). e.g. `-80.19`
- `radius`: Search radius in miles. Default 10. Only used for distance-based ranking — Vrbo natively filters by region not by point-radius. e.g. `10`
- `checkIn`: ISO check-in date YYYY-MM-DD. Must be paired with checkOut
- `checkOut`: ISO check-out date YYYY-MM-DD. Must be paired with checkIn
- `adults`: Adult guests (ages 13+). Default 2. e.g. `2`
- `children`: Comma-separated child ages, e.g. 4,8. Ages 0-17
- `priceRange`: Nightly or total price (basis controlled by pricingType). Possible Inputs: - For Minimum: min:100 - For Maximum: max:600 - For a Range: min:100,max:600 Values are USD integers. e.g. `min:50,max:500`
- `pricingType`: one of `nightly`, `total`. Price-range basis. nightly (default) compares to the listing's per-night rate; total compares to the all-in total for the selected dates
- `bedrooms`: Minimum bedrooms. Format min:N (Vrbo only filters on a floor, not a range). Example: min:2
- `bathrooms`: Minimum bathrooms. Format min:N. Example: min:1
- `propertyType`: Comma-separated property types. Multi-select supported. Common values: house, villa, cabin, apartment, condo, townhouse, cottage, bungalow, studio, boat, chalet, treehouse, resort, bed_and_breakfast, farmhouse, hotel,. e.g. `House,Villa,Cabin`
- `amenities`: Comma-separated amenities. Common values: private_pool, hot_tub, pool, wifi, kitchen, air_conditioning, parking, washer, dryer, fireplace, gym, pet_friendly, balcony, bbq, sauna, electric_vehicle_charger, boat_rentals,. e.g. `private_pool,hot_tub`
- `commonSpaces`: Comma-separated indoor / outdoor common spaces. Values: kitchen, dining_room, living_room, outdoor_space, office, game_room
- `rating`: Guest-rating floor. Single value. Values: wonderful_9 (Wonderful 9+), very_good_8 (Very Good 8+), good_7 (Good 7+)
- `houseRules`: Comma-separated house-rule filters. Values: pets_allowed, no_pets_allowed, events_allowed, non_smoking
- `nearbyActivities`: Comma-separated nearby-activity filters. Values: theme_parks, fishing, golfing, skiing, cycling, hiking, snorkeling, surfing, boating, horseback_riding
- `accessibility`: Comma-separated accessibility filters. Values: wheelchair_accessible, single_level_property, accessible_pool, step_free_entrance, elevator
- `areaType`: Comma-separated area-type filters (UI: "Location" section). Values: lake, downtown, golf_course, beach, mountain, city_center, ski, rural, village, waterfront
- `beach`: Beach proximity. Comma-separated. Values: on_the_beach, near_the_beach
- `goodFor`: Properties highly rated for. Comma-separated. Values: cleanliness, families, location, value
- `discounts`: Discount filters. Comma-separated. Values: weekly_discount, monthly_discount, new_listing_discount, last_minute_booking
- `premierHost`: Set to true to return only Premier Host listings (Vrbo's vetted-host badge)
- `freeCancellation`: Set to true to return only listings offering free cancellation
- `instantConfirmation`: Set to true to return only listings with instant confirmation
- `onlyAvailable`: Set to true to hide listings not available on the requested checkIn / checkOut dates
- `neighborhoodId`: Numeric Vrbo neighborhood IDs (comma-separated). Discover via /autocomplete — each suggestion includes its regionId
- `sortOrder`: one of `Recommended`, `Price_Low_to_High`, `Price_High_to_Low`, `Distance`, `Review_Rating`, `Most_Reviewed`. Result sort order. Default Recommended
- `page`: 1-based page number. Default 1. e.g. `1`
- `resultCount`: Listings per page (1-200). Default 50. e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/search_bypolygon`

Search Vrbo listings inside an arbitrary polygon (3+ vertices). The polygon's bounding box is converted to mapBounds and sent to Vrbo — results outside the exact polygon but inside its bounding box may be returned. Same filter set as /search_bylocation.

- `polygon` (required): Polygon vertices as lat,lon;lat,lon;... (≥3 points). The polygon's bounding box is sent to Vrbo as a 4-point mapBounds rectangle — Vrbo's GraphQL API doesn't natively accept arbitrary polygons, so results may include a. e.g. `25.7,-80.3;25.7,-80.1;25.85,-80.1;25.85,-80.3`
- `checkIn`: ISO check-in date YYYY-MM-DD. Must be paired with checkOut
- `checkOut`: ISO check-out date YYYY-MM-DD. Must be paired with checkIn
- `adults`: Adult guests (ages 13+). Default 2. e.g. `2`
- `children`: Comma-separated child ages, e.g. 4,8. Ages 0-17
- `priceRange`: Nightly or total price (basis controlled by pricingType). Possible Inputs: - For Minimum: min:100 - For Maximum: max:600 - For a Range: min:100,max:600 Values are USD integers. e.g. `min:50,max:500`
- `pricingType`: one of `nightly`, `total`. Price-range basis. nightly (default) compares to the listing's per-night rate; total compares to the all-in total for the selected dates
- `bedrooms`: Minimum bedrooms. Format min:N (Vrbo only filters on a floor, not a range). Example: min:2
- `bathrooms`: Minimum bathrooms. Format min:N. Example: min:1
- `propertyType`: Comma-separated property types. Multi-select supported. Common values: house, villa, cabin, apartment, condo, townhouse, cottage, bungalow, studio, boat, chalet, treehouse, resort, bed_and_breakfast, farmhouse, hotel,. e.g. `House,Villa,Cabin`
- `amenities`: Comma-separated amenities. Common values: private_pool, hot_tub, pool, wifi, kitchen, air_conditioning, parking, washer, dryer, fireplace, gym, pet_friendly, balcony, bbq, sauna, electric_vehicle_charger, boat_rentals,. e.g. `private_pool,hot_tub`
- `commonSpaces`: Comma-separated indoor / outdoor common spaces. Values: kitchen, dining_room, living_room, outdoor_space, office, game_room
- `rating`: Guest-rating floor. Single value. Values: wonderful_9 (Wonderful 9+), very_good_8 (Very Good 8+), good_7 (Good 7+)
- `houseRules`: Comma-separated house-rule filters. Values: pets_allowed, no_pets_allowed, events_allowed, non_smoking
- `nearbyActivities`: Comma-separated nearby-activity filters. Values: theme_parks, fishing, golfing, skiing, cycling, hiking, snorkeling, surfing, boating, horseback_riding
- `accessibility`: Comma-separated accessibility filters. Values: wheelchair_accessible, single_level_property, accessible_pool, step_free_entrance, elevator
- `areaType`: Comma-separated area-type filters (UI: "Location" section). Values: lake, downtown, golf_course, beach, mountain, city_center, ski, rural, village, waterfront
- `beach`: Beach proximity. Comma-separated. Values: on_the_beach, near_the_beach
- `goodFor`: Properties highly rated for. Comma-separated. Values: cleanliness, families, location, value
- `discounts`: Discount filters. Comma-separated. Values: weekly_discount, monthly_discount, new_listing_discount, last_minute_booking
- `premierHost`: Set to true to return only Premier Host listings (Vrbo's vetted-host badge)
- `freeCancellation`: Set to true to return only listings offering free cancellation
- `instantConfirmation`: Set to true to return only listings with instant confirmation
- `onlyAvailable`: Set to true to hide listings not available on the requested checkIn / checkOut dates
- `neighborhoodId`: Numeric Vrbo neighborhood IDs (comma-separated). Discover via /autocomplete — each suggestion includes its regionId
- `sortOrder`: one of `Recommended`, `Price_Low_to_High`, `Price_High_to_Low`, `Distance`, `Review_Rating`, `Most_Reviewed`. Result sort order. Default Recommended
- `page`: 1-based page number. Default 1. e.g. `1`
- `resultCount`: Listings per page (1-200). Default 50. e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/search_byurl`

Paste any Vrbo search URL — the API parses destination, dates, and filters from the query string and re-runs the search via Vrbo's GraphQL. Faster than reverse-engineering the filters by hand if you already have a working search URL.

- `url` (required): Full Vrbo search URL. Any https://www.vrbo.com/search?... link works — destination, dates, and most filters are extracted from the query string and replayed against the GraphQL API. Use this when you have a URL the user. e.g. `https://www.vrbo.com/search?destination=Orlando%2C+FL&regionId=2693`
- `page`: 1-based page number (overrides anything in the URL). e.g. `1`
- `resultCount`: Listings per page (1-200). e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/autocomplete`

Find Vrbo regions / cities / neighborhoods / properties matching a free-text query. Returns each suggestion's regionId, label, geoType (CITY / NEIGHBORHOOD / HOTEL), and coordinates. The regionId field is what every other Vrbo search endpoint uses internally — you can pass location="Orlando, FL" to /search_bylocation...

- `input` (required): Free-text destination — e.g. Orlando, Lake Tahoe, London, Miami. e.g. `Miami`
- `limit`: Max suggestions (1-20). Default 10. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{regionId, regionName, primaryText, secondaryText, geoType, propertyId, airportCode}`, `searchResults[].coordinates.{latitude, longitude}`.
