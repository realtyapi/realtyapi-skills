# Redfin (`redfin.realtyapi.io`)

Data from redfin.com. Region: United States. 31 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py redfin <path> name=value ...` (from the realtyapi-api skill folder).

## Property Search

### `/autocomplete`

Get Autocomplete results from query/location.

- `query` (required): Enter location/query to get autocompleted results. Ex. New York, Austin,Texas. e.g. `Texas`
- `listingStatus`: one of `For_Sale_or_Sold`, `For_Rent`. Note: Sale/Sold → shows standard sale response. Rent → shows matching rental listings

Answer fields seen in live calls (11 Dec 2026): `message`, `extraResults`, `hasFakeResults`, `isGeocoded`, `isRedfinServiced`, `sections[].name`, `sections[].rows[].{id, type, name, subName, url, active, claimedHome, invalidMRS, businessMarketIds[], countryCode, internalSearchVolume}`.

### `/search/bycoordinates`

This endpoint lets you search Redfin via latitude, longitude and radius(miles). Response propertyType codes: 1 = Other/Unknown, 3 = Condo/Co-op, 4 = Multi-Family (2-4 unit), 5 = Multi-Family (5+ unit), 6 = Single Family Residential, 7 = Ranch, 8 = Vacant Land, 10 = Mobile/Manufactured, 12 = Moorage, 13 = Townhouse....

- `latitude` (required): Enter latitude, longitude, and radius to make a square area search. e.g. `40.748817`
- `longitude`: Enter longitude. e.g. `-73.985428`
- `radius` (required): Enter a radius in mile. This is more of a distance from latitude,longitude point to each side making a square area. e.g. `1.5`
- `resultCount`: Number of results per page: Specify how many properties to return in each call. Default: 100 ; Maximum: 1000 ; Minimum: 1. e.g. `100`
- `page`: Page number for pagination: Each request will return a nextPage value as True or False. Use pagination until nextPage = False. e.g. `1`
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Select the type of property data you want to find
- `soldWithin`: one of `Last_7_Days`, ` Last_1_Month`, `Last_3_Months`, `Last_6_Months`, `Last_1_Year`, `Last_2_Years`, `Last_3_Years`, `Last_5_Years`. > (For Sold searches only) Sold properties time filter Filter recently sold properties by time period. Available options: - Last_7_Days (default) - Last_1_Month - Last_3_Months - Last_6_Months - Last_1_Year -
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Most_Recently_Sold`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Price_per_Sqft`, `Beds`, `Baths`. Sort search results: Select how you want to sort your search results. For Sale:Recommended,Newest,Price_High_to_Low,Price_Low_to_High,Square_Feet,Lot_Size,Price_per_Sqft For Rent:
- `minPrice`: Minimum price filter: Set the minimum price for properties in the search results. - Format: Numeric value (e.g., 100000 for $100,000)
- `maxPrice`: Maximum price filter: Set the maximum price for properties in the search results. - Format: Numeric value (e.g., 500000 for $500,000)
- `minBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Minimum number of bedrooms: Filter properties by minimum bedroom count. Available options: - Any - No minimum - Studio - Studio apartments - One - 1+ bedrooms - Two - 2+ bedrooms - Three - 3+ bedrooms - Four - 4+
- `maxBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Same as minBeds
- `baths`: one of `Any`, `OnePlus`, `OnePointFivePlus`, `Two`, `TwoPointFivePlus`, `ThreePlus`, `FourPlus`, `FivePlus`, `SixPlus`. Number of bathrooms: Filter properties by minimum bathroom count. Available options: - Any - No minimum - OnePlus - 1+ bathrooms - OnePointFivePlus - 1.5+ bathrooms - Two - 2+ bathrooms - TwoPointFivePlus - 2.5+
- `homeType`: Property types to include: You can combine multiple types seprated by comma. Example: house,condo,townhouse - For Sale/Sold options: House, condo, townhouse,Multi family,Land,Other,Mobile,Co-op - For Rent options:. e.g. `House,Condo,Townhouse,Multi family,Land,Other,Mobile,Co-op, Apartment`
- `minSquareFeet`: Format: Numeric value (e.g., 1000 for 1,000 sq ft)
- `maxSquareFeet`: Maximum square footage: Filter properties by maximum living space size. Format: Numeric value (e.g., 3000 for 3,000 sq ft)
- `minLotSize`: > (For Sale/Sold searches only) - Minimum lot size: Filter properties by minimum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 5000 for 5,000 sq ft)
- `maxLotSize`: > (For Sale/Sold searches only) - Maximum lot size: Filter properties by maximum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 20000 for 20,000 sq ft)
- `status`: one of `Active_ComingSoon`, `Active`, `ComingSoon`, `UnderContractOrPending`, `Active_UnderContractOrPending`, `Active_ComingSoon_UnderContract`. > (For Sale searches only) Property listing status: Filter by property listing status. Available options: - Active_ComingSoon - Active + Coming soon (default) - Active - Active listings only - ComingSoon - Coming soon
- `timeOnRedfin`: one of `Any`, `New_listings`, `Less_than_3d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_7d`, `More_than_14d`, `More_than_30d`, `More_than_45d`, `More_than_60d`, `More_than_90d`, `More_than_180d`. > (For Sale searches only) Time on market filter: Filter properties by how long they've been on the market. Available options: - Any - No time filter - New_listings - New listings only - Less_than_3d - Less than 3 days
- `minStories`: > (For Sale/Sold searches only) - Default: 1
- `maxStories`: > (For Sale/Sold searches only) - Default: 1
- `minYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 1900
- `maxYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 2025
- `minMonthlyPayment`: > (For Sale searches only) Minimum monthly payment: Filter by estimated minimum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 2000 for
- `maxMonthlyPayment`: > (For Sale searches only) Maximum monthly payment: Filter by estimated maximum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 5000 for
- `hasFixerUpper`: > (For Sale/Sold searches only)
- `hide55plusComm`: > (For Sale/Sold searches only) Exclude 55+ communities
- `poolTypes`: one of `None`, `Private`, `Community`, `Private_or_Community`, `No_private_pool`. > (For Sale/Sold searches only) Pool type filter: Filter properties by pool type availability. Available options: - None - Select none(Default) - Private - Private pool only - Community - Community pool only -
- `garageSpots`: one of `No_Min`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`. > (For Sale/Sold searches only) Garage spots: Filter properties by minimum garage/parking spaces. Available options: - No_Min - No minimum garage requirement - 1plus - 1+ garage spots - 2plus - 2+ garage spots - 3plus -
- `homeFeatures`: > (For Sale/Sold searches only) - For multiple inputs, separate each with comma. For example: Air conditioning, Fireplace, Waterfront, Guest house Available amenities: - Include outdoor parking - RV parking - Air
- `basementTypes`: > (For Sale/Sold searches only) Enter numbers only. Available values: - 0,1,3 : Finished+Unfinished - 1 : Finished - 3 : Unfinished
- `HOAfees`: one of `No_max`, `25`, `50`, `75`, `100`, `150`, `200`, `250`, `300`, `350`, `400`, `450`, `500`, `600`, . > (Only available for sale/sold searches) - Each number shows cost/month. So, input 25, means $25/month. Available value ranges from 25/month to 5000/month. - Default: No_max
- `minPricePerSQFT`: one of `No_min`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `maxPricePerSQFT`: one of `No_max`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `propertyTaxes`: one of `No_max`, `250`, `500`, `750`, `1000`, `1250`, `1500`, `1750`, `2000`, `2500`, `3000`, `3500`, `4000`, `4500`, . > (Only available for sale/sold searches) - Each number shows cost/year. So, input 250, means $250/year. Available value ranges from 250/year to 24,000/year. - Default: No_max
- `acceptedFinancing`: one of `Any`, `FHA`, `VA`. > (Only available for sale/sold searches) Available Values: - Any by default. - FHA - VA
- `priceReduced`: one of `None`, `AnyTime`, `Less_than_1d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_30d`, `More_than_60d`, `More_than_120d`. > (Only available for sale/Sold searches) Available Values: - None by default. - AnyTime, Less_than_1d, Less_than_7d, Less_than_14d, Less_than_30d, More_than_30d,More_than_60d, More_than_120d
- `excludeLandLeases`: > (Only available for sale/Sold searches)
- `listingType`: > (Only available for sale searches): Enter listing type. - Available values: New Constructions, By Agent, MLS listed Foreclosures, For Sale by owner, Foreclosures - Example Input: New Constructions, By Agent - Keeping. e.g. `New Constructions,By Agent,MLS listed Foreclosures,For Sale by owner,Foreclosures`
- `excludeShortSales`: > (Only available for sale searches)
- `hasDeals`: > (For Rent searches only) Show rental deals: Filter to show only rental properties with special deals or promotions
- `moveInDate`: > (For Rent searches only) Move-in date: Specify desired move-in date for rental properties. Format: MM/DD/YYYY Example: 12/15/2024
- `pets`: > (For Rent searches only) Available options: - Cats allowed - Dogs allowed - Dogs allowed, Cats allowed
- `amenitiesRentalProperties`: > (For Rent searches only) - For multiple inputs, separate each with comma. For example: Air Conditioning, Laundry Facility, Dishwasher, Pool Available amenities: - Air conditioning - In-unit washer and dryer - Laundry
- `greatSchoolsRating`: one of `Any`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`, `6plus`, `7plus`, `8plus`, `9plus`, `10`. School rating filter Filter properties by GreatSchools rating for nearby schools. Available options: - Any - No school rating filter - 1plus - Rating 1+ - 2plus - Rating 2+ - 3plus - Rating 3+ - 4plus - Rating 4+ -
- `schoolTypes`: Only applies when greatSchoolsRating is not 'Any'. For multi-select, separate with commas. Example: Elementary,High Available options: - Elementary - Elementary schools - Middle - Middle schools - High - High schools
- `walkScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Walk Score filter: Filter properties by Walk Score rating (walkability). Available options: - Any - No walk score filter - 10plus - Walk Score 10+ - 20plus - Walk Score 20+ - 30plus - Walk Score 30+ - 40plus - Walk
- `transitScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Transit Score filter: Filter properties by Transit Score rating (public transportation access). Available options: Same as walkScore
- `bikeScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Bike Score filter Filter properties by Bike Score rating (bike-friendliness). Available options: Same as walkScore
- `openHouse_Anytime`: >(For Sale searches only) Open house anytime: Filter properties with open house events (any time)
- `openHouse_ThisWeekend`: > (For Sale searches only) Open house this weekend: Filter properties with open house events this weekend
- `3dVideoTour`: > (For Sale/Rent searches only) 3D/Video tour available: Filter properties that have 3D virtual tours or video tours available
- `keyword`: > (For Sale/Sold searches only) Keyword search: Search properties by specific keywords in property descriptions. Examples: granite countertops, pool, updated kitchen

### `/search/bylocation`

This endpoint lets you search Redfin via location. Response propertyType codes: 1 = Other/Unknown, 3 = Condo/Co-op, 4 = Multi-Family (2-4 unit), 5 = Multi-Family (5+ unit), 6 = Single Family Residential, 7 = Ranch, 8 = Vacant Land, 10 = Mobile/Manufactured, 12 = Moorage, 13 = Townhouse. These response codes differ...

- `locationName` (required): Enter an address, neighborhood, city, or ZIP code. Examples: New York, NY; 10001; Brooklyn; Manhattan. e.g. `New York`
- `locationSubName`: Location sub-identifier: You can use this to be specific. For example, if locationName=Texas, locationSubName=Austin, TX, USA. - For Zip codes(10001) in locationName, leave locationSubName empty or use it as the. e.g. `NY`
- `resultCount`: Number of results per page: Specify how many properties to return in each call. Default: 100 ; Maximum: 1000 ; Minimum: 1. e.g. `100`
- `page`: Page number for pagination: Each request will return a nextPage value as True or False. Use pagination until nextPage = False. e.g. `1`
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Select the type of property data you want to find
- `soldWithin`: one of `Last_7_Days`, ` Last_1_Month`, `Last_3_Months`, `Last_6_Months`, `Last_1_Year`, `Last_2_Years`, `Last_3_Years`, `Last_5_Years`. > (For Sold searches only) Sold properties time filter Filter recently sold properties by time period. Available options: - Last_7_Days (default) - Last_1_Month - Last_3_Months - Last_6_Months - Last_1_Year -
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Most_Recently_Sold`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Price_per_Sqft`, `Beds`, `Baths`. Sort search results: Select how you want to sort your search results. For Sale:Recommended,Newest,Price_High_to_Low,Price_Low_to_High,Square_Feet,Lot_Size,Price_per_Sqft For Rent:
- `minPrice`: Minimum price filter: Set the minimum price for properties in the search results. - Format: Numeric value (e.g., 100000 for $100,000)
- `maxPrice`: Maximum price filter: Set the maximum price for properties in the search results. - Format: Numeric value (e.g., 500000 for $500,000)
- `minBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Minimum number of bedrooms: Filter properties by minimum bedroom count. Available options: - Any - No minimum - Studio - Studio apartments - One - 1+ bedrooms - Two - 2+ bedrooms - Three - 3+ bedrooms - Four - 4+
- `maxBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Same as minBeds
- `baths`: one of `Any`, `OnePlus`, `OnePointFivePlus`, `Two`, `TwoPointFivePlus`, `ThreePlus`, `FourPlus`, `FivePlus`, `SixPlus`. Number of bathrooms: Filter properties by minimum bathroom count. Available options: - Any - No minimum - OnePlus - 1+ bathrooms - OnePointFivePlus - 1.5+ bathrooms - Two - 2+ bathrooms - TwoPointFivePlus - 2.5+
- `homeType`: Property types to include: You can combine multiple types seprated by comma. Example: house,condo,townhouse - For Sale/Sold options: House, condo, townhouse,Multi family,Land,Other,Mobile,Co-op - For Rent options:. e.g. `House,Condo,Townhouse,Multi family,Land,Other,Mobile,Co-op, Apartment`
- `minSquareFeet`: Format: Numeric value (e.g., 1000 for 1,000 sq ft)
- `maxSquareFeet`: Maximum square footage: Filter properties by maximum living space size. Format: Numeric value (e.g., 3000 for 3,000 sq ft)
- `minLotSize`: > (For Sale/Sold searches only) - Minimum lot size: Filter properties by minimum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 5000 for 5,000 sq ft)
- `maxLotSize`: > (For Sale/Sold searches only) - Maximum lot size: Filter properties by maximum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 20000 for 20,000 sq ft)
- `status`: one of `Active_ComingSoon`, `Active`, `ComingSoon`, `UnderContractOrPending`, `Active_UnderContractOrPending`, `Active_ComingSoon_UnderContract`. > (For Sale searches only) Property listing status: Filter by property listing status. Available options: - Active_ComingSoon - Active + Coming soon (default) - Active - Active listings only - ComingSoon - Coming soon
- `timeOnRedfin`: one of `Any`, `New_listings`, `Less_than_3d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_7d`, `More_than_14d`, `More_than_30d`, `More_than_45d`, `More_than_60d`, `More_than_90d`, `More_than_180d`. > (For Sale searches only) Time on market filter: Filter properties by how long they've been on the market. Available options: - Any - No time filter - New_listings - New listings only - Less_than_3d - Less than 3 days
- `minStories`: > (For Sale/Sold searches only) - Default: 1
- `maxStories`: > (For Sale/Sold searches only) - Default: 1
- `minYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 1900
- `maxYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 2025
- `minMonthlyPayment`: > (For Sale searches only) Minimum monthly payment: Filter by estimated minimum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 2000 for
- `maxMonthlyPayment`: > (For Sale searches only) Maximum monthly payment: Filter by estimated maximum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 5000 for
- `hasFixerUpper`: > (For Sale/Sold searches only)
- `hide55plusComm`: > (For Sale/Sold searches only) Exclude 55+ communities
- `poolTypes`: one of `None`, `Private`, `Community`, `Private_or_Community`, `No_private_pool`. > (For Sale/Sold searches only) Pool type filter: Filter properties by pool type availability. Available options: - None - Select none(Default) - Private - Private pool only - Community - Community pool only -
- `garageSpots`: one of `No_Min`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`. > (For Sale/Sold searches only) Garage spots: Filter properties by minimum garage/parking spaces. Available options: - No_Min - No minimum garage requirement - 1plus - 1+ garage spots - 2plus - 2+ garage spots - 3plus -
- `homeFeatures`: > (For Sale/Sold searches only) - For multiple inputs, separate each with comma. For example: Air conditioning, Fireplace, Waterfront, Guest house Available amenities: - Include outdoor parking - RV parking - Air
- `basementTypes`: > (For Sale/Sold searches only) Enter numbers only. Available values: - 0,1,3 : Finished+Unfinished - 1 : Finished - 3 : Unfinished
- `HOAfees`: one of `No_max`, `25`, `50`, `75`, `100`, `150`, `200`, `250`, `300`, `350`, `400`, `450`, `500`, `600`, . > (Only available for sale/sold searches) - Each number shows cost/month. So, input 25, means $25/month. Available value ranges from 25/month to 5000/month. - Default: No_max
- `minPricePerSQFT`: one of `No_min`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `maxPricePerSQFT`: one of `No_max`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `propertyTaxes`: one of `No_max`, `250`, `500`, `750`, `1000`, `1250`, `1500`, `1750`, `2000`, `2500`, `3000`, `3500`, `4000`, `4500`, . > (Only available for sale/sold searches) - Each number shows cost/year. So, input 250, means $250/year. Available value ranges from 250/year to 24,000/year. - Default: No_max
- `acceptedFinancing`: one of `Any`, `FHA`, `VA`. > (Only available for sale/sold searches) Available Values: - Any by default. - FHA - VA
- `priceReduced`: one of `None`, `AnyTime`, `Less_than_1d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_30d`, `More_than_60d`, `More_than_120d`. > (Only available for sale/Sold searches) Available Values: - None by default. - AnyTime, Less_than_1d, Less_than_7d, Less_than_14d, Less_than_30d, More_than_30d,More_than_60d, More_than_120d
- `excludeLandLeases`: > (Only available for sale/Sold searches)
- `listingType`: > (Only available for sale searches): Enter listing type. - Available values: New Constructions, By Agent, MLS listed Foreclosures, For Sale by owner, Foreclosures - Example Input: New Constructions, By Agent - Keeping. e.g. `New Constructions,By Agent,MLS listed Foreclosures,For Sale by owner,Foreclosures`
- `excludeShortSales`: > (Only available for sale searches)
- `hasDeals`: > (For Rent searches only) Show rental deals: Filter to show only rental properties with special deals or promotions
- `moveInDate`: > (For Rent searches only) Move-in date: Specify desired move-in date for rental properties. Format: MM/DD/YYYY Example: 12/15/2024
- `pets`: > (For Rent searches only) Available options: - Cats allowed - Dogs allowed - Dogs allowed, Cats allowed
- `amenitiesRentalProperties`: > (For Rent searches only) - For multiple inputs, separate each with comma. For example: Air Conditioning, Laundry Facility, Dishwasher, Pool Available amenities: - Air conditioning - In-unit washer and dryer - Laundry
- `greatSchoolsRating`: one of `Any`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`, `6plus`, `7plus`, `8plus`, `9plus`, `10`. School rating filter Filter properties by GreatSchools rating for nearby schools. Available options: - Any - No school rating filter - 1plus - Rating 1+ - 2plus - Rating 2+ - 3plus - Rating 3+ - 4plus - Rating 4+ -
- `schoolTypes`: Only applies when greatSchoolsRating is not 'Any'. For multi-select, separate with commas. Example: Elementary,High Available options: - Elementary - Elementary schools - Middle - Middle schools - High - High schools
- `walkScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Walk Score filter: Filter properties by Walk Score rating (walkability). Available options: - Any - No walk score filter - 10plus - Walk Score 10+ - 20plus - Walk Score 20+ - 30plus - Walk Score 30+ - 40plus - Walk
- `transitScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Transit Score filter: Filter properties by Transit Score rating (public transportation access). Available options: Same as walkScore
- `bikeScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Bike Score filter Filter properties by Bike Score rating (bike-friendliness). Available options: Same as walkScore
- `openHouse_Anytime`: >(For Sale searches only) Open house anytime: Filter properties with open house events (any time)
- `openHouse_ThisWeekend`: > (For Sale searches only) Open house this weekend: Filter properties with open house events this weekend
- `3dVideoTour`: > (For Sale/Rent searches only) 3D/Video tour available: Filter properties that have 3D virtual tours or video tours available
- `keyword`: > (For Sale/Sold searches only) Keyword search: Search properties by specific keywords in property descriptions. Examples: granite countertops, pool, updated kitchen

Answer fields seen in live calls (11 Dec 2026), first 70 of 114: `message`, `source`, `nextPage`, `resultCount`, `searchResults[].homeData.{propertyId, listingId, url, propertyType, beds, baths, timezone, sashes[], personalization, insights, fullBaths, partialBaths, isEarlyAccess, hasAttFiber, brokers}`, `searchResults[].homeData.listingMetadata.{searchStatus, listingType, isRedfin, hasVirtualTour}`, `searchResults[].homeData.priceInfo.{amount, priceType, homePrice}`, `searchResults[].homeData.sqftInfo.amount`, `searchResults[].homeData.daysOnMarket.{daysOnMarket, timeOnRedfin, listingAddedDate}`, `searchResults[].homeData.yearBuilt.yearBuilt`, `searchResults[].homeData.lotSize.amount`, `searchResults[].homeData.lastSaleData.lastSoldDate`, `searchResults[].homeData.addressInfo.{formattedStreetLine, city, state, zip, location}`, `searchResults[].defaultExtension`, `searchResults[].homeData.hoaDues.amount`, `searchResults[].rentalExtension.bedRange.{min, max}`, `searchResults[].rentalExtension.bathRange.{min, max}`, `searchResults[].rentalExtension.sqftRange.{min, max}`, `searchResults[].rentalExtension.rentPriceRange.{min, max}`, `searchResults[].rentalExtension.{lastUpdated, numAvailableUnits, status, propertyName, rentalDetailsPageType, freshnessTimestamp, description, revenuePerLead, isCommercialPaid, feedOriginalSource, desktopPhone, mobileWebPhone, mobileAppPhone, feedSource, leadRequiresMoveInDate, paidPhone, isTotalPrice, isInTotalPriceState, isIncomeRestricted, isSeniorLiving, isStudent, isMilitary}`.

Full field list: `references/fields/redfin.md`.

### `/search/bypolygon`

This endpoint lets you search Redfin via polygon. Response propertyType codes: 1 = Other/Unknown, 3 = Condo/Co-op, 4 = Multi-Family (2-4 unit), 5 = Multi-Family (5+ unit), 6 = Single Family Residential, 7 = Ranch, 8 = Vacant Land, 10 = Mobile/Manufactured, 12 = Moorage, 13 = Townhouse. These response codes differ from...

- `polygon` (required): First call /autocomplete, then grab the regionId from sections.rows.id, and finally plug that regionId into your search request for accurate results. e.g. `-74.00697603821754 40.73390034908897,-73.98166503757238 40.73390034908897,-73.98166503757238 40.762112501069815,-74.0...`
- `resultCount`: Number of results per page: Specify how many properties to return in each call. Default: 100 ; Maximum: 1000 ; Minimum: 1. e.g. `100`
- `page`: Page number for pagination: Each request will return a nextPage value as True or False. Use pagination until nextPage = False. e.g. `1`
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Select the type of property data you want to find. > For Sale/For Rent/Sold returns list of homes under key: searchResults
- `soldWithin`: one of `Last_7_Days`, ` Last_1_Month`, `Last_3_Months`, `Last_6_Months`, `Last_1_Year`, `Last_2_Years`, `Last_3_Years`, `Last_5_Years`. > (For Sold searches only) Sold properties time filter Filter recently sold properties by time period. Available options: - Last_7_Days (default) - Last_1_Month - Last_3_Months - Last_6_Months - Last_1_Year -
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Most_Recently_Sold`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Price_per_Sqft`, `Beds`, `Baths`. Sort search results: Select how you want to sort your search results. For Sale:Recommended,Newest,Price_High_to_Low,Price_Low_to_High,Square_Feet,Lot_Size,Price_per_Sqft For Rent:
- `minPrice`: Minimum price filter: Set the minimum price for properties in the search results. - Format: Numeric value (e.g., 100000 for $100,000)
- `maxPrice`: Maximum price filter: Set the maximum price for properties in the search results. - Format: Numeric value (e.g., 500000 for $500,000)
- `minBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Minimum number of bedrooms: Filter properties by minimum bedroom count. Available options: - Any - No minimum - Studio - Studio apartments - One - 1+ bedrooms - Two - 2+ bedrooms - Three - 3+ bedrooms - Four - 4+
- `maxBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Same as minBeds
- `baths`: one of `Any`, `OnePlus`, `OnePointFivePlus`, `Two`, `TwoPointFivePlus`, `ThreePlus`, `FourPlus`, `FivePlus`, `SixPlus`. Number of bathrooms: Filter properties by minimum bathroom count. Available options: - Any - No minimum - OnePlus - 1+ bathrooms - OnePointFivePlus - 1.5+ bathrooms - Two - 2+ bathrooms - TwoPointFivePlus - 2.5+
- `homeType`: Property types to include: You can combine multiple types seprated by comma. Example: house,condo,townhouse - For Sale/Sold options: House, condo, townhouse,Multi family,Land,Other,Mobile,Co-op - For Rent options:. e.g. `House,Condo,Townhouse,Multi family,Land,Other,Mobile,Co-op, Apartment`
- `minSquareFeet`: Format: Numeric value (e.g., 1000 for 1,000 sq ft)
- `maxSquareFeet`: Maximum square footage: Filter properties by maximum living space size. Format: Numeric value (e.g., 3000 for 3,000 sq ft)
- `minLotSize`: > (For Sale/Sold searches only) - Minimum lot size: Filter properties by minimum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 5000 for 5,000 sq ft)
- `maxLotSize`: > (For Sale/Sold searches only) - Maximum lot size: Filter properties by maximum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 20000 for 20,000 sq ft)
- `status`: one of `Active_ComingSoon`, `Active`, `ComingSoon`, `UnderContractOrPending`, `Active_UnderContractOrPending`, `Active_ComingSoon_UnderContract`. > (For Sale searches only) Property listing status: Filter by property listing status. Available options: - Active_ComingSoon - Active + Coming soon (default) - Active - Active listings only - ComingSoon - Coming soon
- `timeOnRedfin`: one of `Any`, `New_listings`, `Less_than_3d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_7d`, `More_than_14d`, `More_than_30d`, `More_than_45d`, `More_than_60d`, `More_than_90d`, `More_than_180d`. > (For Sale searches only) Time on market filter: Filter properties by how long they've been on the market. Available options: - Any - No time filter - New_listings - New listings only - Less_than_3d - Less than 3 days
- `minStories`: > (For Sale/Sold searches only) - Default: 1
- `maxStories`: > (For Sale/Sold searches only) - Default: 1
- `minYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 1900
- `maxYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 2025
- `minMonthlyPayment`: > (For Sale searches only) Minimum monthly payment: Filter by estimated minimum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 2000 for
- `maxMonthlyPayment`: > (For Sale searches only) Maximum monthly payment: Filter by estimated maximum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 5000 for
- `hasFixerUpper`: > (For Sale/Sold searches only)
- `hide55plusComm`: > (For Sale/Sold searches only) Exclude 55+ communities
- `poolTypes`: one of `None`, `Private`, `Community`, `Private_or_Community`, `No_private_pool`. > (For Sale/Sold searches only) Pool type filter: Filter properties by pool type availability. Available options: - None - Select none(Default) - Private - Private pool only - Community - Community pool only -
- `garageSpots`: one of `No_Min`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`. > (For Sale/Sold searches only) Garage spots: Filter properties by minimum garage/parking spaces. Available options: - No_Min - No minimum garage requirement - 1plus - 1+ garage spots - 2plus - 2+ garage spots - 3plus -
- `homeFeatures`: > (For Sale/Sold searches only) - For multiple inputs, separate each with comma. For example: Air conditioning, Fireplace, Waterfront, Guest house Available amenities: - Include outdoor parking - RV parking - Air
- `basementTypes`: > (For Sale/Sold searches only) Enter numbers only. Available values: - 0,1,3 : Finished+Unfinished - 1 : Finished - 3 : Unfinished
- `HOAfees`: one of `No_max`, `25`, `50`, `75`, `100`, `150`, `200`, `250`, `300`, `350`, `400`, `450`, `500`, `600`, . > (Only available for sale/sold searches) - Each number shows cost/month. So, input 25, means $25/month. Available value ranges from 25/month to 5000/month. - Default: No_max
- `minPricePerSQFT`: one of `No_min`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `maxPricePerSQFT`: one of `No_max`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `propertyTaxes`: one of `No_max`, `250`, `500`, `750`, `1000`, `1250`, `1500`, `1750`, `2000`, `2500`, `3000`, `3500`, `4000`, `4500`, . > (Only available for sale/sold searches) - Each number shows cost/year. So, input 250, means $250/year. Available value ranges from 250/year to 24,000/year. - Default: No_max
- `acceptedFinancing`: one of `Any`, `FHA`, `VA`. > (Only available for sale/sold searches) Available Values: - Any by default. - FHA - VA
- `priceReduced`: one of `None`, `AnyTime`, `Less_than_1d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_30d`, `More_than_60d`, `More_than_120d`. > (Only available for sale/Sold searches) Available Values: - None by default. - AnyTime, Less_than_1d, Less_than_7d, Less_than_14d, Less_than_30d, More_than_30d,More_than_60d, More_than_120d
- `excludeLandLeases`: > (Only available for sale/Sold searches)
- `listingType`: > (Only available for sale searches): Enter listing type. - Available values: New Constructions, By Agent, MLS listed Foreclosures, For Sale by owner, Foreclosures - Example Input: New Constructions, By Agent - Keeping. e.g. `New Constructions,By Agent,MLS listed Foreclosures,For Sale by owner,Foreclosures`
- `excludeShortSales`: > (Only available for sale searches)
- `hasDeals`: > (For Rent searches only) Show rental deals: Filter to show only rental properties with special deals or promotions
- `moveInDate`: > (For Rent searches only) Move-in date: Specify desired move-in date for rental properties. Format: MM/DD/YYYY Example: 12/15/2024
- `pets`: > (For Rent searches only) Available options: - Cats allowed - Dogs allowed - Dogs allowed, Cats allowed
- `amenitiesRentalProperties`: > (For Rent searches only) - For multiple inputs, separate each with comma. For example: Air Conditioning, Laundry Facility, Dishwasher, Pool Available amenities: - Air conditioning - In-unit washer and dryer - Laundry
- `greatSchoolsRating`: one of `Any`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`, `6plus`, `7plus`, `8plus`, `9plus`, `10`. School rating filter Filter properties by GreatSchools rating for nearby schools. Available options: - Any - No school rating filter - 1plus - Rating 1+ - 2plus - Rating 2+ - 3plus - Rating 3+ - 4plus - Rating 4+ -
- `schoolTypes`: Only applies when greatSchoolsRating is not 'Any'. For multi-select, separate with commas. Example: Elementary,High Available options: - Elementary - Elementary schools - Middle - Middle schools - High - High schools
- `walkScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Walk Score filter: Filter properties by Walk Score rating (walkability). Available options: - Any - No walk score filter - 10plus - Walk Score 10+ - 20plus - Walk Score 20+ - 30plus - Walk Score 30+ - 40plus - Walk
- `transitScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Transit Score filter: Filter properties by Transit Score rating (public transportation access). Available options: Same as walkScore
- `bikeScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Bike Score filter Filter properties by Bike Score rating (bike-friendliness). Available options: Same as walkScore
- `openHouse_Anytime`: >(For Sale searches only) Open house anytime: Filter properties with open house events (any time)
- `openHouse_ThisWeekend`: > (For Sale searches only) Open house this weekend: Filter properties with open house events this weekend
- `3dVideoTour`: > (For Sale/Rent searches only) 3D/Video tour available: Filter properties that have 3D virtual tours or video tours available
- `keyword`: > (For Sale/Sold searches only) Keyword search: Search properties by specific keywords in property descriptions. Examples: granite countertops, pool, updated kitchen

### `/search/byregionid`

This endpoint lets you search Redfin via regionId. Response propertyType codes: 1 = Other/Unknown, 3 = Condo/Co-op, 4 = Multi-Family (2-4 unit), 5 = Multi-Family (5+ unit), 6 = Single Family Residential, 7 = Ranch, 8 = Vacant Land, 10 = Mobile/Manufactured, 12 = Moorage, 13 = Townhouse. These response codes differ...

- `regionId` (required): First call /autocomplete, then grab the regionId from sections.rows.id, and finally plug that regionId into your search request for accurate results. e.g. `4_3244`
- `resultCount`: Number of results per page: Specify how many properties to return in each call. Default: 100 ; Maximum: 1000 ; Minimum: 1. e.g. `100`
- `page`: Page number for pagination: Each request will return a nextPage value as True or False. Use pagination until nextPage = False. e.g. `1`
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Select the type of property data you want to find. > For Sale/For Rent/Sold returns list of homes under key: searchResults
- `soldWithin`: one of `Last_7_Days`, ` Last_1_Month`, `Last_3_Months`, `Last_6_Months`, `Last_1_Year`, `Last_2_Years`, `Last_3_Years`, `Last_5_Years`. > (For Sold searches only) Sold properties time filter Filter recently sold properties by time period. Available options: - Last_7_Days (default) - Last_1_Month - Last_3_Months - Last_6_Months - Last_1_Year -
- `sortOrder`: one of `Recommended`, `Newest`, `Oldest`, `Most_Recently_Sold`, `Price_High_to_Low`, `Price_Low_to_High`, `Square_Feet`, `Lot_Size`, `Price_per_Sqft`, `Beds`, `Baths`. Sort search results: Select how you want to sort your search results. For Sale:Recommended,Newest,Price_High_to_Low,Price_Low_to_High,Square_Feet,Lot_Size,Price_per_Sqft For Rent:
- `minPrice`: Minimum price filter: Set the minimum price for properties in the search results. - Format: Numeric value (e.g., 100000 for $100,000)
- `maxPrice`: Maximum price filter: Set the maximum price for properties in the search results. - Format: Numeric value (e.g., 500000 for $500,000)
- `minBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Minimum number of bedrooms: Filter properties by minimum bedroom count. Available options: - Any - No minimum - Studio - Studio apartments - One - 1+ bedrooms - Two - 2+ bedrooms - Three - 3+ bedrooms - Four - 4+
- `maxBeds`: one of `Any`, `Studio`, `One`, `Two`, `Three`, `Four`, `FivePlus`, `SixPlus`. Same as minBeds
- `baths`: one of `Any`, `OnePlus`, `OnePointFivePlus`, `Two`, `TwoPointFivePlus`, `ThreePlus`, `FourPlus`, `FivePlus`, `SixPlus`. Number of bathrooms: Filter properties by minimum bathroom count. Available options: - Any - No minimum - OnePlus - 1+ bathrooms - OnePointFivePlus - 1.5+ bathrooms - Two - 2+ bathrooms - TwoPointFivePlus - 2.5+
- `homeType`: Property types to include: You can combine multiple types seprated by comma. Example: house,condo,townhouse - For Sale/Sold options: House, condo, townhouse,Multi family,Land,Other,Mobile,Co-op - For Rent options:. e.g. `House,Condo,Townhouse,Multi family,Land,Other,Mobile,Co-op, Apartment`
- `minSquareFeet`: Format: Numeric value (e.g., 1000 for 1,000 sq ft)
- `maxSquareFeet`: Maximum square footage: Filter properties by maximum living space size. Format: Numeric value (e.g., 3000 for 3,000 sq ft)
- `minLotSize`: > (For Sale/Sold searches only) - Minimum lot size: Filter properties by minimum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 5000 for 5,000 sq ft)
- `maxLotSize`: > (For Sale/Sold searches only) - Maximum lot size: Filter properties by maximum lot size in square feet. For acre-sqft calculation: 1 acre = 43560 sqft - Format: Numeric value (e.g., 20000 for 20,000 sq ft)
- `status`: one of `Active_ComingSoon`, `Active`, `ComingSoon`, `UnderContractOrPending`, `Active_UnderContractOrPending`, `Active_ComingSoon_UnderContract`. > (For Sale searches only) Property listing status: Filter by property listing status. Available options: - Active_ComingSoon - Active + Coming soon (default) - Active - Active listings only - ComingSoon - Coming soon
- `timeOnRedfin`: one of `Any`, `New_listings`, `Less_than_3d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_7d`, `More_than_14d`, `More_than_30d`, `More_than_45d`, `More_than_60d`, `More_than_90d`, `More_than_180d`. > (For Sale searches only) Time on market filter: Filter properties by how long they've been on the market. Available options: - Any - No time filter - New_listings - New listings only - Less_than_3d - Less than 3 days
- `minStories`: > (For Sale/Sold searches only) - Default: 1
- `maxStories`: > (For Sale/Sold searches only) - Default: 1
- `minYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 1900
- `maxYearBuilt`: > (For Sale/Sold searches only) - Input year as number: 2025
- `minMonthlyPayment`: > (For Sale searches only) Minimum monthly payment: Filter by estimated minimum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 2000 for
- `maxMonthlyPayment`: > (For Sale searches only) Maximum monthly payment: Filter by estimated maximum monthly payment including HOA fees, property taxes, homeowners insurance, and mortgage payments. Format: Numeric value (e.g., 5000 for
- `hasFixerUpper`: > (For Sale/Sold searches only)
- `hide55plusComm`: > (For Sale/Sold searches only) Exclude 55+ communities
- `poolTypes`: one of `None`, `Private`, `Community`, `Private_or_Community`, `No_private_pool`. > (For Sale/Sold searches only) Pool type filter: Filter properties by pool type availability. Available options: - None - Select none(Default) - Private - Private pool only - Community - Community pool only -
- `garageSpots`: one of `No_Min`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`. > (For Sale/Sold searches only) Garage spots: Filter properties by minimum garage/parking spaces. Available options: - No_Min - No minimum garage requirement - 1plus - 1+ garage spots - 2plus - 2+ garage spots - 3plus -
- `homeFeatures`: > (For Sale/Sold searches only) - For multiple inputs, separate each with comma. For example: Air conditioning, Fireplace, Waterfront, Guest house Available amenities: - Include outdoor parking - RV parking - Air
- `basementTypes`: > (For Sale/Sold searches only) Enter numbers only. Available values: - 0,1,3 : Finished+Unfinished - 1 : Finished - 3 : Unfinished
- `HOAfees`: one of `No_max`, `25`, `50`, `75`, `100`, `150`, `200`, `250`, `300`, `350`, `400`, `450`, `500`, `600`, . > (Only available for sale/sold searches) - Each number shows cost/month. So, input 25, means $25/month. Available value ranges from 25/month to 5000/month. - Default: No_max
- `minPricePerSQFT`: one of `No_min`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `maxPricePerSQFT`: one of `No_max`, `50`, `100`, `150`, `200`, `250`, `300`, `400`, `500`, `600`, `800`, `1000`, `1400`, `1800`, . > (Only available for sale/sold searches) - Each value is $ in number. $50 is 50
- `propertyTaxes`: one of `No_max`, `250`, `500`, `750`, `1000`, `1250`, `1500`, `1750`, `2000`, `2500`, `3000`, `3500`, `4000`, `4500`, . > (Only available for sale/sold searches) - Each number shows cost/year. So, input 250, means $250/year. Available value ranges from 250/year to 24,000/year. - Default: No_max
- `acceptedFinancing`: one of `Any`, `FHA`, `VA`. > (Only available for sale/sold searches) Available Values: - Any by default. - FHA - VA
- `priceReduced`: one of `None`, `AnyTime`, `Less_than_1d`, `Less_than_7d`, `Less_than_14d`, `Less_than_30d`, `More_than_30d`, `More_than_60d`, `More_than_120d`. > (Only available for sale/Sold searches) Available Values: - None by default. - AnyTime, Less_than_1d, Less_than_7d, Less_than_14d, Less_than_30d, More_than_30d,More_than_60d, More_than_120d
- `excludeLandLeases`: > (Only available for sale/Sold searches)
- `listingType`: > (Only available for sale searches): Enter listing type. - Available values: New Constructions, By Agent, MLS listed Foreclosures, For Sale by owner, Foreclosures - Example Input: New Constructions, By Agent - Keeping. e.g. `New Constructions,By Agent,MLS listed Foreclosures,For Sale by owner,Foreclosures`
- `excludeShortSales`: > (Only available for sale searches)
- `hasDeals`: > (For Rent searches only) Show rental deals: Filter to show only rental properties with special deals or promotions
- `moveInDate`: > (For Rent searches only) Move-in date: Specify desired move-in date for rental properties. Format: MM/DD/YYYY Example: 12/15/2024
- `pets`: > (For Rent searches only) Available options: - Cats allowed - Dogs allowed - Dogs allowed, Cats allowed
- `amenitiesRentalProperties`: > (For Rent searches only) - For multiple inputs, separate each with comma. For example: Air Conditioning, Laundry Facility, Dishwasher, Pool Available amenities: - Air conditioning - In-unit washer and dryer - Laundry
- `greatSchoolsRating`: one of `Any`, `1plus`, `2plus`, `3plus`, `4plus`, `5plus`, `6plus`, `7plus`, `8plus`, `9plus`, `10`. School rating filter Filter properties by GreatSchools rating for nearby schools. Available options: - Any - No school rating filter - 1plus - Rating 1+ - 2plus - Rating 2+ - 3plus - Rating 3+ - 4plus - Rating 4+ -
- `schoolTypes`: Only applies when greatSchoolsRating is not 'Any'. For multi-select, separate with commas. Example: Elementary,High Available options: - Elementary - Elementary schools - Middle - Middle schools - High - High schools
- `walkScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Walk Score filter: Filter properties by Walk Score rating (walkability). Available options: - Any - No walk score filter - 10plus - Walk Score 10+ - 20plus - Walk Score 20+ - 30plus - Walk Score 30+ - 40plus - Walk
- `transitScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Transit Score filter: Filter properties by Transit Score rating (public transportation access). Available options: Same as walkScore
- `bikeScore`: one of `Any`, `10plus`, `20plus`, `30plus`, `40plus`, `50plus`, `60plus`, `70plus`, `80plus`, `90plus`. Bike Score filter Filter properties by Bike Score rating (bike-friendliness). Available options: Same as walkScore
- `openHouse_Anytime`: >(For Sale searches only) Open house anytime: Filter properties with open house events (any time)
- `openHouse_ThisWeekend`: > (For Sale searches only) Open house this weekend: Filter properties with open house events this weekend
- `3dVideoTour`: > (For Sale/Rent searches only) 3D/Video tour available: Filter properties that have 3D virtual tours or video tours available
- `keyword`: > (For Sale/Sold searches only) Keyword search: Search properties by specific keywords in property descriptions. Examples: granite countertops, pool, updated kitchen

### `/search/byurl`

Search by the Redfin search URL. Response propertyType codes: 1 = Other/Unknown, 3 = Condo/Co-op, 4 = Multi-Family (2-4 unit), 5 = Multi-Family (5+ unit), 6 = Single Family Residential, 7 = Ranch, 8 = Vacant Land, 10 = Mobile/Manufactured, 12 = Moorage, 13 = Townhouse. These response codes differ from the homeType...

- `searchUrl` (required): e.g. `https://www.redfin.com/zipcode/10002/filter/property-type=house,min-price=150k,max-price=2M`
- `resultCount`: Set resultCount from 1 to 350. ### Note: This endpoint processes these filters only: - For sale, For rent, Sold - Min price, max price - Min beds, max beds - Baths - HomeType : House, Condo, Townhouse, Multi family,. e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `nextPage`, `resultCount`, `searchResults[]`.

## Property Details

### `/detailsbyaddress`

Get details by property address.

- `property_address` (required): Example: 161 W 15th St Unit 4C, New York, NY 10011. ##### Note: This endpoint costs 2 requests/call and it's 2x slower than the /detailsByID endpoint. e.g. `166 W 22nd St Unit 1D, New York, NY 10011`

Answer fields seen in live calls (11 Dec 2026), first 70 of 339: `status`, `message`, `details.aboveTheFold.mainHouseInfo.{listingId, searchStatus}`, `details.aboveTheFold.mainHouseInfo.propertyAddress.city`, `details.aboveTheFold.mediaBrowserInfo.photos[]`, `details.aboveTheFold.homeViewFactsDTO.{propertyId, favoriteCount}`, `details.aboveTheFold.photoTags.listingId`, `details.belowTheFold.publicRecordsInfo.addressInfo.{street, city, state, zip}`, `details.belowTheFold.publicRecordsInfo.latestListingInfo.{beds, baths, yearBuilt}`, `details.belowTheFold.propertyHistoryInfo.addressInfo.{street, city, state, zip}`, `details.belowTheFold.schoolsInfo.elementarySchools[]`, `details.belowTheFold.schoolsAndDistrictsInfo.elementarySchools[]`, `details.tourInsights.{noteCount, tourCount, displayTimeZone, insightCreationPermission, sectionPreviewText, showDisclaimer, isBlockedFromTouring}`, `details.tourInsights.addressInfo.{street, city, state, zip}`, `details.neighborhoodStats.walkScoreData.walkScore.{value, link, description}`, `details.neighborhoodStats.walkScoreData.bikeScore.{value, link}`, `details.neighborhoodStats.walkScoreData.transitScore.{value, link}`, `details.customerQualificationsForTouring.{verificationAttempted, shouldBlockFromTouring, shouldShowQualificationQuestion, shouldShowSellingQuestion, shouldShowSmsVerification, shouldShowGuidanceStage, numPreviousTours}`, `details.mainHouseInfoPanelInfo.mainHouseInfo.{listingId, searchStatus}`, `details.mainHouseInfoPanelInfo.mainHouseInfo.propertyAddress.city`, `details.agenInfo.agent.{name, rating, slug}`, `details.agenInfo.{customerAgentStatus, city}`, `details.customerConversionInfo.{searchStatus, propertyType}`, `details.floodInfo.chance[].{low, mid, high, year}`, `details.floodInfo.cumulative[].{low, mid, high, year}`, `details.floodInfo.depth.{low, mid, high, year}`, `details.floodInfo.expandableSummary.value`.

Full field list: `references/fields/redfin.md`.

### `/detailsbyid`

Get details by property id and listing id.

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `20739181`
- `listing_id` (required): e.g. `192575318`

Answer fields seen in live calls (11 Dec 2026), first 70 of 350: `status`, `message`, `details.aboveTheFold.mainHouseInfo.{listingId, searchStatus}`, `details.aboveTheFold.mainHouseInfo.propertyAddress.city`, `details.aboveTheFold.mediaBrowserInfo.photos[]`, `details.aboveTheFold.homeViewFactsDTO.{propertyId, favoriteCount}`, `details.aboveTheFold.photoTags.listingId`, `details.aboveTheFold.photoTags.includedFilterTags.{All, Bed}`, `details.belowTheFold.publicRecordsInfo.basicInfo.yearBuilt`, `details.belowTheFold.publicRecordsInfo.addressInfo.{street, city, state, zip}`, `details.belowTheFold.publicRecordsInfo.latestListingInfo.{beds, baths, yearBuilt}`, `details.belowTheFold.propertyHistoryInfo.addressInfo.{street, city, state, zip}`, `details.belowTheFold.schoolsInfo.elementarySchools[]`, `details.belowTheFold.schoolsAndDistrictsInfo.elementarySchools[]`, `details.tourInsights.{noteCount, tourCount, displayTimeZone, insightCreationPermission, sectionPreviewText, showDisclaimer, isBlockedFromTouring}`, `details.tourInsights.addressInfo.{street, city, state, zip}`, `details.neighborhoodStats.walkScoreData.walkScore.{value, link, description}`, `details.neighborhoodStats.walkScoreData.bikeScore.{value, link}`, `details.neighborhoodStats.walkScoreData.transitScore.{value, link}`, `details.customerQualificationsForTouring.{verificationAttempted, shouldBlockFromTouring, shouldShowQualificationQuestion, shouldShowSellingQuestion, shouldShowSmsVerification, shouldShowGuidanceStage, numPreviousTours}`, `details.mainHouseInfoPanelInfo.mainHouseInfo.{listingId, searchStatus}`, `details.mainHouseInfoPanelInfo.mainHouseInfo.propertyAddress.city`, `details.agenInfo.agent.{name, rating, slug}`, `details.agenInfo.{customerAgentStatus, city, cityCount, isOnePercentListingFee, numReviews, profilePhoneNumber, avgResponseMinutes, agentHeroPhoto, phoneNumber, buySellOrHybrid, agentCardPhoto}`, `details.customerConversionInfo.{searchStatus, propertyType}`, `details.amenities.superGroups[].types[]`.

Full field list: `references/fields/redfin.md`.

### `/detailsbyurl`

Get details by property url.

- `property_url` (required): property_url can be retrieved directly from the Property Search endpoint, or you can use any valid property URL you already have. The shortened path format is also supported, for example:. e.g. `https://www.redfin.com/NY/Saint-Albans/10970-203rd-St-11412/unit-I/home/20739181`

Answer fields seen in live calls (11 Dec 2026), first 70 of 386: `status`, `message`, `details.aboveTheFold.mainHouseInfo.{listingId, searchStatus}`, `details.aboveTheFold.mainHouseInfo.propertyAddress.city`, `details.aboveTheFold.mediaBrowserInfo.photos[]`, `details.aboveTheFold.homeViewFactsDTO.{propertyId, favoriteCount}`, `details.aboveTheFold.photoTags.listingId`, `details.aboveTheFold.photoTags.includedFilterTags.{All, Bed}`, `details.belowTheFold.publicRecordsInfo.basicInfo.yearBuilt`, `details.belowTheFold.publicRecordsInfo.addressInfo.{street, city, state, zip}`, `details.belowTheFold.publicRecordsInfo.latestListingInfo.{beds, baths, yearBuilt}`, `details.belowTheFold.propertyHistoryInfo.addressInfo.{street, city, state, zip}`, `details.belowTheFold.schoolsInfo.elementarySchools[]`, `details.belowTheFold.schoolsAndDistrictsInfo.elementarySchools[]`, `details.tourInsights.{noteCount, tourCount, displayTimeZone, insightCreationPermission, sectionPreviewText, showDisclaimer, isBlockedFromTouring}`, `details.tourInsights.addressInfo.{street, city, state, zip}`, `details.neighborhoodStats.walkScoreData.walkScore.{value, link, description}`, `details.neighborhoodStats.walkScoreData.bikeScore.{value, link}`, `details.neighborhoodStats.walkScoreData.transitScore.{value, link}`, `details.customerQualificationsForTouring.{verificationAttempted, shouldBlockFromTouring, shouldShowQualificationQuestion, shouldShowSellingQuestion}`, `details.mainHouseInfoPanelInfo.mainHouseInfo.{listingId, searchStatus}`, `details.mainHouseInfoPanelInfo.mainHouseInfo.propertyAddress.city`, `details.agenInfo.agent.{name, rating, slug}`, `details.agenInfo.city`, `details.customerConversionInfo.{searchStatus, propertyType}`, `details.amenities.superGroups[].types[]`, `details.floodInfo.chance[].{low, mid, high, year}`, `details.floodInfo.cumulative[].{low, mid, high, year}`, `details.floodInfo.depth.{low, mid, high, year}`, `details.floodInfo.expandableSummary.value`.

Full field list: `references/fields/redfin.md`.

## Individual Details

### `/agentInfo`

Get agent details

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `20739181`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `192575318`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.estimatedSalePriceRange.{minSalePriceRange, maxSalePriceRange, minExpandedSalePriceRange, maxExpandedSalePriceRange, minAggressiveExpandedSalePriceRange, maxAggressiveExpandedSalePriceRange}`, `data.agent.{id, loginId, first_name, last_name, name, displayName, displayNamePossessive, business_market, business_market_id, trading_photo_url_nonsecure, trading_photo_url_secure, business_card_photo_url_nonsecure, business_card_photo_url_secure, small_square_photo_url_nonsecure, small_square_photo_url_secure, large_rect_photo_url_nonsecure, large_rect_photo_url_secure, agent_type, servicing, rating, numReviews, isActive, slug, url, is_premier, past_year_deal_count, past_year_deal_volume, past_year_deal_avg_price}`, `data.agent.agent_stat_display_group.statDisplayList[]`, `data.{customerAgentStatus, city, cityCount, isOnePercentListingFee, numReviews, profilePhoneNumber, avgResponseMinutes, agentHeroPhoto, phoneNumber, buySellOrHybrid, agentCardPhoto, showAskAnAgent}`.

### `/amenities`

Get amenities details

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.superGroups[].{types[], amenityGroups[], titleString}`, `data.{isFMLS, showGhostTown, showListingVOW, amenitiesLocked, totalAmenities, userHasAccess}`.

### `/avm`

Get avm details.

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`.

### `/basicDetails`

Get basic details from this endpoint.

- `property_url` (required): property_url can be retrieved directly from the Property Search endpoint, or you can use any valid property URL you already have. The shortened path format is also supported, for example:. e.g. `https://www.redfin.com/NY/Hollis/9452-199th-St-11423/home/20743109`

### `/customerConversionInfo`

Get customerConversionInfo data.

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.{experienceType, customerAgentStatus, sellsideThreshold, servicePolicy, isServicedByRedfinAgent, detailsPageContext, serviceThreshold, serviceRegionId, askAQuestionExperienceType, contactServiceType, serviceRegionStatus, hasActivePartnerAgents, searchStatus, listingPrice, propertyType, businessMarketId}`, `data.experienceData.{showMLSStatus, blockedType}`.

### `/floodInfo`

Get flood info data.

- `fipsCode` (required): Get fipsCode from Individual Details (/basicDetails) or (/parcelBound). e.g. `36081`
- `apn` (required): Get apn from Individual Details (/basicDetails) or (/parcelBound). e.g. `4109420115`
- `lat` (required): Get lat from Individual Details (/basicDetails). e.g. `40.7059662`
- `lng` (required): Get lng from Individual Details (/basicDetails). e.g. `-73.754585`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.{fsid, floodFactor, environmentalRisk, riskDirection, femaZones[], historic[], adaptation[], ffLink, lowInsurancePrice, highInsurancePrice, numberOfProviders, expandableHeading, yMax0, yMax5, yMax10, yMax15, yMax20, yMax25, yMax30}`, `data.chance[].{low, mid, high, year, threshold}`, `data.cumulative[].{low, mid, high, year, threshold}`, `data.depth.{low, mid, high, year, returnPeriod}`, `data.quotes[].providerUrl`, `data.expandableSummary.value`.

### `/getDatePickerData`

Get getDatePickerData data.

- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.{datepickerShown, isFirstTourSubmitted, isListingRecentlyMarkedSold, useAndroidMultiStageTourCheckout, isNextTourTimeToday, isNextTourTimeTomorrow, isInStickyTourExperiment, isOutsideBusinessHours, isListingOnExistingUnrepShowing, isListingUnderContract, isListingOnExistingTour, isDatepickerShown, isNextTourTimeAfterTomorrow, canShowStickyTour, isInPersonTourDisabled, isFirstTimeTourerWithUnconfirmedTour, isRequestingPartnerAgent}`.

### `/hotMarketInfo`

Get hotMarketInfo data.

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.{percentageOfHomesOffMarket, numberOfWeeks, isAboveThreshold}`.

### `/insights`

Get insights (below the fold) data

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `20739181`
- `listing_id` (required): The lisyingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `192575318`

Answer fields seen in live calls (11 Dec 2026), first 70 of 289: `status`, `data.publicRecordsInfo.basicInfo.yearBuilt`, `data.publicRecordsInfo.addressInfo.{street, city, state, zip}`, `data.publicRecordsInfo.latestListingInfo.{beds, baths, yearBuilt}`, `data.propertyHistoryInfo.events[].price`, `data.propertyHistoryInfo.addressInfo.{street, city, state, zip}`, `data.schoolsInfo.elementarySchools[].{greatSchoolsRating, parentRating, name, greatSchoolOverviewUrl, numberOfStudents, studentToTeacherRatio, middle, high}`, `data.schoolsInfo.middleSchools[].{greatSchoolsRating, parentRating, name, greatSchoolOverviewUrl, numberOfStudents, studentToTeacherRatio, middle, high}`, `data.schoolsInfo.servingThisHomeSchools[].{greatSchoolsRating, parentRating, name, numberOfStudents, studentToTeacherRatio, middle, high}`, `data.schoolsAndDistrictsInfo.elementarySchools[].{parentRating, name, numberOfStudents, middle, high}`, `data.schoolsAndDistrictsInfo.middleSchools[].{greatSchoolsRating, parentRating, name, numberOfStudents, studentToTeacherRatio, middle, high}`, `data.schoolsAndDistrictsInfo.highSchools[].{greatSchoolsRating, parentRating, name, numberOfStudents, studentToTeacherRatio, middle, high}`, `data.schoolsAndDistrictsInfo.servingThisHomeSchools[].{greatSchoolsRating, parentRating, name, numberOfStudents, studentToTeacherRatio, middle, high}`, `data.schoolsAndDistrictsInfo.schoolsToShowOnDP[].{greatSchoolsRating, parentRating, name, numberOfStudents, studentToTeacherRatio, middle, high}`.

Full field list: `references/fields/redfin.md`.

### `/mainHouseInfoPanelInfo`

Get mainHouseInfoPanel details

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026), first 70 of 71: `status`, `message`, `data.mainHouseInfo.{listingId, openHousesDisplayLevel, lastCheckedDate, lastUpdatedDate, remarksDisplayLevel, url, timezone, streetAddress, fullStreetAddress, mlsId, mlsIdDisplayLevel, mapNearbyHomesUrl, searchStatus, showPriceHomeLink, showClaimHomeLink, alwaysShowAgentAttribution, showOffMarketWarning, propertyIsActivish, isComingSoonListing, hasOfferDeadlineInEffect, isOpendoorEligible, isBDXEligible, isAiChatEligible, isDirectNewConstruction, isRedesignEligible, isNewConstruction, isFMLS, propertyIsPremier, doNotElevatePremierAgentCard, customerAgentIsPremier, customerAgentStatus, isLikelyUnderContractOrRecentlySold, isKeyListingEligible, showKeyListing, isRedfinDirectSaleEligible, isRedfinDirectSaleListing}`, `data.mainHouseInfo.hotnessInfo.{isHot, hotnessMessageInfoWithTourLink}`, `data.mainHouseInfo.source.{dataSourceId, dataSourceDescription, dataSourceName, shouldShowLargerLogo}`, `data.mainHouseInfo.listingAgents[].{agentInfo, brokerName, isOpendoor}`, `data.mainHouseInfo.buyingAgents[].{agentInfo, brokerName, isOpendoor}`, `data.mainHouseInfo.marketingRemarks[].marketingRemark`, `data.mainHouseInfo.selectedAmenities[].{header, content}`, `data.mainHouseInfo.mlsStatusDisplay.{displayValue, definition, longerDefinitionToken}`, `data.mainHouseInfo.propertyAddress.{streetNumber, directionalPrefix, streetName, streetType, directionalSuffix, unitType, unitValue, city, stateOrProvinceCode, postalCode, countryCode}`, `data.openHouseInfo.{openHouseList[], openHouseConfirmationIdMap, openHouseCalendarInformationMap}`.

Full field list: `references/fields/redfin.md`.

### `/mortgageCalculatorInfo`

Get mortgage calculator info.

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

### `/overview`

Get overview (above the fold)

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `20739181`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `192575318`

Answer fields seen in live calls (11 Dec 2026), first 70 of 169: `status`, `message`, `data.mainHouseInfo.{listingId, searchStatus, alwaysShowAgentAttribution, showOffMarketWarning, propertyIsActivish, isComingSoonListing, hasOfferDeadlineInEffect, isOpendoorEligible, isBDXEligible, isAiChatEligible, isDirectNewConstruction, isRedesignEligible, isNewConstruction, listingContactInfo, isFMLS, propertyIsPremier, doNotElevatePremierAgentCard, customerAgentIsPremier, customerAgentStatus, isLikelyUnderContractOrRecentlySold, isKeyListingEligible, showKeyListing, isRedfinDirectSaleEligible, isRedfinDirectSaleListing}`, `data.mainHouseInfo.hotnessInfo.isHot`, `data.mainHouseInfo.mlsStatusDisplay.{displayValue, definition, longerDefinitionToken}`, `data.mainHouseInfo.propertyAddress.{streetNumber, directionalPrefix, streetName, streetType, directionalSuffix, unitType, unitValue, city}`, `data.mediaBrowserInfo.{isHot, previousListingPhotosCount}`, `data.openHouseInfo.{openHouseConfirmationIdMap, openHouseCalendarInformationMap}`, `data.homeViewFactsDTO.{propertyId, totalViews, favoriteCount, listingDate}`, `data.photoTags.listingId`, `data.photoTags.tagsByPhotoId.2642859654.tags[]`, `data.photoTags.tagsByPhotoId.2642859655.tags[]`, `data.photoTags.tagsByPhotoId.2642859652.tags[]`, `data.photoTags.tagsByPhotoId.2642859653.tags[]`, `data.photoTags.tagsByPhotoId.2642859650.tags[]`, `data.photoTags.tagsByPhotoId.2642859651.tags[]`, `data.photoTags.tagsByPhotoId.2642859648.tags[]`, `data.photoTags.tagsByPhotoId.2642859649.tags[]`, `data.photoTags.tagsByPhotoId.2642859656.tags[]`, `data.photoTags.tagsByPhotoId.2636780634.tags[]`, `data.photoTags.tagsByPhotoId.2642859639.tags[]`, `data.photoTags.tagsByPhotoId.2636780633.tags[]`, `data.photoTags.tagsByPhotoId.2642860402.tags[]`, `data.photoTags.tagsByPhotoId.2642859646.tags[]`, `data.photoTags.tagsByPhotoId.2642859647.tags[]`, `data.photoTags.tagsByPhotoId.2642859644.tags[]`, `data.photoTags.tagsByPhotoId.2642859645.tags[]`, `data.photoTags.tagsByPhotoId.2642859642.tags[]`, `data.photoTags.tagsByPhotoId.2642859643.tags[]`, `data.photoTags.tagsByPhotoId.2642859640.tags[]`, `data.photoTags.tagsByPhotoId.2642859641.tags[]`, `data.photoTags.includedFilterTags.{All, Bed}`.

Full field list: `references/fields/redfin.md`.

### `/popularityInfo`

Get popularityInfo data.

- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.{numHomeViews, p90ViewThreshold, isPopular, isFirstTour}`.

### `/priceDropInfo`

Get priceDropInfo data.

- `listing_id` (required): e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.isEligible`.

### `/tourInsights`

Get tourInsights data

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.previousTourInsights[].{note, lastModified, noteId, teamName, authorName, agentRoleName, agentEmail, displayLevel, editable, responseMinutesToReturn}`, `data.previousTourInsights[].agentInfo.{agentName, agentFirstName, isRedfinAgent, isPartnerAgent, isExternalAgent, isPremierAgent, isAssociateAgent, agentUrl, agentPhotoUrl, agentId, inquirySource, linkType}`, `data.{currentAgentFeedbackIds[], noteCount, tourCount, primaryListingId, displayLevel, dataSourceId, displayTimeZone, insightCreationPermission, sectionPreviewText, showDisclaimer, isBlockedFromTouring}`, `data.addressInfo.{isFMLS, street, city, state, zip, countryCode}`.

### `/walkScore`

Get walkScore data.

- `property_id` (required): The propertyId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `13543215`
- `listing_id` (required): The listingId can be obtained in two ways: either from the Property Search (/search) endpoint, or by passing a property URL to the Property Details (/basicDetails) endpoint. e.g. `207197529`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `data.walkScoreData.walkScore.{value, link, shortDescription, description, color}`, `data.walkScoreData.bikeScore.{value, link}`, `data.walkScoreData.transitScore.{value, link}`.

## Market & Region Data

### `/housingMarketTrends`

Time-series housing market trends for a ZIP, city, county, neighborhood, or region_id. Returns: - Median Sale Price - # Homes Sold - Days on Market + Sale-to-List, Above-list, Price Drops For US-national figures use /usHousingMarketTrends instead.

- `location` (required): Free-form location string. Accepts: - ZIP code — 27522 - City — Cary, NC - County or neighborhood - A direct region_id in the form 4_10960 The backend resolves free-text inputs via Redfin's autocomplete. e.g. `27522`
- `propertyType`: one of `All`, `Houses`, `Condos`, `Townhouses`. Filter the trend series by property type. Default: All

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `regionType`, `regionId`, `regionName`, `propertyType`, `sections[].{section, regionName, metricLabels[]}`, `sections[].metrics[].{label, value, aggregateData[]}`.

### `/usHousingMarketTrends`

US-national housing market trends. The backend hard-codes the US national region — no location param needed. Returns three blocks: - Overview — Median Sale Price, # Homes Sold, Mortgage Rate - Supply — # Homes for Sale, Newly Listed, Days on Market, Months of Supply - Demand — Above-list, Price Drops, Sale-to-List For...

- `propertyType`: one of `All`, `Houses`, `Condos`, `Townhouses`. Filter the national trend series by property type. Default: All

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `regionName`, `propertyType`, `sections[].{section, metricLabels[]}`, `sections[].metrics[].{label, value, description, aggregateData[]}`, `sections[].topRegions.{title, regions[]}`.

### `/marketHotness`

How hot is the market in this region? Returns the Redfin Compete Score plus a nearby-ZIP comparison block.

- `location` (required): Free-form location string. Accepts: - ZIP code — 27522 - City — Cary, NC - County or neighborhood - A direct region_id in the form 4_10960 The backend resolves free-text inputs via Redfin's autocomplete. e.g. `27522`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `regionType`, `regionId`, `regionName`, `competeScoreError`, `nearbyCompeteScoresError`, `competeScore.scoreAggs[].{hhSaleToList, hhDom, score, saleToList, dom, lookBack}`, `nearbyCompeteScores.regionTypeName`, `nearbyCompeteScores.nearbyCompeteScores[].{regionName, regionUrl}`, `nearbyCompeteScores.nearbyCompeteScores[].scoreAggs.{hhSaleToList, hhDom, score, saleToList, dom, lookBack}`.

### `/schools`

Schools serving the region — Elementary, Middle, and High — with GreatSchools ratings.

- `location` (required): Free-form location string. Accepts: - ZIP code — 27522 - City — Cary, NC - County or neighborhood - A direct region_id in the form 4_10960 The backend resolves free-text inputs via Redfin's autocomplete. e.g. `27522`

Answer fields seen in live calls (11 Dec 2026), first 70 of 107: `status`, `message`, `regionType`, `regionName`, `data.{elementarySchoolCount, middleSchoolCount, highSchoolCount, districtsInRegion[]}`, `data.elementarySchools[].{servesHome, greatSchoolsRating, parentRating, gradeRanges, institutionType, name, greatSchoolOverviewUrl, id, numberOfStudents, fullAddress, numReviews, studentToTeacherRatio, elementary, middle, high, lastUpdatedDate, hasMultipleCatchmentAreas}`, `data.elementarySchools[].schoolDistrict.{address, city, zip, latitude, longitude}`, `data.middleSchools[].{servesHome, parentRating, gradeRanges, institutionType, name, greatSchoolOverviewUrl, id, numberOfStudents, fullAddress, numReviews, studentToTeacherRatio, elementary, middle, high, lastUpdatedDate, hasMultipleCatchmentAreas}`, `data.middleSchools[].schoolDistrict.{address, city, zip, latitude, longitude}`, `data.highSchools[].{servesHome, greatSchoolsRating, parentRating, gradeRanges, institutionType, name, greatSchoolOverviewUrl, id, numberOfStudents, fullAddress, numReviews, studentToTeacherRatio, middle, high}`, `data.highSchools[].schoolDistrict.{address, city, zip, latitude, longitude}`.

Full field list: `references/fields/redfin.md`.

### `/climateRisk`

Climate risk for the region from First Street Foundation: Flood, Fire, Wind, and Heat factors.

- `location` (required): Free-form location string. Accepts: - ZIP code — 27522 - City — Cary, NC - County or neighborhood - A direct region_id in the form 4_10960 The backend resolves free-text inputs via Redfin's autocomplete. e.g. `27522`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `regionType`, `regionId`, `regionName`, `data.{fsid, county}`, `data.flood.{link, score, scoreText, regionalRiskChange, nationalRiskChange, propertiesAtRisk, propertiesAffected, percentagePropertiesAtRisk, percentagePropertiesAffected, totalProperties}`, `data.fire.{link, score, scoreText, propertiesAtRisk, percentagePropertiesAtRisk, totalProperties}`, `data.heat.{link, score, scoreText, hotTemperature, hotDaysPercentChange, hotDaysToday, hotDaysFuture, coolingEnergyPercentChange, propertiesAtRisk, percentagePropertiesAtRisk, propertiesAtRiskLevel, totalProperties}`, `data.wind.{link, score, scoreText, greatestWindRisk, propertiesAtRisk, percentagePropertiesAtRisk, propertiesAtRiskLevel, windGustToday, windGustFuture, totalProperties}`.

### `/recentlySold`

Recently sold homes in the region.

- `location` (required): Free-form location string. Accepts: - ZIP code — 27522 - City — Cary, NC - County or neighborhood - A direct region_id in the form 4_10960 The backend resolves free-text inputs via Redfin's autocomplete. e.g. `27522`
- `count`: How many recently-sold homes to return. Default: 24. Min: 1. Max: 350. e.g. `24`

Answer fields seen in live calls (11 Dec 2026): `status`, `message`, `regionType`, `regionId`, `regionName`, `searchUrl`, `dataSourceNames.102`, `homes.homes[].mlsId.{label, value}`, `homes.homes[].{showMlsId, showDatasourceLogo, hideSalePrice, beds, baths, fullBaths, stories, city, state, zip, countryCode, showAddressOnMap, staticMapUrl, soldDate, searchStatus, propertyType, listingType, propertyId, listingId, dataSourceId, isEarlyAccess, marketId, timeZone, primaryPhotoDisplayLevel, numPictures, additionalPhotosInfo[], url, sashes[], hasInteractiveFloorplan, newConstructionCommunityInfo, isRedfin, listingRemarks}`, `homes.homes[].price.{value, level}`, `homes.homes[].listPrice.{value, level}`, `homes.homes[].sqFt.{value, level}`, `homes.homes[].pricePerSqFt.{value, level}`, `homes.homes[].latLong.{value, level}`, `homes.homes[].streetLine.{value, level}`, `homes.homes[].unitNumber.level`, `homes.homes[].postalCode.{value, level}`, `homes.homes[].dom.{value, level}`, `homes.homes[].timeOnRedfin.level`, `homes.homes[].photos.{value, level}`, `homes.{dataSources[], buildings}`.
