# StreetEasy (`streeteasy.realtyapi.io`)

Data from streeteasy.com. Region: New York City. 6 endpoints, all `GET`.

**Needs a monthly RealtyAPI plan.** Free-tier keys get HTTP 402 here; use a free site for the same job when the user has no plan.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py streeteasy <path> name=value ...` (from the realtyapi-api skill folder).

## Other

### `/all_locations`

Get all locations and boroughs listed on the StreetEasy website..

No parameters.

Answer fields seen in live calls (11 Dec 2026): `[].{id, name}`.

### `/schools`

List of /schools.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `[].{id, name, idstr}`.

## Get Property Details

### `/rental_detailsbyid`

Get rental_detailsbyid.

- `buildingid` (required): You can find rental property ids from /search/rent response > search_results > listings > node > id - For any confusion, please contact the API provider. e.g. `4735143`

Answer fields seen in live calls (11 Dec 2026), first 70 of 149: `message`, `status`, `listing_id`, `propertyStatus`, `availableAt`, `createdAt`, `description`, `pricing.{interestingPriceDelta, leaseTermMonths, monthsFree, netEffectiveRent, noFee, price}`, `locationChain.{borough, area, hood, city}`, `propertyDetails.address.{city, state, street, unit, zipCode}`, `propertyDetails.amenities.list[]`, `propertyDetails.{bedroomCount, fullBathroomCount, halfBathroomCount, livingAreaSize, roomCount}`, `propertyDetails.features.list[]`, `propertyDetails.policies.{petsAllowed, petPolicy}`, `media.photos[]`, `more_building_details.{id, closed_at, created_at, days_on_market, license, status}`, `more_building_details.area.name`, `more_building_details.building.address.{city, latitude, longitude, state, zip}`, `more_building_details.building.building_area.name`, `more_building_details.building.building_type_info.title`, `more_building_details.building.nearby_subways[].distance`, `more_building_details.building.nearby_schools[].{name, grades[]}`, `more_building_details.building.{subtitle, title, year_built}`, `propertyHistory[].listingId`, `propertyHistory[].rentalEventsOfInterest[].{date, price, status}`, `getSimilarRentalListings[].listingDigest.{furnished, price, status, street, unit}`, `getAgentsForRentalExpress[].{name, phone, email}`, `getAgentsForRentalExpress[].license.address.{city, state, street, unit, zipCode}`, `getAgentsForRentalExpress[].profileImage.key`.

Full field list: `references/fields/streeteasy.md`.

### `/sale_detailsbyid`

Get sale_detailsbyid.

- `buildingid` (required): You can find rental property ids from buy search response > search_results > listings > node > id - For any confusion, please contact the API provider. e.g. `1771911`

Answer fields seen in live calls (11 Dec 2026), first 70 of 146: `message`, `status`, `listing_id`, `propertyStatus`, `createdAt`, `description`, `pricing.{interestingPriceDelta, maintenanceFee, taxes, maxFinancing, price, soldPrice}`, `locationChain.{borough, area, hood, city}`, `propertyDetails.address.{city, state, street, unit, zipCode}`, `propertyDetails.amenities.list[]`, `propertyDetails.{bedroomCount, features, fullBathroomCount, halfBathroomCount, livingAreaSize, policies, roomCount}`, `media.photos[]`, `more_building_details.{id, closed_at, created_at, days_on_market, has_video_chat_tour, is_featured, is_furnished, is_sponsored, is_viewed, status, price_per_sqft}`, `more_building_details.area.name`, `more_building_details.building.address.{city, latitude, longitude, state, zip}`, `more_building_details.building.building_area.name`, `more_building_details.building.building_type_info.title`, `more_building_details.building.nearby_subways[].distance`, `more_building_details.building.nearby_schools[].{name, grades[]}`, `more_building_details.building.{subtitle, title, year_built}`, `more_building_details.license.license_type.label`, `propertyHistory[].{listingId, soldDate}`, `propertyHistory[].saleEventsOfInterest[].{date, price, status}`, `getSimilarSaleListings[].listingDigest.{furnished, price, status, street, unit}`, `getAgentsForSaleExpress.listingAgents[].{name, phone}`, `getAgentsForSaleExpress.listingAgents[].license.address`, `getAgentsForSaleExpress.listingAgents[].profileImage.key`.

Full field list: `references/fields/streeteasy.md`.

## Search StreetEasy

### `/search/buy`

Search buy properties.

- `location` (required): Location to search for properties. Can be multiple locations separated by commas. Ex: manhattan,bronx,brooklyn. e.g. `manhattan`
- `page`: If the value of hasNextPage is True in the previous request, increase the page number to get more details
- `priceRange`: Price range for Price range for properties in format min-max. Ex: 100000-30000000. - For minimum only: 100000- - For Maximum only: -30000000. e.g. `100000-30000000`
- `beds`: one of `any`, `studio`, `1`, `1_plus`, `2`, `2_plus`, `3`, `3_plus`, `4_plus`. Number of bedrooms
- `baths`: one of `any`, `1_plus`, `1point5_plus`, `2_plus`, `3_plus`. Number of bathrooms
- `sort_by`: one of `Default`, `Newest`, `Recently_updated`, `Most_expensive`, `Least_expensive`, `Largest`, `Smallest`. Sort order for results
- `building_type`: Set one or multiple types of building. Ex: condo,house,co-op,multi_family
- `pets`: e.g. `true`
- `amenities`: Comma separated amenities list. - Available amenities:
- `maintenance`: Monthly maintenance filter. Ex: <=4000 - Available values: <=500,<=750,<=1000,<=1500,<=2000,<=2500,<=3000,<=4000,<=5000,<=6000,<=7000,<=8000,<=9000,<=10000,<=15000
- `taxes`: Monthly taxes filter. Ex: <=3000 - Available values: <=500,<=750,<=1000,<=1500,<=2000,<=2500,<=3000,<=4000,<=5000,<=6000,<=7000,<=8000,<=9000,<=10000,<=15000
- `pricePerSquareFoot`: Price per square foot range(min-max). Ex: 300-1000 - For minimum only: 300- - For Maximum only: -1000
- `includeUnknownSqftHomes`: Include unknown sqft homes
- `open_house`: one of `No_preference`, `today`, `tomorrow`, `next_2_days`, `next_4_days`, `next_7_days`
- `has_videos`
- `has_3d_tour`
- `sale_type`: Input one or multiple types of sale separated by comma. Ex: Resale,Forecloure,Sponsor Unit,Restricted Sale
- `status`: one of `any`, `active`, `rented`, `active_or_contract`, `unavailable`, `in_contract`. Property status. Ex: active,rented,active_or_contract,unavailable,in_contract
- `year_built`: Year built filter. Ex: 2000-2010 - For start-year only: 2000- - For end-year only: -2010
- `prewar`: one of `no_preference`, `prewar_listings_only`, `hide_prewar_listings`
- `new_developments`: one of `no_preference`, `only_new_development`, `pre_construction`, `hide_new_developments`
- `income_restricted`: one of `no_preference`, `show_only_income_restricted`, `hide_income_restricted`
- `sqft`: Square footage filter. Ex: >=700 - Available values: >=500,>=600,>=700,>=800,>=900,>=1000,>=1250,>=2000,>=2500,>=3000,>=3500,>=4000,>=5000
- `transit_lines`: Nearby transit lines. Ex: 1,2,3,4,5,6,7,A,B,C,D,E,F,M,G,N,Q,R,W,J,Z,L,S,PATH,HBLR
- `school`: Nearby schools. Ex: ps110-manhattan,ps165-manhattan - Available schools list can be found in /schools endpoint
- `zip`: Zip code. Ex: 10005
- `keywords`: Search keywords. Ex: garden,balcony

Answer fields seen in live calls (11 Dec 2026): `message`, `status`, `search_results.{totalCount, listings[]}`, `search_results.pageInfo.{currentPage, hasNextPage, hasPreviousPage, totalPages}`.

### `/search/rent`

Search rent properties.

- `location` (required): Location to search for properties. Can be multiple locations separated by commas. Ex: manhattan,bronx,brooklyn. e.g. `manhattan`
- `page`: If the value of hasNextPage is True in the previous request, increase the page number to get more details. e.g. `1`
- `priceRange`: Price range for properties in format min-max. Ex: 500-10000. - For minimum only: 500- - For Maximum only: -10000. e.g. `500-10000`
- `beds`: one of `any`, `studio`, `1`, `1_plus`, `2`, `2_plus`, `3`, `3_plus`, `4_plus`. Number of bedrooms. 0 for studio, 1, 2, 3, >=4
- `baths`: one of `any`, `1_plus`, `1point5_plus`, `2_plus`, `3_plus`. Number of bathrooms
- `sort_by`: one of `Default`, `Newest`, `Recently_updated`, `Most_expensive`, `Least_expensive`, `Largest`, `Smallest`. Sort order for results
- `pets`: Filter by pet-friendly properties. Corresponds to amenities:pets
- `amenities`: Comma separated amenities list. - Available amenities:
- `open_house`: one of `no_preference`, `today`, `tomorrow`, `next_2_days`, `next_4_days`, `next_7_days`. Filter by open house schedule
- `has_videos`: Filter by properties that have videos
- `has_3d_tour`: Filter by properties that have a 3D tour
- `move_in_date`: Move-in date in YYYYMMDD format. Used with move_in_date_type parameter
- `move_in_date_type`: one of `on_or_before`, `on_or_after`. Type of move-in date filter: 'on_or_before' (available) or 'on_or_after' (available_after)
- `status`: one of `any`, `active`, `rented`, `active_or_contract`, `unavailable`, `in_contract`. Property status
- `building_type`: Set one or multiple types of building. Ex: rental_units,house,condo,co-op,multi_family
- `sqft`: Square footage filter. Ex: >=700 - Available values: >=500,>=600,>=700,>=800,>=900,>=1000,>=1250,>=2000,>=2500,>=3000,>=3500,>=4000,>=5000
- `transit_lines`: Nearby transit lines, comma-separated. Ex: 1,6,A,L - Available lines: 1,2,3,4,5,6,7,A,B,C,D,E,F,M,G,N,Q,R,W,J,Z,L,S,PATH,HBLR
- `prewar`: one of `no_preference`, `prewar_only`, `hide_prewar`
- `new_developments`: one of `no_preference`, `only_new_development`, `pre_construction`, `hide_new_developments`. Filter by new development status
- `keywords`: Search keywords. Ex: fireplace,hardwood

Answer fields seen in live calls (11 Dec 2026): `message`, `status`, `search_results.{totalCount, listings[]}`, `search_results.pageInfo.{currentPage, hasNextPage, hasPreviousPage, totalPages}`.
