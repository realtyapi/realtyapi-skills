---
name: rental-property-analyzer
description: Use when the user wants to know if a rental property is a good deal - cash flow, cap rate, cash-on-cash return, DSCR, gross yield, break-even rent, the 1% rule, or a BRRRR refinance - for a specific home or listing link. Pulls price, taxes, HOA, insurance and rent from the listing sites, uses today's mortgage rates, does the math with a script, and labels every assumption. Produces a deal sheet with a buy, negotiate or pass read.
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
      - rental-property
      - cash-flow
      - cap-rate
      - brrrr
      - investing
---

# Rental Property Analyzer

## Overview

Answer "does this rental make money?" with real inputs instead of guesses. Pull the price and holding costs from the listing, the rent from the rent estimate and rental comps, the rate from today's mortgage rates, then run the numbers through `scripts/deal_math.py` so the arithmetic is exact.

The deal sheet must make every input traceable: which number came from which site, and which number is an assumption the user can change.

## When to use

- "Does 412 Elm St cash flow at 25% down?"
- "What's the cap rate on this listing?"
- "Run BRRRR numbers: buy at 180k, 40k rehab, ARV 275k."
- "What's the most I can pay and still break even?"

For finding candidate deals across a market, use `investment-deal-finder` first, then this skill on the shortlist.

## Data sources

| Input | Where it comes from | Fallback |
|---|---|---|
| Price | User's number, else list price: Zillow `/pro/byaddress` `price`, Realtor.com `/details/byaddress` `list_price` | Last sold price, labeled |
| Rent | Zillow `rentZestimate` plus rental comps, as in the `rent-estimate` skill | User's number |
| Property tax (yearly) | Latest Zillow `taxHistory[].taxPaid` (fresher than `resoFacts.taxAnnualAmount`), and `propertyTaxRate` × price for after a sale (`propertyTaxRate` is a percent, e.g. 1.92 = 1.92%); Realtor.com `tax_history` | Ask, or state an assumption |
| HOA (monthly) | Zillow `monthlyHoaFee`; Realtor.com `hoa_fee` | 0 only if the listing shows no HOA |
| Insurance (yearly) | Zillow `annualHomeownersInsurance` is an owner-occupant estimate; a landlord policy usually costs more | Ask, or state an assumption |
| Mortgage rate | Zillow `/current_mortgage_rates` (no parameters). Use `30_Year_Fixed_Conforming.rate` (a string such as "7.3750"), not the jumbo line | User's rate |

Tax on the listing reflects the current owner's assessment. Many states reassess at sale, so compare the last `taxPaid` with `propertyTaxRate` × purchase price and use the higher figure in the conservative case. Don't compare price with the assessed value directly: some states assess at a fraction of value (Ohio at 35%).

## Workflow

1. **Collect the user's terms.** Purchase price or offer, down payment (default 25% for investment loans), loan type and term (default 30 years), rehab budget, and for BRRRR the after-repair value (ARV) and refinance LTV. Don't ask about anything you can fetch.
2. **Pull the property** with Zillow `/pro/byaddress` (or `/pro/byurl`). On HTTP 402 use Realtor.com `/details/byaddress`. Take price, beds, baths, sqft, year built, `monthlyHoaFee`, tax and insurance fields.
3. **Get the rent.** Use the `rent-estimate` workflow: Rent Zestimate (it can be null; then use comps and Zillow `/rental_market`) plus a few rental comps. Use the middle of the comp range, not the top. If the user gave a rent, use theirs and show the estimate next to it.
4. **Get the rate.** Call Zillow `/current_mortgage_rates` and pick the 30-year fixed figure (investment loans usually price higher; mention it). Use the user's rate if they gave one.
5. **Run the numbers:**

   ```bash
   python3 scripts/deal_math.py --price 350000 --rent 2600 --rate 6.9 \
       --taxes 4200 --insurance 1800 --hoa 0
   ```

   Add `--rehab`, `--down`, `--closing`, `--vacancy`, `--repairs`, `--capex`, `--management` when the user or the property calls for it. For BRRRR add `--arv`, `--refi-ltv`, `--refi-rate`. Use `--json` if you need the numbers for a table.
6. **Stress test once.** Rerun with rent 10% lower and the rate 1 point higher, and a conservative case with the post-sale tax and a landlord insurance figure. Report whether each still cash flows.
7. **Find the price that works.** Solve for the price at which monthly cash flow is about zero in the conservative case (rerun with lower `--price` values) and report it. That is the user's negotiation anchor.
8. **Write the deal sheet.**

Typical cost: 3 to 8 calls.

## Output format

```markdown
# Deal sheet: {address}

**Read:** {Cash flows / Breaks even / Loses money} at {price} with {down}% down at {rate}%. {One-line reason.}

| | Monthly | Yearly |
|---|---:|---:|
| Rent ({source}) | | |
| Vacancy, repairs, capex, management | | |
| Taxes ({source}) · Insurance ({source}) · HOA | | |
| Mortgage P&I | | |
| **Cash flow** | | |

| Ratio | Value |
|---|---:|
| Cap rate | |
| Cash-on-cash | |
| DSCR | |
| Gross yield · rent-to-price (1% rule) | |
| Break-even rent | |
| Cash needed at closing | |

**Stress test:** rent -10% and rate +1 pt gives {cash flow}/month.
**Price that breaks even:** about {price}.

{BRRRR block if asked: new loan, cash out, cash left in the deal, cash flow after refinance.}

Assumptions you can change: {list with values}.
Sources: {listing links}, mortgage rates from Zillow via RealtyAPI on {date}.
```

## Common pitfalls

- Don't use the Rent Zestimate alone when comps disagree with it. Show both.
- Don't treat assumptions as data. Vacancy, repairs, capex and management are rules of thumb; print them.
- Don't forget closing costs and rehab in cash invested; cash-on-cash is meaningless without them.
- Many DSCR lenders look for a ratio of 1.0 to 1.25 or higher. Say where the deal lands.
- Taxes can jump after a sale. Flag it when `propertyTaxRate` × price is well above the last tax paid.
- This is analysis, not financial advice.
