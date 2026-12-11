# HotPads (`hotpads.realtyapi.io`)

Data from hotpads.com. Region: United States. 6 endpoints, all `GET`.

**Needs a monthly RealtyAPI plan.** Free-tier keys get HTTP 402 here; use a free site for the same job when the user has no plan.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py hotpads <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full details for a rental listing by its Hotpads alias ID. Returns pricing by unit type, address, photos, amenities, building info, and similar listings. The listing_id is the aliasEncoded value from search results (e.g. 4y217cc1nzpm3).

- `listing_id` (required): The listing alias ID from search results (aliasEncoded field). e.g. `4y217cc1nzpm3`

Answer fields seen in live calls (11 Dec 2026), first 70 of 105: `message`, `source`, `detail.{listing_id, building_id, property_type, listing_type, name, title, uri_building, uri_malone, is_active, is_featured, has_special_offers, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, description, short_description, photos[], photo_count, amenities[], num_units, furnished, website, website_original}`, `detail.pricing.by_unit_type.1.names`, `detail.units[].{name, beds, baths, sqft}`, `detail.address.{street, city, state, zip, latitude, longitude}`, `detail.amenity_categories[].{category, subtypes[]}`, `detail.pet_policy[].{allowed, size}`, `detail.schools[].{name, rating, grades, phone}`, `detail.schools[].address.{street, city, state, zip}`, `detail.neighborhood.{name, type, resource_id}`, `detail.breadcrumbs[].name`, `detail.contact.{company, agent_name, phone, website, member_since}`, `detail.contact_requirements.{requires_phone, requires_name, requires_email, requires_message, default_inquiry_message}`, `detail.costs_info.{showCostsAndFees, descriptionText}`, `detail.history.created`.

Full field list: `references/fields/hotpads.md`.

### `/details/byurl`

Full details for a rental listing by its Hotpads URL. The endpoint parses the URL to extract the listing alias and returns the same data as /details/byid.

- `url` (required): Full Hotpads listing URL (e.g. https://www.hotpads.com/111-worth-new-york-ny-10013-skg1ra/pad). e.g. `https://www.hotpads.com/111-worth-new-york-ny-10013-skg1ra/pad`

Answer fields seen in live calls (11 Dec 2026), first 70 of 93: `message`, `source`, `detail.{listing_id, building_id, property_type, listing_type, name, title, uri_building, uri_malone, is_active, is_featured, has_special_offers, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, description, short_description, photos[], photo_count, amenities[], num_units, furnished, website, website_original}`, `detail.pricing.summary.price_low`, `detail.pricing.by_unit_type.1.names`, `detail.units[].{name, beds, baths, sqft}`, `detail.address.{street, city, state, zip, latitude, longitude}`, `detail.amenity_categories[].{category, subtypes[]}`, `detail.pet_policy[].{allowed, size}`, `detail.neighborhood.{name, type, resource_id}`, `detail.breadcrumbs[].name`, `detail.contact.{company, agent_name, phone, website, member_since}`, `detail.contact_requirements.{requires_phone, requires_name, requires_email, requires_message, default_inquiry_message}`, `detail.costs_info.{showCostsAndFees, descriptionText}`, `detail.history.{created, last_updated, activated}`, `detail.flags.{student_housing, senior_housing, military_housing, is_mls, trusted}`.

Full field list: `references/fields/hotpads.md`.

## Search

### `/autocomplete`

Location typeahead — suggests cities, neighborhoods, ZIP codes, and addresses for a text prefix. Use the results to drive /search/bylocation.

- `input` (required): Text prefix to suggest on (city, neighborhood, ZIP, address). e.g. `New York`
- `limit`: Max suggestions (1–20). Default 10. e.g. `10`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{id, name, type, resource_id, area_id, state, city, zip, neighborhood, county, uri}`.

### `/search/bylocation`

Search rental listings by a text location (city, neighborhood, ZIP code). The endpoint resolves the location via autocomplete, then searches using the area's bounding box. Supports all standard filters: price range, beds, baths, property type, pets, and sort order.

- `location` (required): Free-text location — city, neighborhood, ZIP code, or address. e.g. `New York, NY`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Results per page (1–100). Default: 30. e.g. `30`
- `sortOrder`: one of `Newest`, `Price_High_to_Low`, `Price_Low_to_High`, `Distance`. Sort order for results. Default: Distance
- `propertyType`: Property type filter. Valid values: Apartment, House, Condo, Townhome, Room. Comma-separated for multiple
- `priceRange`: Price filter as min:X,max:Y string. Either half optional. - For Minimum: min:1000 - For Maximum: max:3000 - For a Range: min:1000,max:3000
- `bedsRange`: Bedrooms filter as min:X,max:Y string. Use min:0 for studio
- `bathsRange`: Bathrooms filter as min:X,max:Y string
- `petsAllowed`: Pet filter: dog or cat (or both comma-separated)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, building_id, property_type, listing_type, name, title, uri_malone, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, activated, updated, is_active, is_featured, has_special_offers, photo_count, photos[], amenities[], description, company}`, `searchResults[].address.{street, city, state, zip, latitude, longitude}`, `searchResults[].building.{id, uri}`, `searchResults[].flags.{student_housing, senior_housing, military_housing}`.

### `/search/bycoordinates`

Search rental listings by latitude/longitude and radius. Internally builds a bounding box from the center point and radius in miles. Returns buildings with listings in the specified area.

- `latitude` (required): Latitude of the search center. e.g. `40.7128`
- `longitude` (required): Longitude of the search center. e.g. `-74.0060`
- `radius`: Search radius in miles. Default: 1.5. e.g. `1`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Results per page (1–100). Default: 30. e.g. `30`
- `sortOrder`: one of `Newest`, `Price_High_to_Low`, `Price_Low_to_High`, `Distance`. Sort order for results. Default: Distance
- `propertyType`: Property type filter. Valid values: Apartment, House, Condo, Townhome, Room. Comma-separated for multiple
- `priceRange`: Price filter as min:X,max:Y string. Either half optional. - For Minimum: min:1000 - For Maximum: max:3000 - For a Range: min:1000,max:3000
- `bedsRange`: Bedrooms filter as min:X,max:Y string. Use min:0 for studio
- `bathsRange`: Bathrooms filter as min:X,max:Y string
- `petsAllowed`: Pet filter: dog or cat (or both comma-separated)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, building_id, property_type, listing_type, name, title, uri_malone, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, activated, updated, is_active, is_featured, has_special_offers, photo_count, photos[], amenities[], description, company}`, `searchResults[].address.{street, city, state, zip, latitude, longitude}`, `searchResults[].building.{id, uri}`, `searchResults[].flags.{student_housing, senior_housing, military_housing}`.

### `/search/byurl`

Search rental listings by Hotpads URL. Parses the URL to extract location and filter parameters, then performs a search.

- `url` (required): Full Hotpads search or listing URL. e.g. `https://www.hotpads.com/new-york-ny/apartments-for-rent`
- `page`: Page number (1-based). Default: 1. e.g. `1`
- `resultCount`: Results per page (1–100). Default: 30. e.g. `30`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, building_id, property_type, listing_type, name, title, uri_malone, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, activated, updated, is_active, is_featured, has_special_offers, photo_count, photos[], amenities[], description, company}`, `searchResults[].address.{street, city, state, zip, latitude, longitude}`, `searchResults[].building.{id, uri}`, `searchResults[].flags.{student_housing, senior_housing, military_housing}`.
