# Cian: every answer field seen

Complete field lists from live calls on 11 Dec 2026. The main reference (`../cian.md`) shows the most useful ones.

### `/autocomplete`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{id, type, regionId, name, fullName, address}`.

### `/newbuilding/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, name, url, address, region, completionYear, status, class, materials[], totalArea, description, housesCount}`, `detail.decoration.formattedType`, `detail.ceilingHeightRange.{from, to}`, `detail.parking[].{type, levels}`, `detail.security[].{id, name}`, `detail.infrastructure[].{id, name}`, `detail.periods[].{queue, text}`, `detail.documents[].{url, name}`, `detail.videoUrls[].{url, type, previewUrl}`.

### `/similar/byid`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `resultCount`, `searchResults[]`.

### `/agent/details`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, name, companyName, avatarUrl, email, isDeveloper, age, status, regions[], skills[], socialProfiles[], hasFairplay, hasRgrParticipation, reviewsCount, rating, offersCount}`, `agent.moderationInfo.{isUserIdentified, isUserIdentifiedByDocuments}`.

### `/agent/offers`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `group`, `total`, `nextPage`, `resultCount`, `searchResults[]`.
