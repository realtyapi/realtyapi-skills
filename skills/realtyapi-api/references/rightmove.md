# Rightmove (`rightmove.realtyapi.io`)

Data from rightmove.co.uk. Region: United Kingdom. 13 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py rightmove <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Get full Rightmove property details by numeric propertyId. Returns the complete listing payload: address, photos, displayed and numeric prices, beds, baths, property type, key features, full description, floorplans, EPC, tenure, council tax band, branch (estate agent) info, and lat/lon. The propertyId is the id field...

- `propertyId` (required): Rightmove property id (digits only). Source from any /search/ result's id field, or the trailing digits in a listing URL. Example: 171185315. e.g. `171185315`

Answer fields seen in live calls (11 Dec 2026), first 70 of 130: `message`, `source`, `detail.{id, propertyId, transactionType, channel, bedrooms, bathrooms, address, postcode, propertyPhrase, propertyDisplayType, propertyType, propertySubType, listingUpdateReason, firstVisibleDate, fullDescription, keyFeatures[], tags[], lettingsInfo, propertyDisclaimer, photoCount, floorplanCount, showBroadband, contactMethod, saved, buildToRent, featuredProperty, premiumDisplay, brandPlus, countryCode}`, `detail.status.{available, label, soldSTC, underOffer}`, `detail.price.{primary, secondary, numericValue, qualifier}`, `detail.size.{primary, secondary}`, `detail.councilTax.{type, band, status}`, `detail.salesInfo.{tenureType, tenureDisplayType, groundRent, annualServiceCharge, estateCharge, lengthOfLease, sharedOwnershipPercentage, sharedOwnershipRent}`, `detail.stampDutyCalculator.{country, price, buyerType, result}`, `detail.mortgageCalculator.{price, propertyTypeAlias}`, `detail.mortgageInPrinciple.{title, description, url}`, `detail.stations[].{name, distance}`, `detail.branch.{name, address, phone}`, `detail.location.{latitude, longitude}`, `detail.location.streetView.{latitude, longitude}`.

Full field list: `references/fields/rightmove.md`.

### `/details/byurl`

Get full Rightmove property details from a listing URL. The numeric propertyId is parsed out of the URL path (/properties/<id>) and forwarded to /details/byid. Use this when you have a Rightmove listing URL (e.g. shared from the website) but not the numeric id.

- `url` (required): Rightmove listing URL. Example: https://www.rightmove.co.uk/properties/171185315. e.g. `https://www.rightmove.co.uk/properties/171185315`

Answer fields seen in live calls (11 Dec 2026), first 70 of 130: `message`, `source`, `detail.{id, propertyId, transactionType, channel, bedrooms, bathrooms, address, postcode, propertyPhrase, propertyDisplayType, propertyType, propertySubType, listingUpdateReason, firstVisibleDate, fullDescription, keyFeatures[], tags[], lettingsInfo, propertyDisclaimer, photoCount, floorplanCount, showBroadband, contactMethod, saved, buildToRent, featuredProperty, premiumDisplay, brandPlus, countryCode}`, `detail.status.{available, label, soldSTC, underOffer}`, `detail.price.{primary, secondary, numericValue, qualifier}`, `detail.size.{primary, secondary}`, `detail.councilTax.{type, band, status}`, `detail.salesInfo.{tenureType, tenureDisplayType, groundRent, annualServiceCharge, estateCharge, lengthOfLease, sharedOwnershipPercentage, sharedOwnershipRent}`, `detail.stampDutyCalculator.{country, price, buyerType, result}`, `detail.mortgageCalculator.{price, propertyTypeAlias}`, `detail.mortgageInPrinciple.{title, description, url}`, `detail.stations[].{name, distance}`, `detail.branch.{name, address, phone}`, `detail.location.{latitude, longitude}`, `detail.location.streetView.{latitude, longitude}`.

Full field list: `references/fields/rightmove.md`.

### `/details/byaddress`

Look up a UK property's full Rightmove record by free-text address (postcode + street / building name). The address is resolved internally via a multi-step pipeline: postcode → /address lookup → typeahead → property-listing radius search → string-match against the input → /details/byid. Returns the same fat detail...

- `address` (required): Free-text UK property address — must include a postcode or outcode for the resolver to anchor on. Examples: - One Hyde Park, Knightsbridge, London, SW1X 7LA - 10 Downing Street, London, SW1A 2AA - 221B Baker Street,. e.g. `One Hyde Park, Knightsbridge, London, SW1X 7LA`

Answer fields seen in live calls (11 Dec 2026), first 70 of 135: `message`, `source`, `matchConfidence`, `resolvedAddress`, `alternatives[].{id, address, score}`, `detail.{id, propertyId, transactionType, channel, bedrooms, bathrooms, address, postcode, propertyPhrase, propertyDisplayType, propertyType, propertySubType, listingUpdateReason, firstVisibleDate, fullDescription, keyFeatures[], tags[], lettingsInfo, propertyDisclaimer, photoCount, floorplanCount, showBroadband, contactMethod, saved, buildToRent, featuredProperty, premiumDisplay, brandPlus, countryCode}`, `detail.status.{available, label, soldSTC, underOffer}`, `detail.price.{primary, secondary, numericValue, qualifier}`, `detail.size.{primary, secondary}`, `detail.councilTax.{type, band, status}`, `detail.salesInfo.{tenureType, tenureDisplayType, groundRent, annualServiceCharge, estateCharge, lengthOfLease, sharedOwnershipPercentage}`, `detail.stampDutyCalculator.{price, result}`, `detail.mortgageCalculator.price`, `detail.mortgageInPrinciple.{title, description}`, `detail.stations[].{name, distance}`, `detail.branch.{name, address, phone}`, `detail.location.{latitude, longitude}`, `detail.location.streetView.{latitude, longitude}`.

Full field list: `references/fields/rightmove.md`.

## Search Rightmove

### `/search/bylocation`

Search Rightmove listings by free-text UK location — city, town, neighbourhood, region, station, county, or outcode. The location is resolved to a Rightmove locationIdentifier via the same typeahead /autocomplete uses, then all listings within that region are returned. Returns paginated listings each with id, address,...

- `location` (required): UK location — city, town, neighbourhood, region, station, county, or outcode. Resolved internally via Rightmove's typeahead. Examples: London, Manchester, Edinburgh, Clapham Junction, SW1A. e.g. `London`
- `radius`: Search radius in miles around the resolved location centre. Default: 0.0 (region-only). Max 40.0. Examples: 0.25, 1, 5, 10. e.g. `0.0`
- `page`: 1-based page index. Default: 1. Response includes nextPage — keep paging until it's false. e.g. `1`
- `resultCount`: Records per page. Default: 25. Min 1, max 40 (Rightmove server cap). e.g. `25`
- `sortOrder`: one of `highest_price`, `lowest_price`, `newest`, `oldest`, `distance`. Result sorting. Default: highest_price. - highest_price — most expensive first - lowest_price — cheapest first - newest — most recently listed first - oldest — oldest listed first - distance — nearest to the location
- `searchType`: one of `BUY`, `RENT`. Listing channel. Default: BUY. - BUY — properties currently listed for sale - RENT — lettings (rental listings); price ranges are interpreted as pounds per month, monthlyRent is populated on each result
- `propertyType`: Comma-separated list of UK property types. Leave empty to include all. Allowed values: house, detached, semi_detached, terraced, flat, bungalow, commercial, land, park_home, student_halls, other Examples: flat,
- `priceRange`: Price range, in GBP (£). For RENT channel, values are pounds per month. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:1500000 - For a Range: min:500000,max:1500000
- `bedroomsRange`: Bedroom range. Possible Inputs: - For Minimum Beds: min:2 - For Maximum Beds: max:4 - For an Exact Match: min:3,max:3 - For a Range: min:2,max:4
- `bathroomsRange`: Bathroom range. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:3 - For a Range: min:1,max:3
- `mustHave`: Comma-separated property characteristics that listings must have. Allowed values: garden, parking, new_home, retirement, house_share, shared_ownership, auction, student Examples: garden, garden,parking, new_home
- `dontShow`: Comma-separated property characteristics to exclude. Same vocabulary as mustHave. Examples: retirement,shared_ownership, auction
- `furnishType`: Furnishing filter. Used for searchType = RENT only (ignored on BUY). Allowed values (comma-separated): furnished, part_furnished, unfurnished Examples: furnished, furnished,part_furnished
- `letType`: one of `long_term`, `short_term`, `student`. Letting term. Used for searchType = RENT only. - long_term — standard assured shorthold tenancy - short_term — serviced / short lets - student — student lets
- `keywords`: Free-text keyword search over the listing description. Comma-separate multiple keywords. Examples: garden, loft conversion,balcony, period property
- `daysSinceAdded`: one of `1`, `3`, `7`, `14`. Restrict to listings added in the last N days. Leave empty for any age. Allowed values: 1, 3, 7, 14
- `includeUnavailable`: Set to true to also include sold / let-agreed / under-offer listings alongside live ones. Default: false

Answer fields seen in live calls (11 Dec 2026), first 70 of 95: `message`, `source`, `total`, `page`, `perPage`, `nextPage`, `resultCount`, `channel`, `radius`, `locationInfo.{locationIdentifier, name, eastLongitude, westLongitude, northLatitude, southLatitude, centreLatitude, centreLongitude}`, `outcodes.{userToPostcodeArea, userToPostcodeDistrict}`, `searchResults[].{id, address, propertyType, bedrooms, price, displayPrice, priceQualifier, monthlyRent, status, photoCount, floorplanCount, photos[], latitude, longitude, showMap, development, premiumDisplay, premiumDisplayStickerName, featuredProperty, buildToRent, overseas, showStreetView, sortDate, autoEmailReasonType, hasVideoContent, distance, keywords[], url}`, `searchResults[].branch.{name, address}`, `featured[].{id, address, propertyType, bedrooms, price, displayPrice, priceQualifier, monthlyRent, status, photoCount, floorplanCount, photos[], latitude, longitude, showMap, development, premiumDisplay, distance, keywords[]}`, `featured[].branch.{name, address}`.

Full field list: `references/fields/rightmove.md`.

### `/search/byzip`

Search Rightmove listings by UK postcode. Accepts both full postcodes (SW1A 1AA) and outcodes (SW1A). The postcode is resolved to a Rightmove locationIdentifier via typeahead. Supports the full filter set from /search/bylocation.

- `zipCode` (required): UK postcode or outcode. Accepts both full postcodes (SW1A 1AA) and outcodes (SW1A). Examples: SW1A 1AA, SW1A, M1 1AA, EH1, B33. e.g. `SW1A 1AA`
- `radius`: Search radius in miles around the resolved location centre. Default: 0.0 (region-only). Max 40.0. Examples: 0.25, 1, 5, 10. e.g. `0.0`
- `page`: 1-based page index. Default: 1. Response includes nextPage — keep paging until it's false. e.g. `1`
- `resultCount`: Records per page. Default: 25. Min 1, max 40 (Rightmove server cap). e.g. `25`
- `sortOrder`: one of `highest_price`, `lowest_price`, `newest`, `oldest`, `distance`. Result sorting. Default: highest_price. - highest_price — most expensive first - lowest_price — cheapest first - newest — most recently listed first - oldest — oldest listed first - distance — nearest to the location
- `searchType`: one of `BUY`, `RENT`. Listing channel. Default: BUY. - BUY — properties currently listed for sale - RENT — lettings (rental listings); price ranges are interpreted as pounds per month, monthlyRent is populated on each result
- `propertyType`: Comma-separated list of UK property types. Leave empty to include all. Allowed values: house, detached, semi_detached, terraced, flat, bungalow, commercial, land, park_home, student_halls, other Examples: flat,
- `priceRange`: Price range, in GBP (£). For RENT channel, values are pounds per month. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:1500000 - For a Range: min:500000,max:1500000
- `bedroomsRange`: Bedroom range. Possible Inputs: - For Minimum Beds: min:2 - For Maximum Beds: max:4 - For an Exact Match: min:3,max:3 - For a Range: min:2,max:4
- `bathroomsRange`: Bathroom range. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:3 - For a Range: min:1,max:3
- `mustHave`: Comma-separated property characteristics that listings must have. Allowed values: garden, parking, new_home, retirement, house_share, shared_ownership, auction, student Examples: garden, garden,parking, new_home
- `dontShow`: Comma-separated property characteristics to exclude. Same vocabulary as mustHave. Examples: retirement,shared_ownership, auction
- `furnishType`: Furnishing filter. Used for searchType = RENT only (ignored on BUY). Allowed values (comma-separated): furnished, part_furnished, unfurnished Examples: furnished, furnished,part_furnished
- `letType`: one of `long_term`, `short_term`, `student`. Letting term. Used for searchType = RENT only. - long_term — standard assured shorthold tenancy - short_term — serviced / short lets - student — student lets
- `keywords`: Free-text keyword search over the listing description. Comma-separate multiple keywords. Examples: garden, loft conversion,balcony, period property
- `daysSinceAdded`: one of `1`, `3`, `7`, `14`. Restrict to listings added in the last N days. Leave empty for any age. Allowed values: 1, 3, 7, 14
- `includeUnavailable`: Set to true to also include sold / let-agreed / under-offer listings alongside live ones. Default: false

### `/search/bycoordinates`

Search Rightmove listings within a radius (miles) of a latitude/longitude point. The point is reverse-geocoded to the nearest UK outcode via postcodes.io, then routed through Rightmove's typeahead. Supports the full filter set from /search/bylocation.

- `latitude` (required): Centre-point latitude (WGS84). Example: 51.5074 (central London). e.g. `51.5074`
- `longitude` (required): Centre-point longitude (WGS84). Example: -0.1278 (central London). e.g. `-0.1278`
- `radius`: Search radius in miles around the lat/lon centre (0–40). Default: 1.0. e.g. `1.0`
- `page`: 1-based page index. Default: 1. Response includes nextPage — keep paging until it's false. e.g. `1`
- `resultCount`: Records per page. Default: 25. Min 1, max 40 (Rightmove server cap). e.g. `25`
- `sortOrder`: one of `highest_price`, `lowest_price`, `newest`, `oldest`, `distance`. Result sorting. Default: highest_price. - highest_price — most expensive first - lowest_price — cheapest first - newest — most recently listed first - oldest — oldest listed first - distance — nearest to the location
- `searchType`: one of `BUY`, `RENT`. Listing channel. Default: BUY. - BUY — properties currently listed for sale - RENT — lettings (rental listings); price ranges are interpreted as pounds per month, monthlyRent is populated on each result
- `propertyType`: Comma-separated list of UK property types. Leave empty to include all. Allowed values: house, detached, semi_detached, terraced, flat, bungalow, commercial, land, park_home, student_halls, other Examples: flat,
- `priceRange`: Price range, in GBP (£). For RENT channel, values are pounds per month. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:1500000 - For a Range: min:500000,max:1500000
- `bedroomsRange`: Bedroom range. Possible Inputs: - For Minimum Beds: min:2 - For Maximum Beds: max:4 - For an Exact Match: min:3,max:3 - For a Range: min:2,max:4
- `bathroomsRange`: Bathroom range. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:3 - For a Range: min:1,max:3
- `mustHave`: Comma-separated property characteristics that listings must have. Allowed values: garden, parking, new_home, retirement, house_share, shared_ownership, auction, student Examples: garden, garden,parking, new_home
- `dontShow`: Comma-separated property characteristics to exclude. Same vocabulary as mustHave. Examples: retirement,shared_ownership, auction
- `furnishType`: Furnishing filter. Used for searchType = RENT only (ignored on BUY). Allowed values (comma-separated): furnished, part_furnished, unfurnished Examples: furnished, furnished,part_furnished
- `letType`: one of `long_term`, `short_term`, `student`. Letting term. Used for searchType = RENT only. - long_term — standard assured shorthold tenancy - short_term — serviced / short lets - student — student lets
- `keywords`: Free-text keyword search over the listing description. Comma-separate multiple keywords. Examples: garden, loft conversion,balcony, period property
- `daysSinceAdded`: one of `1`, `3`, `7`, `14`. Restrict to listings added in the last N days. Leave empty for any age. Allowed values: 1, 3, 7, 14
- `includeUnavailable`: Set to true to also include sold / let-agreed / under-offer listings alongside live ones. Default: false

### `/search/byurl`

Replicate a Rightmove search URL. Both /property-for-sale/find.html?... and /property-to-rent/find.html?... forms are supported. locationIdentifier, price/beds/baths ranges, property types, must-have / don't-show, keywords, sort, and pagination are all parsed out of the URL. Use this when you already have a Rightmove...

- `url` (required): Rightmove search URL. Examples: - https://www.rightmove.co.uk/property-for-sale/find.html?locationIdentifier=REGION%5E87490&maxPrice=500000 -. e.g. `https://www.rightmove.co.uk/property-for-sale/find.html?locationIdentifier=REGION%5E87490&maxPrice=500000`
- `page`: Override the page number parsed from the URL. Default: 1. e.g. `1`
- `resultCount`: Records per page. Default: 25. Min 1, max 40. e.g. `25`

Answer fields seen in live calls (11 Dec 2026), first 70 of 94: `message`, `source`, `total`, `page`, `perPage`, `nextPage`, `resultCount`, `channel`, `radius`, `outcodes[]`, `locationInfo.{locationIdentifier, name, eastLongitude, westLongitude, northLatitude, southLatitude, centreLatitude, centreLongitude}`, `searchResults[].{id, address, propertyType, bedrooms, price, displayPrice, priceQualifier, monthlyRent, status, photoCount, floorplanCount, photos[], latitude, longitude, showMap, development, premiumDisplay, premiumDisplayStickerName, featuredProperty, buildToRent, overseas, showStreetView, sortDate, autoEmailReasonType, hasVideoContent, distance, keywords[], url}`, `searchResults[].branch.{name, address}`, `featured[].{id, address, propertyType, bedrooms, price, displayPrice, priceQualifier, monthlyRent, status, photoCount, floorplanCount, photos[], latitude, longitude, showMap, development, premiumDisplay, premiumDisplayStickerName, distance, keywords[]}`, `featured[].branch.{name, address}`.

Full field list: `references/fields/rightmove.md`.

## Branch and Agent

### `/agent/details`

Get full details for a Rightmove branch (estate agent) by numeric branchId. Returns the branch's name, summary, address, phone, opening hours, logo URLs, and lettings / sale capabilities. The branchId is the branch.id field returned on every /search/ and /details/ response.

- `branchId` (required): Rightmove branch identifier (digits only). Source from any /search/ or /details/ response's branch.id field. Example: 1941. e.g. `1941`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, name, displayName, brandName, summary, address, telephoneNumber, openingHours, url, logoUrl, largeLogoUrl, contactEmail, latitude, longitude, isLettings, isSale, isDevelopment, saleCount, rentCount}`.

## Sold Prices

### `/sold-prices`

Get Land Registry sold-price history for a UK location. Returns paginated sold-property records with full transaction history per address — sale date, sale price, property type, tenure, and address. Filter by property type, tenure, and recency. Sortable by price or address.

- `location` (required): UK location to look up — city, town, neighbourhood, outcode, or postcode. Resolved to a Rightmove location identifier via typeahead. Examples: London, Manchester, SW1A, Edinburgh. e.g. `London`
- `radius`: Search radius in miles around the location centre. Default: 0.0 (region-only). Max 40.0. e.g. `0.0`
- `page`: 1-based page index. Default: 1. e.g. `1`
- `propertyType`: one of `detached`, `semi_detached`, `terraced`, `flat`, `other`. Filter to a single property type. Leave empty to include all. Allowed values: detached, semi_detached, terraced, flat, other
- `tenure`: one of `FREEHOLD`, `LEASEHOLD`. Filter by tenure. Leave empty to include both. - FREEHOLD — own the building and the land - LEASEHOLD — own the property for a fixed term, ground rent paid to freeholder
- `soldIn`: Restrict to sales completed in the last N years. Examples: 1, 3, 5, 10
- `sortBy`: one of `price`, `address`. Sort field. Default: price. Rightmove's sold-price endpoint only supports price or address
- `sortOrder`: one of `DESC`, `ASC`. Sort direction. Default: DESC (highest / Z first). - DESC — highest price first, or Z–A by address - ASC — lowest price first, or A–Z by address

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `page`, `perPage`, `averagePrice`, `results[].{id, address, postcode, propertyType, tenure, bedrooms, bathrooms, detailUrl, dateSold, displayPrice, price, newBuild, latitude, longitude, transactionHistory[]}`.

## Utilities

### `/autocomplete`

Rightmove search-box autocomplete (/api/typeahead). Returns up to 10 ranked region / outcode / station suggestions for a free-text query. Each result includes a locationIdentifier (e.g. REGION^87490) ready to feed into any /search/ call. Use this for type-ahead UIs or to pre-resolve a location before search.

- `input` (required): Search term — partial city, neighbourhood, outcode, or station name. Examples: London, Manchester, SW1A, Clapham Junction, Edinburgh. e.g. `London`
- `limit`: Maximum suggestions returned (1–20). Default: 10. e.g. `10`
- `channel`: one of `BUY`, `RENT`. Bias suggestions for sale or lettings searches. Default: BUY

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{id, type, displayName, locationIdentifier}`.

### `/address`

Postcode → address lookup. Returns the list of full UK addresses for a given postcode (/api/address). Useful for address-level resolution before a /details/ call, or as a postcode-validation helper.

- `postcode` (required): Full UK postcode (with or without the inner space). Examples: SW1A 1AA, M1 1AA, EH1 2NL. e.g. `SW1A 1AA`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `addresses.{postcode, outcode}`, `addresses.addresses[].{id, displayAddress}`.

## Commercial

### `/commercial/search/bylocation`

Search Rightmove commercial property (offices, retail, industrial, leisure, land) by location. Set channel=buy for for sale or channel=rent for to let. Returns paginated listings with price, size (sq ft), address, agent/branch and photos. This is a separate Rightmove backend from the residential /search/bylocation —...

- `locationName` (required): Free-text location to search — a city, town, region, postcode district or area (e.g. London, Manchester, EC1, Birmingham). Resolved to a Rightmove location via autocomplete. Use locationIdentifier instead if you already. e.g. `London`
- `channel`: one of `buy`, `rent`. Listing type. buy = commercial property for sale; rent = commercial property to let. Default: buy
- `page`: Page number (24 results per page). Default: 1. e.g. `1`
- `sortOrder`: one of `relevance`, `highest_price`, `lowest_price`, `largest`, `smallest`. Result ordering. Default: relevance (Rightmove's own order). highest_price / lowest_price sort by price; largest / smallest sort by floor size
- `propertyType`: Filter by commercial type(s), comma-separated. Valid values: office, retail, industrial, leisure, land, healthcare, hotel, commercial, other. Example: office,retail. e.g. `office`
- `minPrice`: Minimum price (GBP). Example: 100000. e.g. `100000`
- `maxPrice`: Maximum price (GBP). Example: 2000000. e.g. `2000000`
- `minSize`: Minimum floor area in sq ft. Example: 500. e.g. `500`
- `maxSize`: Maximum floor area in sq ft. Example: 10000. e.g. `10000`
- `radius`: Search radius around the location in miles (0–40). Default: 0. e.g. `1.0`
- `keywords`: Free-text keywords to match in listings (comma-separated). Example: freehold,a1
- `locationIdentifier`: Advanced: pass a Rightmove location identifier directly (e.g. REGION^87490, OUTCODE^...), bypassing locationName. Get one from the /autocomplete endpoint

Answer fields seen in live calls (11 Dec 2026), first 70 of 136: `message`, `channel`, `total`, `page`, `nextPage`, `resultCount`, `searchResults[].{channel, propertySubType, propertyType, summary, description, status, commercial, bedrooms, bathrooms, floorplans[], firstVisibleDate, distance, latitude, longitude, keyFeatures[]}`, `searchResults[].size.{size, minSize, maxSize, unit}`, `searchResults[].price.{amount, frequency, displayPrice}`, `searchResults[].units[].{name, size, unit, price}`, `searchResults[].branch.{name, phone, email}`, `searchResults[].agents[].{name, phone, email}`, `featured[].{channel, propertySubType, propertyType, summary, description, status, commercial, bedrooms, bathrooms, floorplans[], firstVisibleDate, distance, latitude, longitude, keyFeatures[]}`, `featured[].size.{size, minSize, maxSize, unit}`, `featured[].price.{amount, frequency, displayPrice}`, `featured[].units[].{name, size, unit, price}`, `featured[].branch.{name, phone, email}`, `featured[].agents[].{name, phone, email}`.

Full field list: `references/fields/rightmove.md`.

### `/commercial/details/byid`

Get full details for a single Rightmove commercial listing by its id. Returns description, price (incl. price per sq ft), sizings, use classes, tenure, key features, images, floorplans, EPC, brochures and agent/branch contact. Use the id from /commercial/search/bylocation. Residential ids return a flag pointing to...

- `propertyId` (required): Rightmove commercial listing id — the number in the listing URL rightmove.co.uk/properties/<id>. Note: standard commercial listings have 9-digit ids; some promoted/development slots returned by search are not resolvable. e.g. `160827305`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, propertyId, channel, transactionType, propertySubType, businessForSale, commercialUseClasses[], commercial, description, keyFeatures[], bedrooms, bathrooms, tags[], feesApply, virtualTours[], industryAffiliations[], propertyUrl}`, `detail.address.{displayAddress, outcode, incode, ukCountry, countryCode}`, `detail.prices.{primaryPrice, secondaryPrice, displayPriceQualifier, pricePerSqFt, message}`, `detail.sizings[].{unit, displayUnit, minimumSize, maximumSize}`, `detail.tenure.{tenureType, yearsRemainingOnLease, message}`, `detail.images[].{url, caption}`, `detail.floorplans[].{url, caption}`, `detail.brochures[].{url, caption}`, `detail.epcGraphs[].{url, caption}`, `detail.nearestStations[].{name, types[], distance, unit}`, `detail.listingHistory.listingUpdateReason`, `detail.location.{latitude, longitude, zoomLevel}`, `detail.branch.{id, name, brandName, phone, logoUrl, url, displayAddress}`.
