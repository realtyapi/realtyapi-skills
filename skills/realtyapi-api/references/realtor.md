# Realtor.com (`realtor.realtyapi.io`)

Data from realtor.com. Region: United States. 18 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py realtor <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byaddress`

INPUT: Property Address (9504 Quail Village Ln, Austin, TX 78758) Get full property details by a Realtor.com street address. The API resolves the address to a property_id internally — split into street line + city/state/zip — and disambiguates by city/state/zip when multiple matches come back. ##### Note: - This...

- `address` (required): Full property address. Format: street, city, state, zip - Example 1: 9504 Quail Village Ln, Austin, TX 78758 - Example 2: 1875 AVONDALE Circle, Jacksonville, FL 32205 - Example 3: 166 W 22nd St Unit 1D, New York, NY. e.g. `9504 Quail Village Ln, Austin, TX 78758`

Answer fields seen in live calls (11 Dec 2026), first 70 of 138: `message`, `source`, `detail.{property_id, listing_id, listing_key, status, href, list_date, last_update_date, last_price_change_date, last_price_change_amount, list_price, list_price_min, list_price_max, price_per_sqft, last_sold_price, last_sold_date, coming_soon_date, flags, hoa_fee, monthly_fees, neighborhoods[], floorplans[], terms, units}`, `detail.details.{beds, baths, sqft, lot_sqft, year_built, garage, pool, heating, cooling, units, name}`, `detail.tax_history[].{tax, year}`, `detail.tax_history[].assessment.{building, land, total}`, `detail.address.{line, city, state, latitude, longitude}`, `detail.schools[].{name, grades[], rating}`, `detail.property_history[].{date, price, sqft, photos[]}`, `detail.advertisers[].{name, email, href}`, `detail.advertisers[].office.{name, email, address}`, `detail.mls.{name, listing_id}`, `detail.photos[].{href, tags[]}`, `detail.mortgage.estimate.{rate, term}`, `detail.estimates.current_values[].estimate`, `detail.estimates.historical_values[].estimates[]`, `detail.estimates.forecast_values[].estimates[]`, `detail.local.noise.score`, `detail.details_sections[].category`.

Full field list: `references/fields/realtor.md`.

### `/details/byid`

INPUT: property_id (e.g. 8955838462) Get full property details using Realtor.com's internal property_id. The fastest details endpoint — 1 credit/call. ##### Where to find a property_id: - Returned in every /search_ response (each result includes property_id and listing_id). - Embedded in a Realtor.com listing URL: the...

- `property_id` (required): Realtor.com property id (digits only — strip any hyphens from a URL's _M segment). Examples: 8955838462, 2092046099, 1925898832. e.g. `8955838462`
- `listing_id`: Optional listing_id to disambiguate when a property has multiple active listings (e.g. relisted, multi-MLS). When omitted, the primary/active listing is used. Returned alongside property_id in every /search_ response
- `listing_type`: Optional listing type hint passed through to Realtor.com's GraphQL. Leave empty unless you know the exact value (rarely needed)

Answer fields seen in live calls (11 Dec 2026), first 70 of 138: `message`, `source`, `detail.{property_id, listing_id, listing_key, status, href, list_date, last_update_date, last_price_change_date, last_price_change_amount, list_price, list_price_min, list_price_max, price_per_sqft, last_sold_price, last_sold_date, coming_soon_date, flags, hoa_fee, monthly_fees, neighborhoods[], floorplans[], terms, units}`, `detail.details.{beds, baths, sqft, lot_sqft, year_built, garage, pool, heating, cooling, units, name}`, `detail.tax_history[].{tax, year}`, `detail.tax_history[].assessment.{building, land, total}`, `detail.address.{line, city, state, latitude, longitude}`, `detail.schools[].{name, grades[], rating}`, `detail.property_history[].{date, price, sqft, photos[]}`, `detail.advertisers[].{name, email, href}`, `detail.advertisers[].office.{name, email, address}`, `detail.mls.{name, listing_id}`, `detail.photos[].{href, tags[]}`, `detail.mortgage.estimate.{rate, term}`, `detail.estimates.current_values[].estimate`, `detail.estimates.historical_values[].estimates[]`, `detail.estimates.forecast_values[].estimates[]`, `detail.local.noise.score`, `detail.details_sections[].category`.

Full field list: `references/fields/realtor.md`.

### `/details/byurl`

INPUT: Realtor.com listing URL Get full property details from a Realtor.com listing URL. The trailing _M<digits>-<digits> chunk is parsed to extract the property_id. If the URL has no _M segment, the address slug is treated as a free-text address and resolved via the search index. ##### Supported URL shapes: -...

- `url` (required): Realtor.com listing URL. Example: https://www.realtor.com/realestateandhomes-detail/9504-Quail-Village-Ln_Austin_TX_78758_M89558-38462. e.g. `https://www.realtor.com/realestateandhomes-detail/9504-Quail-Village-Ln_Austin_TX_78758_M89558-38462`

Answer fields seen in live calls (11 Dec 2026), first 70 of 138: `message`, `source`, `detail.{property_id, listing_id, listing_key, status, href, list_date, last_update_date, last_price_change_date, last_price_change_amount, list_price, list_price_min, list_price_max, price_per_sqft, last_sold_price, last_sold_date, coming_soon_date, flags, hoa_fee, monthly_fees, neighborhoods[], floorplans[], terms, units}`, `detail.details.{beds, baths, sqft, lot_sqft, year_built, garage, pool, heating, cooling, units, name}`, `detail.tax_history[].{tax, year}`, `detail.tax_history[].assessment.{building, land, total}`, `detail.address.{line, city, state, latitude, longitude}`, `detail.schools[].{name, grades[], rating}`, `detail.property_history[].{date, price, sqft, photos[]}`, `detail.advertisers[].{name, email, href}`, `detail.advertisers[].office.{name, email, address}`, `detail.mls.{name, listing_id}`, `detail.photos[].{href, tags[]}`, `detail.mortgage.estimate.{rate, term}`, `detail.estimates.current_values[].estimate`, `detail.estimates.historical_values[].estimates[]`, `detail.estimates.forecast_values[].estimates[]`, `detail.local.noise.score`, `detail.details_sections[].category`.

Full field list: `references/fields/realtor.md`.

## Search Realtor

### `/autocomplete`

Realtor.com search-box autocomplete (/parser/suggest). Returns ranked suggestions across cities, ZIPs, neighborhoods, counties, addresses, schools, school districts, parks, universities and streets — each with geo metadata (centroid, slug_id, geo_id, state_code, etc.) ready to feed into a /search_ call.

- `input` (required): Search query — partial city / ZIP / neighborhood / address. Examples: Austin, Brook, 78758, 9504 Qu, Westlake. e.g. `Austin`
- `limit`: Maximum number of suggestions to return. - Default: 10 - Realtor.com typically returns up to ~20. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{id, area_type, score, slug_id, geo_id, city, state_code, country, display_name}`, `searchResults[].centroid.{lon, lat}`, `searchResults[].counties[].{name, fips, state_code}`.

### `/search/bylocation`

Search Realtor.com listings by free-text location — city, ZIP, neighborhood, county, or state. Returns paginated listings with property_id, listing_id, address, photos, price, beds/baths/sqft, status, days on market, listing date, and the listing-advertiser block (use fulfillment_id with /agent). Supports the full...

- `location` (required): City, ZIP, neighborhood, county, or state. Examples: - New York, NY - Brooklyn, NY - 78758 - Westlake, Austin, TX - Travis County, TX. e.g. `New York, NY`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 200. e.g. `50`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Beds`, `Baths`, `Most_Recently_Sold`, `Open_House_Date`. Sort order for the result list. Default: Recommended. - Recommended — Realtor.com's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_High_to_Low -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. - Default: For_Sale - Multi-value supported (comma-separated): e.g. For_Sale,Sold to combine on-market + sold comps. Ready_to_Build returns spec / new-build inventory; For_Sale already includes
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Condo, Townhome, Multi_Family, Mobile, Farm, Land, Co-op Aliases accepted: Single_Family → House; Manufactured → Mobile; Ranch → Farm;. e.g. `House,Condo,Townhome,Multi_Family,Mobile,Farm,Land,Co-op`
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:3,max:5
- `bathsRange`: Bathroom range — decimals supported (2.5 = 2 full + 1 half). Possible Inputs: - For Minimum Baths: min:2 - For Maximum Baths: max:3.5 - For a Range: min:2,max:3.5
- `sqftRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:1000 - For Maximum Sqft: max:3000 - For a Range: min:1000,max:3000
- `lotSqftRange`: Lot size range, in square feet. For acre-sqft conversion: 1 acre = 43560 sqft. Possible Inputs: - For Minimum Lot Sqft: min:5000 - For Maximum Lot Sqft: max:30000 - For a Range: min:5000,max:30000
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum Year: min:2000 - For Maximum Year: max:2024 - For a Range: min:2000,max:2024
- `hoaFeeMax`: Maximum HOA fee per month, in dollars (integer). Examples: 200, 500, 1000. Listings without HOA data are still included
- `newConstruction`: Set to true to return only new construction listings, or false to exclude them. Omit to include both
- `foreclosure`: Set to true to return only foreclosures, or false to exclude them. Omit to include both
- `pending`: Set to true to return only pending / under-contract listings, or false to exclude them. Omit to include both
- `seniorCommunity`: Set to true to return only 55+ / senior communities, or false to exclude them. Omit to include both
- `openHouse`: Set to true to return only listings with an upcoming open house. Used for searchType = For_Sale
- `hasTour`: Set to true to return only listings with a 3D / virtual tour
- `hasPhotos`: Set to true to return only listings that have at least one photo
- `hasSpecials`: Set to true to return only listings with deals / incentives (rent specials, builder incentives, closing-cost help). Most common on For_Rent and Ready_to_Build
- `petsAllowed`: Comma-separated pet allowance. Used for searchType = For_Rent. Available values: dog, cat Examples: dog, cat, dog,cat
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, fireplace, granite countertops, pool,fireplace
- `daysOnMarketMax`: Only listings whose list_date is within the last N days. Integer. Examples: 7, 14, 30, 90
- `priceReducedDays`: Only listings whose price was reduced within the last N days. Integer. Examples: 7, 14, 30
- `includeTax`: Set to true to add the latest tax assessment to every result as tax: {year, tax, assessment: {total, land, building}}. tax is null when the property has no public tax record. - Default: false - Adds about 1 second to a

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{property_id, listing_id, status, href, list_price, list_price_min, list_price_max, list_date, last_sold_date, last_sold_price, price_reduced_amount, price_reduced_date, beds, beds_min, beds_max, baths, baths_min, baths_max, sqft, sqft_min, sqft_max, lot_sqft, year_built, property_type, description_text, neighborhoods[], county, primary_photo, photo_count, photos[], virtual_tours[], street_view_url, open_houses[], pet_policy, source_type, source_feed, estimate, has_specials, flags}`, `searchResults[].address.{line, unit, city, state_code, state, postal_code, country, latitude, longitude}`, `searchResults[].flags.{is_new_listing, is_foreclosure}`, `searchResults[].advertisers[].{fulfillment_id, name, type, office}`, `searchResults[].pet_policy.{cats, dogs, dogs_small, dogs_large}`.

### `/search/byzip`

Search Realtor.com listings by US ZIP code. Cleaner than /search_bylocation when you specifically want a postal-code search (no fuzzy matching). Supports the full filter set below.

- `zipCode` (required): 5-digit US ZIP code. Examples: 78758, 10001, 90210. e.g. `78758`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 200. e.g. `50`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Beds`, `Baths`, `Most_Recently_Sold`, `Open_House_Date`. Sort order for the result list. Default: Recommended. - Recommended — Realtor.com's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_High_to_Low -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. - Default: For_Sale - Multi-value supported (comma-separated): e.g. For_Sale,Sold to combine on-market + sold comps. Ready_to_Build returns spec / new-build inventory; For_Sale already includes
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Condo, Townhome, Multi_Family, Mobile, Farm, Land, Co-op Aliases accepted: Single_Family → House; Manufactured → Mobile; Ranch → Farm;. e.g. `House,Condo,Townhome,Multi_Family,Mobile,Farm,Land,Co-op`
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:3,max:5
- `bathsRange`: Bathroom range — decimals supported (2.5 = 2 full + 1 half). Possible Inputs: - For Minimum Baths: min:2 - For Maximum Baths: max:3.5 - For a Range: min:2,max:3.5
- `sqftRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:1000 - For Maximum Sqft: max:3000 - For a Range: min:1000,max:3000
- `lotSqftRange`: Lot size range, in square feet. For acre-sqft conversion: 1 acre = 43560 sqft. Possible Inputs: - For Minimum Lot Sqft: min:5000 - For Maximum Lot Sqft: max:30000 - For a Range: min:5000,max:30000
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum Year: min:2000 - For Maximum Year: max:2024 - For a Range: min:2000,max:2024
- `hoaFeeMax`: Maximum HOA fee per month, in dollars (integer). Examples: 200, 500, 1000. Listings without HOA data are still included
- `newConstruction`: Set to true to return only new construction listings, or false to exclude them. Omit to include both
- `foreclosure`: Set to true to return only foreclosures, or false to exclude them. Omit to include both
- `pending`: Set to true to return only pending / under-contract listings, or false to exclude them. Omit to include both
- `seniorCommunity`: Set to true to return only 55+ / senior communities, or false to exclude them. Omit to include both
- `openHouse`: Set to true to return only listings with an upcoming open house. Used for searchType = For_Sale
- `hasTour`: Set to true to return only listings with a 3D / virtual tour
- `hasPhotos`: Set to true to return only listings that have at least one photo
- `hasSpecials`: Set to true to return only listings with deals / incentives (rent specials, builder incentives, closing-cost help). Most common on For_Rent and Ready_to_Build
- `petsAllowed`: Comma-separated pet allowance. Used for searchType = For_Rent. Available values: dog, cat Examples: dog, cat, dog,cat
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, fireplace, granite countertops, pool,fireplace
- `daysOnMarketMax`: Only listings whose list_date is within the last N days. Integer. Examples: 7, 14, 30, 90
- `priceReducedDays`: Only listings whose price was reduced within the last N days. Integer. Examples: 7, 14, 30
- `includeTax`: Set to true to add the latest tax assessment to every result as tax: {year, tax, assessment: {total, land, building}}. tax is null when the property has no public tax record. - Default: false - Adds about 1 second to a

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{property_id, listing_id, status, href, list_price, list_price_min, list_price_max, list_date, last_sold_date, last_sold_price, price_reduced_amount, price_reduced_date, beds, beds_min, beds_max, baths, baths_min, baths_max, sqft, sqft_min, sqft_max, lot_sqft, year_built, property_type, description_text, neighborhoods[], county, primary_photo, photo_count, photos[], virtual_tours[], street_view_url, open_houses[], pet_policy, source_type, source_feed, estimate, has_specials}`, `searchResults[].address.{line, unit, city, state_code, state, postal_code, country, latitude, longitude}`, `searchResults[].flags.is_new_listing`, `searchResults[].advertisers[].{fulfillment_id, name, type, office}`.

### `/search/bycoordinates`

Search Realtor.com listings inside a circular area defined by latitude + longitude + radius (miles). The circle is converted internally to an axis-aligned bounding-box polygon (4-corner ring). For arbitrary shapes use /search_bypolygon. Supports the full filter set below.

- `latitude` (required): Center latitude in decimal degrees. Example: 30.4108 (Austin, TX area). e.g. `30.4108`
- `longitude` (required): Center longitude in decimal degrees. Example: -97.7177 (Austin, TX area). e.g. `-97.7177`
- `radius`: Radius in miles. Float supported. - Default: 1.5 - Larger values widen the bounding box; very large radii will hit Realtor.com's 200-result page cap — narrow with filters or paginate. e.g. `1.5`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 200. e.g. `50`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Beds`, `Baths`, `Most_Recently_Sold`, `Open_House_Date`. Sort order for the result list. Default: Recommended. - Recommended — Realtor.com's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_High_to_Low -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. - Default: For_Sale - Multi-value supported (comma-separated): e.g. For_Sale,Sold to combine on-market + sold comps. Ready_to_Build returns spec / new-build inventory; For_Sale already includes
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Condo, Townhome, Multi_Family, Mobile, Farm, Land, Co-op Aliases accepted: Single_Family → House; Manufactured → Mobile; Ranch → Farm;. e.g. `House,Condo,Townhome,Multi_Family,Mobile,Farm,Land,Co-op`
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:3,max:5
- `bathsRange`: Bathroom range — decimals supported (2.5 = 2 full + 1 half). Possible Inputs: - For Minimum Baths: min:2 - For Maximum Baths: max:3.5 - For a Range: min:2,max:3.5
- `sqftRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:1000 - For Maximum Sqft: max:3000 - For a Range: min:1000,max:3000
- `lotSqftRange`: Lot size range, in square feet. For acre-sqft conversion: 1 acre = 43560 sqft. Possible Inputs: - For Minimum Lot Sqft: min:5000 - For Maximum Lot Sqft: max:30000 - For a Range: min:5000,max:30000
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum Year: min:2000 - For Maximum Year: max:2024 - For a Range: min:2000,max:2024
- `hoaFeeMax`: Maximum HOA fee per month, in dollars (integer). Examples: 200, 500, 1000. Listings without HOA data are still included
- `newConstruction`: Set to true to return only new construction listings, or false to exclude them. Omit to include both
- `foreclosure`: Set to true to return only foreclosures, or false to exclude them. Omit to include both
- `pending`: Set to true to return only pending / under-contract listings, or false to exclude them. Omit to include both
- `seniorCommunity`: Set to true to return only 55+ / senior communities, or false to exclude them. Omit to include both
- `openHouse`: Set to true to return only listings with an upcoming open house. Used for searchType = For_Sale
- `hasTour`: Set to true to return only listings with a 3D / virtual tour
- `hasPhotos`: Set to true to return only listings that have at least one photo
- `hasSpecials`: Set to true to return only listings with deals / incentives (rent specials, builder incentives, closing-cost help). Most common on For_Rent and Ready_to_Build
- `petsAllowed`: Comma-separated pet allowance. Used for searchType = For_Rent. Available values: dog, cat Examples: dog, cat, dog,cat
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, fireplace, granite countertops, pool,fireplace
- `daysOnMarketMax`: Only listings whose list_date is within the last N days. Integer. Examples: 7, 14, 30, 90
- `priceReducedDays`: Only listings whose price was reduced within the last N days. Integer. Examples: 7, 14, 30
- `includeTax`: Set to true to add the latest tax assessment to every result as tax: {year, tax, assessment: {total, land, building}}. tax is null when the property has no public tax record. - Default: false - Adds about 1 second to a

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{property_id, listing_id, status, href, list_price, list_price_min, list_price_max, list_date, last_sold_date, last_sold_price, price_reduced_amount, price_reduced_date, beds, beds_min, beds_max, baths, baths_min, baths_max, sqft, sqft_min, sqft_max, lot_sqft, year_built, property_type, description_text, neighborhoods[], county, primary_photo, photo_count, photos[], virtual_tours[], street_view_url, open_houses[], pet_policy, source_type, source_feed, estimate, has_specials}`, `searchResults[].address.{line, unit, city, state_code, state, postal_code, country, latitude, longitude}`, `searchResults[].flags.is_new_listing`, `searchResults[].advertisers[].{fulfillment_id, name, type, office}`.

### `/search/bypolygon`

Search Realtor.com listings inside an arbitrary polygon. Useful for irregular boundaries — neighborhoods, school catchment areas, drawn map regions. The polygon is sent to Realtor.com as a GeoJSON Polygon boundary. Polygon format: a comma-separated list of lon lat pairs (note: longitude first, then latitude — GeoJSON...

- `polygon` (required): Polygon ring as lon lat,lon lat,lon lat,... (whitespace between lon and lat, comma between points). Closing the loop is optional — the API auto-closes if needed. Example (a small box around Austin, TX): -97.74. e.g. `-97.74 30.40,-97.70 30.40,-97.70 30.43,-97.74 30.43`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 200. e.g. `50`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Beds`, `Baths`, `Most_Recently_Sold`, `Open_House_Date`. Sort order for the result list. Default: Recommended. - Recommended — Realtor.com's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_High_to_Low -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. - Default: For_Sale - Multi-value supported (comma-separated): e.g. For_Sale,Sold to combine on-market + sold comps. Ready_to_Build returns spec / new-build inventory; For_Sale already includes
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Condo, Townhome, Multi_Family, Mobile, Farm, Land, Co-op Aliases accepted: Single_Family → House; Manufactured → Mobile; Ranch → Farm;. e.g. `House,Condo,Townhome,Multi_Family,Mobile,Farm,Land,Co-op`
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:3,max:5
- `bathsRange`: Bathroom range — decimals supported (2.5 = 2 full + 1 half). Possible Inputs: - For Minimum Baths: min:2 - For Maximum Baths: max:3.5 - For a Range: min:2,max:3.5
- `sqftRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:1000 - For Maximum Sqft: max:3000 - For a Range: min:1000,max:3000
- `lotSqftRange`: Lot size range, in square feet. For acre-sqft conversion: 1 acre = 43560 sqft. Possible Inputs: - For Minimum Lot Sqft: min:5000 - For Maximum Lot Sqft: max:30000 - For a Range: min:5000,max:30000
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum Year: min:2000 - For Maximum Year: max:2024 - For a Range: min:2000,max:2024
- `hoaFeeMax`: Maximum HOA fee per month, in dollars (integer). Examples: 200, 500, 1000. Listings without HOA data are still included
- `newConstruction`: Set to true to return only new construction listings, or false to exclude them. Omit to include both
- `foreclosure`: Set to true to return only foreclosures, or false to exclude them. Omit to include both
- `pending`: Set to true to return only pending / under-contract listings, or false to exclude them. Omit to include both
- `seniorCommunity`: Set to true to return only 55+ / senior communities, or false to exclude them. Omit to include both
- `openHouse`: Set to true to return only listings with an upcoming open house. Used for searchType = For_Sale
- `hasTour`: Set to true to return only listings with a 3D / virtual tour
- `hasPhotos`: Set to true to return only listings that have at least one photo
- `hasSpecials`: Set to true to return only listings with deals / incentives (rent specials, builder incentives, closing-cost help). Most common on For_Rent and Ready_to_Build
- `petsAllowed`: Comma-separated pet allowance. Used for searchType = For_Rent. Available values: dog, cat Examples: dog, cat, dog,cat
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, fireplace, granite countertops, pool,fireplace
- `daysOnMarketMax`: Only listings whose list_date is within the last N days. Integer. Examples: 7, 14, 30, 90
- `priceReducedDays`: Only listings whose price was reduced within the last N days. Integer. Examples: 7, 14, 30
- `includeTax`: Set to true to add the latest tax assessment to every result as tax: {year, tax, assessment: {total, land, building}}. tax is null when the property has no public tax record. - Default: false - Adds about 1 second to a

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{property_id, listing_id, status, href, list_price, list_price_min, list_price_max, list_date, last_sold_date, last_sold_price, price_reduced_amount, price_reduced_date, beds, beds_min, beds_max, baths, baths_min, baths_max, sqft, sqft_min, sqft_max, lot_sqft, year_built, property_type, description_text, neighborhoods[], county, primary_photo, photo_count, photos[], virtual_tours[], street_view_url, open_houses[], flags, pet_policy, source_type, source_feed, estimate, has_specials}`, `searchResults[].address.{line, unit, city, state_code, state, postal_code, country, latitude, longitude}`, `searchResults[].advertisers[].{fulfillment_id, name, type, office}`.

### `/search/byurl`

Run the search that a Realtor.com search URL represents. The location slug + filter segments (price-, beds-, baths-, sqft-, lot-sqft-, type-, shw-nc, nc-hide, shw-oh, show-price-reduced, shw-pr) are parsed into the friendly query-builder vocabulary, then routed through the matching /search_by endpoint (postal / city /...

- `url` (required): Realtor.com search URL. Example: https://www.realtor.com/realestateandhomes-search/Austin_TX/type-single-family-home/price-na-1500000/beds-3 Supported URL shapes: - /realestateandhomes-search/<City>_<ST>/... -. e.g. `https://www.realtor.com/realestateandhomes-search/Austin_TX/type-single-family-home/price-na-1500000/beds-3`
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 200. e.g. `50`
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Beds`, `Baths`, `Most_Recently_Sold`, `Open_House_Date`. Sort order for the result list. Default: Recommended. - Recommended — Realtor.com's default relevance bucket - Newest — most recently listed first - Oldest — least recently listed first - Price_High_to_Low -
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status. - Default: For_Sale - Multi-value supported (comma-separated): e.g. For_Sale,Sold to combine on-market + sold comps. Ready_to_Build returns spec / new-build inventory; For_Sale already includes
- `propertyType`: Comma-separated property types. Leave empty to include all. Allowed values: House, Condo, Townhome, Multi_Family, Mobile, Farm, Land, Co-op Aliases accepted: Single_Family → House; Manufactured → Mobile; Ranch → Farm;. e.g. `House,Condo,Townhome,Multi_Family,Mobile,Farm,Land,Co-op`
- `priceRange`: Possible Inputs: - For Minimum Price: min:500000 - For Maximum Price: max:1500000 - For a Price Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:3 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:3,max:5
- `bathsRange`: Bathroom range — decimals supported (2.5 = 2 full + 1 half). Possible Inputs: - For Minimum Baths: min:2 - For Maximum Baths: max:3.5 - For a Range: min:2,max:3.5
- `sqftRange`: Living area range, in square feet. Possible Inputs: - For Minimum Sqft: min:1000 - For Maximum Sqft: max:3000 - For a Range: min:1000,max:3000
- `lotSqftRange`: Lot size range, in square feet. For acre-sqft conversion: 1 acre = 43560 sqft. Possible Inputs: - For Minimum Lot Sqft: min:5000 - For Maximum Lot Sqft: max:30000 - For a Range: min:5000,max:30000
- `yearBuiltRange`: Year-built range. Possible Inputs: - For Minimum Year: min:2000 - For Maximum Year: max:2024 - For a Range: min:2000,max:2024
- `hoaFeeMax`: Maximum HOA fee per month, in dollars (integer). Examples: 200, 500, 1000. Listings without HOA data are still included
- `newConstruction`: Set to true to return only new construction listings, or false to exclude them. Omit to include both
- `foreclosure`: Set to true to return only foreclosures, or false to exclude them. Omit to include both
- `pending`: Set to true to return only pending / under-contract listings, or false to exclude them. Omit to include both
- `seniorCommunity`: Set to true to return only 55+ / senior communities, or false to exclude them. Omit to include both
- `openHouse`: Set to true to return only listings with an upcoming open house. Used for searchType = For_Sale
- `hasTour`: Set to true to return only listings with a 3D / virtual tour
- `hasPhotos`: Set to true to return only listings that have at least one photo
- `hasSpecials`: Set to true to return only listings with deals / incentives (rent specials, builder incentives, closing-cost help). Most common on For_Rent and Ready_to_Build
- `petsAllowed`: Comma-separated pet allowance. Used for searchType = For_Rent. Available values: dog, cat Examples: dog, cat, dog,cat
- `keywords`: Free-text amenity keywords matched against listing descriptions, comma-separated. Examples: pool, fireplace, granite countertops, pool,fireplace
- `daysOnMarketMax`: Only listings whose list_date is within the last N days. Integer. Examples: 7, 14, 30, 90
- `priceReducedDays`: Only listings whose price was reduced within the last N days. Integer. Examples: 7, 14, 30
- `includeTax`: Set to true to add the latest tax assessment to every result as tax: {year, tax, assessment: {total, land, building}}. tax is null when the property has no public tax record. - Default: false - Adds about 1 second to a

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{property_id, listing_id, status, href, list_price, list_price_min, list_price_max, list_date, last_sold_date, last_sold_price, price_reduced_amount, price_reduced_date, beds, beds_min, beds_max, baths, baths_min, baths_max, sqft, sqft_min, sqft_max, lot_sqft, year_built, property_type, description_text, neighborhoods[], county, primary_photo, photo_count, photos[], virtual_tours[], street_view_url, open_houses[], pet_policy, source_type, source_feed, estimate, has_specials}`, `searchResults[].address.{line, unit, city, state_code, state, postal_code, country, latitude, longitude}`, `searchResults[].flags.is_new_construction`, `searchResults[].advertisers[].{fulfillment_id, name, type, office}`.

### `/search/bymls`

Look a listing up by its MLS number — the number printed on the listing sheet and shown on other portals (e.g. 9647628, A11896816, ML82050291). Returns the same result cards as the other /search/ endpoints, plus mls_id, mls_board and mls_name on every card, so you can chain straight into /details/byid with the...

- `mlsId` (required): The MLS number to look up, exactly as shown on the listing (letters allowed, case-insensitive). Examples: 9647628 (UnlockMLS, Austin TX), A11896816 (Miami FL), ML82050291 (San Jose CA), S1670712 (Syracuse NY). e.g. `9647628`
- `mlsBoard`: MLS board code to restrict the match to a single MLS, as Realtor.com codes it — it is the mls_board value on any result card. Examples seen on listings: AUTX (Austin TX), FLFL (Miami FL), SJCA (San Jose CA), BSMA
- `location`: Optional area to narrow the match — city, ZIP, neighborhood or state, same as /search/bylocation. Handy when you know where the property is but not the board code. Example: Phoenix, AZ
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Listing status to match. - Default: For_Sale,Sold — finds the listing whether it is active or already closed. - Multi-value supported (comma-separated). - For_Rent matches Realtor's rental feed ids (rentals carry no MLS
- `page`: 1-based page number. The response includes a nextPage boolean — keep paging until nextPage = false. An MLS lookup rarely needs more than one page. e.g. `1`
- `resultCount`: Results per page. - Default: 50 - Min: 1 - Max: 200. e.g. `50`
- `includeTax`: Set to true to add the latest tax assessment to every result as tax: {year, tax, assessment: {total, land, building}}. tax is null when the property has no public tax record. - Default: false - Adds about 1 second to a

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{property_id, listing_id, status, href, list_price, list_price_min, list_price_max, list_date, last_sold_date, last_sold_price, price_reduced_amount, price_reduced_date, beds, beds_min, beds_max, baths, baths_min, baths_max, sqft, sqft_min, sqft_max, lot_sqft, year_built, property_type, description_text, neighborhoods[], county, primary_photo, photo_count, photos[], virtual_tours[], street_view_url, open_houses[], flags, pet_policy, source_type, source_feed, estimate, has_specials, mls_id, mls_board, mls_name}`, `searchResults[].address.{line, unit, city, state_code, state, postal_code, country, latitude, longitude}`, `searchResults[].advertisers[].{fulfillment_id, name, type, office}`.

## Tools

### `/mortgage`

Estimate the monthly mortgage payment for a home price using Realtor.com's mortgage calculator. Returns: - loan_amount — price minus down payment - monthly_payment — total $/mo - total_payment — total over the loan term - breakdown — per-component split: principal & interest, property tax, home insurance, HOA,...

- `price` (required): Home price in dollars (integer or float — coerced to int). Examples: 525000, 1200000, 350000. e.g. `525000`
- `downPayment`: Down payment in dollars (integer). - Default: 20% of price (e.g. 105000 for a 525000 home)
- `rate`: Annual interest rate as a decimal (NOT a percentage). - Default: 0.065 (= 6.5%) - Examples: 0.065, 0.07, 0.0575. e.g. `0.065`
- `term`: Loan term in years. - Default: 30 - Common values: 15, 20, 30. e.g. `30`
- `propertyTaxRate`: Annual property tax rate as a decimal of home value (NOT a percentage). - Default: 0.013 (= 1.3%, US national average) - Texas typical: 0.018–0.022; California typical: 0.0073. e.g. `0.013`
- `hoaFees`: Monthly HOA fees in dollars. - Default: 0 - Examples: 150, 400, 750
- `homeInsurance`: Monthly home insurance cost in dollars. - Default: 130 (US national average ≈ $1,560/yr). e.g. `130`
- `applyVeteransBenefits`: Apply VA-loan benefits (no PMI, VA funding fee model). - Default: false - Set true for an active-duty / veteran scenario

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `mortgage.{loan_amount, rate, term, monthly_payment, total_payment}`, `mortgage.breakdown[].{type, amount, display_name}`.

### `/mapLayer`

Returns Realtor.com map-overlay data for any region. Pick one of 19 layers (Estimate, MarketHotness, Schools, Flood, etc.) via the layer enum and pass a free-text location (zip / city / neighborhood / address). Response shape varies by layer family — vector cells, base64 PNG tiles, or GraphQL records — and always...

- `layer` (required): one of `Estimate`, `EstimatePpsqft`, `LotAcres`, `LotSlope`, `Sqft`, `YearBuilt`, `Noise`, `MarketHotness`, `SoldPriceVsListPrice`, `SoldSqft`, `DaysOnMarket`, `HousingForecast`, `Flood`, `Wildfire`, . Which Realtor map-layer to fetch. Default: Estimate. Three families share this endpoint — the response shape is determined by the layer you pick: TopHap vector layers (return cell arrays with lat/lng + per-layer
- `location` (required): Region to fetch the map layer for. Accepts anything Realtor.com's autocomplete handles — ZIP, city, neighborhood, county, state, or full address. - Example 1: 10027 (ZIP) - Example 2: New York, NY (city) - Example 3:. e.g. `10027`
- `zoom`: Web-Mercator tile zoom level for the fetched tiles. Typical range 10–16. Leave blank to use the per-layer default: - TopHap hex-cell layers (Estimate, Sqft, Noise, etc.): 12 - TopHap per-ZIP layers (MarketHotness,
- `relativeYear`: Forecast horizon for raster layers only (Flood, Wildfire, Heat, Wind, Air). Accepted values: 0 (current year, default), 15, 30. Ignored for non-raster layers — there's no time dimension on TopHap vector cells

## Agents

### `/agent/search`

Search Realtor.com agents by location and/or name (the realtor.com/realestateagents "Find a Realtor" data). Returns a ranked list of agents — each with name, brokerage/office, ratings & review counts, listing stats (active/sold counts, price range), served areas, specializations, languages, phone, avatar, and...

- `location`: City, neighborhood, or ZIP to find agents in. A free-text location is resolved to a postal code internally. Examples: Austin, TX · Miami, FL · 78701. e.g. `Austin, TX`
- `agentName`: Optional. Filter results to agents whose name matches this text (works with or alongside location). Example: Watters
- `page`: 1-based page number. Increase to page through the agent's listings. e.g. `1`
- `limit`: Results per page (default 20, max 100). e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `page`, `postalCode`, `searchResults[].{id, fulfillment_id, name, is_realtor, is_paid, bio, website, license_number, designations[], languages[], profile_url, photo, initials, phones[], served_areas[], specializations[]}`, `searchResults[].office.{name, website, phones[], address}`, `searchResults[].broker.{name, fulfillment_id}`, `searchResults[].ratings.{average_rating, stars_count, reviews_count, recommendations_count}`, `searchResults[].listing_stats.{for_sale_count, sold_last_year, price_range_min, price_range_max}`.

### `/agent/details`

Full Realtor.com agent profile by fulfillment_id. Returns the agent's bio, contact (phones, website), brokerage/office + broker, ratings rollup, license number, designations, languages, served areas, and specializations — plus a preview of the agent's for_sale_listings, for_rent_listings, and recently_sold_listings....

- `fulfillmentId` (required): Realtor.com agent fulfillment_id — the join key for all agent endpoints. Get it from any /agent/search result (searchResults[].fulfillment_id), or from a listing's advertisers[].fulfillment_id. Example: 725142. e.g. `725142`
- `listings`: Set to false to skip the embedded listing previews (faster). Defaults to true (includes for-sale, for-rent, and recently-sold previews). e.g. `true`

Answer fields seen in live calls (11 Dec 2026), first 70 of 90: `message`, `source`, `agent.{id, fulfillment_id, name, is_realtor, is_paid, bio, website, license_number, designations[], languages[], profile_url, photo, initials, served_areas[], specializations[]}`, `agent.phones[].number`, `agent.office.{name, website}`, `agent.office.phones[].number`, `agent.office.address.city`, `agent.broker.{name, fulfillment_id}`, `agent.ratings.{average_rating, stars_count, reviews_count, recommendations_count}`, `agent.listing_stats.{for_sale_count, sold_last_year, price_range_min, price_range_max}`, `agent.about_video.{url, id}`, `agent.for_sale_listings[].{property_id, listing_id, status, list_price, last_sold_price, last_sold_date, href, beds, baths, sqft}`, `agent.for_sale_listings[].address.{line, city}`, `agent.for_rent_listings[].{property_id, listing_id, status, list_price, last_sold_price, last_sold_date, href, beds, baths, sqft}`, `agent.for_rent_listings[].address.{line, city}`, `agent.recently_sold_listings[].{property_id, listing_id, status, list_price, last_sold_price, last_sold_date, href, beds, baths, sqft}`, `agent.recently_sold_listings[].address.{line, city}`.

Full field list: `references/fields/realtor.md`.

### `/agent/reviews`

Ratings, reviews, and recommendations for a Realtor.com agent by fulfillment_id. Returns the ratings rollup (average rating, review & recommendation counts) plus the full list of written reviews (overall star rating + sub-scores for responsiveness, market expertise, negotiation, and professionalism/communication, the...

- `fulfillmentId` (required): Realtor.com agent fulfillment_id — the join key for all agent endpoints. Get it from any /agent/search result (searchResults[].fulfillment_id), or from a listing's advertisers[].fulfillment_id. Example: 725142. e.g. `725142`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `fulfillmentId`, `total`, `reviewCount`, `recommendationCount`, `ratings.{average_rating, stars_count, reviews_count, recommendations_count}`, `reviews[].{id, source, rating, comment, author, location, year, date_display, reviewer_type, agent_reply}`, `reviews[].sub_ratings.{responsiveness, market_expertise, negotiation_skills, professionalism_communication}`, `recommendations[].{source, comment, author, last_updated}`.

### `/agent/for_sale`

An agent's active for-sale listings by fulfillment_id (paginated). Each result includes price, address, beds/baths/sqft, property type, photo, and the listing URL. See also /agent/for_rent and /agent/sold.

- `fulfillmentId` (required): Realtor.com agent fulfillment_id — the join key for all agent endpoints. Get it from any /agent/search result (searchResults[].fulfillment_id), or from a listing's advertisers[].fulfillment_id. Example: 725142. e.g. `725142`
- `page`: 1-based page number. Increase to page through the agent's listings. e.g. `1`
- `limit`: Results per page (default 50, max 200). e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `fulfillmentId`, `status`, `total`, `resultCount`, `page`, `results[].{property_id, listing_id, status, list_price, last_sold_price, last_sold_date, href, photo, beds, baths, sqft, type}`, `results[].address.{line, city, state_code, postal_code}`, `results[].address.coordinate.{lat, lon}`.

### `/agent/for_rent`

An agent's active rental listings by fulfillment_id (paginated). Each result includes price, address, beds/baths/sqft, property type, photo, and the listing URL. See also /agent/for_sale and /agent/sold.

- `fulfillmentId` (required): Realtor.com agent fulfillment_id — the join key for all agent endpoints. Get it from any /agent/search result (searchResults[].fulfillment_id), or from a listing's advertisers[].fulfillment_id. Example: 725142. e.g. `725142`
- `page`: 1-based page number. Increase to page through the agent's listings. e.g. `1`
- `limit`: Results per page (default 50, max 200). e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `fulfillmentId`, `status`, `total`, `resultCount`, `page`, `results[].{property_id, listing_id, status, list_price, last_sold_price, last_sold_date, href, photo, beds, baths, sqft, type}`, `results[].address.{line, city, state_code, postal_code}`, `results[].address.coordinate.{lat, lon}`.

### `/agent/sold`

An agent's recently sold listings by fulfillment_id (paginated). Each result includes the last sold price & date, address, beds/baths/sqft, property type, photo, and the listing URL. See also /agent/for_sale and /agent/for_rent.

- `fulfillmentId` (required): Realtor.com agent fulfillment_id — the join key for all agent endpoints. Get it from any /agent/search result (searchResults[].fulfillment_id), or from a listing's advertisers[].fulfillment_id. Example: 725142. e.g. `725142`
- `page`: 1-based page number. Increase to page through the agent's listings. e.g. `1`
- `limit`: Results per page (default 50, max 200). e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `fulfillmentId`, `status`, `total`, `resultCount`, `page`, `results[].{property_id, listing_id, status, list_price, last_sold_price, last_sold_date, href, photo, beds, baths, sqft, type}`, `results[].address.{line, city, state_code, postal_code}`, `results[].address.coordinate.{lat, lon}`.
