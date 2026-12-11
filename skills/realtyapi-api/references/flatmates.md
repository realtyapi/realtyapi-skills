# Flatmates (`flatmates.realtyapi.io`)

Data from flatmates.com.au. Region: Australia (share housing). 8 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py flatmates <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full detail for one listing — a room/property (P<id>) or a person/team-up (F<id>). Pass the link from search or a bare numeric id (the prefix is resolved automatically).

- `id` (required): Listing id. Use the link from a search result (P1963101 = property, F4772991 = person), or a bare number. e.g. `1963101`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingKind, type, link, status, memberId, listerName, title, subheading, address, propertyType, bedroomCount, bathroomCount, occupantCount, description, occupantsDescription, internetConnection, parking, parkingDescription, preferences[], images[], activatedAt, earlyBird, disasterRelief}`, `detail.rooms[].{id, status, name, rent, deposit, bills, roomType, bathroomType, furnishings, bedSize, genderPreference, dateAvailable, minStay, maxStay, features[]}`, `detail.location.{suburb, city, state, postcode, country, key, latitude, longitude}`.

### `/details/byurl`

Full listing detail from a flatmates.com.au listing URL. The trailing P…/F… token in the URL is the listing id.

- `url` (required): A flatmates.com.au listing URL. e.g. `https://flatmates.com.au/share-house-sydney-lidcombe-2141-P1963101`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, listingKind, type, link, status, memberId, listerName, title, subheading, address, propertyType, bedroomCount, bathroomCount, occupantCount, description, occupantsDescription, internetConnection, parking, parkingDescription, preferences[], images[], activatedAt, earlyBird, disasterRelief}`, `detail.rooms[].{id, status, name, rent, deposit, bills, roomType, bathroomType, furnishings, bedSize, genderPreference, dateAvailable, minStay, maxStay, features[]}`, `detail.location.{suburb, city, state, postcode, country, key, latitude, longitude}`.

## Search

### `/search/bylocation`

Search share-accommodation listings by suburb, city, university or postcode. searchType selects rooms available, people looking, or team-ups; combine with the filters below.

- `location` (required): Suburb, city, university or postcode. Comma-separate for multiple, e.g. surry-hills-2010,newtown-2042. e.g. `Sydney`
- `searchType`: one of `rooms`, `people`, `teamups`. Listing type: rooms (rooms/whole properties available), people (people looking for a place), or teamups (groups looking together). Default rooms
- `page`: Page number, 1-based. ~12 results per page (fixed upstream); use the nextPage flag to advance. e.g. `1`
- `sort`: one of `featured`, `newest`, `cheapest`, `mostExpensive`, `earliestAvailable`, `moveEarliest`, `lowestBudget`, `recentlyActive`. Result ordering. Default featured
- `budgetRange`: Weekly rent/budget in AUD. Use min:200, max:450, or min:200,max:450
- `numberOfBedroom`: Exact bedroom count (property listings only)
- `propertyType`: One or more, comma-separated: granny_flat, homestay, one_bed, share_house, shared_room, student_accommodation, studio, whole_property
- `roomType`: private_room or shared_room
- `bathroomType`: ensuite or own
- `furnishingType`: furnished or unfurnished
- `parkingType`: no_parking, off_street_parking or on_street_parking
- `billsIncluded`: Only listings with bills included in the rent
- `propertyAcceptGenderType`: Who the property accepts: couples, females or males
- `propertyAcceptTypes`: Comma-separated: backpackers, children, lgbt_friendly, over_40, pets, retirees, smokers, students
- `flatmateGenderType`: People mode — gender: couples, female, male or no_couples
- `personProfessionTypes`: People mode — comma-separated: backpacker, full_time, part_time, retired, student, unemployed, working_holiday
- `flatmatePreferenceTypes`: People mode — comma-separated: have_kids, have_pets, lgbt, no_kids, no_pets, non_smokers, smoker
- `allFemale`: People mode — all-female households only
- `ageRange`: People mode — age range, e.g. min:20,max:35
- `lengthOfStay`: one_week, two_weeks, four_weeks, six_weeks, two_months, three_months, four_months, six_months, nine_months or one_year
- `dateAvailable`: Available-from date, YYYY-MM-DD
- `keywords`: Free-text keyword filter

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchUrl`, `searchPath`, `searchResults[].{id, link, listingKind, type, heading, label, rent, availability, idVerified, badge, images[], address, bedroomCount, bathroomCount, occupantCount}`.

### `/search/byurl`

Run a search from a flatmates.com.au results URL (e.g. /rooms/sydney). Mode, location(s) and filters are parsed from the URL; any param you also pass overrides the parsed value.

- `url` (required): A flatmates.com.au search-results URL. e.g. `https://flatmates.com.au/rooms/sydney`
- `page`: Page number, 1-based (overrides any ?page= in the URL). e.g. `1`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchUrl`, `searchPath`, `searchResults[].{id, link, listingKind, type, heading, label, rent, availability, idVerified, badge, images[], address, bedroomCount, bathroomCount, occupantCount}`.

### `/search/surrounding`

Listings in the suburbs surrounding the requested location — widens a thin suburb. Accepts the same searchType and filters as /search/bylocation.

- `location` (required): Suburb, city, university or postcode to expand around. Comma-separate for multiple. e.g. `Sydney`
- `searchType`: one of `rooms`, `people`, `teamups`. Listing type: rooms (rooms/whole properties available), people (people looking for a place), or teamups (groups looking together). Default rooms
- `page`: Page number, 1-based. ~12 results per page (fixed upstream); use the nextPage flag to advance. e.g. `1`
- `sort`: one of `featured`, `newest`, `cheapest`, `mostExpensive`, `earliestAvailable`, `moveEarliest`, `lowestBudget`, `recentlyActive`. Result ordering. Default featured
- `budgetRange`: Weekly rent/budget in AUD. Use min:200, max:450, or min:200,max:450
- `numberOfBedroom`: Exact bedroom count (property listings only)
- `propertyType`: One or more, comma-separated: granny_flat, homestay, one_bed, share_house, shared_room, student_accommodation, studio, whole_property
- `roomType`: private_room or shared_room
- `bathroomType`: ensuite or own
- `furnishingType`: furnished or unfurnished
- `parkingType`: no_parking, off_street_parking or on_street_parking
- `billsIncluded`: Only listings with bills included in the rent
- `propertyAcceptGenderType`: Who the property accepts: couples, females or males
- `propertyAcceptTypes`: Comma-separated: backpackers, children, lgbt_friendly, over_40, pets, retirees, smokers, students
- `flatmateGenderType`: People mode — gender: couples, female, male or no_couples
- `personProfessionTypes`: People mode — comma-separated: backpacker, full_time, part_time, retired, student, unemployed, working_holiday
- `flatmatePreferenceTypes`: People mode — comma-separated: have_kids, have_pets, lgbt, no_kids, no_pets, non_smokers, smoker
- `allFemale`: People mode — all-female households only
- `ageRange`: People mode — age range, e.g. min:20,max:35
- `lengthOfStay`: one_week, two_weeks, four_weeks, six_weeks, two_months, three_months, four_months, six_months, nine_months or one_year
- `dateAvailable`: Available-from date, YYYY-MM-DD
- `keywords`: Free-text keyword filter

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `nextPage`, `searchResults[].{id, link, listingKind, type, heading, label, rent, availability, idVerified, badge, images[], address, bedroomCount, bathroomCount, occupantCount}`.

### `/member/listings`

All currently-active listings for one member/lister. Pass the memberId taken from any listing detail's memberId field.

- `memberId` (required): Member id from a listing detail's memberId field. e.g. `4504173`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `memberId`, `resultCount`, `listings[].{id, listingKind, path, rent, availability, images[], heading, address}`.

## Locations & Reference

### `/autocomplete`

Resolve free text (suburb, city, university, train/tram stop or postcode) to the location key used by the search endpoints.

- `input` (required): Search text, e.g. Sydney, Bondi or 2000. e.g. `Sydney`
- `limit`: Max suggestions to return (default 10)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{key, locationType, title, shortTitle}`.

### `/filters`

Static reference of every accepted filter enum value and range format. Takes no parameters.

No parameters.

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `filters.{searchType[], sort[], propertyType[], roomType[], bathroomType[], furnishingType[], parkingType[], billsIncluded[], propertyAcceptGenderType[], propertyAcceptTypes[], flatmateGenderType[], personProfessionTypes[], flatmatePreferenceTypes[], lengthOfStay[], locationType[]}`, `ranges.{budgetRange, ageRange, stayRange, numberOfBedroom, page, dateAvailable, keywords}`.
