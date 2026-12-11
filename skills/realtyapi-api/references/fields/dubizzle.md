# Dubizzle: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../dubizzle.md`) shows the most useful ones.

### `/details/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{listing_id, category_id, external_id, url_ar, short_url, title, description, price, currency, price_band, rent_frequency, bedrooms, bathrooms, area_sqft, property_age, furnishing, completion_status, purpose, sale_type, is_premium, is_verified, verification_state, posted_on, verified_at, rera_details, video_url, tour_url, photos[], photo_count, has_dld_history, source_data, dld_info}`, `detail.url.{en, ar}`, `detail.location.{city, loc, place_id, lat, lng}`, `detail.location.path_en.{lvl0, lvl1, lvl2, lvl3, lvl4}`, `detail.agent.{id, name, slug, phone, email, photo, bio}`, `detail.agency.{id, name, slug, rera_no, ded_licence_no, logo, email, tier}`, `detail.amenities[].{id, en, ar, value}`, `detail.building.id`, `detail.building.name.{en, ar}`, `detail.property_info[].label.{en, ar}`, `detail.property_info[].value.{en, ar}`, `detail.property_info[].id`, `detail.similar_listings[].{listing_id, category_id, category_slug, category_names[], short_url, title, description, price, currency, rent_frequency, bedrooms, bathrooms, area_sqft, furnished, completion_status, is_verified, is_featured, added_at, updated_at, photos[], photo_count, has_video}`, `detail.similar_listings[].url.{en, ar}`, `detail.similar_listings[].location.{city, neighborhood, neighborhood_id, address, lat, lng}`, `detail.similar_listings[].agent.{id, name, slug, photo, phone, agency_id, agency_name}`.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, name_ar, type, parent_id, city, slug, lat, lng, property_listings_count}`.

### `/search/bylocation`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `resolved_location.{id, name, name_ar, type, parent_id, city, slug, lat, lng, property_listings_count}`, `searchResults[].{listing_id, category_id, category_slug, category_names[], short_url, title, description, price, currency, bedrooms, bathrooms, area_sqft, furnished, completion_status, is_verified, is_featured, added_at, updated_at, photos[], photo_count, has_video}`, `searchResults[].url.{en, ar}`, `searchResults[].rent_frequency.{en, ar}`, `searchResults[].location.{city, neighborhood, neighborhood_id, lat, lng}`, `searchResults[].location.address.{lvl0, lvl1, lvl2}`, `searchResults[].agent.{id, name, slug, photo, phone, agency_id, agency_name}`.

### `/search/bylocationid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

### `/search/bycoordinates`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

### `/search/bypolygon`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

### `/search/byurl`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

### `/details/similar`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, category_id, category_slug, category_names[], short_url, title, description, price, currency, rent_frequency, bedrooms, bathrooms, area_sqft, furnished, completion_status, is_verified, is_featured, added_at, updated_at, photos[], photo_count, has_video}`, `searchResults[].url.{en, ar}`, `searchResults[].location.{city, neighborhood, neighborhood_id, lat, lng}`, `searchResults[].location.address.{lvl0, lvl1, lvl2, lvl3, lvl4, lvl5}`, `searchResults[].agent.{id, name, slug, photo, phone, agency_id, agency_name}`.

### `/details/dld`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `dld_info.{dubailand_listing_validation_url, offplan_project_info[], property_availability_status}`.

### `/agent/details`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, name, slug, phone, email, bio, photo, total_listings}`, `agent.agency.{id, name, slug, logo}`, `agent.languages[].{ar, en}`, `agent.specialities[].{ar, en}`.

### `/agent/listings`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.
