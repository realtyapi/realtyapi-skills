# Agent guide: Real Estate Research Skills

These skills run real estate research on live data from [RealtyAPI](https://www.realtyapi.io). Read this before using or editing them.

## Using the skills

- **Pick the narrowest workflow skill** for the job (a CMA goes to `comparative-market-analysis`, a rent question to `rent-estimate`, and so on). Use `realtyapi-api` directly only for raw data requests.
- **Call the API through `skills/realtyapi-api/scripts/rapi.py`.** It sends the key from `REALTYAPI_API_KEY`, caches answers for 24 hours, logs calls, and exits with code 3 when an error comes back inside a normal-looking answer.
- **Check the site's reference file** in `skills/realtyapi-api/references/` before calling an endpoint you haven't used in this session. It lists parameters and the response fields we have actually seen.
- **Every call costs credits, misses included.** Say how many calls a job needs before running more than about 20, and stop on HTTP 402 (no plan for that API, or out of credits).
- **Report only what the site returned.** A missing field is reported as missing. Never estimate it silently, and never make extra calls to other sites just to fill it.
- **Cite the listing URL** for every property, comp and agent.

## Editing the skills

- One folder per skill under `skills/`, each with a `SKILL.md`. Scripts go in the skill's `scripts/`, long reference material in `references/`.
- Frontmatter needs `name` (same as the folder) and a `description` that says when to use the skill. Keep `allowed-tools`, `homepage` and the `metadata.openclaw` block.
- Body order: Overview, When to use, Data sources, Workflow, Output format, Common pitfalls.
- Field names in a skill must exist in that site's reference file. If you add an endpoint, add what you saw in a live answer to the reference first.
- Keep public prose plain and short. No user names, keys or customer data in examples.
- Validate: `python3 scripts/validate-skills.py`
