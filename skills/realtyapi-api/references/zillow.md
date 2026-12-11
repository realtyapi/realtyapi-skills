# Zillow (`zillow.realtyapi.io`)

Data from zillow.com. Region: United States. 42 endpoints, all `GET`.

**Needs a monthly RealtyAPI plan.** Free-tier keys get HTTP 402 here; use a free site for the same job when the user has no plan.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py zillow <path> name=value ...` (from the realtyapi-api skill folder).

## Property Info - Advanced

### `/pro/byaddress` By Property Address

The API will find its ZPID from the property address at the backend with 100% accuracy, then get you the property details..

- `propertyaddress` (required): e.g. `1875 AVONDALE Circle, Jacksonville, FL 32205`

Answer fields seen in live calls (11 Dec 2026), first 70 of 595: `propertyDetails.{zpid, city, state, homeStatus, bedrooms, bathrooms, price, yearBuilt, county, building, homeType, currency, monthlyHoaFee, livingArea, zestimate, zestimateLowPercent, zestimateHighPercent, rentZestimate, restimateLowPercent, restimateHighPercent, description, pageViewCount, favoriteCount, daysOnZillow, latitude, longitude, propertyTaxRate, lotSize, datePostedString, annualHomeownersInsurance, lastSoldPrice}`, `propertyDetails.address.{city, state, neighborhood, community}`, `propertyDetails.attributionInfo.{agentName, lastUpdated}`, `propertyDetails.resoFacts.{bathrooms, bedrooms, cooling[], furnished, heating[], homeType, lotSize, livingArea, parcelNumber, pricePerSquareFoot, propertySubType[], rooms[], taxAnnualAmount, taxAssessedValue, utilities[], view[], yearBuilt, zoning}`, `propertyDetails.schools[].{distance, name, rating, level, grades, size, totalCount}`, `propertyDetails.priceHistory[].{date, price, time, pricePerSquareFoot, event}`, `propertyDetails.taxHistory[].{time, taxPaid, value}`.

Full field list: `references/fields/zillow.md`.

### `/pro/byzpid`

You can find the ZPID in the Zillow url. If you can't find your ZPID, then use /byaddress endpoint. It works exactly the same.

- `zpid` (required): e.g. `44471319`

Answer fields seen in live calls (11 Dec 2026), first 70 of 603: `propertyDetails.{zpid, city, state, homeStatus, bedrooms, bathrooms, price, yearBuilt, county, building, homeType, currency, monthlyHoaFee, livingArea, zestimate, zestimateLowPercent, zestimateHighPercent, rentZestimate, restimateLowPercent, restimateHighPercent, description, pageViewCount, favoriteCount, daysOnZillow, latitude, longitude, propertyTaxRate, lotSize, datePostedString, annualHomeownersInsurance, lastSoldPrice}`, `propertyDetails.address.{city, state, neighborhood, community}`, `propertyDetails.attributionInfo.{agentName, lastUpdated}`, `propertyDetails.resoFacts.{bathrooms, bedrooms, cooling[], furnished, heating[], homeType, lotSize, livingArea, parcelNumber, pricePerSquareFoot, propertySubType[], taxAnnualAmount, taxAssessedValue, utilities[], view[], yearBuilt, zoning}`, `propertyDetails.resoFacts.rooms[].area`, `propertyDetails.schools[].{distance, name, rating, level, grades, size, totalCount}`, `propertyDetails.priceHistory[].{date, price, time, pricePerSquareFoot, event}`, `propertyDetails.taxHistory[].{time, taxPaid, value}`.

Full field list: `references/fields/zillow.md`.

### `/pro/byurl` By Zillow URL

Get details by a Zillow URL.

- `url` (required): For URLs with ZPIDs only. If it's an apartment (the URL contains /b/ or /apartment/), please use this endpoint instead: Apartment Details Endpoint. e.g. `https://www.zillow.com/homedetails/2762-Downing-St-Jacksonville-FL-32205/44471319_zpid/`

Answer fields seen in live calls (11 Dec 2026), first 70 of 603: `propertyDetails.{zpid, city, state, homeStatus, bedrooms, bathrooms, price, yearBuilt, county, building, homeType, currency, monthlyHoaFee, livingArea, zestimate, zestimateLowPercent, zestimateHighPercent, rentZestimate, restimateLowPercent, restimateHighPercent, description, pageViewCount, favoriteCount, daysOnZillow, latitude, longitude, propertyTaxRate, lotSize, datePostedString, annualHomeownersInsurance, lastSoldPrice}`, `propertyDetails.address.{city, state, neighborhood, community}`, `propertyDetails.attributionInfo.{agentName, lastUpdated}`, `propertyDetails.resoFacts.{bathrooms, bedrooms, cooling[], furnished, heating[], homeType, lotSize, livingArea, parcelNumber, pricePerSquareFoot, propertySubType[], taxAnnualAmount, taxAssessedValue, utilities[], view[], yearBuilt, zoning}`, `propertyDetails.resoFacts.rooms[].area`, `propertyDetails.schools[].{distance, name, rating, level, grades, size, totalCount}`, `propertyDetails.priceHistory[].{date, price, time, pricePerSquareFoot, event}`, `propertyDetails.taxHistory[].{time, taxPaid, value}`.

Full field list: `references/fields/zillow.md`.

## Property Info - Minimal

### `/byaddress` By Property Address

Minimalistic and trimmed version of the /pro/byaddress endpoint for easier navigation.

- `propertyaddress` (required): e.g. `1875 AVONDALE Circle, Jacksonville, FL 32205`

Answer fields seen in live calls (11 Dec 2026): `message`, `Source`, `zestimate`, `Bedrooms`, `Bathrooms`, `Area(sqft)`, `PropertyZPID`, `Price`, `yearBuilt`, `daysOnZillow`, `PropertyZillowURL`, `PropertyAddress.{streetAddress, city, state, zipcode, neighborhood, community, subdivision}`.

### `/byzpid`

You can find the ZPID in the Zillow URL. Minimalistic and trimmed version of the /pro/zpid endpoint for easier navigation.

- `zpid` (required): e.g. `44471319`

Answer fields seen in live calls (11 Dec 2026): `message`, `Source`, `zestimate`, `Bedrooms`, `Bathrooms`, `Area(sqft)`, `PropertyZPID`, `Price`, `yearBuilt`, `daysOnZillow`, `PropertyZillowURL`, `PropertyAddress.{streetAddress, city, state, zipcode, neighborhood, community, subdivision}`.

### `/byurl` By Zillow URL

Put any property url from Zillow to get details. Minimalistic and trimmed version of the /pro/byurl endpoint for easier navigation.

- `url`: For URLs with ZPIDs only. If it's an apartment (the URL contains /b/ or /apartment/), please use this endpoint instead: Apartment Details Endpoint. e.g. `https://www.zillow.com/homedetails/2762-Downing-St-Jacksonville-FL-32205/44471319_zpid/`

Answer fields seen in live calls (11 Dec 2026): `message`, `Source`, `zestimate`, `Bedrooms`, `Bathrooms`, `Area(sqft)`, `PropertyZPID`, `Price`, `yearBuilt`, `daysOnZillow`, `PropertyZillowURL`, `PropertyAddress.{streetAddress, city, state, zipcode, neighborhood, community, subdivision}`.

## Search Zillow

### `/autocomplete`

Provides Zillow search box autocomplete data.

- `query` (required): e.g. `649 Keller St, Bay St Louis, MS 39520`

Answer fields seen in live calls (11 Dec 2026): `results[].{display, resultType}`, `results[].metaData.{addressType, streetNumber, streetName, city, state, country, zipCode, zpid, lat, lng, maloneId}`, `source`.

### `/search/byaddress`

Full Zillow search and filter endpoint. Every search filters you see on Zillow website, is available in this endpoint.

- `location` (required): Enter an address, neighborhood, city, or ZIP code. For Multi-inputs upto 5 (separate with a semicolon): New York, NY; Seattle, WA; 78006. e.g. `New York, NY`
- `page`: Zillow provides 1000 results on each search. This endpoint returns 200 results per call. So the maximum page number could be 5. - To collect all the data: Narrow down your search into smaller areas. (Search by zip code,. e.g. `1`
- `sortOrder`: one of `Homes_for_you`, `Rental_Priority_Score`, `Price_High_to_Low`, `Price_Low_to_High`, `Newest`, `Bedrooms`, `Bathrooms`, `Square_Feet`, `Lot_Size`, `Year_Built`. Select how you want to sort your search results. - Defaults: - For Sale : Homes_for_you - For Rent : Rental_Priority_Score - Sold : Newest
- `listingStatus` (required): one of `For_Sale`, `For_Rent`, `Sold`. Select which type of property data you want to find
- `listPriceRange`: Possible Inputs: - For Minimum Price: min:5000 - For Maximum Price: max:500000 - For a Price Range: min:5000, max:500000
- `monthlyPayment`: Only used for listingStatus: For_Sale. Possible Inputs: - For Minimum Payment: min:5000 - For Maximum Payment: max:50000 - For a Payment Range: min:5000, max:50000
- `downPayment`: Only used for listingStatus: For_Sale. Input a down payment (dollars). Example: 15000. For No Down Payment, do not input anything
- `bed_min`: one of `No_Min`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the minimum number of bedrooms that should be present on the listings. For an exact match, use bed_min and bed_max equal. For example, to see properties with 3 bedrooms: bed_min=3, bed_max=3
- `bed_max`: one of `No_Max`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the maximum number of bedrooms that could be present on the listings
- `bathrooms`: one of `Any`, `OnePlus`, `OneHalfPlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. Input Mapping Explanation: Any → Any OnePlus → 1+ OneHalfPlus → 1.5+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `homeType`: For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingStatus = For_Rent: - Houses, Apartments/Condos/Co-ops, Townhomes 2. Possible values when. e.g. `Houses, Townhomes, Multi-family, Condos/Co-ops, Lots-Land, Apartments, Manufactured`
- `space`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Rent - Possible values: Entire Place, Room
- `maxHOA`: one of `Any`, `No_HOA_Fee`, `50_dollars_month`, `100_dollars_month`, `200_dollars_month`, `300_dollars_month`, `400_dollars_month`, `500_dollars_month`, `600_dollars_month`, `700_dollars_month`, `800_dollars_month`, `900_dollars_month`, `1000_dollars_month`. Only used for listingStatus: For_Sale or Sold
- `incIncompleteHOA`: Include homes with incomplete HOA data. Only used for listingStatus: For_Sale or Sold
- `listingType`: one of `Any`, `By_Agent`, `By_Owner_and_Other`. Only used for listingStatus: For_Sale. Default: Any. Keep it Any to select all types
- `listingTypeOptions`: Only used for listingStatus: For_Sale. For multiple inputs, separate them with a comma or keep it empty for all types selected. - All possible values: - Owner Posted, Agent listed, New Construction, Fore-closures,. e.g. `Agent listed,New Construction,Fore-closures,Auctions`
- `propertyStatus`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Sale - Possible values: Coming soon, Accepting backup offers, Pending & under contract
- `tours`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Rent: - Must have 3D Tour 2. Possible values when listingStatus = For_Sale: - Must
- `parkingSpots`: one of `Any`, `OnePlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. - Only used for listingStatus = For_Sale or Sold - Where: Any → Any OnePlus → 1+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `haveGarage`: - Only used for listingStatus = For_Sale or Sold
- `move_in_date`: Only used for listingStatus = For_Rent
- `hideNoDateListings`: Hide listings with no move-in date provided. Only used: For_Rent
- `squareFeetRange`: Possible Inputs: - For Minimum Square Feet: min:500 - For Maximum Square Feet: max:5000 - For a Square Feet Range: min:500, max:5000
- `lotSizeRange`: Values should be in square feet. For acre-sqft calculation: 1 acre = 43560 sqft 1. Possible Inputs: - For Minimum Lot Size: min:1000 - For Maximum Lot Size: max:7500 - For a Lot Size Range: min:1000, max:7500
- `yearBuiltRange`: Possible Inputs: - For Minimum Year Built: min:2011 - For Maximum Year Built: max:2024 - For a Year Built Range: min:2011, max:2024
- `mustHaveBasement`: one of `No`, `Yes_Finished`, `Yes_Unfinished`, `Yes_Both`
- `singleStoryOnly`
- `hide55plusComm`: Senior Living: Hide 55+ communities - Only used for listingStatus = For_Sale or Sold
- `pets`: For multiple inputs, separate them with a comma. - Only used for listingStatus = For_Rent - Possible values: Allow large dogs, Allow small dogs, Allow cats
- `otherAmenities`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Sale or Sold: - Must have A/C, Must have pool, Waterfront 2. Possible values when
- `view`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Possible values: City, Mountain, Park, Water
- `daysOnZillow`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = For_Sale or Rent
- `soldInLast`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = Sold
- `keywords`: MLS #, yard, fireplace, horses, etc

Answer fields seen in live calls (11 Dec 2026), first 70 of 92: `message`, `source`, `resultsCount.{totalMatchingCount, ungroupedResultCount, scrapeable_count}`, `pagesInfo.{totalPages, currentPage, resultsPerPage}`, `searchResults[].property.{zpid, isFeatured, isShowcaseListing, propertyHasLasViolation, currency, country, listingDateTimeOnZillow, bestGuessTimeZone, isUnmappable, bathrooms, bedrooms, livingArea, yearBuilt, propertyType, daysOnZillow, isPreforeclosureAuction, estimates, region, ssid, hasFloorPlan, lastSoldDate, price, title, groupType, matchingHomeCount, listingStatus, minPrice, maxPrice, unitsGroup[]}`, `searchResults[].property.location.{latitude, longitude}`, `searchResults[].property.address.{streetAddress, zipcode, city, state}`, `searchResults[].property.media.{propertyPhotoLinks, thirdPartyPhotoLinks, hasVRModel, hasVideos, hasIMX, hasApprovedThirdPartyVirtualTour, allPropertyPhotos}`, `searchResults[].property.mapDotTag.name`, `searchResults[].property.rental.{areApplicationsAccepted, hasVirtualTour}`, `searchResults[].property.lotSizeWithUnit.{lotSize, lotSizeUnit}`, `searchResults[].property.listing.{listingStatus, marketingStatus, listingSubType}`, `searchResults[].property.price.{value, pricePerSquareFoot}`, `searchResults[].property.zillowOwnedProperty.isZillowOwned`, `searchResults[].property.taxAssessment.{taxAssessedValue, taxAssessmentYear}`, `searchResults[].property.hdpView.{listingStatus, price, hdpUrl}`, `searchResults[].property.propertyDisplayRules.agent`, `searchResults[].resultType`, `searchResults[].property.estimates.{zestimate, rentZestimate}`.

Full field list: `references/fields/zillow.md`.

### `/search/byurl`

Search Zillow, use any filters. Then copy the url, and put it here to get data.

- `url` (required): e.g. `https://www.zillow.com/jacksonville-fl/?searchQueryState=%7B%22pagination%22%3A%7B%7D%2C%22usersSearchTerm%22%3A%22Ja...`
- `page` (required): e.g. `1`

Answer fields seen in live calls (11 Dec 2026), first 70 of 87: `message`, `total_results`, `resultsPerPage`, `totalPages`, `currentPage`, `listResultsTitle`, `paginated_url`, `Results[].{zpid, rawHomeStatusCd, marketingStatusSimplifiedCd, imgSrc, hasImage, detailUrl, statusType, statusText, countryCurrency, price, unformattedPrice, address, addressStreet, addressCity, addressState, addressZipcode, isUndisclosedAddress, shouldShowRequestOnPrice, beds, baths, area, isZillowOwned, flexFieldText, contentType, isUserConfirmedClaim, pgapt, sgapt, shouldShowZestimateAsPrice, has3DModel, hasVideo, list, relaxed, hasOpenHouse, openHouseStartDate, openHouseEndDate, openHouseDescription, isPaidBuilderNewConstruction}`, `Results[].latLong.{latitude, longitude}`, `Results[].hdpData.homeInfo.{zpid, streetAddress, zipcode, city, state, latitude, longitude, price, bathrooms, bedrooms, livingArea, homeType, homeStatus, daysOnZillow, isFeatured, shouldHighlight, rentZestimate, listing_sub_type, openHouse, isUnmappable, currency, taxAssessedValue}`, `Results[].carouselPhotosComposable.{communityPhotoData, isStaticUrls}`.

Full field list: `references/fields/zillow.md`.

### `/search/bymls`

MLS Search Endpoint on Zillow.

- `mlsid` (required): Enter an MLS ID (ex. S1710866). e.g. `S1710866`
- `listingStatus`: one of `For_Sale`, `For_Rent`, `Sold`
- `homeType`: For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingStatus = For_Rent: - Houses, Apartments/Condos/Co-ops, Townhomes 2. Possible values when. e.g. `Houses, Townhomes, Multi-family, Condos/Co-ops, Lots-Land, Apartments, Manufactured`
- `listingType`: one of `By_Agent`, `By_Owner_and_Other`. Only used for listingStatus: For_Sale. Default: By_Agent
- `listingTypeOptions`: Only used for listingStatus: For_Sale. For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingType = By_Agent: - Agent listed, New Construction,. e.g. `Agent listed,New Construction,Fore-closures,Auctions`

### `/search/bypolygon`

Search on Zillow by polygon input.

- `polygon` (required): Enter polygon ordinates:. e.g. `40.855234480429694 -74.17845832952554, 40.855234480429694 -74.19555443455033, 40.839398873832685 -74.24344650496268, ...`
- `page`: Zillow provides 1000 results on each search. This endpoint returns 200 results per call. So the maximum page number could be 5. - To collect all the data: Narrow down your search into smaller areas. (Search by zip code,. e.g. `1`
- `sortOrder`: one of `Homes_for_you`, `Rental_Priority_Score`, `Price_High_to_Low`, `Price_Low_to_High`, `Newest`, `Bedrooms`, `Bathrooms`, `Square_Feet`, `Lot_Size`, `Year_Built`. Select how you want to sort your search results. - Defaults: - For Sale : Homes_for_you - For Rent : Rental_Priority_Score - Sold : Newest
- `listingStatus` (required): one of `For_Sale`, `For_Rent`, `Sold`. Select which type of property data you want to find
- `listPriceRange`: Possible Inputs: - For Minimum Price: min:5000 - For Maximum Price: max:500000 - For a Price Range: min:5000, max:500000
- `monthlyPayment`: Only used for listingStatus: For_Sale. Possible Inputs: - For Minimum Payment: min:5000 - For Maximum Payment: max:50000 - For a Payment Range: min:5000, max:50000
- `downPayment`: Only used for listingStatus: For_Sale. Input a down payment (dollars). Example: 15000. For No Down Payment, do not input anything
- `bed_min`: one of `No_Min`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the minimum number of bedrooms that should be present on the listings. For an exact match, use bed_min and bed_max equal. For example, to see properties with 3 bedrooms: bed_min=3, bed_max=3
- `bed_max`: one of `No_Max`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the maximum number of bedrooms that could be present on the listings
- `bathrooms`: one of `Any`, `OnePlus`, `OneHalfPlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. Input Mapping Explanation: Any → Any OnePlus → 1+ OneHalfPlus → 1.5+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `homeType`: For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingStatus = For_Rent: - Houses, Apartments/Condos/Co-ops, Townhomes 2. Possible values when. e.g. `Houses, Townhomes, Multi-family, Condos/Co-ops, Lots-Land, Apartments, Manufactured`
- `space`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Rent - Possible values: Entire Place, Room
- `maxHOA`: one of `Any`, `No_HOA_Fee`, `50_dollars_month`, `100_dollars_month`, `200_dollars_month`, `300_dollars_month`, `400_dollars_month`, `500_dollars_month`, `600_dollars_month`, `700_dollars_month`, `800_dollars_month`, `900_dollars_month`, `1000_dollars_month`. Only used for listingStatus: For_Sale or Sold
- `incIncompleteHOA`: Include homes with incomplete HOA data. Only used for listingStatus: For_Sale or Sold
- `listingType`: one of `By_Agent`, `By_Owner_and_Other`. Only used for listingStatus: For_Sale. Default: By_Agent
- `listingTypeOptions`: Only used for listingStatus: For_Sale. For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingType = By_Agent: - Agent listed, New Construction,. e.g. `Agent listed,New Construction,Fore-closures,Auctions`
- `propertyStatus`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Sale - Possible values: Coming soon, Accepting backup offers, Pending & under contract
- `tours`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Rent: - Must have 3D Tour 2. Possible values when listingStatus = For_Sale: - Must
- `parkingSpots`: one of `Any`, `OnePlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. - Only used for listingStatus = For_Sale or Sold - Where: Any → Any OnePlus → 1+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `haveGarage`: - Only used for listingStatus = For_Sale or Sold
- `move_in_date`: Only used for listingStatus = For_Rent
- `hideNoDateListings`: Hide listings with no move-in date provided. Only used: For_Rent
- `squareFeetRange`: Possible Inputs: - For Minimum Square Feet: min:500 - For Maximum Square Feet: max:5000 - For a Square Feet Range: min:500, max:5000
- `lotSizeRange`: Values should be in square feet. For acre-sqft calculation: 1 acre = 43560 sqft 1. Possible Inputs: - For Minimum Lot Size: min:1000 - For Maximum Lot Size: max:7500 - For a Lot Size Range: min:1000, max:7500
- `yearBuiltRange`: Possible Inputs: - For Minimum Year Built: min:2011 - For Maximum Year Built: max:2024 - For a Year Built Range: min:2011, max:2024
- `mustHaveBasement`: one of `No`, `Yes_Finished`, `Yes_Unfinished`, `Yes_Both`
- `singleStoryOnly`
- `hide55plusComm`: Senior Living: Hide 55+ communities - Only used for listingStatus = For_Sale or Sold
- `pets`: For multiple inputs, separate them with a comma. - Only used for listingStatus = For_Rent - Possible values: Allow large dogs, Allow small dogs, Allow cats
- `soldInLast`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = Sold
- `otherAmenities`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Sale or Sold: - Must have A/C, Must have pool, Waterfront 2. Possible values when
- `view`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Possible values: City, Mountain, Park, Water
- `daysOnZillow`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = For_Sale or Rent
- `keywords`: MLS #, yard, fireplace, horses, etc

### `/search/bycoordinates`

Search on Zillow by coordinates input.

- `latitude` (required): Enter latitude, longitude, and radius to make a circle search. e.g. `40.599283`
- `longitude` (required): e.g. `-74.129194`
- `radius` (required): e.g. `0.5`
- `page`: Zillow provides 1000 results on each search. This endpoint returns 200 results per call. So the maximum page number could be 5. - To collect all the data: Narrow down your search into smaller areas. (Search by zip code,. e.g. `1`
- `sortOrder`: one of `Homes_for_you`, `Rental_Priority_Score`, `Price_High_to_Low`, `Price_Low_to_High`, `Newest`, `Bedrooms`, `Bathrooms`, `Square_Feet`, `Lot_Size`, `Year_Built`. Select how you want to sort your search results. - Defaults: - For Sale : Homes_for_you - For Rent : Rental_Priority_Score - Sold : Newest
- `listingStatus` (required): one of `For_Sale`, `For_Rent`, `Sold`. Select which type of property data you want to find
- `listPriceRange`: Possible Inputs: - For Minimum Price: min:5000 - For Maximum Price: max:500000 - For a Price Range: min:5000, max:500000
- `monthlyPayment`: Only used for listingStatus: For_Sale. Possible Inputs: - For Minimum Payment: min:5000 - For Maximum Payment: max:50000 - For a Payment Range: min:5000, max:50000
- `downPayment`: Only used for listingStatus: For_Sale. Input a down payment (dollars). Example: 15000. For No Down Payment, do not input anything
- `bed_min`: one of `No_Min`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the minimum number of bedrooms that should be present on the listings. For an exact match, use bed_min and bed_max equal. For example, to see properties with 3 bedrooms: bed_min=3, bed_max=3
- `bed_max`: one of `No_Max`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the maximum number of bedrooms that could be present on the listings
- `bathrooms`: one of `Any`, `OnePlus`, `OneHalfPlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. Input Mapping Explanation: Any → Any OnePlus → 1+ OneHalfPlus → 1.5+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `homeType`: For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingStatus = For_Rent: - Houses, Apartments/Condos/Co-ops, Townhomes 2. Possible values when. e.g. `Houses, Townhomes, Multi-family, Condos/Co-ops, Lots-Land, Apartments, Manufactured`
- `space`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Rent - Possible values: Entire Place, Room
- `maxHOA`: one of `Any`, `No_HOA_Fee`, `50_dollars_month`, `100_dollars_month`, `200_dollars_month`, `300_dollars_month`, `400_dollars_month`, `500_dollars_month`, `600_dollars_month`, `700_dollars_month`, `800_dollars_month`, `900_dollars_month`, `1000_dollars_month`. Only used for listingStatus: For_Sale or Sold
- `incIncompleteHOA`: Include homes with incomplete HOA data. Only used for listingStatus: For_Sale or Sold
- `listingType`: one of `By_Agent`, `By_Owner_and_Other`. Only used for listingStatus: For_Sale. Default: By_Agent
- `listingTypeOptions`: Only used for listingStatus: For_Sale. For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingType = By_Agent: - Agent listed, New Construction,. e.g. `Agent listed,New Construction,Fore-closures,Auctions`
- `propertyStatus`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Sale - Possible values: Coming soon, Accepting backup offers, Pending & under contract
- `tours`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Rent: - Must have 3D Tour 2. Possible values when listingStatus = For_Sale: - Must
- `parkingSpots`: one of `Any`, `OnePlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. - Only used for listingStatus = For_Sale or Sold - Where: Any → Any OnePlus → 1+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `haveGarage`: - Only used for listingStatus = For_Sale or Sold
- `move_in_date`: Only used for listingStatus = For_Rent
- `hideNoDateListings`: Hide listings with no move-in date provided. Only used: For_Rent
- `squareFeetRange`: Possible Inputs: - For Minimum Square Feet: min:500 - For Maximum Square Feet: max:5000 - For a Square Feet Range: min:500, max:5000
- `lotSizeRange`: Values should be in square feet. For acre-sqft calculation: 1 acre = 43560 sqft 1. Possible Inputs: - For Minimum Lot Size: min:1000 - For Maximum Lot Size: max:7500 - For a Lot Size Range: min:1000, max:7500
- `yearBuiltRange`: Possible Inputs: - For Minimum Year Built: min:2011 - For Maximum Year Built: max:2024 - For a Year Built Range: min:2011, max:2024
- `mustHaveBasement`: one of `No`, `Yes_Finished`, `Yes_Unfinished`, `Yes_Both`
- `singleStoryOnly`
- `hide55plusComm`: Senior Living: Hide 55+ communities - Only used for listingStatus = For_Sale or Sold
- `pets`: For multiple inputs, separate them with a comma. - Only used for listingStatus = For_Rent - Possible values: Allow large dogs, Allow small dogs, Allow cats
- `otherAmenities`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Sale or Sold: - Must have A/C, Must have pool, Waterfront 2. Possible values when
- `view`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Possible values: City, Mountain, Park, Water
- `daysOnZillow`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = For_Sale or Rent
- `soldInLast`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = Sold
- `keywords`: MLS #, yard, fireplace, horses, etc

### `/search/bymapbounds`

Search on Zillow by mapbounds input.

- `eastLongitude` (required): e.g. `-81.3709966319857`
- `northLatitude` (required): e.g. `28.545572508476443`
- `southLatitude` (required): e.g. `28.53109949152356`
- `westLongitude` (required): e.g. `-81.38747136801429`
- `page`: Zillow provides 1000 results on each search. This endpoint returns 200 results per call. So the maximum page number could be 5. - To collect all the data: Narrow down your search into smaller areas. (Search by zip code,. e.g. `1`
- `sortOrder`: one of `Homes_for_you`, `Rental_Priority_Score`, `Price_High_to_Low`, `Price_Low_to_High`, `Newest`, `Bedrooms`, `Bathrooms`, `Square_Feet`, `Lot_Size`, `Year_Built`. Select how you want to sort your search results. - Defaults: - For Sale : Homes_for_you - For Rent : Rental_Priority_Score - Sold : Newest
- `listingStatus` (required): one of `For_Sale`, `For_Rent`, `Sold`. Select which type of property data you want to find
- `listPriceRange`: Possible Inputs: - For Minimum Price: min:5000 - For Maximum Price: max:500000 - For a Price Range: min:5000, max:500000
- `monthlyPayment`: Only used for listingStatus: For_Sale. Possible Inputs: - For Minimum Payment: min:5000 - For Maximum Payment: max:50000 - For a Payment Range: min:5000, max:50000
- `downPayment`: Only used for listingStatus: For_Sale. Input a down payment (dollars). Example: 15000. For No Down Payment, do not input anything
- `bed_min`: one of `No_Min`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the minimum number of bedrooms that should be present on the listings. For an exact match, use bed_min and bed_max equal. For example, to see properties with 3 bedrooms: bed_min=3, bed_max=3
- `bed_max`: one of `No_Max`, `Studio`, `1`, `2`, `3`, `4`, `5`. Input the maximum number of bedrooms that could be present on the listings
- `bathrooms`: one of `Any`, `OnePlus`, `OneHalfPlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. Input Mapping Explanation: Any → Any OnePlus → 1+ OneHalfPlus → 1.5+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `homeType`: For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingStatus = For_Rent: - Houses, Apartments/Condos/Co-ops, Townhomes 2. Possible values when. e.g. `Houses, Townhomes, Multi-family, Condos/Co-ops, Lots-Land, Apartments, Manufactured`
- `space`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Rent - Possible values: Entire Place, Room
- `maxHOA`: one of `Any`, `No_HOA_Fee`, `50_dollars_month`, `100_dollars_month`, `200_dollars_month`, `300_dollars_month`, `400_dollars_month`, `500_dollars_month`, `600_dollars_month`, `700_dollars_month`, `800_dollars_month`, `900_dollars_month`, `1000_dollars_month`. Only used for listingStatus: For_Sale or Sold
- `incIncompleteHOA`: Include homes with incomplete HOA data. Only used for listingStatus: For_Sale or Sold
- `listingTypeOptions`: Only used for listingStatus: For_Sale. For multiple inputs, separate them with a comma or keep it empty for all types selected. 1. Possible values when listingType = By_Agent: - Agent listed, New Construction,. e.g. `Agent listed,New Construction,Fore-closures,Auctions`
- `propertyStatus`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Only used for listingStatus = For_Sale - Possible values: Coming soon, Accepting backup offers, Pending & under contract
- `tours`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Rent: - Must have 3D Tour 2. Possible values when listingStatus = For_Sale: - Must
- `parkingSpots`: one of `Any`, `OnePlus`, `TwoPlus`, `ThreePlus`, `FourPlus`. - Only used for listingStatus = For_Sale or Sold - Where: Any → Any OnePlus → 1+ TwoPlus → 2+ ThreePlus → 3+ FourPlus → 4+
- `move_in_date`: Only used for listingStatus = For_Rent
- `hideNoDateListings`: Hide listings with no move-in date provided. Only used: For_Rent
- `squareFeetRange`: Possible Inputs: - For Minimum Square Feet: min:500 - For Maximum Square Feet: max:5000 - For a Square Feet Range: min:500, max:5000
- `lotSizeRange`: Values should be in square feet. For acre-sqft calculation: 1 acre = 43560 sqft 1. Possible Inputs: - For Minimum Lot Size: min:1000 - For Maximum Lot Size: max:7500 - For a Lot Size Range: min:1000, max:7500
- `yearBuiltRange`: Possible Inputs: - For Minimum Year Built: min:2011 - For Maximum Year Built: max:2024 - For a Year Built Range: min:2011, max:2024
- `mustHaveBasement`: one of `No`, `Yes_Finished`, `Yes_Unfinished`, `Yes_Both`
- `singleStoryOnly`
- `hide55plusComm`: Senior Living: Hide 55+ communities - Only used for listingStatus = For_Sale or Sold
- `otherAmenities`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. 1. Possible values when listingStatus = For_Sale or Sold: - Must have A/C, Must have pool, Waterfront 2. Possible values when
- `view`: For multiple inputs, separate them with a comma. Keeping it empty will NOT select any types. - Possible values: City, Mountain, Park, Water
- `daysOnZillow`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = For_Sale or Rent
- `soldInLast`: one of `Any`, `1_day`, `7_days`, `14_days`, `30_days`, `90_days`, `6_months`, `12_months`, `24_months`, `36_months`. - Only used for listingStatus = Sold
- `keywords`: MLS #, yard, fireplace, horses, etc

### `/search/byaiprompt`

Yes, you can describe the filters you want to use. Zillow's built-in search.

- `ai_search_prompt` (required): This endpoint isn't as accurate as the other search endpoints at identifying filters. If you want accuracy, it's recommended to use the other search endpoints. Example search prompts: - 2+ bedroom homes for sale in New. e.g. `2 bedroom homes for sale in new york`
- `page`: e.g. `1`
- `sortOrder`: one of `Homes_for_you`, `Rental_Priority_Score`, `Price_High_to_Low`, `Price_Low_to_High`, `Newest`, `Bedrooms`, `Bathrooms`, `Square_Feet`, `Lot_Size`, `Year_Built`
- `keywords`: Enter different keywords like MLS #, yard, agent etc

Answer fields seen in live calls (11 Dec 2026), first 70 of 72: `message`, `source`, `resultsCount.{totalMatchingCount, ungroupedResultCount, scrapeable_count}`, `pagesInfo.{totalPages, currentPage, resultsPerPage}`, `searchResults[].property.{zpid, isFeatured, isShowcaseListing, propertyHasLasViolation, currency, country, listingDateTimeOnZillow, bestGuessTimeZone, isUnmappable, bathrooms, bedrooms, livingArea, yearBuilt, propertyType, daysOnZillow, isPreforeclosureAuction, openHouseShowingList[], region, ssid, hasFloorPlan, richMedia[]}`, `searchResults[].property.location.{latitude, longitude}`, `searchResults[].property.address.{streetAddress, zipcode, city, state}`, `searchResults[].property.media.{propertyPhotoLinks, thirdPartyPhotoLinks, hasVRModel, hasVideos, hasIMX, hasApprovedThirdPartyVirtualTour, allPropertyPhotos}`, `searchResults[].property.mapDotTag.name`, `searchResults[].property.rental.{areApplicationsAccepted, hasVirtualTour}`, `searchResults[].property.lotSizeWithUnit.{lotSize, lotSizeUnit}`, `searchResults[].property.listing.{listingStatus, marketingStatus, listingSubType}`, `searchResults[].property.price.{value, pricePerSquareFoot}`, `searchResults[].property.estimates.{zestimate, rentZestimate}`, `searchResults[].property.zillowOwnedProperty.isZillowOwned`, `searchResults[].property.taxAssessment.{taxAssessedValue, taxAssessmentYear}`, `searchResults[].property.hdpView.{listingStatus, price, hdpUrl}`, `searchResults[].property.personalizedResult.{isViewed, userRecommendation}`, `searchResults[].property.propertyDisplayRules.{canShowAddress, canShowOnMap, agent, mls, builder, soldByOffice, listingCategory}`, `searchResults[].resultType`.

Full field list: `references/fields/zillow.md`.

### `/search/offmarket`

Off-market homes (not currently listed) with Zestimates inside a zip code or a lat/lng circle, so one call sweeps an area for valuations and comps. Send zipCode, or latitude + longitude + radius (miles, default 0.5); the circle wins if both are sent. Zillow returns at most one page of 1000 homes (listings plus...

- `zipCode`: Zip code to sweep (the whole zip). Send this OR latitude + longitude. e.g. `90210`
- `latitude`: Centre latitude of a circle search. Use with longitude (+ optional radius). Takes precedence over zipCode. e.g. `43.6455`
- `longitude`: Centre longitude of a circle search. e.g. `-72.3085`
- `radius`: Radius in miles around latitude/longitude. Default 0.5. Keep it small (0.25 to 1): Zillow thins off-market results for large areas, so small circles return far more homes. e.g. `0.5`
- `page`: Page number passed to Zillow. Default 1. Zillow currently returns this search only for page 1 (later pages come back empty), so leave it at 1 and shrink the area instead. e.g. `1`
- `pageSize`: Homes per page requested from Zillow, 1 to 1000 (default 1000). Counts listings and off-market homes together, before the off-market filter. e.g. `1000`
- `includePending`: true to also return homes with a pending sale. e.g. `false`
- `includeClosed`: true to also return homes that recently closed / sold. e.g. `false`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `page`, `pageSize`, `pageResultCount`, `offMarketCount`, `searchResultCounts.{totalMatchingCount, displayResultsCount}`, `searchResultCounts.listingCategoryCounts[].{totalMatching, listingCategory}`, `searchArea.{type, latitude, longitude, radiusMiles, zipCode, regionId}`, `searchArea.boundaries.{eastLongitude, northLatitude, southLatitude, westLongitude}`, `offMarketResults[].{zpid, title, propertyHasLasViolation, currency, country, groupType, listingDateTimeOnZillow, bathrooms, bedrooms, livingArea, yearBuilt, propertyType, daysOnZillow, isPreforeclosureAuction, price, region, hasFloorPlan, highResolutionLink}`, `offMarketResults[].location.{latitude, longitude}`, `offMarketResults[].address.{streetAddress, zipcode, city, state, buildingId}`, `offMarketResults[].rental.{areApplicationsAccepted, isRoomForRent, isBuildToRent, isRentByBed, listPriceIncludesRequiredMonthlyFees, baseRent, hasVirtualTour}`, `offMarketResults[].listing.{listingStatus, marketingStatus, palsId, providerListingID, listingSubType}`, `offMarketResults[].estimates.rentZestimate`, `offMarketResults[].zillowOwnedProperty.isZillowOwned`, `offMarketResults[].personalizedResult.isViewed`, `offMarketResults[].personalizedResult.userRecommendation.isRecommendedForYou`.

## Graphs and Charts (Estimates)

### `/graph_charts` Zestimate History (Home Values)

Get listing price chart data for last TEN(10) years.. - If recent_first = True, Chart data: Current month(first) to previous months(last) - If recent_first = False, Chart data: Previous months(first )to Current month(last)

- `recent_first` (required): one of `True`, `False`
- `which` (required): one of `zestimate_history`
- `byzpid`: e.g. `30907787`
- `byurl`: e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `GraphType`, `RecentFirst`, `DataPoints.{city, state, streetAddress, zipcode}`, `DataPoints.homeValueChartData[].{points[], name}`.

### `/graph_charts` Rent Zestimate History

Get listing price chart data for last TEN(10) years.. - If recent_first = True, Chart data: Current month(first) to previous months(last) - If recent_first = False, Chart data: Previous months(first )to Current month(last)

- `recent_first` (required): one of `True`, `False`
- `byzpid`: e.g. `30907787`
- `byurl`: e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: e.g. `3 W Forest Dr, Rochester, NY 14624`
- `which` (required): one of `rent_zestimate_history`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `GraphType`, `RecentFirst`, `DataPoints.{city, state, streetAddress, zipcode, Current_Rent_Zestimate}`, `DataPoints.homeValueChartData[].{points[], name}`.

### `/graph_charts` Listing Price

Get listing price chart data for last TEN(10) years.. - If recent_first = True, Chart data: Current month(first) to previous months(last) - If recent_first = False, Chart data: Previous months(first )to Current month(last)

- `recent_first` (required): one of `True`, `False`
- `which` (required): one of `listing_price`
- `byzpid`: e.g. `30907787`
- `byurl`: e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `GraphType`, `RecentFirst`, `DataPoints.{city, state, streetAddress, zipcode}`, `DataPoints.homeValueChartData[].{points[], name}`.

### `/graph_charts` Zestimate Percent Change

Get listing price chart data for last TEN(10) years.. - If recent_first = True, Chart data: Current month(first) to previous months(last) - If recent_first = False, Chart data: Previous months(first )to Current month(last)

- `recent_first` (required): one of `True`, `False`
- `which` (required): one of `zestimate_percent_change`
- `byzpid`: e.g. `30907787`
- `byurl`: e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `GraphType`, `RecentFirst`, `DataPoints.{city, state, streetAddress, zipcode}`, `DataPoints.homeValueChartData[].{points[], name}`.

### `/graph_charts` Tax Assessment History

Get listing price chart data for last TEN(10) years.. - If recent_first = True, Chart data: Current month(first) to previous months(last) - If recent_first = False, Chart data: Previous months(first )to Current month(last)

- `recent_first` (required): one of `True`, `False`
- `which` (required): one of `tax_assessment`
- `byzpid`: e.g. `30907787`
- `byurl`: e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `GraphType`, `RecentFirst`, `DataPoints.{city, state, streetAddress, zipcode}`, `DataPoints.homeValueChartData[].{points[], name}`.

### `/graph_charts` Tax Paid History

Get listing price chart data for last TEN(10) years.. - If recent_first = True, Chart data: Current month(first) to previous months(last) - If recent_first = False, Chart data: Previous months(first )to Current month(last)

- `recent_first` (required): one of `True`, `False`
- `which` (required): one of `tax_paid`
- `byzpid`: e.g. `30907787`
- `byurl`: e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `GraphType`, `RecentFirst`, `DataPoints.{city, state, streetAddress, zipcode}`, `DataPoints.homeValueChartData[].{points[], name}`.

## Property Info - Specific

### `/ownerinfo` owner-agent (listedby_info)

Get owner information of a property by zpid/address/url.

- `byzpid`: Enter a property zpid value or you can use byurl or byaddress options below. e.g. `30696332`
- `byurl`: e.g. `https://www.zillow.com/homedetails/220-77th-St-Brooklyn-NY-11209/30696332_zpid/`
- `byaddress`: Use any of the three options(zpid/url/address) to get the output. e.g. `220 77th St, Brooklyn, NY 11209`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `zpid`, `isListedByOwner`, `forSaleOrSold_ListingContact.{listingAgreement, mlsName, agentEmail, agentLicenseNumber, agentName, agentPhoneNumber, attributionTitle, brokerName, brokerPhoneNumber, buyerAgentMemberStateLicense, buyerAgentName, buyerBrokerageName, coAgentLicenseNumber, coAgentName, coAgentNumber, lastChecked, lastUpdated, mlsDisclaimer, mlsId, providerLogo, infoString3, infoString5, infoString10, infoString16, trueStatus}`, `forSaleOrSold_ListingContact.listingOffices[].{associatedOfficeType, officeName}`, `forSaleOrSold_ListingContact.listingAgents[].{associatedAgentType, memberFullName, memberStateLicense}`, `rentalListingContact.{displayName, businessName, phoneNumber, agentBadgeType, photoUrl, reviewsReceivedCount, reviewsUrl, ratingAverage, isBrokerLocalCompliance}`.

### `/comparable_homes`

Get comparable homes nearby a property by zpid/address/url.

- `byzpid`: Enter ZPID. e.g. `44471319`
- `byurl`: e.g. `https://www.zillow.com/homedetails/415-South-St-APT-202-Honolulu-HI-96813/2089316022_zpid/`
- `byaddress`: #### Use any of the three options above, (ZPID/URL/Address). e.g. `1221 Victoria St APT 301, Honolulu, HI 96814`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `zpid`, `comparable_homes[].property.{miniCardPhotos[], price, currency, bedrooms, bathrooms, livingArea, livingAreaValue, livingAreaUnits, livingAreaUnitsShort, lotSize, lotAreaValue, lotAreaUnits, latitude, longitude, zpid, homeStatus, homeType, hdpUrl, hdpTypeDimension, propertyTypeDimension, listingTypeDimension, providerListingID, isShowcaseListing, isPremierBuilder, state, newConstructionType}`, `comparable_homes[].property.listingMetadata.comminglingCategoryIsRulesApplicable`, `comparable_homes[].property.address.{streetAddress, city, state, zipcode}`, `comparable_homes[].property.parentRegion.name`, `comparable_homes[].property.formattedChip.location[]`, `comparable_homes[].property.listing_sub_type.{is_newHome, is_forAuction, is_bankOwned, is_foreclosure, is_FSBO, is_comingSoon, is_FSBA}`, `comparable_homes[].property.attributionInfo.{mlsId, mlsName, providerLogo, agentName, agentPhoneNumber, brokerName, brokerPhoneNumber, trueStatus}`.

### `/similar`

Get similar homes/properties by zpid/address/url/lotid.

- `byzpid`: Enter ZPID. e.g. `44471319`
- `byurl`: e.g. `https://www.zillow.com/homedetails/415-South-St-APT-202-Honolulu-HI-96813/2089316022_zpid/`
- `byaddress`: e.g. `1221 Victoria St APT 301, Honolulu, HI 96814`
- `bylotid`: #### Use any of the Four options above, (byZPID/byURL/byAddress/byLotID) - Lotids are for apartments and buildings. For most of the properties, a ZPID is used. You can get these from search endpoints. - Use any of the. e.g. `1001422618`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `similar_properties.{name, placement}`, `similar_properties.propertyDetails[].{miniCardPhotos[], price, currency, bedrooms, bathrooms, livingArea, livingAreaValue, livingAreaUnits, livingAreaUnitsShort, lotSize, lotAreaValue, lotAreaUnits, latitude, longitude, zpid, homeStatus, homeType, hdpUrl, hdpTypeDimension, propertyTypeDimension, listingTypeDimension, providerListingID, isShowcaseListing, isPremierBuilder, state, newConstructionType}`, `similar_properties.propertyDetails[].listingMetadata.comminglingCategoryIsRulesApplicable`, `similar_properties.propertyDetails[].address.{streetAddress, city, state, zipcode}`, `similar_properties.propertyDetails[].parentRegion.name`, `similar_properties.propertyDetails[].formattedChip.location[]`, `similar_properties.propertyDetails[].listing_sub_type.{is_newHome, is_forAuction, is_bankOwned, is_foreclosure, is_FSBO, is_comingSoon, is_FSBA}`, `similar_properties.propertyDetails[].attributionInfo.{mlsId, mlsName, providerLogo, agentName, agentPhoneNumber, brokerName, brokerPhoneNumber, trueStatus}`.

### `/nearby`

Get nearby properties of a property by zpid/address/url/lotid.

- `byzpid`: Enter ZPID. e.g. `44471319`
- `byurl`: e.g. `https://www.zillow.com/homedetails/415-South-St-APT-202-Honolulu-HI-96813/2089316022_zpid/`
- `byaddress`: e.g. `1221 Victoria St APT 301, Honolulu, HI 96814`
- `bylotid`: #### Use any of the Four options above, (byZPID/byURL/byAddress/byLotID) - Lotids are for apartments and buildings. For most of the properties, a ZPID is used. You can get these from search endpoints. - Use any of the. e.g. `1001422618`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `buildingRentalPremiumPackagesInfo[]`, `nearby_properties[].{zpid, price, currency, bedrooms, bathrooms, livingArea, livingAreaValue, livingAreaUnits, livingAreaUnitsShort, lotSize, lotAreaValue, lotAreaUnits, parentRegion, latitude, longitude, homeStatus, homeType, hdpUrl, hdpTypeDimension, propertyTypeDimension, listingTypeDimension, providerListingID, isShowcaseListing, isPremierBuilder, state, newConstructionType}`, `nearby_properties[].miniCardPhotos[].url`, `nearby_properties[].listingMetadata.comminglingCategoryIsRulesApplicable`, `nearby_properties[].address.{streetAddress, city, state, zipcode}`, `nearby_properties[].formattedChip.location[]`, `nearby_properties[].listing_sub_type.{is_newHome, is_forAuction, is_bankOwned, is_foreclosure, is_FSBO, is_comingSoon, is_FSBA}`, `nearby_properties[].attributionInfo.{mlsId, mlsName, providerLogo, agentName, agentPhoneNumber, brokerName, brokerPhoneNumber, trueStatus}`.

### `/climate`

Get climate risk scores of a property (flood, fire, heat, wind and air quality) by zpid/address/url.

- `byzpid`: Enter ZPID. e.g. `245422059`
- `byurl`: e.g. `https://www.zillow.com/homedetails/84-55-Daniels-St-APT-6E-Jamaica-NY-11435/245422059_zpid/`
- `byaddress`: #### Use any of the three options above, (byZPID/byURL/byAddress) - For most of the properties, a ZPID is used. You can get these from search endpoints. - Use any of the three options available. If you keep all three,. e.g. `8455 Daniels Street #6E, Briarwood, NY 11435`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `floodSources.riskScore.{value, min, max, label}`, `floodSources.{riskGrowth, femaZone, historicCountPropertyAll, historicCountProperty10Year, historicCountAll, historicCount10Year, insuranceRecommendation, insuranceSeparatePolicy}`, `fireSources.riskScore.{value, min, max, label}`, `fireSources.{riskGrowth, historicCountAll, historicCount10Year, insuranceRecommendation, insuranceSeparatePolicy}`, `heatSources.riskScore.{value, min, max, label}`, `heatSources.{riskGrowth, percentile98Temp}`, `heatSources.hotDays[].{relativeYear, dayCount}`, `windSources.riskScore.{value, min, max, label}`, `windSources.{riskGrowth, historicCountAll, historicCount10Year, insuranceRecommendation, insuranceSeparatePolicy}`, `airSources.riskScore.{value, min, max, label}`, `airSources.riskGrowth`, `airSources.badAirDays[].{relativeYear, dayCount}`.

### `/propimages` property_images

Get all the images of any property by ZPID/address/URL.

- `byzpid`: Enter ZPID. e.g. `44472566`
- `byurl`: e.g. `https://www.zillow.com/homedetails/415-South-St-APT-202-Honolulu-HI-96813/2089316022_zpid/`
- `byaddress`: #### Use any of the three options above, (ZPID/URL/Address). e.g. `1221 Victoria St APT 301, Honolulu, HI 96814`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `propertyURL`, `hiResImageLink`, `streetViewImageUrl`, `originalPhotos[].mixedSources.{jpeg[], webp[]}`.

### `/pricehistory`

Gives you Price History information by zpid/url/address. If you provide all three parameters, params accept order will be: ZPID > URL > ADDRESS

- `byzpid`: Input the zpid of a property. e.g. `44466838`
- `byurl`: Input the URL of a property. e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: Input the Address of a property. e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `priceHistory[].{date, price, time, pricePerSquareFoot, priceChangeRate, event, source, buyerAgent, sellerAgent, showCountyLink, postingIsRental}`, `priceHistory[].attributeSource.{infoString1, infoString2, infoString3}`.

### `/taxinfo`

Gives you property tax information by zpid/url/address.. If you provide all three parameters, params access order will be: ZPID > URL > ADDRESS

- `byzpid`: Input the zpid of a property. e.g. `44466838`
- `byurl`: Input the URL of a property. e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: Input the Address of a property. e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `taxHistory[].{time, taxPaid, taxIncreaseRate, value, valueIncreaseRate}`.

### `/walk_transit_bike`

Gives you Walk-Transit-Bike Scores by zpid/url/address.. If you provide all three parameters, params access order will be: ZPID > URL > ADDRESS

- `byzpid`: Input the zpid of a property. e.g. `44466838`
- `byurl`: Input the URL of a property. e.g. `https://www.zillow.com/homedetails/3-W-Forest-Dr-Rochester-NY-14624/30907787_zpid/`
- `byaddress`: Input the Address of a property. e.g. `3 W Forest Dr, Rochester, NY 14624`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `walk_transit_bike.walkScore.{walkscore, description, ws_link}`, `walk_transit_bike.transitScore.{transit_score, description, ws_link}`, `walk_transit_bike.bikeScore.{bikescore, description}`.

### `/lotid_from_address`

Find the lotID from the address. Lotid is used for buildings and apartments.

- `propertyaddress` (required): Only apartment and building addresses will return with a lot ID. Other properties on Zillow use ZPID as an identifier. e.g. `131 Great Circle Rd, Nashville, TN 37228`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `results[].{id, type, rentalCommunitySubType, city, state, zipCode, lotId}`, `results[].location.{latitude, longitude}`, `results[].spellCorrectedMetadata.isSpellCorrected`.

### `/apartment_details`

Get apartment/building details from the lot ID, URL or address.

- `bylotid`: Enter a valid LotID. You can find it from the /lotid_from_address endpoint. e.g. `1001422626`
- `byapturl`: You can put the apartment URL directly to get details. Ex.: - https://www.zillow.com/b/natiivo-austin-austin-tx-CjQbkL - https://www.zillow.com/apartments/nashville-tn/samara/9DsRgb. e.g. `https://www.zillow.com/apartments/nashville-tn/parkwood-villa/5XhxdJ/`
- `byaddress`: Enter the building's address or the apartment community name. Ex.: - 109 Magoun Ave, Medford, MA 02155 - Samara, Nashville, TN Finds apartment communities, condo buildings and small multi-unit buildings. Single-family. e.g. `109 Magoun Ave, Medford, MA 02155`

Answer fields seen in live calls (11 Dec 2026), first 70 of 464: `apartmentBuildingDetails.regionIds.{city, state, county, neighborhood}`, `apartmentBuildingDetails.structuredAmenities.unitFeatures.title`, `apartmentBuildingDetails.structuredAmenities.policies`, `apartmentBuildingDetails.buildingAttributes.detailedPetPolicy.comments`, `apartmentBuildingDetails.{currency, latitude, longitude, zpid, city, county, state, neighborhood, description}`, `apartmentBuildingDetails.address.{city, state, neighborhood}`, `apartmentBuildingDetails.amenitiesVRModels[].label`, `apartmentBuildingDetails.galleryPhotos[].roomType`, `apartmentBuildingDetails.galleryAmenityPhotos[].roomType`, `apartmentBuildingDetails.floorPlans[].{zpid, units[], minPrice, maxPrice, availableFrom, baths, beds, name, photos[], sqft, description}`, `apartmentBuildingDetails.metaData.seoTags.{title, description}`, `apartmentBuildingDetails.nearbyCities[].name`, `apartmentBuildingDetails.nearbyNeighborhoods[].name`, `apartmentBuildingDetails.nearbyZipcodes[].name`, `apartmentBuildingDetails.comps.compBuildings[].{latitude, longitude, maxPrice, minBeds, minPrice, state}`, `apartmentBuildingDetails.comps.petFriendlyBuildings[].{latitude, longitude, maxPrice}`, `apartmentBuildingDetails.assignedSchools[].{distance, grades, level, name, rating, size, totalCount}`, `apartmentBuildingDetails.neighborhoodHighlights[].{name, description}`, `apartmentBuildingDetails.amenityDetails.pets[]`, `apartmentBuildingDetails.photos[].roomType`, `apartmentBuildingDetails.amenityPhotos[].roomType`, `apartmentBuildingDetails.walkScore.description`, `apartmentBuildingDetails.marketTrendsSummary.{medianRent, monthlyChange, yearlyChange, availableRentals}`, `apartmentBuildingDetails.detailedPetPolicy.comments`, `apartmentBuildingDetails.bikeScore.description`, `apartmentBuildingDetails.nearbyTransit[].{name, category}`, `apartmentBuildingDetails.availabilityInsights.{title, description}`.

Full field list: `references/fields/zillow.md`.

### `/lotlines`

Get Lotlines of nearby area, for a property

- `lat`: Input Latitude found from property details. e.g. `39.89637`
- `lng`: Input Longitude found from property details. e.g. `-75.373184`
- `byzpid`: If you don't have long/lat value, use the byzpid parameter. e.g. `9415364`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `zoom`, `tilesFetched`, `query.{latitude, longitude}`, `targetParcel.type`, `targetParcel.properties.{parcelId, clipped, areaSqMeters, areaSqFt, areaAcres, candidateCount}`, `targetParcel.geometry.{type, coordinates[][][]}`, `neighboringParcels.type`, `neighboringParcels.features[].type`, `neighboringParcels.features[].properties.{parcelId, clipped}`, `neighboringParcels.features[].geometry.{type, coordinates[][][]}`.

## Market Analytics

### `/housing_market`

Find the Zillow Home Value Index or housing market data.

- `search_query` (required): Search any city/state/zip code. To search for full country, put: USA/United States. e.g. `Austin, TX`
- `home_type`: one of `All_Homes`, `Single_Family`, `Condo`
- `exclude_rentalMarketTrends`: Set it to False if you want to get rental market data too. Check on the website: https://www.zillow.com/home-values/10221/austin-tx/. e.g. `true`
- `exclude_neighborhoods_zhvi`: e.g. `true`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `search_query`, `search_url`, `market_overview.{typical_home_values, description, for_sale_inventory, new_listings, market_saletolist_ratio, median_sale_price, median_list_price, percent_ofsales_over_list_price, percent_ofsales_under_list_price, median_days_to_pending, whats_zhvi}`, `market_analytics.mrktSaleRange[].{timePeriodEnd, medianSaleToList, pctSoldAboveList, pctSoldBelowList}`, `market_analytics.mrktListingRange[].{medianDaysToPending, timePeriodEnd}`, `market_analytics.mrktListingLatest.{newListings, forSaleInventory, medianListPrice, timePeriodEnd}`.

### `/rental_market`

Get rental market trends for any city/zip.

- `search_query` (required): Search by City or Zip. e.g. `Austin, TX`
- `bedrooom_type`: one of `All_Bedrooms`, `Studio`, `1_Bedroom`, `2_Bedroom`, `3_Bedroom`, `4_Bedroom_Plus`. Select any bedroom types you want to use as a filter
- `home_type`: one of `All_Property_Types`, `Houses`, `Apartments_and_Condos`, `Townhomes`. Select any home types you want to use as a filter

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `rental_market_trends.date.{year, month, day}`, `rental_market_trends.{areaName, areaType, zillowRentalsSrpUrl}`, `rental_market_trends.summary.{medianRent, monthlyChange, yearlyChange, availableRentals}`, `rental_market_trends.rentHistogram.{minPrice, maxPrice}`, `rental_market_trends.rentHistogram.priceAndCount[].{price, count}`, `rental_market_trends.rentCompare.{areaName, medianRent}`, `rental_market_trends.medianRentPriceOverTime.currentYear[].{month, year, price}`, `rental_market_trends.medianRentPriceOverTime.prevYear[].{month, year, price}`, `rental_market_trends.marketTemperature.{temperature, percentChange}`, `rental_market_trends.nearByAreas[].{resourceName, name, city, state, areaType}`, `rental_market_trends.zipcodesInCity[].{resourceName, name, state, areaType}`, `rental_market_trends.nearbyAreaTrends[].date.{year, month, day}`, `rental_market_trends.nearbyAreaTrends[].{areaName, resourceId, medianRent, medianRentPriceOverTime[]}`.

## Find an Agent

### `/agent/search`

Search Zillow Agents.

- `location`: Enter city, neighborhood, or zip code. Ex. Saint Louis, MO or 30043. e.g. `10001`
- `agentName`: Enter an agent name(optional). e.g. `Alex`
- `page`: e.g. `1`
- `isBuying`
- `isSelling`
- `isTopAgent`
- `priceRange`: Set the minimum and maximum price like this: - 300000,10000000
- `specialties`: Set specialties one by one, no space, separated with commas: - Possible Values:
- `languages`: - Keeping it empty will set English by default. Set languages one by one, no space, separated with commas: - Possible Values: arabic,bengali,cantonese,farsi,filipino,french,german,greek,hebrew,hindi,

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agents[].{name, link, username, encodedZuid, imageUrl, isTopAgent}`, `agents[].profileData[].{formattedData, label}`, `agents[].reviewInformation.{rating, totalReviews}`.

### `/agent/details`

Get Zillow agent details.

- `agent_link`: Enter agent's Zillow page URL. e.g. `https://www.zillow.com/profile/Alex-Antigua`
- `username`: Enter an agent username. If given both agent_link and username, it will take agent_link as first priority. e.g. `Alex-Antigua`

Answer fields seen in live calls (11 Dec 2026), first 70 of 123: `source`, `message`, `agent_details.{screenName, email, businessName, inCanada, isTopAgent, isPremierAgent, profileTypes[], profilePhotoSrc, agentSalesStats}`, `agent_details.phoneNumbers.{cell, brokerage}`, `agent_details.businessAddress.{address1, address2, city, state, postalCode}`, `agent_details.ratings.{average, count}`, `agent_details.agentLicenses[].{text, state, status, original_status, license_type, expiration}`, `agent_details.forSaleListings.listings[].{zpid, home_type, address, bedrooms, bathrooms, price, status, latitude, longitude}`, `agent_details.forSaleListings.listing_count`, `agent_details.forRentListings.{listings[], listing_count}`, `agent_details.pastSales.total`, `agent_details.pastSales.past_sales[].{represented, sold_date, price, zpid, latitude, longitude, bathrooms, bedrooms, city, state}`, `agent_details.descriptions.{aboutMe, yearsInIndustry, specialties[], languages[]}`, `agent_details.shownSales[].{zpid, closingPrice}`, `agent_details.shownSales[].property.attributionInfo`, `agent_details.salesLastTwelveMonths.{value, longTitle}`, `agent_details.totalSales.{value, longTitle}`, `agent_details.priceRange.{value, longTitle}`, `agent_details.averagePrice.{value, longTitle}`, `agent_details.preferredLenders.lenders[]`, `agent_details.professionalInformation[].{term, lines[]}`, `agent_details.reviews[].reviewee.encodedZuid`, `agent_details.reviews[].reviewer.encodedZuid`, `agent_details.reviews[].rating`.

Full field list: `references/fields/zillow.md`.

### `/agent/for_sale`

Get agent's for-sale properties.

- `encodedZuid` (required): You can find encodedZuid from the /agent/search endpoint. e.g. `X1-ZU10bs62tnoyy2x_5dugv`
- `page`: Use pagination if total # of results are more than presented. e.g. `1`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `listingCount`, `forSaleListings[].{zpid, home_type, bedrooms, bathrooms, openHouses, hasOpenHouse, primary_photo_url, price, price_currency, status, latitude, longitude, brokerage_name, home_marketing_status, home_marketing_type, has_vr_model, listing_url}`, `forSaleListings[].address.{line1, line2, city, stateOrProvince, postalCode}`.

### `/agent/for_rent`

Get agent's for-rent properties.

- `encodedZuid` (required): You can find encodedZuid from the /agent/search endpoint. e.g. `X1-ZU10bs62tnoyy2x_5dugv`
- `page`: Use pagination if total # of results are more than presented. e.g. `1`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `listingCount`, `forRentListings[].{zpid, home_type, bedrooms, bathrooms, openHouses, hasOpenHouse, primary_photo_url, price, price_currency, status, latitude, longitude, brokerage_name, home_marketing_status, home_marketing_type, has_vr_model, listing_url}`, `forRentListings[].address.{line1, line2, city, stateOrProvince, postalCode}`.

### `/agent/sold_properties`

Get agent's previously sold properties.

- `encodedZuid` (required): You can find encodedZuid from the /agent/search endpoint. e.g. `X1-ZU10bs62tnoyy2x_5dugv`
- `page`: Use pagination if total # of results are more than presented. e.g. `1`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `pastSalesCount`, `pastSales[].{represented, representedList[], sold_date, price, zpid, image_url, medium_image_url, image_alt, home_details_url, street_address, city_state_zipcode, latitude, longitude, bathrooms, bedrooms, city, state, livingAreaValue, livingAreaUnitsShort, mlsLogoSrc}`.

### `/agent/reviews`

Get Zillow agent reviews..

- `encodedZuid` (required): You can find encodedZuid from the /agent/search endpoint. e.g. `X1-ZU10bs62tnoyy2x_5dugv`
- `page`: Use pagination if total # of results are more than presented. e.g. `1`
- `sortby`: one of `newest_first`, `rating_high_to_low`, `rating_low_to_high`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `reviews[].{reviewComment, reviewId, rating, createDate, rebuttal, workDescription}`, `reviews[].subRatings[].{description, score}`, `reviews[].reviewee.{screenName, firstName, lastName, suffix, showName, encodedZuid}`, `reviews[].reviewer.{screenName, firstName, lastName, suffix, showName, encodedZuid}`.

## Mortgage

### `/current_mortgage_rates`

Find Zillow Current Mortgage Rates

No parameters.

Answer fields seen in live calls (11 Dec 2026), first 70 of 119: `10_Year_Fixed_Conforming.{rate, productType, datePriced, apr, pointsPaid, monthlyPayment, pointsPaidDollar}`, `10_Year_VA.{rate, productType, datePriced, apr, pointsPaid, monthlyPayment, pointsPaidDollar, miUpfrontPercent, miUpfrontDollar, miMonthlyPremiumPercent, miMonthlyPremiumDollar}`, `15_Year_Fixed_Conforming.{rate, productType, datePriced, apr, pointsPaid, monthlyPayment, pointsPaidDollar}`, `15_Year_Jumbo_(Non_Conforming).{rate, productType, datePriced, apr, pointsPaid, monthlyPayment, pointsPaidDollar}`, `20_Year_FHA.{rate, productType, datePriced, apr, pointsPaid, monthlyPayment, pointsPaidDollar, miUpfrontPercent, miUpfrontDollar, miMonthlyPremiumPercent, miMonthlyPremiumDollar}`, `20_Year_Fixed_Conforming.{rate, productType, datePriced, apr, pointsPaid, monthlyPayment, pointsPaidDollar}`, `20_Year_VA.{rate, productType, datePriced, apr, pointsPaid, monthlyPayment, pointsPaidDollar, miUpfrontPercent, miUpfrontDollar, miMonthlyPremiumPercent, miMonthlyPremiumDollar}`, `25_Year_FHA.{rate, productType, datePriced, apr}`, `25_Year_VA.rate`, `30_Year_FHA.rate`, `30_Year_Fixed_Conforming.rate`, `30_Year_Jumbo_(Non_Conforming).rate`, `30_Year_VA.rate`.

Full field list: `references/fields/zillow.md`.
