# Bayut (`bayut.realtyapi.io`)

Data from bayut.com. Region: UAE. 7 endpoints, all `GET`.

**Needs a monthly RealtyAPI plan.** Free-tier keys get HTTP 402 here; use a free site for the same job when the user has no plan.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py bayut <path> name=value ...` (from the realtyapi-api skill folder).

## Other

### `/autocomplete`

get autocomplete results.

- `query` (required): Type any term or phrase you are familiar with. For example: dubai. e.g. `dubai`
- `hitsPerPage`: No of result to be shown per page. Default: 25. e.g. `25`
- `page`: For pagination purpose Default: 0. e.g. `0`

Answer fields seen in live calls (11 Dec 2026): `message`, `status_code`, `data.hits[].{id, name, externalID, slug, geo_point[], level, hierarchy[], adCount, aliases[], type, roles, completionStatus, hasChildren, objectID}`, `data.hits[]._geoloc.{lat, lng}`, `data.hits[].geography.{lat, lng}`, `data.{nbHits, page, nbPages, hitsPerPage, query}`.

### `/search/property` property/search

search any property.

- `location_external_id` (required): The location_external_id field returned in /auto-complete endpoint. e.g. `6901`
- `purpose` (required): one of `for-rent`, `for-sale`
- `hitsPerPage`: e.g. `25`
- `page`: e.g. `0`
- `category`: One of the followings : residential or commercial. e.g. `residential`
- `rent_frequency`: One of the following : monthly or yearly or weekly or daily. e.g. `yearly`
- `rooms`
- `baths`
- `min_price`
- `max_price`
- `min_area`
- `max_area`
- `furnishingStatus`: One of the following : unfurnished or furnished
- `agency_external_ids`: agency_external_ids fields returned in /agencies/search endpoint. Separated by comma for multiple agencies. Ex : 7737,5002
- `category_external_id`: Apartment -> 4/Townhouses -> 16/Villas -> 3/Penthouses -> 18/Hotel Apartments -> 21/Villa Compound -> 19/Residential Plot -> 14/Residential Floor -> 12/Residential Building -> 17/Office -> 5/Shop -> 6/Warehouse ->
- `product`: one of `superhot`, `hot`
- `hasFloorplan`
- `hasPanorama`
- `hasVideo`
- `completionStatus`: One of the followings : under-construction or completed Only work when purpose is \\\\\\\\\\\\\\\"for-sale\\\\\\\\\\\\\\\"

Answer fields seen in live calls (11 Dec 2026), first 70 of 106: `message`, `status_code`, `datan.hits[].{id, state, purpose, price, product, productLabel, productVariant, rentFrequency, referenceNumber, title, externalID, slug, location[], category[], createdAt, updatedAt, reactivatedAt, rooms, baths, area, pricePerArea, photoCount, contactName, hash, isVerified, furnishingStatus, type, completionStatus, hasProject, hasMatchingFloorPlans, hidePrice, v6ReactivatedAt, v6RentTermRank, rentTermRank, photos[]}`, `datan.hits[]._geoloc.{lat, lng}`, `datan.hits[].geography.{lat, lng}`, `datan.hits[].coverPhoto.{id, title, url, urls}`, `datan.hits[].phoneNumber.{mobile, phone, whatsapp, proxyPhone}`, `datan.hits[].contactMethodAvailability.{whatsapp, sms, email, call}`, `datan.hits[].agency.{name, externalID, location, slug}`, `datan.hits[].verification.status`, `datan.hits[].ownerAgent.{externalID, name, slug, state}`, `datan.{nbHits, page, nbPages, hitsPerPage, query}`, `datan.hits[].project.{externalID, completionStatus, agency}`.

Full field list: `references/fields/bayut.md`.

### `/details/property` property/details

details of property.

- `property_external_id` (required): The value of externalD returned in /properties/search endpoint. e.g. `16062432`

Answer fields seen in live calls (11 Dec 2026), first 70 of 126: `message`, `status_code`, `source`, `data.{id, state, purpose, price, product, productLabel, productVariant, referenceNumber, title, externalID, slug, createdAt, updatedAt, reactivatedAt, rooms, baths, area, pricePerArea, photoCount, contactName, hash, isVerified, furnishingStatus, type, completionStatus, hasProject, hidePrice, plotArea, v6ReactivatedAt, v6RentTermRank, rentTermRank}`, `data._geoloc.{lat, lng}`, `data.geography.{lat, lng}`, `data.location[].{level, externalID, name, slug}`, `data.category[].{level, externalID, name, slug}`, `data.project.{id, externalID, completionStatus}`, `data.project.agency.{externalID, name, slug}`, `data.coverPhoto.{id, title, url}`, `data.phoneNumber.{mobile, whatsapp, proxyPhone}`, `data.contactMethodAvailability.{email, call}`, `data.agency.{name, externalID, location, slug}`, `data.verification.status`, `data.ownerAgent.{externalID, name, slug, state}`, `data.paymentPlanSummaries[].breakdown.downPaymentPercentage`.

Full field list: `references/fields/bayut.md`.

## Agent

### `/truBroker/agent`

get /truBroker/agent.

- `location_external_id` (required): Get it from /autocomplete. e.g. `5152`
- `hitsPerPage`: e.g. `25`
- `page`: e.g. `1`
- `category`: one of `residential`, `commercial`
- `purpose`: one of `for-sale`, `for-rent`
- `completionStatus`: one of `completed`, `under-construction`

Answer fields seen in live calls (11 Dec 2026), first 70 of 117: `message`, `status_code`, `source`, `data.hits[].{id, externalID, name, sale_count, rent_count, trucheck_count, check_count, about_user, user_image, user_image_id, slug, isHighlyResponsive, isQualityLister, isTruBroker, totalXP, activeInEmirate, hasBadges, hash, proxy_mobile, proxy_phone, cell, phone, whatsapp, proxy_whatsapp, email, agentAdStoriesCount}`, `data.hits[].detailedAdCountStats.{0, 5002, 5003, 5093, 5136, 5274, 5281, 5304, 5305, 5460, 5469, 5470, 5814, 5968, 6768, 7152, 7153, 7498, 8288, 8427, 8429, 8471, 8519, 8520, 8835, 8902, 9026, 9027, 9032}`, `data.hits[].bestDefaultFiltersForLeaderboard.{category, purpose, completionStatus}`, `data.hits[].agency.{name, slug, locations[]}`, `data.hits[].contactMethodAvailability.{email, call}`, `data.{nbHits, page, nbPages, hitsPerPage}`.

Full field list: `references/fields/bayut.md`.

### `/details/agency` agency/details

details of the agency.

- `agency_external_id` (required): The value of agency externalID returned in /properties/search endpoint. e.g. `10499`

Answer fields seen in live calls (11 Dec 2026): `message`, `status_code`, `source`, `data[]`.

### `/details/agent` agent/details

get agent details.

- `agent_slug` (required): The value of hits -> slug field returned in /agency/details endpoint. e.g. `salma-mohamed-mahmoud-hashem-2521536`

Answer fields seen in live calls (11 Dec 2026), first 70 of 205: `message`, `status_code`, `source`, `data.{id, externalID, name, sale_count, rent_count, trucheck_count, check_count, about_user, specialities[], speciality_codes[], user_langs[], language_codes[], user_image, user_image_id, slug, service_areas_external_ids[], service_areas[], isHighlyResponsive, isQualityLister, isTruBroker, totalXP, activeInEmirate, hasBadges, hash, proxy_mobile, proxy_phone, cell, cell_numbers[], phone, phone_numbers[], whatsapp, proxy_whatsapp, email, agentAdStoriesCount}`, `data.detailedAdCountStats.{adCountVerificationStatsKeys[], purposeKeys[], categoryBucketKeys[], completionStatusKeys[]}`, `data.bestDefaultFiltersForLeaderboard.locationSlug.{en, ar, zh, ru, de, fr, es, it, nl, da, no, sv}`, `data.bestDefaultFiltersForLeaderboard.{category, purpose, completionStatus}`, `data.stats.{trucheckCount, checkCount, adsCount}`, `data.agency.{external_id, name, slug, type}`, `data.agency.licenses[].number`, `data.agency.phoneNumber.phone`, `data.contactMethodAvailability.{email, call, whatsapp, storyWhatsapp, sms}`.

Full field list: `references/fields/bayut.md`.

### `/agent/agency` agentByAgency

get agent details from agency.

- `agency_external_id` (required): The value of agency externalID returned in /properties/search endpoint. e.g. `10499`

Answer fields seen in live calls (11 Dec 2026): `message`, `status_code`, `source`, `data[]`.
