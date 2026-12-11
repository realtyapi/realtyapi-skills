# Vrbo: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../vrbo.md`) shows the most useful ones.

### `/details_byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, title, description}`, `detail.rooms.{bedrooms, sleeps, summary}`, `detail.location.{address, latitude, longitude}`, `detail.location.nearby[].{place, distance}`, `detail.amenities.popular[].{icon, label}`, `detail.amenities.categories[].{name, items[]}`, `detail.photos[].{url, description}`, `detail.host.{name, subtitle, badges[], isPremier}`, `detail.reviews.{average, scale, totalCount, superlative}`, `detail.reviews.categories[].{name, score}`, `detail.policies.{cancellation, checkIn, checkOut}`, `detail.policies.houseRules[].{topic, rule}`, `detail.policies.important[].{topic, text}`, `detail.price.{current, perNight, total, currency, availableOnDefaultDates}`.

### `/details_byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, title, description}`, `detail.rooms.{bedrooms, sleeps, summary}`, `detail.location.{address, latitude, longitude}`, `detail.location.nearby[].{place, distance}`, `detail.amenities.popular[].{icon, label}`, `detail.amenities.categories[].{name, items[]}`, `detail.photos[].{url, description}`, `detail.host.{name, subtitle, badges[], isPremier}`, `detail.reviews.{average, scale, totalCount, superlative}`, `detail.reviews.categories[].{name, score}`, `detail.policies.{cancellation, checkIn, checkOut}`, `detail.policies.houseRules[].{topic, rule}`, `detail.policies.important[].{topic, text}`, `detail.price.{current, perNight, total, currency, availableOnDefaultDates}`.

### `/reviews_byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `reviews[].{id, title, author, date, rating, text, stay, liked[], hostReply[]}`.

### `/host_details_byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `host.aboutTheHost.hostContents[].{contentId, content[]}`, `host.aboutTheHost.hostSummary.{hostName, highlightScoreCard[], hostFeaturedInfo[], badges, action, hostActions[], fraudMessage, primaryHostFeaturedInfo[], scoreCardTheme}`, `host.aboutTheHost.hostSummary.hostHeader.header`, `host.aboutTheHost.hostSummary.hostGraphic.{avatar, mark}`, `host.aboutTheHost.hostSummary.header.{accessibility, text, subText, additionalText, icon, impressionAnalytics, image}`, `host.aboutTheHost.shoppingJoinListContainer.{actions[], overlays[]}`.

### `/availability_byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `availability.requestedRange.{checkIn, checkOut, nights, allNightsAvailable, totalAmount, currencySymbol, displayTotal, displayPerNight}`, `availability.requestedRange.nightly[].{date, available, displayPrice, amount}`, `availability.days[].date.{day, month, year}`, `availability.days[].{displayPrice, accessibilityLabel, theme, available, checkinValidity, checkoutValidity}`, `availability.days[].stayConstraints.{maximumStayInDays, minimumStayInDays, stayIncrementInDays}`, `availability.configuration.currentDate.{day, month, year}`, `availability.configuration.beginDate.{day, month, year}`, `availability.configuration.endDate.{day, month, year}`, `availability.configuration.stayConstraints.maximumStayInDays`, `availability.configuration.{calendarTemplateType, availableByDefault}`, `availability.disclaimer.value`, `availability.validationMessage`.

### `/search_bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/search_bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/search_bypolygon`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/search_byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, name, summary, features[], badges[], photos[]}`, `searchResults[].rating.{score, label, reviewCount, theme}`, `searchResults[].price.{current, strikeout, perNight, totalUnits, feesNote}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{regionId, regionName, primaryText, secondaryText, geoType, propertyId, airportCode}`, `searchResults[].coordinates.{latitude, longitude}`.
