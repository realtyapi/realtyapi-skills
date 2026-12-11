# realestate.com.au (`realestateau.realtyapi.io`)

Data from realestate.com.au. Region: Australia. 9 endpoints, all `GET`.

**Needs a monthly RealtyAPI plan.** Free-tier keys get HTTP 402 here; use a free site for the same job when the user has no plan.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py realestateau <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

INPUT: realestate.com.au listingId (e.g. 150342808) Get full property details using realestate.com.au's listingId. Returned in every /search/ response (each result includes listingId). ##### Where to find a listingId: - In any /search/ response — each row has listingId. - Embedded in a realestate.com.au listing URL —...

- `listingId` (required): realestate.com.au listing id (digits only). Examples: 150342808, 150342807. e.g. `152166804`
- `timezone`: User timezone for time-of-day fields in the response (open-house times, auction times). Default: Australia/Sydney. Pass any IANA tz string (Australia/Melbourne, Australia/Perth, UTC, …). e.g. `Australia/Sydney`

Answer fields seen in live calls (11 Dec 2026), first 70 of 164: `message`, `source`, `detail.{listing_id, channel, url, short_url, self_url, title, property_type, construction_status, price, price_raw, modified_date, sold_date, auction_time, beds, baths, parking, main_image, image_count, inspections[], description}`, `detail.land_size.{value, unit, display}`, `detail.address.{street, suburb, postcode, state, latitude, longitude}`, `detail.general_features.bedrooms.{label, value}`, `detail.general_features.bathrooms.{label, value}`, `detail.agency.{name, phone, email}`, `detail.agency.address.{postcode, suburb, state}`, `detail.advertisers[].{name, phone, email, profile_url}`, `detail.calculator._links.logoPng.href`, `detail.calculator._links.logo.href`, `detail.calculator._links.callToAction.href`, `detail.calculator.{subtitle, title}`, `detail.advertising.priceRange`, `detail.details_components.{listing_id, description}`, `detail.details_components.summary.summary.{address, price, propertyType}`, `detail.details_components.summary.overflowMenu.title`, `detail.details_components.features.topPropertyFeatures.title`, `detail.details_components.media[].label`, `detail.details_components.more_info.{title, items[]}`, `detail.details_components.components_raw.ActionPanelComponentV2.name`, `detail.details_components.components_raw.ProjectInformationComponent.name`, `detail.details_components.components_raw.FinanceLauncherComponent.name`, `detail.details_components.components_raw.ProjectOffersComponent.name`, `detail.details_components.components_raw.InspectionsComponent.name`, `detail.details_components.components_raw.DeveloperInspectionsComponent.name`, `detail.details_components.components_raw.DisplaySuiteComponent.name`, `detail.details_components.components_raw.AuctionComponent.name`, `detail.details_components.components_raw.EnquiryFormComponent.name`.

Full field list: `references/fields/realestateau.md`.

### `/details/byurl`

INPUT: realestate.com.au listing URL Get full property details from a realestate.com.au listing URL. The 8–9-digit listing id is parsed out of the URL and the call is forwarded to /details/byid. ##### Supported URL shapes: - https://www.realestate.com.au/property-house-nsw-bondi-150342808 ✅ -...

- `url` (required): Full realestate.com.au listing URL. Example: https://www.realestate.com.au/property-house-nsw-bondi-150342808. e.g. `https://www.realestate.com.au/property-house-nsw-bondi-151848180`

Answer fields seen in live calls (11 Dec 2026), first 70 of 167: `message`, `source`, `detail.{listing_id, channel, url, short_url, self_url, title, property_type, construction_status, price, price_raw, sold_date, auction_time, beds, baths, parking, land_size, inspections[], description}`, `detail.address.{street, suburb, postcode, state, latitude, longitude}`, `detail.general_features.bedrooms.{label, value}`, `detail.general_features.bathrooms.{label, value}`, `detail.general_features.parkingSpaces.{label, value}`, `detail.property_features[].{features[], section, label}`, `detail.agency.{name, phone, email}`, `detail.agency.address.{postcode, suburb, state}`, `detail.advertisers[].{name, phone, email, profile_url}`, `detail.calculator._links.logoPng.href`, `detail.calculator._links.logo.href`, `detail.calculator._links.callToAction.href`, `detail.calculator.{subtitle, title}`, `detail.advertising.priceRange`, `detail.details_components.{listing_id, description}`, `detail.details_components.summary.summary.{address, price, propertyType}`, `detail.details_components.summary.overflowMenu.title`, `detail.details_components.features.topPropertyFeatures.title`, `detail.details_components.media[].label`, `detail.details_components.more_info.{title, items[]}`, `detail.details_components.components_raw.ActionPanelComponentV2.name`, `detail.details_components.components_raw.ProjectInformationComponent.name`, `detail.details_components.components_raw.FinanceLauncherComponent.name`, `detail.details_components.components_raw.ProjectOffersComponent.name`, `detail.details_components.components_raw.InspectionsComponent.name`, `detail.details_components.components_raw.DeveloperInspectionsComponent.name`, `detail.details_components.components_raw.DisplaySuiteComponent.name`, `detail.details_components.components_raw.AuctionComponent.name`, `detail.details_components.components_raw.EnquiryFormComponent.name`.

Full field list: `references/fields/realestateau.md`.

### `/details/byaddress`

INPUT: full property address (e.g. 344 Birrell Street, Bondi NSW 2026) Get full property details by street address. The address is autocompleted against realestate.com.au's /suggest endpoint to a listingId, then forwarded to /details/byid. ##### Note: - This endpoint costs 1 credit/call, same as /details/byid, but is...

- `address` (required): Full property address of an active on-market listing. Format: unit/number street, suburb STATE postcode - Example 1: 344 Birrell Street, Bondi NSW 2026 - Example 2: 21 Macleay St, Potts Point NSW 2011 - Example 3: 12. e.g. `11/34A Fletcher Street, Bondi NSW 2026`

## Search Realestate.com.au

### `/autocomplete`

realestate.com.au search-box autocomplete (/suggest.realestate.com.au). Returns ranked suggestions across suburbs, postcodes, regions, states, addresses, and listings — each with geo metadata ready to feed into a /search/ call.

- `input` (required): Search query — partial suburb / postcode / address. Examples: Bondi, Sydney, 2026, 12 Ocean View Ave, Bronte. e.g. `Bondi`
- `limit`: Maximum number of suggestions to return. - Default: 10 - realestate.com.au typically returns up to ~20. e.g. `10`
- `types`: Optional comma-separated suggestion types to filter the response. Allowed values: suburb, postcode, region, state, address, listing Examples: suburb, address,listing, suburb,postcode

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, type, display, subtext, atlas_id, name, postcode, state, street_number, street, suburb, url, image}`.

### `/search/bylocation`

Search realestate.com.au listings by free-text location — suburb, postcode, region, state, neighborhood, or address. Returns paginated listings with listingId, address, photos, price, beds/baths/parking/landSize, status, listing date, and the listing-agent block (use the agent id with /agent/details). Supports the...

- `location` (required): Suburb / postcode / region / state / neighborhood / address. Examples: - Bondi, NSW 2026 - Sydney - NSW - 2026 - Bondi Beach. e.g. `Bondi, NSW 2026`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 30 - Min: 1 - Max: 200. e.g. `30`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Most_Recently_Sold`, `Oldest_Sold`. Sort order for the result list. Default: Recommended. - Recommended — realestate.com.au's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — Buy channel - For_Rent — Rent channel - Sold — Sold history (use maxSoldAge to bound the window)
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Apartment, Unit, Townhouse, Villa, Land, Acreage, Rural, Block_of_Units, Retirement Aliases accepted: Apartment&Unit → Apartment + Unit;. e.g. `House,Apartment,Unit,Townhouse,Villa,Land,Acreage,Rural,Block_of_Units,Retirement`
- `priceRange`: Price range, in AUD. Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. realestate.com.au caps the wire vocabulary at 5+ — values above 5 are mapped to 5+. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 -
- `bathsRange`: Bathroom range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Baths: min:2 - (max:3 would be ignored)
- `carSpacesRange`: Car-space range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Car Spaces: min:1
- `landSizeRange`: Land area range, in square metres (sqm). Possible Inputs: - For Minimum Land Size: min:500 - For Maximum Land Size: max:5000 - For a Range: min:500,max:5000
- `surroundingSuburbs`: Set to true to include listings from neighboring suburbs around the search location, or false to restrict strictly to the named suburb. Default: true (matches the realestate.com.au website default)
- `excludeUnderContract`: Set to true to exclude listings currently under contract
- `excludeAuctions`: Set to true to exclude auction listings
- `excludePrivateSales`: Set to true to exclude private-sale listings
- `excludeNoDisplayPrice`: Set to true to exclude listings that don't show a display price (e.g. Contact Agent, Offers above)
- `excludeDepositTaken`: Set to true to exclude listings that already have a deposit taken (rentals only)
- `newListingOnly`: Set to true to return only listings added in the last few days (realestate.com.au's New filter)
- `furnished`: Set to true to return only furnished listings. Used for searchType = For_Rent
- `petsAllowed`: Set to true to return only pet-allowed listings. Used for searchType = For_Rent
- `constructionStatus`: one of `established`, `new`. Construction status filter. Leave empty to include both. - established — existing-home listings only - new — new-construction listings only
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, garage, pool,garage
- `maxSoldAge`: Bound the recency window for sold history. Format: value:unit where unit is one of days, months, years. Only meaningful with searchType = Sold. Examples: 90:days, 6:months, 2:years

Answer fields seen in live calls (11 Dec 2026), first 70 of 77: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, channel, url, short_url, self_url, title, description, property_type, construction_status, price, price_raw, modified_date, sold_date, auction_time, beds, baths, parking, main_image, image_count, images[], is_sold, is_rent, is_buy, is_signature, land_size}`, `searchResults[].land_size.{value, unit, display}`, `searchResults[].address.{street, suburb, postcode, state, show_address, latitude, longitude}`, `searchResults[].inspections[].{dateDisplay, startTimeDisplay, endTimeDisplay, startTime, endTime, auction}`, `searchResults[].general_features.bedrooms.{label, type, value}`, `searchResults[].general_features.bathrooms.{label, value}`, `searchResults[].general_features.parkingSpaces.{label, value}`, `searchResults[].property_features[].{features[], section, label}`, `searchResults[].agency.{id, name, phone, email, color, logo, website}`, `searchResults[].agency.address.{postcode, suburb, state}`, `searchResults[].advertisers[].{name, phone, email, profile_url}`.

Full field list: `references/fields/realestateau.md`.

### `/search/byzip`

Search realestate.com.au listings by Australian postcode (4 digits). Cleaner than /search/bylocation when you specifically want a postcode-only search. Supports the full filter set below.

- `zipCode` (required): Australian postcode (4 digits). The route is named /byzip for cross-API consistency; the param is zipCode (with postalCode / postcode accepted as silent aliases). Examples: 2026, 2000, 3000, 6000. e.g. `2026`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 30 - Min: 1 - Max: 200. e.g. `30`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Most_Recently_Sold`, `Oldest_Sold`. Sort order for the result list. Default: Recommended. - Recommended — realestate.com.au's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — Buy channel - For_Rent — Rent channel - Sold — Sold history (use maxSoldAge to bound the window)
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Apartment, Unit, Townhouse, Villa, Land, Acreage, Rural, Block_of_Units, Retirement Aliases accepted: Apartment&Unit → Apartment + Unit;. e.g. `House,Apartment,Unit,Townhouse,Villa,Land,Acreage,Rural,Block_of_Units,Retirement`
- `priceRange`: Price range, in AUD. Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. realestate.com.au caps the wire vocabulary at 5+ — values above 5 are mapped to 5+. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 -
- `bathsRange`: Bathroom range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Baths: min:2 - (max:3 would be ignored)
- `carSpacesRange`: Car-space range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Car Spaces: min:1
- `landSizeRange`: Land area range, in square metres (sqm). Possible Inputs: - For Minimum Land Size: min:500 - For Maximum Land Size: max:5000 - For a Range: min:500,max:5000
- `surroundingSuburbs`: Set to true to include listings from neighboring suburbs around the search location, or false to restrict strictly to the named suburb. Default: true (matches the realestate.com.au website default)
- `excludeUnderContract`: Set to true to exclude listings currently under contract
- `excludeAuctions`: Set to true to exclude auction listings
- `excludePrivateSales`: Set to true to exclude private-sale listings
- `excludeNoDisplayPrice`: Set to true to exclude listings that don't show a display price (e.g. Contact Agent, Offers above)
- `excludeDepositTaken`: Set to true to exclude listings that already have a deposit taken (rentals only)
- `newListingOnly`: Set to true to return only listings added in the last few days (realestate.com.au's New filter)
- `furnished`: Set to true to return only furnished listings. Used for searchType = For_Rent
- `petsAllowed`: Set to true to return only pet-allowed listings. Used for searchType = For_Rent
- `constructionStatus`: one of `established`, `new`. Construction status filter. Leave empty to include both. - established — existing-home listings only - new — new-construction listings only
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, garage, pool,garage
- `maxSoldAge`: Bound the recency window for sold history. Format: value:unit where unit is one of days, months, years. Only meaningful with searchType = Sold. Examples: 90:days, 6:months, 2:years

Answer fields seen in live calls (11 Dec 2026), first 70 of 76: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, channel, url, short_url, self_url, title, description, property_type, construction_status, price, price_raw, modified_date, sold_date, auction_time, beds, baths, parking, main_image, image_count, images[], is_sold, is_rent, is_buy, is_signature}`, `searchResults[].land_size.{value, unit, display}`, `searchResults[].address.{street, suburb, postcode, state, show_address, latitude, longitude}`, `searchResults[].inspections[].{dateDisplay, startTimeDisplay, endTimeDisplay, startTime, endTime, auction}`, `searchResults[].general_features.bedrooms.{label, type, value}`, `searchResults[].general_features.bathrooms.{label, type, value}`, `searchResults[].general_features.parkingSpaces.{label, value}`, `searchResults[].property_features[].{features[], section, label}`, `searchResults[].agency.{id, name, phone, email, color, logo, website}`, `searchResults[].agency.address.{postcode, suburb, state}`, `searchResults[].advertisers[].{name, phone, email, profile_url}`.

Full field list: `references/fields/realestateau.md`.

### `/search/bycoordinates`

Search realestate.com.au listings inside a circular area defined by latitude + longitude + radius (km). The circle is converted internally to an axis-aligned bounding box (the realestate.com.au server returns 500 when radialSearch is combined with boundingBoxSearch, so we use bbox alone — geographic narrowing is...

- `latitude` (required): Center latitude in decimal degrees. Example: -33.89 (Bondi area, Sydney). e.g. `-33.89`
- `longitude` (required): Center longitude in decimal degrees. Example: 151.27 (Bondi area, Sydney). e.g. `151.27`
- `radius`: Radius in kilometres. Float supported. - Default: 5 - Larger values widen the bounding box; very large radii will hit realestate.com.au's 200-result page cap — narrow with filters or paginate. e.g. `5`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 30 - Min: 1 - Max: 200. e.g. `30`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Most_Recently_Sold`, `Oldest_Sold`. Sort order for the result list. Default: Recommended. - Recommended — realestate.com.au's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — Buy channel - For_Rent — Rent channel - Sold — Sold history (use maxSoldAge to bound the window)
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Apartment, Unit, Townhouse, Villa, Land, Acreage, Rural, Block_of_Units, Retirement Aliases accepted: Apartment&Unit → Apartment + Unit;. e.g. `House,Apartment,Unit,Townhouse,Villa,Land,Acreage,Rural,Block_of_Units,Retirement`
- `priceRange`: Price range, in AUD. Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. realestate.com.au caps the wire vocabulary at 5+ — values above 5 are mapped to 5+. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 -
- `bathsRange`: Bathroom range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Baths: min:2 - (max:3 would be ignored)
- `carSpacesRange`: Car-space range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Car Spaces: min:1
- `landSizeRange`: Land area range, in square metres (sqm). Possible Inputs: - For Minimum Land Size: min:500 - For Maximum Land Size: max:5000 - For a Range: min:500,max:5000
- `surroundingSuburbs`: Set to true to include listings from neighboring suburbs around the search location, or false to restrict strictly to the named suburb. Default: true (matches the realestate.com.au website default)
- `excludeUnderContract`: Set to true to exclude listings currently under contract
- `excludeAuctions`: Set to true to exclude auction listings
- `excludePrivateSales`: Set to true to exclude private-sale listings
- `excludeNoDisplayPrice`: Set to true to exclude listings that don't show a display price (e.g. Contact Agent, Offers above)
- `excludeDepositTaken`: Set to true to exclude listings that already have a deposit taken (rentals only)
- `newListingOnly`: Set to true to return only listings added in the last few days (realestate.com.au's New filter)
- `furnished`: Set to true to return only furnished listings. Used for searchType = For_Rent
- `petsAllowed`: Set to true to return only pet-allowed listings. Used for searchType = For_Rent
- `constructionStatus`: one of `established`, `new`. Construction status filter. Leave empty to include both. - established — existing-home listings only - new — new-construction listings only
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, garage, pool,garage
- `maxSoldAge`: Bound the recency window for sold history. Format: value:unit where unit is one of days, months, years. Only meaningful with searchType = Sold. Examples: 90:days, 6:months, 2:years

Answer fields seen in live calls (11 Dec 2026), first 70 of 71: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, channel, url, short_url, self_url, title, description, property_type, construction_status, price, price_raw, modified_date, sold_date, auction_time, beds, baths, parking, main_image, image_count, images[], inspections[], is_sold, is_rent, is_buy, is_signature}`, `searchResults[].land_size.{value, unit, display}`, `searchResults[].address.{street, suburb, postcode, state, show_address, latitude, longitude}`, `searchResults[].general_features.bedrooms.{label, type, value}`, `searchResults[].general_features.bathrooms.{label, type, value}`, `searchResults[].general_features.parkingSpaces.{label, type, value}`, `searchResults[].property_features[].{features[], section, label}`, `searchResults[].agency.{id, name, phone, email, color, logo, website}`, `searchResults[].agency.address.{streetAddress, postcode, suburb, state}`, `searchResults[].advertisers[].{id, name, jobTitle, phone, email, photo, profile_url}`.

Full field list: `references/fields/realestateau.md`.

### `/search/bypolygon`

Search realestate.com.au listings inside an arbitrary polygon. Useful for irregular boundaries — neighborhoods, school catchment areas, drawn map regions. The polygon is collapsed to an axis-aligned bounding box internally (see polygon description for why). Supports the full filter set below.

- `polygon` (required): Polygon ring as lon lat,lon lat,... (longitude first, then latitude — GeoJSON convention; whitespace between lon and lat, comma between points). Note: realestate.com.au's geoShapeSearch field accepts arbitrary polygons. e.g. `151.26 -33.90,151.28 -33.90,151.28 -33.88,151.26 -33.88`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 30 - Min: 1 - Max: 200. e.g. `30`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Most_Recently_Sold`, `Oldest_Sold`. Sort order for the result list. Default: Recommended. - Recommended — realestate.com.au's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — Buy channel - For_Rent — Rent channel - Sold — Sold history (use maxSoldAge to bound the window)
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Apartment, Unit, Townhouse, Villa, Land, Acreage, Rural, Block_of_Units, Retirement Aliases accepted: Apartment&Unit → Apartment + Unit;. e.g. `House,Apartment,Unit,Townhouse,Villa,Land,Acreage,Rural,Block_of_Units,Retirement`
- `priceRange`: Price range, in AUD. Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. realestate.com.au caps the wire vocabulary at 5+ — values above 5 are mapped to 5+. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 -
- `bathsRange`: Bathroom range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Baths: min:2 - (max:3 would be ignored)
- `carSpacesRange`: Car-space range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Car Spaces: min:1
- `landSizeRange`: Land area range, in square metres (sqm). Possible Inputs: - For Minimum Land Size: min:500 - For Maximum Land Size: max:5000 - For a Range: min:500,max:5000
- `surroundingSuburbs`: Set to true to include listings from neighboring suburbs around the search location, or false to restrict strictly to the named suburb. Default: true (matches the realestate.com.au website default)
- `excludeUnderContract`: Set to true to exclude listings currently under contract
- `excludeAuctions`: Set to true to exclude auction listings
- `excludePrivateSales`: Set to true to exclude private-sale listings
- `excludeNoDisplayPrice`: Set to true to exclude listings that don't show a display price (e.g. Contact Agent, Offers above)
- `excludeDepositTaken`: Set to true to exclude listings that already have a deposit taken (rentals only)
- `newListingOnly`: Set to true to return only listings added in the last few days (realestate.com.au's New filter)
- `furnished`: Set to true to return only furnished listings. Used for searchType = For_Rent
- `petsAllowed`: Set to true to return only pet-allowed listings. Used for searchType = For_Rent
- `constructionStatus`: one of `established`, `new`. Construction status filter. Leave empty to include both. - established — existing-home listings only - new — new-construction listings only
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, garage, pool,garage
- `maxSoldAge`: Bound the recency window for sold history. Format: value:unit where unit is one of days, months, years. Only meaningful with searchType = Sold. Examples: 90:days, 6:months, 2:years

Answer fields seen in live calls (11 Dec 2026), first 70 of 76: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, channel, url, short_url, self_url, title, description, property_type, construction_status, price, price_raw, modified_date, sold_date, auction_time, beds, baths, parking, main_image, image_count, images[], is_sold, is_rent, is_buy, is_signature}`, `searchResults[].land_size.{value, unit, display}`, `searchResults[].address.{street, suburb, postcode, state, show_address, latitude, longitude}`, `searchResults[].inspections[].{dateDisplay, startTimeDisplay, endTimeDisplay, startTime, endTime, auction}`, `searchResults[].general_features.bedrooms.{label, type, value}`, `searchResults[].general_features.bathrooms.{label, type, value}`, `searchResults[].general_features.parkingSpaces.{label, value}`, `searchResults[].property_features[].{features[], section, label}`, `searchResults[].agency.{id, name, phone, email, color, logo, website}`, `searchResults[].agency.address.{postcode, suburb, state}`, `searchResults[].advertisers[].{name, phone, email, profile_url}`.

Full field list: `references/fields/realestateau.md`.

### `/search/byurl`

Run the search that a realestate.com.au search URL represents. The channel (buy / rent / sold) + location slug + filter slug are parsed into the friendly query-builder vocabulary, then routed through /search/bylocation under the hood. Additional query-string filters you pass alongside url will be layered on top of...

- `url` (required): realestate.com.au listing-search URL. The buy/, rent/, or sold/ channel and the in-<suburb> slug are parsed; price/beds/baths filters baked into the URL slug (with-2-bedrooms-between-500000-and-1500000-in-...) are also. e.g. `https://www.realestate.com.au/buy/in-bondi+nsw+2026/list-1`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 30 - Min: 1 - Max: 200. e.g. `30`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_Low_to_High`, `Price_High_to_Low`, `Most_Recently_Sold`, `Oldest_Sold`. Sort order for the result list. Default: Recommended. - Recommended — realestate.com.au's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_Low_to_High -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. Default: For_Sale. - For_Sale — Buy channel - For_Rent — Rent channel - Sold — Sold history (use maxSoldAge to bound the window)
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Apartment, Unit, Townhouse, Villa, Land, Acreage, Rural, Block_of_Units, Retirement Aliases accepted: Apartment&Unit → Apartment + Unit;. e.g. `House,Apartment,Unit,Townhouse,Villa,Land,Acreage,Rural,Block_of_Units,Retirement`
- `priceRange`: Price range, in AUD. Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. realestate.com.au caps the wire vocabulary at 5+ — values above 5 are mapped to 5+. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 -
- `bathsRange`: Bathroom range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Baths: min:2 - (max:3 would be ignored)
- `carSpacesRange`: Car-space range — only min is honored by realestate.com.au's search API; max is ignored. Possible Inputs: - For Minimum Car Spaces: min:1
- `landSizeRange`: Land area range, in square metres (sqm). Possible Inputs: - For Minimum Land Size: min:500 - For Maximum Land Size: max:5000 - For a Range: min:500,max:5000
- `surroundingSuburbs`: Set to true to include listings from neighboring suburbs around the search location, or false to restrict strictly to the named suburb. Default: true (matches the realestate.com.au website default)
- `excludeUnderContract`: Set to true to exclude listings currently under contract
- `excludeAuctions`: Set to true to exclude auction listings
- `excludePrivateSales`: Set to true to exclude private-sale listings
- `excludeNoDisplayPrice`: Set to true to exclude listings that don't show a display price (e.g. Contact Agent, Offers above)
- `excludeDepositTaken`: Set to true to exclude listings that already have a deposit taken (rentals only)
- `newListingOnly`: Set to true to return only listings added in the last few days (realestate.com.au's New filter)
- `furnished`: Set to true to return only furnished listings. Used for searchType = For_Rent
- `petsAllowed`: Set to true to return only pet-allowed listings. Used for searchType = For_Rent
- `constructionStatus`: one of `established`, `new`. Construction status filter. Leave empty to include both. - established — existing-home listings only - new — new-construction listings only
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, garage, pool,garage
- `maxSoldAge`: Bound the recency window for sold history. Format: value:unit where unit is one of days, months, years. Only meaningful with searchType = Sold. Examples: 90:days, 6:months, 2:years

Answer fields seen in live calls (11 Dec 2026), first 70 of 76: `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, channel, url, short_url, self_url, title, description, property_type, construction_status, price, price_raw, modified_date, sold_date, auction_time, beds, baths, parking, main_image, image_count, images[], is_sold, is_rent, is_buy, is_signature}`, `searchResults[].land_size.{value, unit, display}`, `searchResults[].address.{street, suburb, postcode, state, show_address, latitude, longitude}`, `searchResults[].inspections[].{dateDisplay, startTimeDisplay, endTimeDisplay, startTime, endTime, auction}`, `searchResults[].general_features.bedrooms.{label, type, value}`, `searchResults[].general_features.bathrooms.{label, type, value}`, `searchResults[].general_features.parkingSpaces.{label, value}`, `searchResults[].property_features[].{features[], section, label}`, `searchResults[].agency.{id, name, phone, email, color, logo, website}`, `searchResults[].agency.address.{postcode, suburb, state}`, `searchResults[].advertisers[].{name, phone, email, profile_url}`.

Full field list: `references/fields/realestateau.md`.
