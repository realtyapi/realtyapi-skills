# Funda (`funda.realtyapi.io`)

Data from funda.nl. Region: Netherlands. 7 endpoints, all `GET`.

Credits: 1 per call, empty and not-found answers included.

Call: `python3 scripts/rapi.py funda <path> name=value ...` (from the realtyapi-api skill folder).

## Property Details

### `/details/byid`

Full listing detail by Funda id (globalId) — price, areas, rooms, energy label, characteristics, photos and location. Deal type and property type are returned in the response, not taken as inputs.

- `id` (required): Funda listing globalId (the search result's id, e.g. 8049549). Aliases: globalId, listingId. e.g. `8206919`

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `detail.{id, tinyId, url, objectType, offeringType, isSoldOrRented, constructionType, publicationDate, salesHistory, labels[], description, photos[], videos[]}`, `detail.price.{display, value, rentDisplay, rentValue, isAuction}`, `detail.coordinates.{lat, lng}`, `detail.address.{title, subtitle, houseNumber, houseNumberExtension, neighbourhood, neighbourhoodIdentifier, city, province, country}`, `detail.fastView.{livingArea, plotArea, bedrooms, energyLabel}`, `detail.popularity.{views, saves, listedOnFunda}`, `detail.characteristics[].{title, id, items[]}`, `detail.agents[].{id, name, association, phone, logoUrl, bannerUrl, contactingEnabled}`.

### `/details/byurl`

Same full listing detail from a funda.nl listing URL (/detail/koop/huur/.../<id>/). The globalId is resolved from the page, then looked up.

- `url` (required): A funda.nl listing URL, e.g. https://www.funda.nl/detail/koop/amsterdam/appartement-korte-amstelstraat-2-b/44494902/. e.g. `https://www.funda.nl/detail/koop/amsterdam/appartement-korte-amstelstraat-2-b/44494902/`

## Search Funda.nl

### `/search/bylocation`

Search listings by free-text location (city, town, neighbourhood or postcode), resolved to a Funda area. The full filter vocabulary (searchType, price, areas, rooms, energy label, sort…) applies here and on every search endpoint.

- `location` (required): Free-text location: a city (Amsterdam, Utrecht), town, neighbourhood or postcode (1018XS). Resolved to the best-matching Funda area. e.g. `Amsterdam`
- `page`: 1-based page. Funda serves 15 listings per page upstream. Default 1
- `resultCount`: Listings to return, 1–75 (assembled from Funda's 15-per-page). Default 15
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Deal type. For_Sale (default), For_Rent, or Sold (sold listings carry a realised price)
- `propertyType`: Property kind, comma-separated: house, apartment, parking, land, berth. Default: all kinds
- `sortOrder`: one of `Default`, `Price_Low_to_High`, `Price_High_to_Low`, `Newest`, `Oldest`. Result order. Default is Funda's relevance
- `priceRange`: Price in EUR as a range string. For Minimum: min:250000 · For Maximum: max:400000 · For a Range: min:250000,max:400000
- `bedroomsRange`: Bedrooms as a range string. For Minimum: min:2 · For Maximum: max:4 · For a Range: min:2,max:4
- `roomsRange`: Total rooms as a range string. For Minimum: min:3 · For Maximum: max:5 · For a Range: min:3,max:5
- `bathroomsRange`: Bathrooms as a range string. For Minimum: min:1 · For Maximum: max:2 · For a Range: min:1,max:2
- `floorAreaRange`: Living area in m² as a range string. For Minimum: min:75 · For Maximum: max:150 · For a Range: min:75,max:150
- `plotAreaRange`: Plot area in m² as a range string. For Minimum: min:100 · For Maximum: max:500 · For a Range: min:100,max:500
- `energyLabel`: Energy labels, comma-separated: A, A+, B, C, D, E, F, G
- `constructionType`: Build status, comma-separated: new (newly built) or resale (existing)
- `constructionPeriod`: Construction period(s), comma-separated, e.g. from_2001_to_2010, from_2011_to_2020, after_2020, before_1906
- `exteriorSpace`: Outdoor space, comma-separated: garden, balcony, terrace, roofterrace, sunterrace
- `zoning`: Zoning, comma-separated: residential, recreational, office, retail, commercial, agricultural
- `keywords`: Extra free-text keywords matched against listings (e.g. monumentaal, tuin)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, offeringType, objectType, type, status, bedrooms, rooms, floorArea, plotArea, energyLabel, constructionType, zoning, publishDate, availableMediaTypes[], photos[]}`, `searchResults[].price.{value, type, priceType, condition}`, `searchResults[].address.{street, houseNumber, houseNumberSuffix, postalCode, neighbourhood, wijk, city, municipality, province, country}`, `searchResults[].agents[].{id, officeId, name, association, isPrimary, logoUrl, url}`.

### `/search/byarea`

Search by one or more Funda geo identifiers directly. Discover identifiers via /autocomplete (each suggestion's id); same filters as /search/bylocation.

- `area` (required): One or more Funda geo identifiers, comma-separated (e.g. amsterdam, gemeente-amsterdam, amsterdam/jordaan). Get identifiers from /autocomplete. e.g. `amsterdam`
- `page`: 1-based page. Funda serves 15 listings per page upstream. Default 1
- `resultCount`: Listings to return, 1–75 (assembled from Funda's 15-per-page). Default 15
- `searchType`: one of `For_Sale`, `For_Rent`, `Sold`. Deal type. For_Sale (default), For_Rent, or Sold (sold listings carry a realised price)
- `propertyType`: Property kind, comma-separated: house, apartment, parking, land, berth. Default: all kinds
- `sortOrder`: one of `Default`, `Price_Low_to_High`, `Price_High_to_Low`, `Newest`, `Oldest`. Result order. Default is Funda's relevance
- `priceRange`: Price in EUR as a range string. For Minimum: min:250000 · For Maximum: max:400000 · For a Range: min:250000,max:400000
- `bedroomsRange`: Bedrooms as a range string. For Minimum: min:2 · For Maximum: max:4 · For a Range: min:2,max:4
- `roomsRange`: Total rooms as a range string. For Minimum: min:3 · For Maximum: max:5 · For a Range: min:3,max:5
- `bathroomsRange`: Bathrooms as a range string. For Minimum: min:1 · For Maximum: max:2 · For a Range: min:1,max:2
- `floorAreaRange`: Living area in m² as a range string. For Minimum: min:75 · For Maximum: max:150 · For a Range: min:75,max:150
- `plotAreaRange`: Plot area in m² as a range string. For Minimum: min:100 · For Maximum: max:500 · For a Range: min:100,max:500
- `energyLabel`: Energy labels, comma-separated: A, A+, B, C, D, E, F, G
- `constructionType`: Build status, comma-separated: new (newly built) or resale (existing)
- `constructionPeriod`: Construction period(s), comma-separated, e.g. from_2001_to_2010, from_2011_to_2020, after_2020, before_1906
- `exteriorSpace`: Outdoor space, comma-separated: garden, balcony, terrace, roofterrace, sunterrace
- `zoning`: Zoning, comma-separated: residential, recreational, office, retail, commercial, agricultural
- `keywords`: Extra free-text keywords matched against listings (e.g. monumentaal, tuin)

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, offeringType, objectType, type, status, bedrooms, rooms, floorArea, plotArea, energyLabel, constructionType, zoning, publishDate, availableMediaTypes[], photos[]}`, `searchResults[].price.{value, type, priceType, condition}`, `searchResults[].address.{street, houseNumber, houseNumberSuffix, postalCode, neighbourhood, wijk, city, municipality, province, country}`, `searchResults[].agents[].{id, officeId, name, association, isPrimary, logoUrl, url}`.

### `/search/byurl`

Replicate a funda.nl/zoeken search URL — the area and all filters are parsed from the URL. Use page/resultCount to paginate; listing URLs belong to /details/byurl.

- `url` (required): A funda.nl/zoeken search URL, e.g. https://www.funda.nl/zoeken/koop?selected_area=["amsterdam"]&object_type=["house"]. e.g. `https://www.funda.nl/zoeken/koop?selected_area=["amsterdam"]&object_type=["house"]`
- `page`: 1-based page. Funda serves 15 listings per page upstream. Default 1
- `resultCount`: Listings to return, 1–75 (assembled from Funda's 15-per-page). Default 15

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `total`, `nextPage`, `resultCount`, `searchResults[].{id, url, offeringType, objectType, type, status, bedrooms, rooms, floorArea, plotArea, energyLabel, constructionType, zoning, publishDate, availableMediaTypes[], photos[]}`, `searchResults[].price.{value, type, priceType, condition}`, `searchResults[].address.{street, houseNumber, houseNumberSuffix, postalCode, neighbourhood, wijk, city, municipality, province, country}`, `searchResults[].agents[].{id, officeId, name, association, isPrimary, logoUrl, url}`.

### `/autocomplete`

Type-ahead Dutch locations (cities, municipalities, neighbourhoods, streets, postcodes, provinces). Each suggestion's id (geo identifier) feeds /search/byarea.

- `input` (required): Free text to resolve — a city, town, neighbourhood, street or postcode (e.g. Amsterdam, 1018). Alias: query. e.g. `Amsterdam`
- `limit`: Max suggestions to return, 1–25. Default 10

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `resultCount`, `searchResults[].{id, name, type, synonyms[]}`, `searchResults[].centroid.{lat, lng}`, `searchResults[].parents[].{name, id, type}`.

## Find an Agent

### `/agent/details`

Full estate-agent/office (makelaar) profile by Funda office id (or a makelaar url) — name, contact, opening hours, employees, certificates and review scores. Funda has no agent search; this is profile-by-id only.

- `id` (required): Funda office id — the id on a listing's agent (search result's agents[].id), e.g. 24131. Aliases: officeId, agentId. e.g. `24131`
- `url`: Alternative to id: a funda makelaar URL, e.g. https://www.funda.nl/makelaars/amsterdam/24131-de-graaf-groot-makelaars/. The office id is read from the URL

Answer fields seen in live calls (11 Dec 2026): `message`, `source`, `agent.{id, uuid, name, affiliation, type, geoIdentifier, slogan, description, logoUrl, languages[], services[], hasListings, reviewsUrl}`, `agent.contact.{email, phone, website}`, `agent.contact.address.{street, number, addition, postcode, city}`, `agent.openingHours[].{day, byAppointment, times[]}`, `agent.socialMedia.{facebook, instagram, linkedin, twitter, whatsapp}`, `agent.certificates[].{value, description}`, `agent.employees[].{name, function, photoUrl}`, `agent.reviews.{average, count, selectivityPercentage}`, `agent.reviews.sample[].{date, average, transactionType, text}`.
