# Agent Guide — RealtyAPI Skills

This repo contains agent skills for real estate research with [RealtyAPI](https://www.realtyapi.io).
Read this before using or editing them.

## Using the skills

- **Start at the data layer.** `skills/realtyapi-api` is the foundation: it covers
  authentication (`x-realtyapi-key` header), the per-provider base URL
  (`https://<provider>.realtyapi.io`), endpoint discovery, credit costs, and
  pagination. The workflow skills build on it.
- **Discover, don't guess.** Find the right endpoint in
  [`https://www.realtyapi.io/llms.txt`](https://www.realtyapi.io/llms.txt), then read
  the provider's keyless OpenAPI spec at `https://<provider>.realtyapi.io/openapi.json`
  for exact parameters before making a call. Never hardcode or invent endpoint paths.
- **Requires `REALTYAPI_API_KEY`** in the environment for any data call. `llms.txt`
  and `openapi.json` are free and keyless.
- **Be credit-aware.** Most endpoints cost 1 request credit; a few cost more. Warn the
  user before pricier endpoints and cap pagination loops; report how many calls you made.
- **Match portal to market.** There is no global search — route each country/region to
  the right portal (see the catalog in `realtyapi-api`).
- **Cite sources** (listing URLs) and present valuations as ranges, not guarantees.
  Public data only; this is research, not licensed advice.

## Editing the skills

- Each skill is a directory under `skills/` with a single `SKILL.md`.
- `SKILL.md` starts with YAML frontmatter — `name` (must match the directory) and a
  specific, trigger-rich `description` are required; keep `allowed-tools` and the
  `metadata.openclaw` block (env requirements, tags) intact.
- Keep `SKILL.md` lean and outcome-focused: Overview → When to Use → Workflow →
  Output Format → Common Pitfalls. Defer endpoint specifics to `llms.txt` /
  `openapi.json` rather than duplicating ~400 endpoints here.
- Validate after changes: `python3 scripts/validate-skills.py`.
