# Dubizzle (`dubizzle.realtyapi.io`)

Data from dubizzle.com. Region: UAE. 12 endpoints, all `GET`.

**Needs a monthly RealtyAPI plan.** Free-tier keys get HTTP 402 here; use a free site for the same job when the user has no plan.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py dubizzle <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Get full Dubizzle listing details by listing_id + category_id. The two-field key is intentional — Dubizzle namespaces listings by category (apartment, villa, office, ...), and you'll always have both fields together from any /search/ or /autocomplete response. Returns the listing payload (price, beds, baths, area,...

- `listing_id` (required): Dubizzle numeric listing id from any /search/ result's listing_id field. e.g. `17639353`
- `category_id` (required): Dubizzle category id paired with listing_id (every search result has it as category_id). Common values: - 31 — apartment / studio / hotel apartment - 50 — villa / compound - 49 — townhouse - 1772 — penthouse / duplex -. e.g. `31`

### `/details/byurl`

Get full listing details from a Dubizzle listing URL. The slug is parsed for the property type + SEO id and matched back to a listing via Algolia, then routed to /details/byid. Both long URLs (e.g. /property-for-sale/residential/apartment/2026/...) and short URLs (/t/..., /s/...) work — short URLs are resolved via a...

- `url` (required): Dubizzle listing URL (long form or short form). e.g. `https://dubai.dubizzle.com/property-for-sale/residential/apartment/2026/6/26/vacant-in-sept-fully-furnished-marina-v-...`

Answer fields seen in live calls (11 Dec 2026), first 70 of 110: `message`, `source`, `detail.{listing_id, category_id, external_id, url_ar, short_url, title, description, price, currency, price_band, rent_frequency, bedrooms, bathrooms, area_sqft, property_age, furnishing, completion_status, purpose, sale_type, is_premium, is_verified, verification_state, posted_on, verified_at, rera_details, video_url, tour_url, photos[], photo_count, has_dld_history, source_data, dld_info}`, `detail.url.{en, ar}`, `detail.location.{city, loc, place_id, lat, lng}`, `detail.agent.{id, name, slug, phone, email, photo}`, `detail.agency.{name, slug, email, tier}`, `detail.amenities[].value`, `detail.similar_listings[].{listing_id, title, description, price, currency, rent_frequency, bedrooms, bathrooms, area_sqft, furnished, added_at, photos[]}`, `detail.similar_listings[].location.{city, neighborhood, address}`, `detail.similar_listings[].agent.{name, slug, phone}`.

Full field list: `references/fields/dubizzle.md`.

## Search Dubizzle

### `/autocomplete`

Dubizzle location autocomplete. Returns neighborhoods, landmarks, developments, cities, and buildings with their internal id and type — pass that id to /search/bylocationid for the cleanest search experience. This is the same autocomplete the Dubizzle website's search box uses.

- `query` (required): Search query (city / neighborhood / building / landmark). Examples: Dubai Marina, Abu Dhabi, Palm Jumeirah, Business Bay. e.g. `Dubai Marina`
- `hitsPerPage`: Results per page. Default: 25. e.g. `25`
- `page`: 0-based page number. Default: 0. e.g. `0`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, name, name_ar, type, parent_id, city, slug, lat, lng, property_listings_count}`.

### `/search/bylocation`

Search Dubizzle listings by free-text location name. The query is resolved through /autocomplete to a locationId (neighborhood / landmark / building / city) and the search runs against that. If you already have a locationId from a prior /autocomplete call, use /search/bylocationid instead to skip the resolution step....

- `locationName` (required): Free-text location: city, neighborhood, building, landmark. The query is resolved through Dubizzle's own location autocomplete. Examples: Dubai Marina, Downtown Dubai, Palm Jumeirah, Business Bay, Abu Dhabi. e.g. `Dubai Marina`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Dubizzle hard-caps at 50. e.g. `35`
- `sortOrder`: one of `Featured`, `Price_Low_to_High`, `Price_High_to_Low`. Sort order for the result list. Default: Featured (Dubizzle's relevance ranking). - Featured — Dubizzle's weighted ranking (default) - Price_Low_to_High - Price_High_to_Low
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — rentals (pair with rentFrequency) Dubizzle does not expose a Sold status via search — sold / transacted prices live behind /details/dld
- `category`: one of `Residential`, `Commercial`. Top-level property bucket. Default: Residential. - Residential — apartments, villas, townhouses, penthouses, studios, compounds, hotel apartments, residential land - Commercial — offices, shops, warehouses, buildings,
- `propertyType`: Comma-separated property types. Case / space / synonym tolerant. Residential (use with category=Residential): Apartment, Villa, Townhouse, Penthouse, Studio, Compound, Hotel_Apartment, Land. Commercial (use with
- `priceRange`: Price range in AED. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:2000000 - For a Range: min:500000,max:2000000
- `areaRange`: Living area range in square feet. Possible Inputs: - For Minimum: min:800 - For Maximum: max:2500 - For a Range: min:800,max:2500
- `bedrooms`: Bedroom count. Examples: 1, 2, 3. Studio: pass 0 or studio
- `bathrooms`: Bathroom count. Examples: 1, 2, 3
- `completionStatus`: one of `All`, `Ready`, `Off_Plan`. Construction status. - All — no filter (default). - Ready — already built and habitable. - Off_Plan — under-construction / pre-launch / off-plan
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status. - All — no filter (default). - Furnished — fully furnished. - Unfurnished — empty. - Partly_Furnished — semi-furnished
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rental frequency. Only applied when searchType=For_Rent — ignored otherwise. Default when renting: Yearly (Dubai market default)
- `isVerified`: Set to true to return only Dubizzle TruCheck-verified listings (Dubizzle staff has physically inspected and confirmed the listing)
- `hasVideo`: Set to true to return only listings with a video tour attached
- `has360`: Set to true to return only listings with a 360° / virtual tour
- `listedBy`: one of `Agent`, `Landlord`, `Developer`. Restrict to listings by a specific lister type. - Agent — listed by a registered Dubizzle agent (the bulk of the inventory). - Landlord — listed directly by the property owner (~0.1% of inventory). - Developer —
- `amenities`: Comma-separated amenity filters (results must include all of them). Case / underscore / synonym tolerant. Common aliases: pool, gym, parking, central_ac, garden, spa, jacuzzi, playground, concierge, cctv, internet,
- `keywords`: Free-text keyword filter. Matches listing title, description, and reference id. Examples: pool, sea view, Ref ID 123456, urgent sale

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `resolved_location.{id, name, name_ar, type, parent_id, city, slug, lat, lng, property_listings_count}`, `searchResults[].{listing_id, category_id, category_slug, category_names[], short_url, title, description, price, currency, bedrooms, bathrooms, area_sqft, furnished, completion_status, is_verified, is_featured, added_at, updated_at, photos[], photo_count, has_video}`, `searchResults[].url.{en, ar}`, `searchResults[].rent_frequency.{en, ar}`, `searchResults[].location.{city, neighborhood, neighborhood_id, lat, lng}`, `searchResults[].location.address.{lvl0, lvl1, lvl2}`, `searchResults[].agent.{id, name, slug, photo, phone, agency_id, agency_name}`.

### `/search/bylocationid`

Search Dubizzle listings by locationId (the internal neighborhood / landmark / building / city id from /autocomplete). This is the recommended search variant when you already have an id — it bypasses the free-text resolution step that /search/bylocation does internally, so it's faster and unambiguous. Supports the...

- `locationId` (required): Dubizzle internal neighborhood / landmark / building / city id. Get it from /autocomplete — every result has an id field. Examples: 63 (Dubai Marina), 6853 (Vida Residences Dubai Marina building). e.g. `63`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Dubizzle hard-caps at 50. e.g. `35`
- `sortOrder`: one of `Featured`, `Price_Low_to_High`, `Price_High_to_Low`. Sort order for the result list. Default: Featured (Dubizzle's relevance ranking). - Featured — Dubizzle's weighted ranking (default) - Price_Low_to_High - Price_High_to_Low
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — rentals (pair with rentFrequency) Dubizzle does not expose a Sold status via search — sold / transacted prices live behind /details/dld
- `category`: one of `Residential`, `Commercial`. Top-level property bucket. Default: Residential. - Residential — apartments, villas, townhouses, penthouses, studios, compounds, hotel apartments, residential land - Commercial — offices, shops, warehouses, buildings,
- `propertyType`: Comma-separated property types. Case / space / synonym tolerant. Residential (use with category=Residential): Apartment, Villa, Townhouse, Penthouse, Studio, Compound, Hotel_Apartment, Land. Commercial (use with
- `priceRange`: Price range in AED. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:2000000 - For a Range: min:500000,max:2000000
- `areaRange`: Living area range in square feet. Possible Inputs: - For Minimum: min:800 - For Maximum: max:2500 - For a Range: min:800,max:2500
- `bedrooms`: Bedroom count. Examples: 1, 2, 3. Studio: pass 0 or studio
- `bathrooms`: Bathroom count. Examples: 1, 2, 3
- `completionStatus`: one of `All`, `Ready`, `Off_Plan`. Construction status. - All — no filter (default). - Ready — already built and habitable. - Off_Plan — under-construction / pre-launch / off-plan
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status. - All — no filter (default). - Furnished — fully furnished. - Unfurnished — empty. - Partly_Furnished — semi-furnished
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rental frequency. Only applied when searchType=For_Rent — ignored otherwise. Default when renting: Yearly (Dubai market default)
- `isVerified`: Set to true to return only Dubizzle TruCheck-verified listings (Dubizzle staff has physically inspected and confirmed the listing)
- `hasVideo`: Set to true to return only listings with a video tour attached
- `has360`: Set to true to return only listings with a 360° / virtual tour
- `listedBy`: one of `Agent`, `Landlord`, `Developer`. Restrict to listings by a specific lister type. - Agent — listed by a registered Dubizzle agent (the bulk of the inventory). - Landlord — listed directly by the property owner (~0.1% of inventory). - Developer —
- `amenities`: Comma-separated amenity filters (results must include all of them). Case / underscore / synonym tolerant. Common aliases: pool, gym, parking, central_ac, garden, spa, jacuzzi, playground, concierge, cctv, internet,
- `keywords`: Free-text keyword filter. Matches listing title, description, and reference id. Examples: pool, sea view, Ref ID 123456, urgent sale

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

### `/search/bycoordinates`

Search Dubizzle listings inside a circular area defined by lat/lon + radius (kilometres). The circle is converted to a bounding-box geo-filter internally (Dubizzle stores _geoloc with lat/lng axes swapped — the API handles the swap, you pass real-world coords). Supports the full Dubizzle filter vocabulary (same shared...

- `latitude` (required): Center latitude (decimal degrees). Example: 25.0808 (Dubai Marina). e.g. `25.0808`
- `longitude` (required): Center longitude (decimal degrees). Example: 55.1402 (Dubai Marina). e.g. `55.1402`
- `radius`: Radius in kilometres. Default 5. e.g. `3`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Dubizzle hard-caps at 50. e.g. `35`
- `sortOrder`: one of `Featured`, `Price_Low_to_High`, `Price_High_to_Low`. Sort order for the result list. Default: Featured (Dubizzle's relevance ranking). - Featured — Dubizzle's weighted ranking (default) - Price_Low_to_High - Price_High_to_Low
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — rentals (pair with rentFrequency) Dubizzle does not expose a Sold status via search — sold / transacted prices live behind /details/dld
- `category`: one of `Residential`, `Commercial`. Top-level property bucket. Default: Residential. - Residential — apartments, villas, townhouses, penthouses, studios, compounds, hotel apartments, residential land - Commercial — offices, shops, warehouses, buildings,
- `propertyType`: Comma-separated property types. Case / space / synonym tolerant. Residential (use with category=Residential): Apartment, Villa, Townhouse, Penthouse, Studio, Compound, Hotel_Apartment, Land. Commercial (use with
- `priceRange`: Price range in AED. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:2000000 - For a Range: min:500000,max:2000000
- `areaRange`: Living area range in square feet. Possible Inputs: - For Minimum: min:800 - For Maximum: max:2500 - For a Range: min:800,max:2500
- `bedrooms`: Bedroom count. Examples: 1, 2, 3. Studio: pass 0 or studio
- `bathrooms`: Bathroom count. Examples: 1, 2, 3
- `completionStatus`: one of `All`, `Ready`, `Off_Plan`. Construction status. - All — no filter (default). - Ready — already built and habitable. - Off_Plan — under-construction / pre-launch / off-plan
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status. - All — no filter (default). - Furnished — fully furnished. - Unfurnished — empty. - Partly_Furnished — semi-furnished
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rental frequency. Only applied when searchType=For_Rent — ignored otherwise. Default when renting: Yearly (Dubai market default)
- `isVerified`: Set to true to return only Dubizzle TruCheck-verified listings (Dubizzle staff has physically inspected and confirmed the listing)
- `hasVideo`: Set to true to return only listings with a video tour attached
- `has360`: Set to true to return only listings with a 360° / virtual tour
- `listedBy`: one of `Agent`, `Landlord`, `Developer`. Restrict to listings by a specific lister type. - Agent — listed by a registered Dubizzle agent (the bulk of the inventory). - Landlord — listed directly by the property owner (~0.1% of inventory). - Developer —
- `amenities`: Comma-separated amenity filters (results must include all of them). Case / underscore / synonym tolerant. Common aliases: pool, gym, parking, central_ac, garden, spa, jacuzzi, playground, concierge, cctv, internet,
- `keywords`: Free-text keyword filter. Matches listing title, description, and reference id. Examples: pool, sea view, Ref ID 123456, urgent sale

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

### `/search/bypolygon`

Search Dubizzle listings inside an arbitrary polygon (GeoJSON ring). The polygon coordinates are stored swapped internally to match Dubizzle's swapped _geoloc axes — pass real-world lon lat pairs, the API handles the swap. Supports the full Dubizzle filter vocabulary (same shared filter set as /search/bylocation).

- `polygon` (required): Polygon ring as lon lat,lon lat,... (longitude first — GeoJSON convention). The ring may be open (auto-closed) or explicitly closed (last point = first point). Example: 55.130 25.075,55.155 25.075,55.155 25.095,55.130. e.g. `55.130 25.075,55.155 25.075,55.155 25.095,55.130 25.095,55.130 25.075`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Dubizzle hard-caps at 50. e.g. `35`
- `sortOrder`: one of `Featured`, `Price_Low_to_High`, `Price_High_to_Low`. Sort order for the result list. Default: Featured (Dubizzle's relevance ranking). - Featured — Dubizzle's weighted ranking (default) - Price_Low_to_High - Price_High_to_Low
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — rentals (pair with rentFrequency) Dubizzle does not expose a Sold status via search — sold / transacted prices live behind /details/dld
- `category`: one of `Residential`, `Commercial`. Top-level property bucket. Default: Residential. - Residential — apartments, villas, townhouses, penthouses, studios, compounds, hotel apartments, residential land - Commercial — offices, shops, warehouses, buildings,
- `propertyType`: Comma-separated property types. Case / space / synonym tolerant. Residential (use with category=Residential): Apartment, Villa, Townhouse, Penthouse, Studio, Compound, Hotel_Apartment, Land. Commercial (use with
- `priceRange`: Price range in AED. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:2000000 - For a Range: min:500000,max:2000000
- `areaRange`: Living area range in square feet. Possible Inputs: - For Minimum: min:800 - For Maximum: max:2500 - For a Range: min:800,max:2500
- `bedrooms`: Bedroom count. Examples: 1, 2, 3. Studio: pass 0 or studio
- `bathrooms`: Bathroom count. Examples: 1, 2, 3
- `completionStatus`: one of `All`, `Ready`, `Off_Plan`. Construction status. - All — no filter (default). - Ready — already built and habitable. - Off_Plan — under-construction / pre-launch / off-plan
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status. - All — no filter (default). - Furnished — fully furnished. - Unfurnished — empty. - Partly_Furnished — semi-furnished
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rental frequency. Only applied when searchType=For_Rent — ignored otherwise. Default when renting: Yearly (Dubai market default)
- `isVerified`: Set to true to return only Dubizzle TruCheck-verified listings (Dubizzle staff has physically inspected and confirmed the listing)
- `hasVideo`: Set to true to return only listings with a video tour attached
- `has360`: Set to true to return only listings with a 360° / virtual tour
- `listedBy`: one of `Agent`, `Landlord`, `Developer`. Restrict to listings by a specific lister type. - Agent — listed by a registered Dubizzle agent (the bulk of the inventory). - Landlord — listed directly by the property owner (~0.1% of inventory). - Developer —
- `amenities`: Comma-separated amenity filters (results must include all of them). Case / underscore / synonym tolerant. Common aliases: pool, gym, parking, central_ac, garden, spa, jacuzzi, playground, concierge, cctv, internet,
- `keywords`: Free-text keyword filter. Matches listing title, description, and reference id. Examples: pool, sea view, Ref ID 123456, urgent sale

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

### `/search/byurl`

Run the search that a dubai.dubizzle.com search URL represents. The category (apartment / villa / ...) and purpose (for-sale / for-rent) are parsed from the path segments and applied to the search. Useful for replaying a search you've curated in the Dubizzle UI without translating its filter URL by hand.

- `url` (required): Dubizzle search URL. The category + purpose are parsed from the path; the search is replayed against Dubizzle's Algolia index. Example: https://dubai.dubizzle.com/property-for-sale/residential/apartment/. e.g. `https://dubai.dubizzle.com/property-for-sale/residential/apartment/`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Dubizzle hard-caps at 50. e.g. `35`
- `sortOrder`: one of `Featured`, `Price_Low_to_High`, `Price_High_to_Low`. Sort order for the result list. Default: Featured (Dubizzle's relevance ranking). - Featured — Dubizzle's weighted ranking (default) - Price_Low_to_High - Price_High_to_Low
- `searchType`: one of `For_Sale`, `For_Rent`. Listing operation. Default: For_Sale. - For_Sale — for-sale listings - For_Rent — rentals (pair with rentFrequency) Dubizzle does not expose a Sold status via search — sold / transacted prices live behind /details/dld
- `category`: one of `Residential`, `Commercial`. Top-level property bucket. Default: Residential. - Residential — apartments, villas, townhouses, penthouses, studios, compounds, hotel apartments, residential land - Commercial — offices, shops, warehouses, buildings,
- `propertyType`: Comma-separated property types. Case / space / synonym tolerant. Residential (use with category=Residential): Apartment, Villa, Townhouse, Penthouse, Studio, Compound, Hotel_Apartment, Land. Commercial (use with
- `priceRange`: Price range in AED. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:2000000 - For a Range: min:500000,max:2000000
- `areaRange`: Living area range in square feet. Possible Inputs: - For Minimum: min:800 - For Maximum: max:2500 - For a Range: min:800,max:2500
- `bedrooms`: Bedroom count. Examples: 1, 2, 3. Studio: pass 0 or studio
- `bathrooms`: Bathroom count. Examples: 1, 2, 3
- `completionStatus`: one of `All`, `Ready`, `Off_Plan`. Construction status. - All — no filter (default). - Ready — already built and habitable. - Off_Plan — under-construction / pre-launch / off-plan
- `furnishing`: one of `All`, `Furnished`, `Unfurnished`, `Partly_Furnished`. Furnishing status. - All — no filter (default). - Furnished — fully furnished. - Unfurnished — empty. - Partly_Furnished — semi-furnished
- `rentFrequency`: one of `Yearly`, `Monthly`, `Weekly`, `Daily`. Rental frequency. Only applied when searchType=For_Rent — ignored otherwise. Default when renting: Yearly (Dubai market default)
- `isVerified`: Set to true to return only Dubizzle TruCheck-verified listings (Dubizzle staff has physically inspected and confirmed the listing)
- `hasVideo`: Set to true to return only listings with a video tour attached
- `has360`: Set to true to return only listings with a 360° / virtual tour
- `listedBy`: one of `Agent`, `Landlord`, `Developer`. Restrict to listings by a specific lister type. - Agent — listed by a registered Dubizzle agent (the bulk of the inventory). - Landlord — listed directly by the property owner (~0.1% of inventory). - Developer —
- `amenities`: Comma-separated amenity filters (results must include all of them). Case / underscore / synonym tolerant. Common aliases: pool, gym, parking, central_ac, garden, spa, jacuzzi, playground, concierge, cctv, internet,
- `keywords`: Free-text keyword filter. Matches listing title, description, and reference id. Examples: pool, sea view, Ref ID 123456, urgent sale

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.

## Property Details - Specific

### `/details/similar`

Similar listings for a given Dubizzle listing — uses Dubizzle's own content-first similar_ads endpoint (location + price + property-type aware). This is cheaper than running a /search/ call with the same filters because Dubizzle precomputes the similarity ranking. Useful for 'you might also like' panels and...

- `listing_id` (required): Dubizzle numeric listing id from any /search/ result. e.g. `17426583`
- `category_id` (required): Dubizzle category id paired with listing_id (same value you'd pass to /details/byid). e.g. `31`
- `count`: Number of similar listings to return. Default: 12. e.g. `12`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{listing_id, category_id, category_slug, category_names[], short_url, title, description, price, currency, rent_frequency, bedrooms, bathrooms, area_sqft, furnished, completion_status, is_verified, is_featured, added_at, updated_at, photos[], photo_count, has_video}`, `searchResults[].url.{en, ar}`, `searchResults[].location.{city, neighborhood, neighborhood_id, lat, lng}`, `searchResults[].location.address.{lvl0, lvl1, lvl2, lvl3, lvl4, lvl5}`, `searchResults[].agent.{id, name, slug, photo, phone, agency_id, agency_name}`.

### `/details/dld`

Dubai Land Department (DLD) information for a listing — RERA registration, building info, ownership / transaction history. This is Dubizzle's exclusive integration with the Dubai Land Department and is the canonical source for sold / transacted prices in Dubai (Dubizzle does not expose a Sold status via /search/; sold...

- `listing_id` (required): Dubizzle numeric listing id. e.g. `17426583`
- `category_id` (required): Dubizzle category id paired with listing_id. e.g. `31`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `dld_info.{dubailand_listing_validation_url, offplan_project_info[], property_availability_status}`.

## Find an Agent

### `/agent/details`

Get a Dubizzle agent's full profile by slug. Returns name, photo, bio, languages, agency, contact info, RERA registration, listing count, and review summary. The slug format is <name>-<dbz_id> (e.g. jamie-neep-192252) and is found in every search-result's agent.slug field.

- `slug` (required): Agent slug in the form <name>-<dbz_id>. Get it from any /search/ result's agent.slug field. Example: jamie-neep-192252. e.g. `jamie-neep-192252`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, name, slug, phone, email, bio, photo, total_listings}`, `agent.agency.{id, name, slug, logo}`, `agent.languages[].{ar, en}`, `agent.specialities[].{ar, en}`.

### `/agent/listings`

All listings posted by a specific Dubizzle agent, filtered by the agent's numeric Dubizzle id (which appears in every search result's agent.id field). Supports the full Dubizzle filter vocabulary (same shared filter set as /search/bylocation) so you can narrow an agent's portfolio by searchType, propertyType,...

- `agent_id` (required): Agent's numeric Dubizzle id (NOT the slug). Found in every /search/ result's agent.id field. Example: 192252. e.g. `192252`
- `page`: 1-based page number. e.g. `1`
- `resultCount`: Results per page (1–50). Dubizzle hard-caps at 50. e.g. `35`
- `searchType`: one of `For_Sale`, `For_Rent`. Filter the agent's portfolio by listing operation
- `category`: one of `Residential`, `Commercial`. Top-level property bucket
- `propertyType`: Comma-separated property types — same vocabulary as /search/bylocation. Examples: Apartment, Villa,Townhouse
- `priceRange`: Price range in AED. Possible Inputs: - For Minimum: min:500000 - For Maximum: max:2000000 - For a Range: min:500000,max:2000000
- `bedrooms`: Bedroom count. Examples: 1, 2, 3. Studio = 0 or studio
- `sortOrder`: one of `Featured`, `Price_Low_to_High`, `Price_High_to_Low`. Sort order. Default: Featured
- `listedBy`: one of `Agent`, `Landlord`, `Developer`. Restrict to listings by a specific lister type. - Agent — listed by a registered Dubizzle agent (the bulk of the inventory). - Landlord — listed directly by the property owner (~0.1% of inventory). - Developer —
- `amenities`: Comma-separated amenity filters (results must include all of them). Case / underscore / synonym tolerant. Common aliases: pool, gym, parking, central_ac, garden, spa, jacuzzi, playground, concierge, cctv, internet,
- `keywords`: Free-text keyword filter. Matches listing title, description, and reference id. Examples: pool, sea view, Ref ID 123456, urgent sale

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[]`.
