# Real Estate Research Skills for AI Agents

Give your AI agent live data from Zillow, Redfin, Realtor.com, Rightmove, Property Finder, Bayut, Domain, Airbnb and 20+ other property sites, plus the know-how to turn it into comps, rent estimates, deal numbers, market reports and more.

Powered by [RealtyAPI](https://www.realtyapi.io/?utm_source=github&utm_medium=skills&utm_campaign=real-estate-research-skills). Every number comes from a live listing page and links back to it.

## Get started

**1. Get a free API key.** Sign up at [realtyapi.io](https://www.realtyapi.io/?utm_source=github&utm_medium=skills&utm_campaign=real-estate-research-skills), then copy your key from [Dashboard, Settings, API Keys](https://www.realtyapi.io/dashboard?tab=settings&section=keys&utm_source=github&utm_medium=skills&utm_campaign=real-estate-research-skills). The free plan gives you 250 calls a month, no card needed.

**2. Install the skills.**

```bash
npx skills add realtyapi/real-estate-research-skills
```

This works with Claude Code, Cursor, Codex, GitHub Copilot, Gemini CLI, Windsurf and any agent that reads [Agent Skills](https://agentskills.io). In Claude Code you can also install it as a plugin: `/plugin marketplace add realtyapi/real-estate-research-skills`, then `/plugin install real-estate-research-skills@realtyapi`.

**3. Add your key.**

```bash
export REALTYAPI_API_KEY=rt_your_key_here
```

**4. Ask your agent.** For example:

```text
Here's a Redfin link. Is it priced fairly? Pull the comps.
What would this house rent for, and does it cash flow with 25% down?
Give me a market snapshot for Tampa 33611.
How much would a 2-bed Airbnb in Gatlinburg make?
Compare 2-bed prices and rents in Dubai Marina and JVC.
```

See what the answers look like in [examples](examples/): a CMA in Austin, a Cleveland rental deal, Dubai Marina and Bondi Beach yields, an Airbnb cabin in Gatlinburg and more, all from live data.

## What's inside

| Skill | What it does |
|---|---|
| `property-research` | Full brief on one home: facts, history, value estimates from each site, schools, climate risk |
| `comparative-market-analysis` | Sold comps and a value range for a home |
| `listing-search` | Shortlists homes for sale, sold or for rent on any site we cover |
| `rent-estimate` | Market rent for a home, with rental comps |
| `rental-property-analyzer` | Cash flow, cap rate, cash-on-cash, DSCR and BRRRR numbers for a deal |
| `investment-deal-finder` | Price cuts, stale listings, below-estimate homes, off-market homes and auctions |
| `market-snapshot` | One-page report on a city or ZIP: prices, days on market, inventory, rents |
| `neighborhood-comparison` | Areas side by side: prices, rents, schools, walkability, risks |
| `short-term-rental-analysis` | Airbnb and Vrbo nightly rates and revenue range |
| `agent-finder` | Find, vet or recruit agents by their sales and reviews |
| `listing-monitor` | Watches a search and reports new listings and price cuts |
| `bulk-property-lookup` | Fills a spreadsheet of addresses with property data |
| `commercial-property-search` | Commercial space and businesses for sale on LoopNet |
| `uk-property-research` | Rightmove listings, Land Registry sold prices, leases, rents and yields |
| `uae-property-research` | Property Finder, Bayut and Dubizzle prices, rents, yields and off-plan projects |
| `australia-property-research` | Domain and realestate.com.au listings, sold results and rentals |
| `realtyapi-api` | Direct access to all 400+ endpoints, used by the skills above |

## Good to know

- Most calls cost 1 credit, and empty or "not found" answers count too. The skills cache answers for a day and tell you before any job needs more than about 20 calls.
- Zillow, Trulia, StreetEasy, HotPads, Bayut, Dubizzle and realestate.com.au need a [paid plan](https://www.realtyapi.io/pricing?utm_source=github&utm_medium=skills&utm_campaign=real-estate-research-skills). On the free plan the skills use Redfin, Realtor.com and other free sites instead.
- Estimates are research, not appraisals or financial advice.

## Links

[Website](https://www.realtyapi.io/?utm_source=github&utm_medium=skills&utm_campaign=real-estate-research-skills) · [Docs](https://www.realtyapi.io/docs/introduction?utm_source=github&utm_medium=skills&utm_campaign=real-estate-research-skills) · [Pricing](https://www.realtyapi.io/pricing?utm_source=github&utm_medium=skills&utm_campaign=real-estate-research-skills) · [All endpoints](https://www.realtyapi.io/llms.txt)

MIT license.
