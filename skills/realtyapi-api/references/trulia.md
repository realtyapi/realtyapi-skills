# Trulia (`trulia.realtyapi.io`)

Data from trulia.com. Region: United States. 10 endpoints, all `GET`.

**Needs a monthly RealtyAPI plan.** Free-tier keys get HTTP 402 here; use a free site for the same job when the user has no plan.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py trulia <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byaddress`

Get full property details by address. Resolves the address via autocomplete, searches for the property, then returns comprehensive details including price, beds/baths, photos, location coordinates, features, and more. Input: Free-text address (street, city, state, zip). Returns: Property details with media, location,...

- `address` (required): Property address. Can be full address or partial (city, state). e.g. `8390 SW 72nd Ave, Miami, FL 33143`

Answer fields seen in live calls (11 Dec 2026), first 70 of 122: `detail.{listingId, address, city, state, zipCode, county, latitude, longitude, price, bedrooms, bathrooms, description, photos[], tags[]}`, `detail.neighborhood.{name, ratings[]}`, `detail.neighborhood.forSalePriceRange.{min, max}`, `detail.neighborhood.forRentPriceRange.{min, max}`, `detail.priceChange.priceChangeValue.price`, `detail.homeHighlights[].{name, value}`, `detail.homeFacts[].category`, `detail.priceHistory[].{date, event, price}`, `detail.taxes.lastUpdated`, `detail.taxes.currentAssessment.{year, taxPaid}`, `detail.taxes.history[].{year, taxPaid}`, `detail.hoaFee.amount`, `detail.listingProvidedBy.summary[]`, `detail.listingProvidedBy.items[].{name, value}`, `detail.schools.assigned[].{name, rating, grades, address, city, state, zipCode, latitude, longitude}`, `detail.schools.nearby[].{name, rating, grades, category[], address, city, state, zipCode, latitude, longitude}`, `detail.schools.categories[].{name, count}`, `detail.localAmenities.items[].{name, category, rating, reviewCount, address, city, state, latitude, longitude, image}`, `detail.demographics.zipCode`, `detail.demographics.stats[].{category, title}`.

Full field list: `references/fields/trulia.md`.

### `/details/byid`

Get property details by Trulia listing ID or property ID. Input: Trulia listing ID (numeric). Returns: Full property details including price, beds/baths, photos, location, features, taxes, price history.

- `id` (required): Trulia listing ID or property ID. e.g. `83157434`

### `/details/byurl`

Get property details by Trulia URL. Input: Full Trulia property URL or path. Returns: Full property details.

- `url` (required): Trulia property URL. Accepts full URL or path (e.g. /home/8390-sw-72nd-ave-707-miami-fl-33143-83157434). e.g. `/home/8390-sw-72nd-ave-707-miami-fl-33143-83157434`

Answer fields seen in live calls (11 Dec 2026), first 70 of 121: `detail.{listingId, address, city, state, zipCode, county, latitude, longitude, price, bedrooms, bathrooms, description, photos[], tags[]}`, `detail.neighborhood.{name, ratings[]}`, `detail.neighborhood.forSalePriceRange.{min, max}`, `detail.neighborhood.forRentPriceRange.{min, max}`, `detail.priceChange.priceChangeValue.price`, `detail.homeHighlights[].{name, value}`, `detail.homeFacts[].category`, `detail.priceHistory[].{date, event, price}`, `detail.taxes.lastUpdated`, `detail.taxes.currentAssessment.{year, taxPaid}`, `detail.taxes.history[].{year, taxPaid}`, `detail.hoaFee.amount`, `detail.listingProvidedBy.summary[]`, `detail.listingProvidedBy.items[].{name, value}`, `detail.schools.assigned[].{name, rating, grades, address, city, state, zipCode, latitude, longitude}`, `detail.schools.nearby[].{name, rating, grades, category[], address, city, state, zipCode, latitude, longitude}`, `detail.schools.categories[].{name, count}`, `detail.localAmenities.items[].{name, category, rating, reviewCount, address, city, state, latitude, longitude, image}`, `detail.demographics.zipCode`, `detail.demographics.stats[].{category, title}`.

Full field list: `references/fields/trulia.md`.

## Search Trulia

### `/autocomplete`

Get location autocomplete suggestions from Trulia. Returns cities, neighborhoods, schools, and addresses matching the query. Returns: List of suggestions with title, details, and searchEncodedHash (can be used for search).

- `query` (required): Search query (city, neighborhood, ZIP, address). e.g. `Dallas`
- `searchType`: one of `FOR_SALE`, `FOR_RENT`, `SOLD`. Search type context. Default: FOR_SALE

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `results[].{title, details, searchEncodedHash, type}`.

### `/search/bylocation`

Search Trulia listings by location name (city, neighborhood, ZIP, or free text). Uses autocomplete to resolve the location, then returns matching properties. Returns: List of matching properties with price, beds/baths, photos, coordinates, and listing status.

- `location` (required): Location to search. Can be city/state, neighborhood, ZIP code, or free text. e.g. `Miami, FL`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Number of results per page. Default: 50. Max: 200. e.g. `20`
- `searchType`: one of `FOR_SALE`, `FOR_RENT`, `SOLD`. Listing type filter. Default: FOR_SALE
- `propertyType`: Property type filter. Comma-separated for multiple types. Valid values: house, condo, townhouse, apartment, multi_family, land, mobile
- `minPrice`: Minimum price filter
- `maxPrice`: Maximum price filter
- `minBedrooms`: Minimum number of bedrooms
- `maxBedrooms`: Maximum number of bedrooms
- `minBathrooms`: Minimum number of bathrooms
- `maxBathrooms`: Maximum number of bathrooms
- `minSquareFeet`: Minimum square footage
- `maxSquareFeet`: Maximum square footage
- `minYearBuilt`: Minimum year built
- `maxYearBuilt`: Maximum year built
- `sort`: one of `relevance`, `price_low`, `price_high`, `newest`, `lot_size`, `sqft`, `price_per_sqft`. Sort order. Default: relevance

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

### `/search/byzip`

Search Trulia listings by ZIP code. Returns: List of properties in the specified ZIP code.

- `zipCode` (required): ZIP code to search. e.g. `33143`
- `searchType`: one of `FOR_SALE`, `FOR_RENT`, `SOLD`. Listing type filter. Default: FOR_SALE
- `resultCount`: Number of results. Default: 50. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

### `/search/bycoordinates`

Search Trulia listings by latitude/longitude coordinates with a radius. Returns: List of properties within the specified radius of the coordinates.

- `latitude` (required): Latitude of the search center. e.g. `25.76`
- `longitude` (required): Longitude of the search center. e.g. `-80.19`
- `radius`: Search radius in miles. Default: 10. e.g. `5`
- `searchType`: one of `FOR_SALE`, `FOR_RENT`, `SOLD`. Listing type filter. Default: FOR_SALE
- `resultCount`: Number of results. Default: 50. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

### `/search/byurl`

Search Trulia by parsing a Trulia search URL. Extracts the location and search type from the URL path. Input: Trulia search URL (e.g. https://www.trulia.com/for_sale/Miami,FL/). Returns: List of matching properties.

- `url` (required): Trulia search URL. e.g. `https://www.trulia.com/for_sale/Miami,FL/`
- `resultCount`: Number of results. Default: 50. e.g. `20`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.

## Property Details - Specific

### `/amenities`

Get local amenities near a Trulia property (restaurants, groceries, nightlife, cafes, shopping, arts & entertainment, fitness). Provide a property url (coordinates are resolved automatically) or an explicit latitude + longitude. Returns: Categorized list of nearby amenities with name, category/subcategory, rating,...

- `url` (required): Trulia property URL or path. Coordinates are resolved from this property. (Alternatively, pass latitude and longitude instead of url.). e.g. `/home/8390-sw-72nd-ave-707-miami-fl-33143-83157434`
- `latitude`: Latitude to search around. Use together with longitude as an alternative to url
- `longitude`: Longitude to search around. Use together with latitude as an alternative to url
- `limit`: Maximum number of amenities to return (default 50). e.g. `50`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{categories[], count}`, `detail.items[].{name, category, subcategory, rating, reviewCount, address, city, state, latitude, longitude, image, url}`.

### `/similar`

Get similar homes for a property on Trulia. Returns properties similar to the specified listing. Returns: List of similar properties with price, beds/baths, photos, and location.

- `url` (required): Trulia property URL or path. e.g. `/home/8390-sw-72nd-ave-707-miami-fl-33143-83157434`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, listingId, listingType, url, address, city, state, zipCode, neighborhood, formattedLocation, latitude, longitude, price, priceValue, bedrooms, bathrooms, floorSpace, heroImage, photos[], isActiveForSale, isActiveForRent, isRecentlySold, isOffMarket, dateListed, tags[], isSaved}`.
