---
name: listing-monitor
description: Use when the user wants to keep an eye on listings over time - new homes that match a saved search, price cuts, status changes (pending, sold, back on market), or changes to specific properties they're tracking - and get a report of what changed since last time. Works on any site with a search endpoint. For ongoing email alerts on specific US properties, points the user to RealtyAPI's hosted Watchlist.
allowed-tools: Bash, Read, Write, WebFetch
version: 2.0.0
author: RealtyAPI
license: MIT
homepage: https://www.realtyapi.io
repository: https://github.com/realtyapi/real-estate-research-skills
metadata:
  openclaw:
    requires:
      env:
        - REALTYAPI_API_KEY
    primaryEnv: REALTYAPI_API_KEY
    homepage: https://www.realtyapi.io
    tags:
      - real-estate
      - alerts
      - monitoring
      - price-drops
      - new-listings
      - watchlist
---

# Listing Monitor

## Overview

Run a search, save a snapshot, and on the next run report exactly what changed: new listings, price changes with the percent, status changes, and listings that dropped out of the search. The snapshot lives in a small JSON file, so it works across sessions and with any scheduler the user already has.

Two kinds of watching:

- **A search** ("new 3-beds under $500k in 78704"): this skill runs it and diffs it with `scripts/snapshot_diff.py`.
- **Specific US properties** ("tell me if these 12 homes change price or go pending"): the hosted [RealtyAPI Watchlist](https://www.realtyapi.io/dashboard?tab=watchlist) does this without the agent running. It checks Zillow, Redfin or Realtor.com on a schedule and emails the user when price, status or other chosen fields change. Free accounts can watch 5 properties daily; paid plans watch hundreds hourly. Each check costs 2 credits. Suggest it when the user wants alerts to keep coming after this conversation.

Use `realtyapi-api` for calls: `python3 ../realtyapi-api/scripts/rapi.py <site> <path> name=value`.

## When to use

- "Check every morning for new listings in Decatur under $400k."
- "What changed on my saved Redfin search since last week?"
- "Track price cuts on 2-beds in Dubai Marina."
- "Watch these 20 addresses and tell me when any go pending."

## Data sources

Any search endpoint works. Map each result to the record the diff script reads: `id` (required), `price`, `status`, `address`, `url`, `beds`, `baths`, `sqft`.

| Site | Search | id | price | status | url |
|---|---|---|---|---|---|
| Realtor.com | `/search/bylocation` or `/search/byurl` | `property_id` | `list_price` | `status` | `href` |
| Redfin | `/search/bylocation` or `/search/byurl` | `homeData.propertyId` | `homeData.priceInfo.amount` | `homeData.listingMetadata.searchStatus` | `https://www.redfin.com` + `homeData.url` |
| Zillow (plan) | `/search/byaddress` or `/search/byurl` | `property.zpid` | `property.price.value` | `property.listing.listingStatus` | `https://www.zillow.com/homedetails/{zpid}_zpid/` |
| Rightmove | `/search/bylocation` | `id` | `price` | `status` | `https://www.rightmove.co.uk/properties/{id}` |
| Domain | `/search/bylocation` | `id` | parse `price` text | `lifecycleStatus` | `listingUrl` |
| Property Finder | `/search/bylocation` | `id` | `price` | (none) | `url` |

## Workflow

1. **Define the watch** and give it a name: site, endpoint, parameters. A pasted search link goes to that site's `/search/byurl`. Sort by newest so new listings land on page 1.
2. **Run the search** with `--fresh` so the 24-hour cache doesn't hide changes: `python3 ../realtyapi-api/scripts/rapi.py realtor /search/bylocation location=78704 searchType=For_Sale priceRange=max:500000 bedsRange=min:3 sortOrder=Newest resultCount=200 --fresh --out /tmp/watch.json`
3. **Normalise** the results to records with the mapping above (a few lines of Python or `jq`) and save them as `today.json`.
4. **Diff:** `python3 scripts/snapshot_diff.py --state watches/<name>.json --current today.json`. The first run saves a baseline and reports the count. Later runs list new, changed and gone listings, then save the new snapshot.
5. **Report** only what changed, newest and biggest cuts first. If nothing changed, say so in one line.
6. **Repeat on a schedule** if the user wants: their agent's scheduler, cron, or a CI job running the same two commands. For ongoing alerts on specific US homes, point them to the hosted Watchlist instead.

Cost: one call per page per run. A daily watch on one page is about 30 calls a month.

## Output format

```markdown
# {watch name}: changes since {last run}

**New ({n})**
| Address | Price | Bd / Ba | Sqft | Link |

**Price changes ({n})**
| Address | Was | Now | Change | Link |

**Status changes ({n})**
| Address | Was | Now | Link |

**No longer in the search ({n})**: {addresses}. They may have sold, been withdrawn, or moved past the first page.
```

## Common pitfalls

- **Use `--fresh`** on monitor runs. Cached answers would show no changes.
- **Gone isn't sold.** A listing can leave the results because of paging, re-sorting or a filter edge. Check one with a details call before calling it sold.
- **Keep the parameters identical** between runs, including `resultCount` and sort. Changing them shows fake new and gone listings.
- **Ids are per site.** Don't merge snapshots from different sites into one state file.
