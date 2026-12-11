# Zoopla (`zoopla.realtyapi.io`)

Data from zoopla.co.uk. Region: United Kingdom. 19 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py zoopla <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

INPUT: listingId (e.g. 72743732) Get full listing details by Zoopla's internal listingId. The fastest details endpoint. ##### Where to find a listingId: - Returned in every /search/ response (each result includes listingId). - Embedded in a Zoopla listing URL — the trailing digits are the listingId: -...

- `listingId` (required): Zoopla listing id — digits only. Examples: 72743732, 73096370, 66781234. e.g. `72743732`

### `/details/byurl`

INPUT: a full Zoopla listing URL Extracts the listingId from the URL and forwards to /details/byid. Accepted URL forms (any section — /for-sale/, /to-rent/, /new-homes/): - https://www.zoopla.co.uk/for-sale/details/72743732/ - https://www.zoopla.co.uk/to-rent/details/12345678

- `url` (required): Full Zoopla listing URL with /details/<listingId>/ in the path. Examples: - https://www.zoopla.co.uk/for-sale/details/72743732/ - https://www.zoopla.co.uk/to-rent/details/68923456/. e.g. `https://www.zoopla.co.uk/for-sale/details/72743732/`

### `/details/byaddress`

INPUT: a UK street address with full postcode Resolves the address to a Unique Property Reference Number (UPRN) and returns the property record — historic listings, sold-price history, sale & rent estimates, plus the latest live listing if there's one currently on Zoopla. The postcode is mandatory: Zoopla's address...

- `address` (required): UK street address — must include a full UK postcode (e.g. NW3 1AA, SW1A 1AA). Examples: - 10 Mansfield Road, NW3 2HN - Caroline Place, London W2 4AW - 10 Downing Street, London SW1A 2AA. e.g. `10 Mansfield Road, NW3 2HN`

## Search Zoopla

### `/autocomplete`

Zoopla search-box autocomplete (getSearchSuggestions). Returns ranked location suggestions for partial input — neighbourhoods, towns, postcodes, counties, regions — each with the slug Zoopla uses internally for searches. Feed the returned displayName into /search/bylocation.

- `input` (required): Search query — partial neighbourhood / town / postcode / county. Examples: Oxford, Hampstead, NW3, Camden, Manchester. e.g. `Oxford`
- `limit`: Maximum number of suggestions to return. - Default: 10 - Zoopla typically returns up to ~10. e.g. `10`

### `/search/bylocation`

Search Zoopla listings by free-text UK location — neighbourhood, town, county, region, postcode area, or full address. Returns paginated listings (25 per page) with listingId, address, photos, price, beds/baths, property type, branch (estate agent), tenure, and listing date. Supports the full filter set below: status,...

- `location` (required): Free-text UK location — neighbourhood, town, county, region, postcode area, or full address. Examples: - NW3 - Hampstead, London - London - Camden - Oxford, Oxfordshire. e.g. `NW3`
- `radius`: Search radius in miles around the location. Zoopla's slug-based search includes nearby properties; this expands the area further. Default: 1 mile. Examples: 0.25, 1, 5, 10. e.g. `1`
- `page`: 1-based page number. Each page returns up to 25 listings (Zoopla's fixed page size). The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `sortOrder`: one of `Newest`, `Price_High_to_Low`, `Price_Low_to_High`, `Most_Reduced`. Sort order for the result list. Default: Newest. - Newest — most recently listed first - Price_High_to_Low - Price_Low_to_High - Most_Reduced — biggest price drop first
- `searchType`: one of `For_Sale`, `To_Rent`, `Sold`. Listing status. - Default: For_Sale - For_Sale — properties currently listed for sale - To_Rent — rental listings (UK convention; the alias For_Rent is also accepted) - Sold — historic sold-price records (Zoopla's
- `propertyType`: Comma-separated UK property types. Leave empty to include all. Allowed values: flat, house, bungalow, terraced, semi_detached, detached, land, park_home, farm Examples: flat, house,bungalow, terraced,semi_detached
- `priceRange`: Price range, in GBP (£). Possible Inputs: - For Minimum: min:500000 - For Maximum: max:1500000 - For a Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:2 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:2,max:5
- `bathsRange`: Bathroom range. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:3 - For a Range: min:1,max:3
- `sizeSqftRange`: Floor area range, in square feet (Zoopla stores floor_area_min/max in sqft). Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:2000 - For a Range: min:600,max:2000
- `tenure`: one of `freehold`, `leasehold`, `share_of_freehold`. Property tenure (UK-specific). Default: omit (any tenure). - freehold — own the building and the land - leasehold — own the property for a fixed term, ground rent paid to freeholder - share_of_freehold — leasehold +
- `newHomes`: one of `true`, `false`, `only`. New-build filter. Three values are accepted (Zoopla maps these to new_homes=include/exclude/only). - true — include new builds alongside resale (Zoopla's default behaviour) - false — exclude new builds - only — only new
- `chainFree`: Set to true to return only chain-free listings (no onward chain — common for new builds, executor sales, repossessions)
- `retirement`: Set to true to return only retirement / over-55 properties
- `sharedOwnership`: Set to true to return only shared-ownership listings (buy a share, rent the rest from a housing association)
- `auction`: Set to true to return only auction listings
- `includeSold`: Set to true to also include sold-STC / under-offer listings alongside live ones. Used for searchType = For_Sale
- `furnished`: one of `furnished`, `unfurnished`, `part_furnished`. Furnishing state. Used for searchType = To_Rent. Default: omit (any)
- `petsAllowed`: Set to true to return only pet-friendly rentals. Used for searchType = To_Rent
- `billsIncluded`: Set to true to return only rentals with bills included in rent. Used for searchType = To_Rent
- `includeRented`: Set to true to also include let-agreed / already-rented listings alongside live ones. Used for searchType = To_Rent
- `sharedLiving`: Set to true to return only shared accommodation / flatshare listings. Used for searchType = To_Rent
- `studentHousing`: Set to true to return only student accommodation listings. Used for searchType = To_Rent
- `keywords`: Free-text amenity keywords matched against listing descriptions. Examples: garden, parking, period features, garden parking

### `/search/byzip`

Search Zoopla listings by UK postcode. Outward code is preferred (NW3, SW1, EC1A, M1) — Zoopla's slug-based search resolves these to real area slugs. Full postcodes (NW3 1AA) often return 0 results because no Zoopla "area" matches a single postcode. Use /search/bycoordinates for a precise radius-around-a-point search....

- `postalCode` (required): UK postcode — outward code preferred (the part before the space). Full postcodes like NW3 1AA typically return 0 results because Zoopla's slug-based search treats them as a single literal location. Outward codes (NW3,. e.g. `NW3`
- `radius`: Search radius in miles around the postcode. Zoopla's slug-based search already covers the postcode area; this expands further. Examples: 0.25, 1, 5
- `page`: 1-based page number. Each page returns up to 25 listings (Zoopla's fixed page size). The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `sortOrder`: one of `Newest`, `Price_High_to_Low`, `Price_Low_to_High`, `Most_Reduced`. Sort order for the result list. Default: Newest. - Newest — most recently listed first - Price_High_to_Low - Price_Low_to_High - Most_Reduced — biggest price drop first
- `searchType`: one of `For_Sale`, `To_Rent`, `Sold`. Listing status. - Default: For_Sale - For_Sale — properties currently listed for sale - To_Rent — rental listings (UK convention; the alias For_Rent is also accepted) - Sold — historic sold-price records (Zoopla's
- `propertyType`: Comma-separated UK property types. Leave empty to include all. Allowed values: flat, house, bungalow, terraced, semi_detached, detached, land, park_home, farm Examples: flat, house,bungalow, terraced,semi_detached
- `priceRange`: Price range, in GBP (£). Possible Inputs: - For Minimum: min:500000 - For Maximum: max:1500000 - For a Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:2 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:2,max:5
- `bathsRange`: Bathroom range. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:3 - For a Range: min:1,max:3
- `sizeSqftRange`: Floor area range, in square feet (Zoopla stores floor_area_min/max in sqft). Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:2000 - For a Range: min:600,max:2000
- `tenure`: one of `freehold`, `leasehold`, `share_of_freehold`. Property tenure (UK-specific). Default: omit (any tenure). - freehold — own the building and the land - leasehold — own the property for a fixed term, ground rent paid to freeholder - share_of_freehold — leasehold +
- `newHomes`: one of `true`, `false`, `only`. New-build filter. Three values are accepted (Zoopla maps these to new_homes=include/exclude/only). - true — include new builds alongside resale (Zoopla's default behaviour) - false — exclude new builds - only — only new
- `chainFree`: Set to true to return only chain-free listings (no onward chain — common for new builds, executor sales, repossessions)
- `retirement`: Set to true to return only retirement / over-55 properties
- `sharedOwnership`: Set to true to return only shared-ownership listings (buy a share, rent the rest from a housing association)
- `auction`: Set to true to return only auction listings
- `includeSold`: Set to true to also include sold-STC / under-offer listings alongside live ones. Used for searchType = For_Sale
- `furnished`: one of `furnished`, `unfurnished`, `part_furnished`. Furnishing state. Used for searchType = To_Rent. Default: omit (any)
- `petsAllowed`: Set to true to return only pet-friendly rentals. Used for searchType = To_Rent
- `billsIncluded`: Set to true to return only rentals with bills included in rent. Used for searchType = To_Rent
- `includeRented`: Set to true to also include let-agreed / already-rented listings alongside live ones. Used for searchType = To_Rent
- `sharedLiving`: Set to true to return only shared accommodation / flatshare listings. Used for searchType = To_Rent
- `studentHousing`: Set to true to return only student accommodation listings. Used for searchType = To_Rent
- `keywords`: Free-text amenity keywords matched against listing descriptions. Examples: garden, parking, period features, garden parking

### `/search/bycoordinates`

Search Zoopla listings by lat/lon + radius. Useful for app maps and 'nearby properties' widgets. Returns paginated listings (25 per page) with the same shape as /search/bylocation. Supports the full filter set.

- `latitude` (required): Latitude (decimal degrees). London centre = 51.5074. e.g. `51.5074`
- `longitude` (required): Longitude (decimal degrees). London centre = -0.1278 (negative = west of Greenwich). e.g. `-0.1278`
- `radius`: Search radius in miles around (latitude, longitude). Default: 1 mile. Examples: 0.25, 0.5, 1, 5. e.g. `1`
- `page`: 1-based page number. Each page returns up to 25 listings (Zoopla's fixed page size). The response includes a nextPage boolean — keep paging until nextPage = false. e.g. `1`
- `sortOrder`: one of `Newest`, `Price_High_to_Low`, `Price_Low_to_High`, `Most_Reduced`. Sort order for the result list. Default: Newest. - Newest — most recently listed first - Price_High_to_Low - Price_Low_to_High - Most_Reduced — biggest price drop first
- `searchType`: one of `For_Sale`, `To_Rent`, `Sold`. Listing status. - Default: For_Sale - For_Sale — properties currently listed for sale - To_Rent — rental listings (UK convention; the alias For_Rent is also accepted) - Sold — historic sold-price records (Zoopla's
- `propertyType`: Comma-separated UK property types. Leave empty to include all. Allowed values: flat, house, bungalow, terraced, semi_detached, detached, land, park_home, farm Examples: flat, house,bungalow, terraced,semi_detached
- `priceRange`: Price range, in GBP (£). Possible Inputs: - For Minimum: min:500000 - For Maximum: max:1500000 - For a Range: min:500000,max:1500000
- `bedsRange`: Bedroom range. Studio = min:0. Possible Inputs: - For Minimum Beds: min:2 - For Maximum Beds: max:5 - For an Exact Match: min:3,max:3 - For a Range: min:2,max:5
- `bathsRange`: Bathroom range. Possible Inputs: - For Minimum Baths: min:1 - For Maximum Baths: max:3 - For a Range: min:1,max:3
- `sizeSqftRange`: Floor area range, in square feet (Zoopla stores floor_area_min/max in sqft). Possible Inputs: - For Minimum Sqft: min:600 - For Maximum Sqft: max:2000 - For a Range: min:600,max:2000
- `tenure`: one of `freehold`, `leasehold`, `share_of_freehold`. Property tenure (UK-specific). Default: omit (any tenure). - freehold — own the building and the land - leasehold — own the property for a fixed term, ground rent paid to freeholder - share_of_freehold — leasehold +
- `newHomes`: one of `true`, `false`, `only`. New-build filter. Three values are accepted (Zoopla maps these to new_homes=include/exclude/only). - true — include new builds alongside resale (Zoopla's default behaviour) - false — exclude new builds - only — only new
- `chainFree`: Set to true to return only chain-free listings (no onward chain — common for new builds, executor sales, repossessions)
- `retirement`: Set to true to return only retirement / over-55 properties
- `sharedOwnership`: Set to true to return only shared-ownership listings (buy a share, rent the rest from a housing association)
- `auction`: Set to true to return only auction listings
- `includeSold`: Set to true to also include sold-STC / under-offer listings alongside live ones. Used for searchType = For_Sale
- `furnished`: one of `furnished`, `unfurnished`, `part_furnished`. Furnishing state. Used for searchType = To_Rent. Default: omit (any)
- `petsAllowed`: Set to true to return only pet-friendly rentals. Used for searchType = To_Rent
- `billsIncluded`: Set to true to return only rentals with bills included in rent. Used for searchType = To_Rent
- `includeRented`: Set to true to also include let-agreed / already-rented listings alongside live ones. Used for searchType = To_Rent
- `sharedLiving`: Set to true to return only shared accommodation / flatshare listings. Used for searchType = To_Rent
- `studentHousing`: Set to true to return only student accommodation listings. Used for searchType = To_Rent
- `keywords`: Free-text amenity keywords matched against listing descriptions. Examples: garden, parking, period features, garden parking

### `/search/byurl`

Search by pasting a Zoopla.co.uk search URL. The URL's path + query string is forwarded directly to Zoopla's GraphQL — any filter combination the site's UI generates is replicated 1:1. Since the URL already encodes every filter, this endpoint takes no other parameters. To override individual filters, use...

- `url` (required): Full Zoopla search URL — paste any URL from the Zoopla site's search/filter page. Examples: - https://www.zoopla.co.uk/for-sale/property/london/?price_min=500000&beds_min=2 -. e.g. `https://www.zoopla.co.uk/for-sale/property/london/`

## Property Details - Specific

### `/pricehistory`

Slim endpoint — returns just the price-change timeline for one listing. Useful for tracking reductions / increases over the listing's life on the market without paying for the full /details/byid payload. Returns: currentPrice, firstPublished date, and a priceChanges[] array (each with date, price, direction, percent).

- `listingId` (required): Zoopla listing id — digits only. Find it in any /search/ response or extract from a Zoopla URL's /details/<id>/ segment. Examples: 72743732, 73096370. e.g. `72743732`

### `/images`

Slim endpoint — returns just the photos + floor-plans for one listing. Useful for image-focused integrations (galleries, AI vision pipelines, comparable-look apps) without paying for the full /details/byid payload. Returns: numberOfImages, photos[] (full-resolution URLs), floorPlans[].

- `listingId` (required): Zoopla listing id — digits only. Examples: 72743732, 73096370. e.g. `72743732`

### `/poi`

Slim endpoint — returns just the points of interest + transport links around one listing. Useful for neighborhood-context widgets without paying for the full /details/byid payload. Returns: pointsOfInterest[] (schools, parks, etc. with type + distance) and transports[] (rail / tube / bus stops with distance).

- `listingId` (required): Zoopla listing id — digits only. Examples: 72743732, 73096370. e.g. `72743732`

### `/history`

Slim endpoint — returns the historic listings & sold-price records for one property, by address. Resolves the address to a UPRN (so a full UK postcode is required), then returns: - historicListings[] — every time the property has been listed for sale or rent on Zoopla - historicSales[] — Land Registry sold-price...

- `address`: UK street address — must include a full UK postcode (e.g. NW3 1AA). Use address or uprn (one is required). Examples: 10 Mansfield Road, NW3 2HN, Caroline Place, London W2 4AW. e.g. `10 Mansfield Road, NW3 2HN`
- `uprn`: Unique Property Reference Number — Zoopla's stable property identifier. Use this instead of address to skip the address-resolution step and save ~200 ms. Find a UPRN in any /details/byaddress response (detail.uprn)

### `/estimates`

Slim endpoint — returns just the sale estimate + rent estimate for one property, by address. Resolves the address to a UPRN (so a full UK postcode is required), then returns Zoopla's automated valuation: - saleEstimate — current estimated sale price - rentEstimate — current estimated monthly rent - Property facts:...

- `address`: UK street address — must include a full UK postcode (e.g. NW3 1AA). Use address or uprn (one is required). Examples: 10 Mansfield Road, NW3 2HN, Caroline Place, London W2 4AW. e.g. `10 Mansfield Road, NW3 2HN`
- `uprn`: Unique Property Reference Number. Use this instead of address to skip the address-resolution step. Examples: 100022732322

### `/sold-prices`

Browse Zoopla's sold-price database (mirrors the Prices tab in the Zoopla mobile app). Returns Land Registry sold-price entries plus Zoopla's matching property metadata. One geo selector is required — pass exactly one of: - geoId — slug from /autocomplete (e.g. london/elm-row/nw3-1aa). Most precise. - postcode — UK...

- `geoId`: Zoopla geo identifier slug — most precise option. Get one from /autocomplete results. Examples: london, london/elm-row, london/elm-row/nw3-1aa
- `postcode`: UK postcode forwarded as a geo identifier. Less reliable than geoId — results depend on whether Zoopla can resolve the postcode to one of its area slugs. Examples: NW3 1AA, SW1A 1AA
- `lat`: Latitude (decimal degrees) for an exact-coordinate search. Use together with lon. Examples: 51.5074, 51.55
- `lon`: Longitude (decimal degrees) for an exact-coordinate search. Use together with lat. Examples: -0.1278, -0.16
- `bbox`: Map-bounded search — bounding box as ne_lat,ne_lon,sw_lat,sw_lon (north-east corner, south-west corner). Example: 51.56,-0.15,51.54,-0.18
- `first`: Number of results to return per page. Default: 50. Min: 1. Max: 100. e.g. `50`
- `after`: Cursor for pagination — pass the endCursor value from the previous response. Default: 0 (first page). e.g. `0`
- `from`: Filter by earliest sale date (inclusive). ISO format YYYY-MM-DD. Examples: 2020-01-01, 2024-06-01
- `to`: Filter by latest sale date (inclusive). ISO format YYYY-MM-DD. Examples: 2024-12-31
- `propertyType`: Filter by Zoopla's property type code. Single value (no comma list). Allowed values: detached, semi_detached, terraced, flat, bungalow
- `sortOrder`: Sort field. Default: last_sale_date. Other accepted values: address, last_sale_price. e.g. `last_sale_date`
- `sortDirection`: Sort direction. Default: desc (most recent / highest first). Allowed values: asc, desc. e.g. `desc`

### `/ev-charging`

EV charging stations near a property. Mirrors the EV-charging widget on Zoopla's mobile detail screen. Two ways to call: - listingId — the endpoint resolves the listing's coordinates internally - lat + lon — direct coordinates (skips the listing lookup) Returns up to ~20 nearby chargers with name, address, postcode,...

- `listingId`: Zoopla listing id — digits only. The endpoint will resolve the listing's coordinates and search around them. Use listingId or lat + lon (one is required). Examples: 71295522, 72743732. e.g. `71295522`
- `lat`: Latitude (decimal degrees) for direct-coordinate search (no listing lookup). Use together with lon. Examples: 51.5074
- `lon`: Longitude (decimal degrees) for direct-coordinate search. Use together with lat. Examples: -0.1278

## Agents

### `/agent/search`

Search Zoopla estate-agent branches by location (with optional name filter, radius, pagination). Returns 25 agents per page with branchId, name, address, phone, logo, branch URL, and per-section listing stats (forSale, toRent, commercial — each with available count, average asking price, average weeks on market). Feed...

- `location` (required): Single-token UK location slug — town, neighbourhood, or postcode-area outward code. Examples: oxford, london, nw3, se17, manchester. e.g. `oxford`
- `name`: Filter agents by company name (substring match). Examples: Foxtons, Knight Frank, Savills
- `radius`: Search radius in miles around the location slug. Default: 0. Allowed values (Zoopla's UI): 0, 1, 3, 5, 10, 20, 40. e.g. `0`
- `page`: 1-based page number. 25 results per page. e.g. `1`

### `/agent/details`

Get estate-agent branch details by Zoopla's internal branchId. Bundles three concurrent calls in one response: 1. Branch info — display name, contact details (phone, email), full address, professional memberships (ARLA, NAEA, Ombudsman scheme). 2. For-sale stats — current forSaleProperties total + a 5-listing sample....

- `branchId` (required): Zoopla branch id — digits only. Examples: 2879, 4613, 1990. e.g. `2879`

### `/agent/forsaleproperties`

Slim slice of /agent/details — returns a full page of an agent's for-sale listings (not just the 5-listing sample). 25 results per page. Returns total, page, and results[] (each with the same shape as a /search/ listing).

- `branchId` (required): Zoopla branch id — digits only. Examples: 1990, 2879, 4613. e.g. `1990`
- `page`: 1-based page number. 25 results per page. e.g. `1`
- `sortOrder`: Optional sort order — passed straight through to Zoopla's results_sort query param. Leave empty to use Zoopla's default (newest_listings). Examples: newest_listings, highest_price, lowest_price, most_reduced

### `/agent/forrentproperties`

Slim slice of /agent/details — returns a full page of an agent's to-rent listings. 25 results per page. Returns total, page, and results[] (each with the same shape as a /search/ listing).

- `branchId` (required): Zoopla branch id — digits only. Examples: 2879, 1990, 4613. e.g. `2879`
- `page`: 1-based page number. 25 results per page. e.g. `1`
- `sortOrder`: Optional sort order — passed straight through to Zoopla's results_sort query param. Leave empty to use Zoopla's default (newest_listings). Examples: newest_listings, highest_price, lowest_price, most_reduced
