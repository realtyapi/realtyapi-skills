# Apartments.com (`apartments.realtyapi.io`)

Data from apartments.com. Region: United States. 29 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py apartments <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

INPUT: listingKey (e.g. B22w35) Get the full property record by apartments.com listing key — the fastest details endpoint. ##### Where to find a listingKey: - Returned as listingKey in every /search/ response. - Trailing segment of a listing URL: https://www.apartments.com/the-victor-by-windsor-boston-ma/B22w35/ →...

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026), first 70 of 225: `message`, `source`, `detail.{listingKey, name, phone, oneLineAddress, latitude, longitude, description, rating, rentRange, priceRange, bedRange, propertyType, listingStyle, specialties[], specialtiesText, availabilityText, hasAvailabilities, isMultifamily, isFurnished, yearBuilt, unitCount}`, `detail.address.{city, state}`, `detail.amenities[].name`, `detail.availabilities[].{name, details[]}`, `detail.schools[].schools[]`, `detail.transits[].stops[]`, `detail.submarket.name`, `detail.officeHours[].day`, `detail.managementCompany.name`, `detail.onetimeExpenses[].amount`, `detail.reviews[].{key, title, rating, comments[]}`, `detail.fees.propertyFee.fees[]`, `detail.fees.key`, `detail.walkScore.{walk, transit, bike}`, `detail.raw.{name, location[], bedRange, rentRange, phone, rating, yearBuilt, status, priceRange, key}`, `detail.raw.onetimeExpenses[].amount`, `detail.raw.officeHours[].day`, `detail.raw.managementCompany.name`, `detail.raw.schools[].schools[]`, `detail.raw.availabilities[].{name, details[]}`, `detail.raw.transits[].stops[]`, `detail.raw.amenities[].name`, `detail.raw.submarket.name`, `detail.raw.review.{key, title, rating, comments[]}`, `detail.raw.reviews[].{key, title, rating, comments[]}`.

Full field list: `references/fields/apartments.md`.

### `/details/byurl`

Get the full property record by an apartments.com listing URL. The trailing path segment of an apartments.com listing URL is the listing key — we extract it and forward to /details/byid. URL forms accepted: - https://www.apartments.com/<property-slug>/<listingKey>/ -...

- `url` (required): Full apartments.com listing URL. Example: https://www.apartments.com/the-victor-by-windsor-boston-ma/B22w35/. e.g. `https://www.apartments.com/cmpnd-9-homestead-jersey-city-nj/1b3d2v5/`

Answer fields seen in live calls (11 Dec 2026), first 70 of 206: `message`, `source`, `detail.{listingKey, name, phone, oneLineAddress, latitude, longitude, description, rating, rentRange, priceRange, bedRange, propertyType, listingStyle, specialties[], specialtiesText, availabilityText, hasAvailabilities, isMultifamily, isFurnished, yearBuilt, unitCount, storyCount, parkingPolicies, leaseTerms, reviews, propertyWebsiteUri, lastModifiedDate, primaryImage, photoCount}`, `detail.address.{lineOne, city, state}`, `detail.amenities[].name`, `detail.availabilities[].{name, details[]}`, `detail.schools[].schools[]`, `detail.transits[].stops[]`, `detail.submarket.name`, `detail.officeHours[].day`, `detail.petPolicies[].{deposit, rent}`, `detail.managementCompany.name`, `detail.onetimeExpenses[].amount`, `detail.fees.key`, `detail.walkScore.{walk, transit, bike}`, `detail.raw.{name, location[], bedRange, rentRange, phone, rating, yearBuilt, status, priceRange, key}`, `detail.raw.onetimeExpenses[].amount`, `detail.raw.officeHours[].day`, `detail.raw.managementCompany.name`, `detail.raw.petPolicies[].{deposit, rent}`, `detail.raw.schools[].schools[]`, `detail.raw.availabilities[].{name, details[]}`, `detail.raw.transits[].stops[]`, `detail.raw.amenities[].name`, `detail.raw.submarket.name`.

Full field list: `references/fields/apartments.md`.

### `/details/byaddress`

Get the full property record by street address. Internally this hits apartments.com's typeahead with the address, picks the property-type match, and uses its geo id to fetch the matching placard — same path the mobile app takes when a user taps an address suggestion. Note: apartments.com only knows about properties...

- `address` (required): Full property address (street + city + state, ZIP optional). Examples: - 110 Beverly St, Boston, MA 02114 - 1500 Mass Ave, Cambridge, MA. e.g. `9 Homestead Pl, Jersey City, NJ`

Answer fields seen in live calls (11 Dec 2026), first 70 of 206: `message`, `source`, `detail.{listingKey, name, phone, oneLineAddress, latitude, longitude, description, rating, rentRange, priceRange, bedRange, propertyType, listingStyle, specialties[], specialtiesText, availabilityText, hasAvailabilities, isMultifamily, isFurnished, yearBuilt, unitCount, storyCount, parkingPolicies, leaseTerms, reviews, propertyWebsiteUri, lastModifiedDate, primaryImage, photoCount}`, `detail.address.{lineOne, city, state}`, `detail.amenities[].name`, `detail.availabilities[].{name, details[]}`, `detail.schools[].schools[]`, `detail.transits[].stops[]`, `detail.submarket.name`, `detail.officeHours[].day`, `detail.petPolicies[].{deposit, rent}`, `detail.managementCompany.name`, `detail.onetimeExpenses[].amount`, `detail.fees.key`, `detail.walkScore.{walk, transit, bike}`, `detail.raw.{name, location[], bedRange, rentRange, phone, rating, yearBuilt, status, priceRange, key}`, `detail.raw.onetimeExpenses[].amount`, `detail.raw.officeHours[].day`, `detail.raw.managementCompany.name`, `detail.raw.petPolicies[].{deposit, rent}`, `detail.raw.schools[].schools[]`, `detail.raw.availabilities[].{name, details[]}`, `detail.raw.transits[].stops[]`, `detail.raw.amenities[].name`, `detail.raw.submarket.name`.

Full field list: `references/fields/apartments.md`.

## Search Rentals

### `/autocomplete`

Apartments.com search-box autocomplete — the same typeahead the mobile app uses. Returns ranked suggestions across cities, ZIPs, neighborhoods, counties, submarkets, buildings, streets, and addresses — each with a region id, typeCode, displayText, centroid (lat, lon), and bounding box. Feed the id + typeCode into...

- `term` (required): Search query — partial city / ZIP / neighborhood / address / property name. Examples: Brooklyn, Bro, 11201, Williamsburg, Brooklyn, NY, The Victor by Windsor. e.g. `Brooklyn`
- `maxItems`: Maximum number of suggestions to return. - Default: 20 - apartments.com's typeahead returns up to ~40. e.g. `20`
- `latitude`: Optional caller latitude — biases ranking toward nearby suggestions. Pair with longitude
- `longitude`: Optional caller longitude — biases ranking toward nearby suggestions. Pair with latitude

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{id, displayText, type, typeCode, lat, lon, box[], placeId, externalId, isHospitality}`.

### `/search/bylocation`

Search apartments.com rentals by free-text location — city, ZIP, neighborhood, county, submarket, or address. The location string is resolved through apartments.com's autocomplete and the matched region's bounding box is used for the search area — so a query of Brooklyn, NY searches the entire borough rather than...

- `location` (required): City, ZIP, neighborhood, county, submarket, or address. Resolved through apartments.com's typeahead, then the matching region's bounding box is used as the search area. Examples: - New York, NY - Brooklyn, NY - 11201 -. e.g. `New York, NY`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 500. e.g. `50`
- `sortOrder`: one of `Default`, `Lowest_Rent`, `Newest`, `Highest_Rent`, `Has_Video`, `Has_3D_Tour`, `Recently_Updated`. Sort order for the result list. Default: Default (apartments.com's relevance bucket). - Default — apartments.com's default ranking - Lowest_Rent — cheapest first - Highest_Rent — most expensive first - Newest — most
- `propertyType`: Comma-separated property types to include. Leave empty for all types. Allowed values: Apartment, House, Condo, Townhouse, Room Aliases accepted: Townhome → Townhouse; Single_Family / SFH → House. Examples: Apartment,
- `priceRange`: Monthly rent range, in dollars. Possible Inputs: - For Minimum Rent: min:1500 - For Maximum Rent: max:4000 - For a Range: min:1500,max:4000
- `bedRange`: Bedroom range. Studio = min:0,max:0. Possible Inputs: - For Minimum Beds: min:1 - For Maximum Beds: max:3 - For an Exact Match: min:2,max:2 - For a Range: min:1,max:3
- `bathRange`: Bathroom range — integers only on apartments.com. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:2 - For a Range: min:1,max:2
- `squareFeetRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:1500 - For a Range: min:600,max:1500
- `petPolicy`: one of `Dog`, `Cat`, `Dog_and_Cat`. Pet allowance. - Dog — listings that allow dogs - Cat — listings that allow cats - Dog_and_Cat — listings that allow both Omit to include all listings (pet-free or pet-friendly)
- `amenities`: Comma-separated amenity filters. Listings must have all of the selected amenities. Allowed values (38): smoke_free, washer_dryer, dishwasher, heating, air_conditioning, balcony, fireplace, furnished, gym, pool,
- `specialties`: Comma-separated specialty-housing filters. Allowed values: Senior, Military, Student, Corporate, Short_Term, Income_Restricted Examples: Student, Senior,Income_Restricted, Short_Term,Corporate
- `toolFilters`: Comma-separated apartments.com deal-finder filters (powered by their internal ranking). Allowed values: Rent_Special, Best_Value, Top_Deal, Luxury, Cheap - Rent_Special — listings actively running rent specials /
- `minRating`: Minimum resident rating, on a 1–5 star scale (integer). Returns listings with a resident-rating ≥ N stars. Leave empty to include unrated listings. Examples: 3, 4
- `availableFrom`: Earliest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or after this value are returned. Example: 2026-06-01
- `availableTo`: Latest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or before this value are returned. Example: 2026-09-01
- `keywords`: Free-text keywords matched against listing descriptions (comma- or space-separated). Examples: loft brick, hardwood,exposed brick, pool,doorman

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/byzip`

Search apartments.com rentals by 5-digit US ZIP code. Same response shape and filter set as /search/bylocation — only the location-block param changes.

- `zipCode` (required): 5-digit US ZIP code. Resolved through apartments.com's typeahead and the ZIP's bounding box is used for the search area. Examples: 11201, 78758, 90210. e.g. `11201`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 500. e.g. `50`
- `sortOrder`: one of `Default`, `Lowest_Rent`, `Newest`, `Highest_Rent`, `Has_Video`, `Has_3D_Tour`, `Recently_Updated`. Sort order for the result list. Default: Default (apartments.com's relevance bucket). - Default — apartments.com's default ranking - Lowest_Rent — cheapest first - Highest_Rent — most expensive first - Newest — most
- `propertyType`: Comma-separated property types to include. Leave empty for all types. Allowed values: Apartment, House, Condo, Townhouse, Room Aliases accepted: Townhome → Townhouse; Single_Family / SFH → House. Examples: Apartment,
- `priceRange`: Monthly rent range, in dollars. Possible Inputs: - For Minimum Rent: min:1500 - For Maximum Rent: max:4000 - For a Range: min:1500,max:4000
- `bedRange`: Bedroom range. Studio = min:0,max:0. Possible Inputs: - For Minimum Beds: min:1 - For Maximum Beds: max:3 - For an Exact Match: min:2,max:2 - For a Range: min:1,max:3
- `bathRange`: Bathroom range — integers only on apartments.com. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:2 - For a Range: min:1,max:2
- `squareFeetRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:1500 - For a Range: min:600,max:1500
- `petPolicy`: one of `Dog`, `Cat`, `Dog_and_Cat`. Pet allowance. - Dog — listings that allow dogs - Cat — listings that allow cats - Dog_and_Cat — listings that allow both Omit to include all listings (pet-free or pet-friendly)
- `amenities`: Comma-separated amenity filters. Listings must have all of the selected amenities. Allowed values (38): smoke_free, washer_dryer, dishwasher, heating, air_conditioning, balcony, fireplace, furnished, gym, pool,
- `specialties`: Comma-separated specialty-housing filters. Allowed values: Senior, Military, Student, Corporate, Short_Term, Income_Restricted Examples: Student, Senior,Income_Restricted, Short_Term,Corporate
- `toolFilters`: Comma-separated apartments.com deal-finder filters (powered by their internal ranking). Allowed values: Rent_Special, Best_Value, Top_Deal, Luxury, Cheap - Rent_Special — listings actively running rent specials /
- `minRating`: Minimum resident rating, on a 1–5 star scale (integer). Returns listings with a resident-rating ≥ N stars. Leave empty to include unrated listings. Examples: 3, 4
- `availableFrom`: Earliest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or after this value are returned. Example: 2026-06-01
- `availableTo`: Latest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or before this value are returned. Example: 2026-09-01
- `keywords`: Free-text keywords matched against listing descriptions (comma- or space-separated). Examples: loft brick, hardwood,exposed brick, pool,doorman

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/bycoordinates`

Search apartments.com rentals by latitude + longitude + radius (miles). Use this when you have map coordinates rather than a city/ZIP — the request is sent to apartments.com as a circle around the centroid. Same response shape and filter set as /search/bylocation.

- `latitude` (required): Latitude of the search center (decimal degrees). Example: 40.6943 (Brooklyn, NY). e.g. `40.6943`
- `longitude` (required): Longitude of the search center (decimal degrees). Example: -73.9903 (Brooklyn, NY). e.g. `-73.9903`
- `radius`: Search radius around the centroid, in miles. - Default: 5 - Sensible range: 1 – 25. e.g. `5`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 500. e.g. `50`
- `sortOrder`: one of `Default`, `Lowest_Rent`, `Newest`, `Highest_Rent`, `Has_Video`, `Has_3D_Tour`, `Recently_Updated`. Sort order for the result list. Default: Default (apartments.com's relevance bucket). - Default — apartments.com's default ranking - Lowest_Rent — cheapest first - Highest_Rent — most expensive first - Newest — most
- `propertyType`: Comma-separated property types to include. Leave empty for all types. Allowed values: Apartment, House, Condo, Townhouse, Room Aliases accepted: Townhome → Townhouse; Single_Family / SFH → House. Examples: Apartment,
- `priceRange`: Monthly rent range, in dollars. Possible Inputs: - For Minimum Rent: min:1500 - For Maximum Rent: max:4000 - For a Range: min:1500,max:4000
- `bedRange`: Bedroom range. Studio = min:0,max:0. Possible Inputs: - For Minimum Beds: min:1 - For Maximum Beds: max:3 - For an Exact Match: min:2,max:2 - For a Range: min:1,max:3
- `bathRange`: Bathroom range — integers only on apartments.com. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:2 - For a Range: min:1,max:2
- `squareFeetRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:1500 - For a Range: min:600,max:1500
- `petPolicy`: one of `Dog`, `Cat`, `Dog_and_Cat`. Pet allowance. - Dog — listings that allow dogs - Cat — listings that allow cats - Dog_and_Cat — listings that allow both Omit to include all listings (pet-free or pet-friendly)
- `amenities`: Comma-separated amenity filters. Listings must have all of the selected amenities. Allowed values (38): smoke_free, washer_dryer, dishwasher, heating, air_conditioning, balcony, fireplace, furnished, gym, pool,
- `specialties`: Comma-separated specialty-housing filters. Allowed values: Senior, Military, Student, Corporate, Short_Term, Income_Restricted Examples: Student, Senior,Income_Restricted, Short_Term,Corporate
- `toolFilters`: Comma-separated apartments.com deal-finder filters (powered by their internal ranking). Allowed values: Rent_Special, Best_Value, Top_Deal, Luxury, Cheap - Rent_Special — listings actively running rent specials /
- `minRating`: Minimum resident rating, on a 1–5 star scale (integer). Returns listings with a resident-rating ≥ N stars. Leave empty to include unrated listings. Examples: 3, 4
- `availableFrom`: Earliest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or after this value are returned. Example: 2026-06-01
- `availableTo`: Latest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or before this value are returned. Example: 2026-09-01
- `keywords`: Free-text keywords matched against listing descriptions (comma- or space-separated). Examples: loft brick, hardwood,exposed brick, pool,doorman

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/bypolygon`

Search apartments.com rentals inside a polygon. The polygon's bounding box is sent to apartments.com's BFF, then results are post-filtered with a precise point-in-polygon test on each listing's centroid — so the returned list matches the polygon you passed (not just its bounding box). Same response shape and filter...

- `polygon` (required): Polygon ring as lon lat,lon lat,... (longitude first, then latitude — GeoJSON convention). Minimum 3 points. The first and last points are typically the same to close the ring; if they differ, the closure is implicit. e.g. `-73.9990 40.7012,-73.9740 40.7012,-73.9740 40.7250,-73.9990 40.7250,-73.9990 40.7012`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 500. e.g. `50`
- `sortOrder`: one of `Default`, `Lowest_Rent`, `Newest`, `Highest_Rent`, `Has_Video`, `Has_3D_Tour`, `Recently_Updated`. Sort order for the result list. Default: Default (apartments.com's relevance bucket). - Default — apartments.com's default ranking - Lowest_Rent — cheapest first - Highest_Rent — most expensive first - Newest — most
- `propertyType`: Comma-separated property types to include. Leave empty for all types. Allowed values: Apartment, House, Condo, Townhouse, Room Aliases accepted: Townhome → Townhouse; Single_Family / SFH → House. Examples: Apartment,
- `priceRange`: Monthly rent range, in dollars. Possible Inputs: - For Minimum Rent: min:1500 - For Maximum Rent: max:4000 - For a Range: min:1500,max:4000
- `bedRange`: Bedroom range. Studio = min:0,max:0. Possible Inputs: - For Minimum Beds: min:1 - For Maximum Beds: max:3 - For an Exact Match: min:2,max:2 - For a Range: min:1,max:3
- `bathRange`: Bathroom range — integers only on apartments.com. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:2 - For a Range: min:1,max:2
- `squareFeetRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:1500 - For a Range: min:600,max:1500
- `petPolicy`: one of `Dog`, `Cat`, `Dog_and_Cat`. Pet allowance. - Dog — listings that allow dogs - Cat — listings that allow cats - Dog_and_Cat — listings that allow both Omit to include all listings (pet-free or pet-friendly)
- `amenities`: Comma-separated amenity filters. Listings must have all of the selected amenities. Allowed values (38): smoke_free, washer_dryer, dishwasher, heating, air_conditioning, balcony, fireplace, furnished, gym, pool,
- `specialties`: Comma-separated specialty-housing filters. Allowed values: Senior, Military, Student, Corporate, Short_Term, Income_Restricted Examples: Student, Senior,Income_Restricted, Short_Term,Corporate
- `toolFilters`: Comma-separated apartments.com deal-finder filters (powered by their internal ranking). Allowed values: Rent_Special, Best_Value, Top_Deal, Luxury, Cheap - Rent_Special — listings actively running rent specials /
- `minRating`: Minimum resident rating, on a 1–5 star scale (integer). Returns listings with a resident-rating ≥ N stars. Leave empty to include unrated listings. Examples: 3, 4
- `availableFrom`: Earliest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or after this value are returned. Example: 2026-06-01
- `availableTo`: Latest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or before this value are returned. Example: 2026-09-01
- `keywords`: Free-text keywords matched against listing descriptions (comma- or space-separated). Examples: loft brick, hardwood,exposed brick, pool,doorman

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/byurl`

Paste an apartments.com search results URL and we replicate the search. The URL's path segments (city-state slug, property-type, bedroom count, price cap) are parsed and translated to the equivalent search params, then forwarded to /search/bylocation. Any of the optional filters below override what the URL implies....

- `url` (required): Apartments.com search results URL. The path is parsed for location + property-type + bedroom + price-cap segments and the equivalent search is replayed. Examples: - https://www.apartments.com/new-york-ny/ -. e.g. `https://www.apartments.com/new-york-ny/`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 500. e.g. `50`
- `sortOrder`: one of `Default`, `Lowest_Rent`, `Newest`, `Highest_Rent`, `Has_Video`, `Has_3D_Tour`, `Recently_Updated`. Sort order for the result list. Default: Default (apartments.com's relevance bucket). - Default — apartments.com's default ranking - Lowest_Rent — cheapest first - Highest_Rent — most expensive first - Newest — most
- `propertyType`: Comma-separated property types to include. Leave empty for all types. Allowed values: Apartment, House, Condo, Townhouse, Room Aliases accepted: Townhome → Townhouse; Single_Family / SFH → House. Examples: Apartment,
- `priceRange`: Monthly rent range, in dollars. Possible Inputs: - For Minimum Rent: min:1500 - For Maximum Rent: max:4000 - For a Range: min:1500,max:4000
- `bedRange`: Bedroom range. Studio = min:0,max:0. Possible Inputs: - For Minimum Beds: min:1 - For Maximum Beds: max:3 - For an Exact Match: min:2,max:2 - For a Range: min:1,max:3
- `bathRange`: Bathroom range — integers only on apartments.com. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:2 - For a Range: min:1,max:2
- `squareFeetRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:1500 - For a Range: min:600,max:1500
- `petPolicy`: one of `Dog`, `Cat`, `Dog_and_Cat`. Pet allowance. - Dog — listings that allow dogs - Cat — listings that allow cats - Dog_and_Cat — listings that allow both Omit to include all listings (pet-free or pet-friendly)
- `amenities`: Comma-separated amenity filters. Listings must have all of the selected amenities. Allowed values (38): smoke_free, washer_dryer, dishwasher, heating, air_conditioning, balcony, fireplace, furnished, gym, pool,
- `specialties`: Comma-separated specialty-housing filters. Allowed values: Senior, Military, Student, Corporate, Short_Term, Income_Restricted Examples: Student, Senior,Income_Restricted, Short_Term,Corporate
- `toolFilters`: Comma-separated apartments.com deal-finder filters (powered by their internal ranking). Allowed values: Rent_Special, Best_Value, Top_Deal, Luxury, Cheap - Rent_Special — listings actively running rent specials /
- `minRating`: Minimum resident rating, on a 1–5 star scale (integer). Returns listings with a resident-rating ≥ N stars. Leave empty to include unrated listings. Examples: 3, 4
- `availableFrom`: Earliest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or after this value are returned. Example: 2026-06-01
- `availableTo`: Latest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or before this value are returned. Example: 2026-09-01
- `keywords`: Free-text keywords matched against listing descriptions (comma- or space-separated). Examples: loft brick, hardwood,exposed brick, pool,doorman

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/search/byregionid`

Search by apartments.com region id — the same id + typeCode returned by /autocomplete. This reproduces the exact search the app fires after a user picks a typeahead suggestion — apartments.com matches the region by its internal id rather than re-resolving a string, so this is the most precise location-search variant...

- `geographyId` (required): Apartments.com region/property id (the id field returned by /autocomplete). Examples: - 20752 — Brooklyn, NY (city) - 5302 — Manhattan, NY (city). e.g. `20752`
- `geographyType`: Type code for the region (the typeCode field returned by /autocomplete). Common values: 3 City · 2 PostalCode · 5 SubMarket · 10 County · 11 Subdivision · 16 PostalCodeGroup · 17 Region. If omitted, we attempt to. e.g. `3`
- `displayText`: Optional human-readable name (the displayText field from autocomplete, e.g. Brooklyn, NY). Used only when geographyType and boundingBox aren't passed — we look the value up in autocomplete and fill in the missing geo
- `boundingBox`: Optional bounding box for the region as west,south,east,north (lon,lat). Pass this through verbatim from autocomplete's box field for an exact-area search. If omitted, the region's centroid + a small radius is used
- `centroid`: Optional region centroid as lat,lon. Pass this through verbatim from autocomplete's (lat, lon) fields. Used as a fallback when boundingBox isn't supplied
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 500. e.g. `50`
- `sortOrder`: one of `Default`, `Lowest_Rent`, `Newest`, `Highest_Rent`, `Has_Video`, `Has_3D_Tour`, `Recently_Updated`. Sort order for the result list. Default: Default (apartments.com's relevance bucket). - Default — apartments.com's default ranking - Lowest_Rent — cheapest first - Highest_Rent — most expensive first - Newest — most
- `propertyType`: Comma-separated property types to include. Leave empty for all types. Allowed values: Apartment, House, Condo, Townhouse, Room Aliases accepted: Townhome → Townhouse; Single_Family / SFH → House. Examples: Apartment,
- `priceRange`: Monthly rent range, in dollars. Possible Inputs: - For Minimum Rent: min:1500 - For Maximum Rent: max:4000 - For a Range: min:1500,max:4000
- `bedRange`: Bedroom range. Studio = min:0,max:0. Possible Inputs: - For Minimum Beds: min:1 - For Maximum Beds: max:3 - For an Exact Match: min:2,max:2 - For a Range: min:1,max:3
- `bathRange`: Bathroom range — integers only on apartments.com. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:2 - For a Range: min:1,max:2
- `squareFeetRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:1500 - For a Range: min:600,max:1500
- `petPolicy`: one of `Dog`, `Cat`, `Dog_and_Cat`. Pet allowance. - Dog — listings that allow dogs - Cat — listings that allow cats - Dog_and_Cat — listings that allow both Omit to include all listings (pet-free or pet-friendly)
- `amenities`: Comma-separated amenity filters. Listings must have all of the selected amenities. Allowed values (38): smoke_free, washer_dryer, dishwasher, heating, air_conditioning, balcony, fireplace, furnished, gym, pool,
- `specialties`: Comma-separated specialty-housing filters. Allowed values: Senior, Military, Student, Corporate, Short_Term, Income_Restricted Examples: Student, Senior,Income_Restricted, Short_Term,Corporate
- `toolFilters`: Comma-separated apartments.com deal-finder filters (powered by their internal ranking). Allowed values: Rent_Special, Best_Value, Top_Deal, Luxury, Cheap - Rent_Special — listings actively running rent specials /
- `minRating`: Minimum resident rating, on a 1–5 star scale (integer). Returns listings with a resident-rating ≥ N stars. Leave empty to include unrated listings. Examples: 3, 4
- `availableFrom`: Earliest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or after this value are returned. Example: 2026-06-01
- `availableTo`: Latest move-in date (YYYY-MM-DD). Listings whose earliest available date is on or before this value are returned. Example: 2026-09-01
- `keywords`: Free-text keywords matched against listing descriptions (comma- or space-separated). Examples: loft brick, hardwood,exposed brick, pool,doorman

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

## Property Info  Specific

### `/details/info`

INPUT: listingKey (e.g. B22w35) Returns the core property record — name, address, coordinates, property type, year built, total units, building photo URLs, headline rent range, and the building-level description.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `info.{listingKey, id, name, phone, rating, preciseBlendedRating, communityRating, description, headline, freshText, oneLineAddress, location[], bedRange, rentRange, priceRange, yearBuilt, unitCount, storyCount, isFurnished, isMultifamily, apartmentStyle, specialties, specialtiesText, propertyWebsiteUri, finderSiteUri, lastModifiedDate, status}`, `info.address.{cc, lineOne, lineTwo, l, s, pc}`.

### `/details/amenities`

INPUT: listingKey (e.g. B22w35) Returns the amenities list for a property — both unit-level features (in-unit washer/dryer, dishwasher, hardwood, etc.) and building-level features (gym, pool, doorman, controlled access, etc.).

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `amenities[].{category, categoryId}`, `amenities[].groups[].{id, name, items[]}`.

### `/details/availabilities`

INPUT: listingKey (e.g. B22w35) Returns the available units at the property — each unit's beds, baths, square footage, asking rent, available-from date, and floor plan label. This is the most-fetched sub-block for users tracking listings — it changes daily.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `availabilities[].name`, `availabilities[].details[].{area, rentRange, mk, availabilityText, availabilityDate, modelName, beds, baths, bedNum, bathNum, rentPricingType, priceRange, floorPlanThumbnail}`.

### `/details/schools`

INPUT: listingKey (e.g. B22w35) Returns the assigned schools for the property — elementary, middle, and high — with name, distance, ratings, grade range, and student counts.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `schools[].category`, `schools[].schools[].{name, grades, rating, street, address, enrollment, phone, assigned, location[], districtId, districtName, levelDisplay}`.

### `/details/transits`

INPUT: listingKey (e.g. B22w35) Returns nearby transit stops — subway, light rail, commuter rail, and bus — with line, stop name, distance from the property, and walking time.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `transits[].category`, `transits[].stops[].{name, dist, drive, walk, location[], logoAttachments[]}`.

### `/details/officehours`

INPUT: listingKey (e.g. B22w35) Returns the leasing office's hours of operation for each day of the week, plus contact phone.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `officeHours[].{day, dayIso, timeRange}`.

### `/details/petpolicy`

INPUT: listingKey (e.g. B22w35) Returns the property's pet policy — whether dogs / cats / other pets are allowed, weight limits, breed restrictions, monthly pet rent, and one-time pet deposits.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `petPolicies[].{type, desc, monetaryUnitId}`.

### `/details/parkingpolicy`

INPUT: listingKey (e.g. B22w35) Returns the property's parking policy — covered / uncovered / garage availability, monthly parking fees, and EV charging availability.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `parkingPolicies[].{type, desc, areAssignedAvailable}`.

### `/details/leaseterms`

INPUT: listingKey (e.g. B22w35) Returns the property's lease term options — minimum / maximum lease length, short-term availability, and corporate housing eligibility.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `leaseTerms.{leaseTerms, minLeaseTermMonths, maxLeaseTermMonths}`.

### `/details/management`

INPUT: listingKey (e.g. B22w35) Returns the property management block — management company name, contact phone / email, leasing office address, and the listing-advertiser metadata.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `management.{companyId, companyName, phone}`, `management.submarket.{i, name}`.

### `/details/expenses`

INPUT: listingKey (e.g. B22w35) Returns the property's monthly expense estimate — utilities (water, gas, electric, trash) breakdown and average total monthly cost beyond rent.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `expenses.onetimeExpenses[].{amount, type}`, `expenses.{customFees[], hasFeeTransparency}`, `expenses.profileFees[].{feeType, apartmentFeeTypeDesc, feeAmount, isReducedWaved, isRefundable, isFeeRecurring, monetaryUnitId}`.

### `/details/photos`

INPUT: listingKey (e.g. B22w35) Returns the photo gallery — full-resolution URLs for every property photo (exterior, interior, common areas, floor plans), in display order.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `photos[].{url, caption, width, height, type}`.

### `/details/attachments`

INPUT: listingKey (e.g. B22w35) Returns attached documents — floor plan PDFs, brochures, application packets, lease previews, and any other PDFs the property has uploaded.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `attachments[].{k, ak, u, t, c, rs, w, h}`.

## Property Computations

### `/details/walkscore`

INPUT: listingKey (e.g. B22w35) Returns the Walk / Transit / Bike scores for the property's location — sourced from Walk Score's API and surfaced on the apartments.com listing page.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `walkscore.{walk, walkDesc, transit, transitDesc, bike, bikeDesc}`.

### `/details/fees`

INPUT: listingKey (e.g. B22w35) Returns one-time and recurring fees charged at the property — application fee, security deposit, admin fee, broker fee, amenity fee, and any other line items.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `fees.{id, propertyID, key}`, `fees.propertyFee.{entityId, residentialProfileId, isVisitorParkingAvailableFlag, isPetNegotiableFlag, noParkingAvailableFlag, noPetsAllowedFlag, maxPetsAllowed, maxParkingSpacesAllowed, maxStorageUnitsAllowed, feeInheritanceEnabled}`, `fees.propertyFee.fees[].{apartmentFeeType, id, apartmentFeeCategory, residentialProfileId, feeAmountType, feeDisplayName, feeFixedAmount, feeAmount, feeFrequency, feeDueAt, monetaryUnit, isFeeRequiredFlag, isEnabledFlag, feeMethodType}`, `fees.propertyFee.parkingFees[].{residentialPolicyType, residentialPolicyUnitType, policyEntityID, apartmentFeeType, id, apartmentFeeCategory, residentialProfileId, feeAmountType, feeDisplayName, feeFixedAmount, feeAmount, feeFrequency, monetaryUnit, isFeeRecurringFlag, isEnabledFlag, maxUnitsAllowed, feeMethodType}`, `fees.propertyFee.petPolicies[].petType`, `fees.propertyFee.parkingPolicies[].{assignedSpacesAvailableFlag, numSpaces, parkingType}`, `fees.modelFees[].entityId`, `fees.unitFees[].{modelID, entityId}`.

### `/details/rentalcosts`

INPUT: listingKey (e.g. B22w35) Returns the all-in monthly cost estimate — base rent + estimated utilities + recurring fees + parking + pet rent — broken out by line item.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `rentalCosts.rentals[].{minRent, maxRent, bedCount, bathCount, onetimeCosts[], area, rentRange, mk, availabilityText, availabilityDate, modelName, beds, baths, bedNum, bathNum, rentPricingType, priceRange}`, `rentalCosts.{currencySymbol, currencyCode}`.

### `/details/similar`

INPUT: listingKey (e.g. B22w35) Returns similar listings — apartments.com's recommended alternatives based on neighborhood, price band, and bedroom count. Each entry is a full placard ready to feed back into /details/byid.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{listingKey, name, oneLineAddress, latitude, longitude, phone, rating, primaryImage, multimediaUrl, threeDScanUrl, bedRange, rentRange, priceRange, rentPricingTypes, rentDeals, specialtiesText, availabilityText, hasAvailabilities, isMultifamily, amenitiesBitmap, amenityNames[], specialties[], attachmentCount, listingType, propertyType, adTier, bvText, hasLeadEmail}`, `searchResults[].address.{lineOne, lineTwo, city, state, postalCode, countryCode}`, `searchResults[].propertyManager.{name, companyId}`.

### `/details/reviews`

INPUT: listingKey (e.g. B22w35) Returns resident reviews — overall star rating, sub-ratings (location, value, noise, amenities, etc.), and individual review text with author + date.

- `listingKey` (required): Apartments.com listing key (alphanumeric, ~6 chars). Returned in every search response as listingKey on each placard. Also the trailing path segment of an apartments.com listing URL, e.g. e.g. `33fdtgf`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{key, title, text, isOwner, submissionDate, rating}`, `searchResults[].comments[].{text, createdDate}`.

## Market Data

### `/rental/trends`

Rental market trends — scrapes apartments.com's rent-market-trends/<scope>/ page for monthly rent indices and historical change. Returns nationwide / state / city averages with studio, 1BR, 2BR, 3BR rent breakdowns, plus the underlying market table (which states the requested scope ranks against). ##### Scope options...

- `scope`: URL slug for the trends page (us for nationwide, a state code, or a city slug). Examples: us, ny, new-york-ny, austin-tx, los-angeles-ca. Pass either scope, state, or city — scope takes precedence if multiple are. e.g. `us`
- `state`: 2-letter US state code (lowercase). Use this when you only want state-level trends. Examples: ny, ca, tx, fl, wa
- `city`: City slug as it appears in the apartments.com URL (<city>-<state>, lowercase, hyphens for spaces). Examples: new-york-ny, austin-tx, los-angeles-ca, san-francisco-ca
