# Auction.com (`auction.realtyapi.io`)

Data from auction.com. Region: United States. 12 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py auction <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full enriched auction listing detail by listingId — the complete property + auction package (facts, schedule, bidding state, photos, comparables) in one call. Set enrich=false for a lean, faster response.

- `listingId` (required): auction.com listing id — the numeric tail of any listing URL (https://www.auction.com/details/<slug>-<listingId>) and the listingId field on every search result card. Aliases: listing_id, id. e.g. `2060582`
- `enrich`: Defaults to true (full enriched detail: photo gallery, foreclosure financials, seller terms, open houses, comparables). Set false for the lean core listing detail only — faster when you just need the facts

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, estimatedValue, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, financingAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, venueType, photo, marketingTags[], photos[]}`, `detail.auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `detail.event.{eventCode, trusteeSale}`, `detail.estimatedValueRange.{estimated, low, high}`, `detail.sellingMethod.{type, startingBidAmount, currentHighestBid, bidCount, reserveStatus, segmentStatus, currentIncrementAmount, winningBidAmount, startDate, initialEndDate}`, `detail.foreclosureFinancials.{itemNumber, redemptionExpirationDate}`, `detail.sellerTerms.inspection_terms.{is_option_contingency, is_contingency}`, `detail.sellerTerms.leaseback_terms.{leaseback_period_in_days, leaseback_period_rent}`, `detail.sellerTerms.finance_terms.{finance_preference, is_contingency}`, `detail.sellerTerms.intent`.

### `/details/byurl`

Enriched listing detail from a full auction.com property URL (/details/<slug>-<id>) — the listing id is parsed from the URL tail. Identical response to /details/byid.

- `url` (required): Full auction.com property URL of the form https://www.auction.com/details/<slug>-<listingId> (the url field on every search result card). A bare /details/... path also works. e.g. `https://www.auction.com/details/7105-pineberry-rd-dallas-tx-2060582`
- `enrich`: Defaults to true (full enriched detail: photo gallery, foreclosure financials, seller terms, open houses, comparables). Set false for the lean core listing detail only — faster when you just need the facts

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, estimatedValue, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, financingAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, venueType, photo, marketingTags[], photos[]}`, `detail.auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `detail.event.{eventCode, trusteeSale}`, `detail.estimatedValueRange.{estimated, low, high}`, `detail.sellingMethod.{type, startingBidAmount, currentHighestBid, bidCount, reserveStatus, segmentStatus, currentIncrementAmount, winningBidAmount, startDate, initialEndDate}`, `detail.foreclosureFinancials.itemNumber`, `detail.sellerTerms.inspection_terms.{is_option_contingency, is_contingency}`, `detail.sellerTerms.leaseback_terms.{leaseback_period_in_days, leaseback_period_rent}`, `detail.sellerTerms.finance_terms.{finance_preference, is_contingency}`, `detail.sellerTerms.intent`.

## Search Auction.com

### `/autocomplete`

Type-ahead location suggestions — cities, counties and ZIP codes with auction inventory. Feed the returned value straight into /search/bylocation.

- `input` (required): Partial location text to complete — e.g. Dallas, Cook County, 19143 (aliases: query, q, search). e.g. `Dallas`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{value, type, city, county, state, urn, latitude, longitude}`.

### `/search/bylocation`

The canonical search — find foreclosure, bank-owned and private-seller auction listings by a free-text location (city/county/ZIP) or omit location for nationwide. Filter by buying type, asset type, property type, price and beds/baths.

- `location`: City, county or ZIP — anything auction.com's autocomplete resolves, e.g. Dallas, TX, Cook County, IL, 60628. The top suggestion wins; use /autocomplete to preview matches. Omit for a nationwide search. e.g. `Dallas, TX`
- `page`: Page number of the result window (default 1). Combine with resultCount. An explicit offset param is also accepted and overrides the page math
- `resultCount`: Results per page — default 50, maximum 250 (aliases: limit, pageSize)
- `sort`: one of `auction_date`, `newest`, `oldest`, `price_low`, `price_high`, `distance`. Sort order. Default auction_date — soonest auction first. newest / oldest sort by when the listing was activated, price_low / price_high by the auction starting bid, distance by proximity (only meaningful on
- `availability`: one of `active`, `removed`. Listing availability. active (default) = live & upcoming auctions currently on the marketplace. removed = closed/ended listings (sold, cancelled, or pulled from auction). Aliases accepted when calling directly: closed,
- `buyingType`: one of `Any`, `Foreclosure Homes`, `REO Bank Owned`, `Private Seller`. Buying type, using auction.com's own labels: Foreclosure Homes = trustee/courthouse foreclosure auctions (incl. pre-foreclosure), REO Bank Owned = bank-owned (REO) inventory, Private Seller = private-seller and
- `assetType`: Finer-grained alternative to buyingType: a comma-separated list of asset-type enums — FORECLOSURE, PRE_FORECLOSURE, BANK_OWNED, REO, PRIVATE_SELLER, SHORT_SALE. Example: FORECLOSURE,PRE_FORECLOSURE. Client-side filter —
- `propertyType`: one of `house`, `condo`, `townhouse`, `multi_family`, `mobile`, `land`, `commercial`. Property structure type, matched client-side against the listing's propertyType / propertyTypeGroup (house covers all SINGLE_FAMILY variants, condo covers condominium units, multi_family covers multi-unit buildings). A
- `minPrice`: Minimum price in USD. Price = the auction starting bid when available, otherwise the property valuation. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan
- `maxPrice`: Maximum price in USD — see minPrice for how the price is derived
- `minBeds`: Minimum bedrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bedroom data are excluded while set
- `maxBeds`: Maximum bedrooms (see minBeds)
- `minBaths`: Minimum bathrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bathroom data are excluded while set
- `maxBaths`: Maximum bathrooms (see minBaths)
- `minSqft`: Minimum living-area square footage. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without square-footage data are excluded while set
- `maxSqft`: Maximum living-area square footage (see minSqft)
- `minYear`: Earliest year built. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without year-built data are excluded while set
- `maxYear`: Latest year built (see minYear)
- `occupancy`: one of `OCCUPIED`, `VACANT`, `OWNER_OCCUPIED`, `TENANT_OCCUPIED`, `ADVERSELY_OCCUPIED`. Occupancy status — a key auction-buying differentiator (an OCCUPIED foreclosure needs eviction / leaseback diligence; VACANT usually allows faster possession). Server-side filter
- `presale`: Set true to return only pre-foreclosure (presale) listings — properties scheduled for foreclosure that have not gone to auction yet
- `keywords`: Free-text search over listings (aliases: search, query, q)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, photo, photoCount, marketingTags[], estimatedValue}`, `searchResults[].auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `searchResults[].event.{eventCode, trusteeSale}`, `searchResults[].estimatedValueRange.{estimated, low, high}`, `searchResults[].sellingMethod.{type, startingBidAmount, bidCount, reserveStatus, segmentStatus, currentIncrementAmount, startDate, initialEndDate}`.

### `/search/byzip`

Auction listings in one ZIP code. Same full filter set as /search/bylocation — buying type, property type, price, beds/baths.

- `zipCode` (required): 5-digit US ZIP code (alias: zip), e.g. 60628. e.g. `60628`
- `page`: Page number of the result window (default 1). Combine with resultCount. An explicit offset param is also accepted and overrides the page math
- `resultCount`: Results per page — default 50, maximum 250 (aliases: limit, pageSize)
- `sort`: one of `auction_date`, `newest`, `oldest`, `price_low`, `price_high`, `distance`. Sort order. Default auction_date — soonest auction first. newest / oldest sort by when the listing was activated, price_low / price_high by the auction starting bid, distance by proximity (only meaningful on
- `availability`: one of `active`, `removed`. Listing availability. active (default) = live & upcoming auctions currently on the marketplace. removed = closed/ended listings (sold, cancelled, or pulled from auction). Aliases accepted when calling directly: closed,
- `buyingType`: one of `Any`, `Foreclosure Homes`, `REO Bank Owned`, `Private Seller`. Buying type, using auction.com's own labels: Foreclosure Homes = trustee/courthouse foreclosure auctions (incl. pre-foreclosure), REO Bank Owned = bank-owned (REO) inventory, Private Seller = private-seller and
- `assetType`: Finer-grained alternative to buyingType: a comma-separated list of asset-type enums — FORECLOSURE, PRE_FORECLOSURE, BANK_OWNED, REO, PRIVATE_SELLER, SHORT_SALE. Example: FORECLOSURE,PRE_FORECLOSURE. Client-side filter —
- `propertyType`: one of `house`, `condo`, `townhouse`, `multi_family`, `mobile`, `land`, `commercial`. Property structure type, matched client-side against the listing's propertyType / propertyTypeGroup (house covers all SINGLE_FAMILY variants, condo covers condominium units, multi_family covers multi-unit buildings). A
- `minPrice`: Minimum price in USD. Price = the auction starting bid when available, otherwise the property valuation. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan
- `maxPrice`: Maximum price in USD — see minPrice for how the price is derived
- `minBeds`: Minimum bedrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bedroom data are excluded while set
- `maxBeds`: Maximum bedrooms (see minBeds)
- `minBaths`: Minimum bathrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bathroom data are excluded while set
- `maxBaths`: Maximum bathrooms (see minBaths)
- `minSqft`: Minimum living-area square footage. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without square-footage data are excluded while set
- `maxSqft`: Maximum living-area square footage (see minSqft)
- `minYear`: Earliest year built. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without year-built data are excluded while set
- `maxYear`: Latest year built (see minYear)
- `occupancy`: one of `OCCUPIED`, `VACANT`, `OWNER_OCCUPIED`, `TENANT_OCCUPIED`, `ADVERSELY_OCCUPIED`. Occupancy status — a key auction-buying differentiator (an OCCUPIED foreclosure needs eviction / leaseback diligence; VACANT usually allows faster possession). Server-side filter
- `presale`: Set true to return only pre-foreclosure (presale) listings — properties scheduled for foreclosure that have not gone to auction yet
- `keywords`: Free-text search over listings (aliases: search, query, q)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, squareFootage, lotSize, yearBuilt, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, isReserveDisplayed, buyerPremiumAvailable, interiorAccessAllowed, isFirstLookEnabled, isDirectOfferEnabled, venueType, photo, photoCount, marketingTags[]}`, `searchResults[].auction.{startDate, auctionStartDateTime, isOnline}`, `searchResults[].event.{eventCode, trusteeSale}`, `searchResults[].estimatedValueRange.{estimated, low, high}`, `searchResults[].sellingMethod.type`.

### `/search/bycoordinates`

Auction listings around a lat/lon point, reverse-geocoded through auction.com. Set sort=distance for nearest-first ordering.

- `latitude` (required): Latitude of the search center, e.g. 32.7767 (alias: lat). e.g. `32.7767`
- `longitude` (required): Longitude of the search center, e.g. -96.797 (aliases: lon, lng). e.g. `-96.7970`
- `radius`: Search radius in miles around the point (alias: nearby_search_radius)
- `page`: Page number of the result window (default 1). Combine with resultCount. An explicit offset param is also accepted and overrides the page math
- `resultCount`: Results per page — default 50, maximum 250 (aliases: limit, pageSize)
- `sort`: one of `auction_date`, `newest`, `oldest`, `price_low`, `price_high`, `distance`. Sort order. Default auction_date — soonest auction first. newest / oldest sort by when the listing was activated, price_low / price_high by the auction starting bid, distance by proximity (only meaningful on
- `availability`: one of `active`, `removed`. Listing availability. active (default) = live & upcoming auctions currently on the marketplace. removed = closed/ended listings (sold, cancelled, or pulled from auction). Aliases accepted when calling directly: closed,
- `buyingType`: one of `Any`, `Foreclosure Homes`, `REO Bank Owned`, `Private Seller`. Buying type, using auction.com's own labels: Foreclosure Homes = trustee/courthouse foreclosure auctions (incl. pre-foreclosure), REO Bank Owned = bank-owned (REO) inventory, Private Seller = private-seller and
- `assetType`: Finer-grained alternative to buyingType: a comma-separated list of asset-type enums — FORECLOSURE, PRE_FORECLOSURE, BANK_OWNED, REO, PRIVATE_SELLER, SHORT_SALE. Example: FORECLOSURE,PRE_FORECLOSURE. Client-side filter —
- `propertyType`: one of `house`, `condo`, `townhouse`, `multi_family`, `mobile`, `land`, `commercial`. Property structure type, matched client-side against the listing's propertyType / propertyTypeGroup (house covers all SINGLE_FAMILY variants, condo covers condominium units, multi_family covers multi-unit buildings). A
- `minPrice`: Minimum price in USD. Price = the auction starting bid when available, otherwise the property valuation. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan
- `maxPrice`: Maximum price in USD — see minPrice for how the price is derived
- `minBeds`: Minimum bedrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bedroom data are excluded while set
- `maxBeds`: Maximum bedrooms (see minBeds)
- `minBaths`: Minimum bathrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bathroom data are excluded while set
- `maxBaths`: Maximum bathrooms (see minBaths)
- `minSqft`: Minimum living-area square footage. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without square-footage data are excluded while set
- `maxSqft`: Maximum living-area square footage (see minSqft)
- `minYear`: Earliest year built. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without year-built data are excluded while set
- `maxYear`: Latest year built (see minYear)
- `occupancy`: one of `OCCUPIED`, `VACANT`, `OWNER_OCCUPIED`, `TENANT_OCCUPIED`, `ADVERSELY_OCCUPIED`. Occupancy status — a key auction-buying differentiator (an OCCUPIED foreclosure needs eviction / leaseback diligence; VACANT usually allows faster possession). Server-side filter
- `presale`: Set true to return only pre-foreclosure (presale) listings — properties scheduled for foreclosure that have not gone to auction yet
- `keywords`: Free-text search over listings (aliases: search, query, q)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[]`.

### `/search/byurl`

Paste an auction.com URL: a /details/<slug>-<id> property URL returns that single listing, and a state browse URL (e.g. /residential/tx/) runs as a search. The full search filter set applies.

- `url` (required): An auction.com URL — either a /details/<slug>-<id> property page or a state browse/search page like https://www.auction.com/residential/tx/ (alias: link). e.g. `https://www.auction.com/residential/tx/`
- `page`: Page number of the result window (default 1). Combine with resultCount. An explicit offset param is also accepted and overrides the page math
- `resultCount`: Results per page — default 50, maximum 250 (aliases: limit, pageSize)
- `sort`: one of `auction_date`, `newest`, `oldest`, `price_low`, `price_high`, `distance`. Sort order. Default auction_date — soonest auction first. newest / oldest sort by when the listing was activated, price_low / price_high by the auction starting bid, distance by proximity (only meaningful on
- `availability`: one of `active`, `removed`. Listing availability. active (default) = live & upcoming auctions currently on the marketplace. removed = closed/ended listings (sold, cancelled, or pulled from auction). Aliases accepted when calling directly: closed,
- `buyingType`: one of `Any`, `Foreclosure Homes`, `REO Bank Owned`, `Private Seller`. Buying type, using auction.com's own labels: Foreclosure Homes = trustee/courthouse foreclosure auctions (incl. pre-foreclosure), REO Bank Owned = bank-owned (REO) inventory, Private Seller = private-seller and
- `assetType`: Finer-grained alternative to buyingType: a comma-separated list of asset-type enums — FORECLOSURE, PRE_FORECLOSURE, BANK_OWNED, REO, PRIVATE_SELLER, SHORT_SALE. Example: FORECLOSURE,PRE_FORECLOSURE. Client-side filter —
- `propertyType`: one of `house`, `condo`, `townhouse`, `multi_family`, `mobile`, `land`, `commercial`. Property structure type, matched client-side against the listing's propertyType / propertyTypeGroup (house covers all SINGLE_FAMILY variants, condo covers condominium units, multi_family covers multi-unit buildings). A
- `minPrice`: Minimum price in USD. Price = the auction starting bid when available, otherwise the property valuation. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan
- `maxPrice`: Maximum price in USD — see minPrice for how the price is derived
- `minBeds`: Minimum bedrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bedroom data are excluded while set
- `maxBeds`: Maximum bedrooms (see minBeds)
- `minBaths`: Minimum bathrooms. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without bathroom data are excluded while set
- `maxBaths`: Maximum bathrooms (see minBaths)
- `minSqft`: Minimum living-area square footage. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without square-footage data are excluded while set
- `maxSqft`: Maximum living-area square footage (see minSqft)
- `minYear`: Earliest year built. Client-side filter — applied over the first 250 listings fetched, so total reflects matches within that scan window. Listings without year-built data are excluded while set
- `maxYear`: Latest year built (see minYear)
- `occupancy`: one of `OCCUPIED`, `VACANT`, `OWNER_OCCUPIED`, `TENANT_OCCUPIED`, `ADVERSELY_OCCUPIED`. Occupancy status — a key auction-buying differentiator (an OCCUPIED foreclosure needs eviction / leaseback diligence; VACANT usually allows faster possession). Server-side filter
- `presale`: Set true to return only pre-foreclosure (presale) listings — properties scheduled for foreclosure that have not gone to auction yet
- `keywords`: Free-text search over listings (aliases: search, query, q)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[]`.

## Auction Calendar

### `/calendar`

Real Estate Auction Calendar — upcoming auction events (live courthouse foreclosure sales and online REO auctions), soonest first. Filter by state, dateFrom/dateTo or assetType, and drill into one event with /calendar/event.

- `state`: Two-letter US state code to scope the calendar, e.g. TX. Use /states for the full list. e.g. `TX`
- `dateFrom`: Start of the date window, YYYY-MM-DD (aliases: date_from, startDate). With hidePast true (the default) the effective start is never before today
- `dateTo`: End of the date window, YYYY-MM-DD (aliases: date_to, endDate). Defaults to ~120 days out so the batch isn't dominated by far-future sales
- `assetType`: one of `foreclosure`, `bank-owned`. The calendar's Asset Type facet: foreclosure = LIVE trustee/courthouse foreclosure sales, bank-owned = ONLINE REO auctions. auction.com's website labels (Foreclosure Homes, REO Bank Owned) are accepted verbatim; leave
- `hidePast`: Defaults to true — only today-and-future events. Set false to include past auction dates (combine with dateFrom)
- `page`: Page number of the event window (default 1)
- `limit`: Events per page — default 50, maximum 250 (aliases: resultCount, pageSize)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `calendar[].{venueId, eventCode, eventName, venueName, date, venueType, assetType, totalAssets, state, county, city, zipCode, status, auctioncomAuctioneer, venueUrl}`.

### `/calendar/event`

One auction event's detail plus its properties, with all/available/removed counts. eventId accepts an event code (E-31553A, R-101) or numeric venueId from /calendar.

- `eventId` (required): Event code (E-31553A, R-101) or numeric venueId — both come from /calendar rows (eventCode / venueId fields). For an event code spanning several venue instances, the soonest upcoming instance provides the event detail. e.g. `R-101`
- `availability`: one of `all`, `available`, `removed`. Which of the event's properties to return: all (default), available (active listings), or removed (sold / pulled). The counts object always reports all three buckets
- `propertyType`: one of `house`, `condo`, `townhouse`, `multi_family`, `mobile`, `land`, `commercial`. Property structure type (house covers all SINGLE_FAMILY variants). Client-side filter
- `minPrice`: Minimum price in USD (auction starting bid when available, otherwise valuation). Properties without price data are excluded while set
- `maxPrice`: Maximum price in USD (see minPrice)
- `minBeds`: Minimum bedrooms. Properties without bedroom data are excluded while set
- `state`: Two-letter state code to narrow the event's properties, e.g. TX
- `city`: City name to narrow the event's properties
- `county`: County name to narrow the event's properties
- `page`: Page number of the property window (default 1)
- `limit`: Properties per page — default 50, maximum 250 (aliases: resultCount, pageSize)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `event.{venueId, eventCode, eventName, venueName, date, startTime, venueType, assetType, totalAssets, status}`, `counts.{all, available, removed}`, `searchResults[].{listingId, urn, url, status, statusGroup, statusLabel, address, cityStateZip, city, state, county, zipCode, latitude, longitude, bedrooms, bathrooms, propertyType, propertyTypeGroup, assetType, productType, occupancyStatus, buyerPremiumAvailable, interiorAccessAllowed, isDirectOfferEnabled, venueType, photo, photoCount, marketingTags[]}`, `searchResults[].auction.{startDate, auctionStartDateTime, endDate, startingBid, isOnline}`, `searchResults[].event.{eventCode, trusteeSale}`, `searchResults[].sellingMethod.{type, startingBidAmount, currentHighestBid, bidCount, reserveStatus, segmentStatus}`.

## Tools

### `/states`

All US states from auction.com's own lookup. Use the two-letter abbreviations for every state filter on this API.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `states[].{name, abbreviation, stateId}`.

### `/enums`

Every filter vocabulary this API accepts (availability, buying/asset type, property type, occupancy, sort) in one call. Build valid queries without guessing values.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `enums.{availability[], buyingType[], assetType[], propertyType[], occupancyStatus[], sort[], productType[], venueType[]}`.

### `/sell`

Informational endpoint on selling with auction.com — seller types and how the process works. No anonymous seller data API exists upstream, so this documents the flow rather than returning listings.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `info.{summary, sellerTypes[], howToSell[], sellerUrl, note}`.
