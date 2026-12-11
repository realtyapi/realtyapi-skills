# HotPads: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../hotpads.md`) shows the most useful ones.

### `/details/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listing_id, building_id, property_type, listing_type, name, title, uri_building, uri_malone, is_active, is_featured, has_special_offers, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, description, short_description, photos[], photo_count, amenities[], num_units, furnished, website, website_original}`, `detail.pricing.summary.{price_low, price_high, beds_low, beds_high, baths_low, baths_high, sqft_low, sqft_high}`, `detail.pricing.by_unit_type.1.{bedsLow, bedsHigh, priceLow, priceHigh, bathsLow, bathsHigh, sqFtLow, sqFtHigh, names}`, `detail.units[].{model_id, name, type, beds, baths, sqft, price_low, price_high}`, `detail.address.{street, city, state, zip, latitude, longitude}`, `detail.amenity_categories[].{category, subtypes[]}`, `detail.pet_policy[].{type, allowed, max_number, size}`, `detail.schools[].{name, type, rating, grades, is_private, students, phone}`, `detail.schools[].address.{street, city, state, zip, hideStreet}`, `detail.neighborhood.{name, type, resource_id}`, `detail.breadcrumbs[].{name, type, resource_id}`, `detail.contact.{company, agent_name, phone, website, member_since}`, `detail.contact_requirements.{requires_phone, requires_name, requires_email, requires_message, default_inquiry_message}`, `detail.costs_info.{showCostsAndFees, descriptionText}`, `detail.history.{created, last_updated, activated}`, `detail.flags.{student_housing, senior_housing, military_housing, is_mls, trusted}`.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listing_id, building_id, property_type, listing_type, name, title, uri_building, uri_malone, is_active, is_featured, has_special_offers, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, description, short_description, photos[], photo_count, amenities[], num_units, furnished, website, website_original}`, `detail.pricing.summary.{price_low, price_high, beds_low, beds_high, baths_low, baths_high, sqft_low, sqft_high}`, `detail.pricing.by_unit_type.1.{bedsLow, bedsHigh, priceLow, priceHigh, bathsLow, bathsHigh, sqFtLow, sqFtHigh, names}`, `detail.units[].{model_id, name, type, beds, baths, sqft, price_low, price_high}`, `detail.address.{street, city, state, zip, latitude, longitude}`, `detail.amenity_categories[].{category, subtypes[]}`, `detail.pet_policy[].{type, allowed, max_number, size}`, `detail.neighborhood.{name, type, resource_id}`, `detail.breadcrumbs[].{name, type, resource_id}`, `detail.contact.{company, agent_name, phone, website, member_since}`, `detail.contact_requirements.{requires_phone, requires_name, requires_email, requires_message, default_inquiry_message}`, `detail.costs_info.{showCostsAndFees, descriptionText}`, `detail.history.{created, last_updated, activated}`, `detail.flags.{student_housing, senior_housing, military_housing, is_mls, trusted}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[].{id, name, type, resource_id, area_id, state, city, zip, neighborhood, county, uri}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, building_id, property_type, listing_type, name, title, uri_malone, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, activated, updated, is_active, is_featured, has_special_offers, photo_count, photos[], amenities[], description, company}`, `searchResults[].address.{street, city, state, zip, latitude, longitude}`, `searchResults[].building.{id, uri}`, `searchResults[].flags.{student_housing, senior_housing, military_housing}`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, building_id, property_type, listing_type, name, title, uri_malone, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, activated, updated, is_active, is_featured, has_special_offers, photo_count, photos[], amenities[], description, company}`, `searchResults[].address.{street, city, state, zip, latitude, longitude}`, `searchResults[].building.{id, uri}`, `searchResults[].flags.{student_housing, senior_housing, military_housing}`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, building_id, property_type, listing_type, name, title, uri_malone, price, price_high, beds, beds_high, baths, baths_high, sqft, sqft_high, activated, updated, is_active, is_featured, has_special_offers, photo_count, photos[], amenities[], description, company}`, `searchResults[].address.{street, city, state, zip, latitude, longitude}`, `searchResults[].building.{id, uri}`, `searchResults[].flags.{student_housing, senior_housing, military_housing}`.
