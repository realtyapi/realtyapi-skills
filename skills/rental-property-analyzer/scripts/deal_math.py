#!/usr/bin/env python3
"""Rental deal math: mortgage, cash flow, cap rate, cash-on-cash, DSCR, BRRRR.

Every input is a flag. Money is in the listing's currency; rates are percents.

    python3 deal_math.py --price 350000 --rent 2600 --rate 6.9 \
        --taxes 4200 --insurance 1800 --hoa 0

    # BRRRR: buy, rehab, rent, refinance at an after-repair value
    python3 deal_math.py --price 180000 --rehab 40000 --rent 1900 --rate 7.2 \
        --taxes 2600 --insurance 1400 --arv 275000 --refi-ltv 75 --refi-rate 7.0

Required: --price, --rent (monthly), --taxes (yearly), --insurance (yearly).
Use --rate for a financed purchase, or --cash for an all-cash one.

Operating assumptions default to common rules of thumb and are printed with the
result so the reader can see them: vacancy 5%, repairs 5%, capital
expenditures 5%, property management 8% (all of gross rent). Override any of
them.

Add --json for machine-readable output.
"""
import argparse
import json
import sys


def payment(principal, annual_rate_pct, years):
    if principal <= 0:
        return 0.0
    n = int(round(years * 12))
    r = annual_rate_pct / 100.0 / 12.0
    if r == 0:
        return principal / n
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)


def money(x):
    sign = "-" if x < 0 else ""
    return "%s%s" % (sign, "{:,.0f}".format(abs(x)))


def pct(x):
    return "n/a" if x is None else "%.2f%%" % x


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--price", type=float, required=True, help="purchase price")
    p.add_argument("--rent", type=float, required=True, help="monthly rent")
    p.add_argument("--other-income", type=float, default=0.0, help="other monthly income (parking, laundry)")
    p.add_argument("--taxes", type=float, required=True, help="yearly property tax")
    p.add_argument("--insurance", type=float, required=True, help="yearly insurance")
    p.add_argument("--hoa", type=float, default=0.0, help="monthly HOA or service charge")
    p.add_argument("--utilities", type=float, default=0.0, help="monthly utilities the owner pays")
    p.add_argument("--other-expenses", type=float, default=0.0, help="other monthly expenses")
    p.add_argument("--vacancy", type=float, default=5.0, help="vacancy, %% of gross rent (default 5)")
    p.add_argument("--repairs", type=float, default=5.0, help="repairs and maintenance, %% of gross rent (default 5)")
    p.add_argument("--capex", type=float, default=5.0, help="capital expenditures, %% of gross rent (default 5)")
    p.add_argument("--management", type=float, default=8.0, help="property management, %% of gross rent (default 8)")
    p.add_argument("--cash", action="store_true", help="all-cash purchase, no loan")
    p.add_argument("--down", type=float, default=25.0, help="down payment, %% of price (default 25)")
    p.add_argument("--rate", type=float, help="loan interest rate, %% per year")
    p.add_argument("--term", type=float, default=30.0, help="loan term in years (default 30)")
    p.add_argument("--closing", type=float, default=3.0, help="buyer closing costs, %% of price (default 3)")
    p.add_argument("--rehab", type=float, default=0.0, help="repair budget paid in cash at purchase")
    p.add_argument("--arv", type=float, help="after-repair value, for a BRRRR refinance")
    p.add_argument("--refi-ltv", type=float, default=75.0, help="refinance loan-to-value %% (default 75)")
    p.add_argument("--refi-rate", type=float, help="refinance rate %% (default: --rate)")
    p.add_argument("--refi-term", type=float, default=30.0, help="refinance term in years (default 30)")
    p.add_argument("--refi-costs", type=float, default=2.0, help="refinance costs, %% of the new loan (default 2)")
    p.add_argument("--json", action="store_true", help="print JSON")
    a = p.parse_args(argv)

    if not a.cash and a.rate is None:
        p.error("give --rate for a financed purchase, or --cash")

    gross_monthly = a.rent + a.other_income
    gross_yearly = gross_monthly * 12
    pct_costs = (a.vacancy + a.repairs + a.capex + a.management) / 100.0 * gross_monthly
    fixed_monthly = a.taxes / 12 + a.insurance / 12 + a.hoa + a.utilities + a.other_expenses
    opex_monthly = pct_costs + fixed_monthly
    noi_yearly = (gross_monthly - opex_monthly) * 12

    closing = a.price * a.closing / 100.0
    loan = 0.0 if a.cash else a.price * (1 - a.down / 100.0)
    down = a.price - loan
    cash_in = down + closing + a.rehab
    pi = 0.0 if a.cash else payment(loan, a.rate, a.term)
    cash_flow_monthly = gross_monthly - opex_monthly - pi
    cash_flow_yearly = cash_flow_monthly * 12
    all_in_cost = a.price + closing + a.rehab

    r = {
        "inputs": vars(a),
        "assumptions": {
            "vacancy_pct": a.vacancy, "repairs_pct": a.repairs, "capex_pct": a.capex,
            "management_pct": a.management, "closing_pct": a.closing,
            "down_pct": None if a.cash else a.down, "term_years": None if a.cash else a.term,
        },
        "monthly": {
            "gross_income": gross_monthly,
            "vacancy_repairs_capex_management": pct_costs,
            "taxes": a.taxes / 12, "insurance": a.insurance / 12, "hoa": a.hoa,
            "utilities_and_other": a.utilities + a.other_expenses,
            "operating_expenses": opex_monthly,
            "mortgage_payment": pi,
            "cash_flow": cash_flow_monthly,
        },
        "yearly": {"gross_income": gross_yearly, "noi": noi_yearly, "cash_flow": cash_flow_yearly},
        "purchase": {"loan": loan, "down_payment": down, "closing_costs": closing,
                     "rehab": a.rehab, "cash_invested": cash_in, "all_in_cost": all_in_cost},
        "ratios": {
            "cap_rate_pct": noi_yearly / a.price * 100 if a.price else None,
            "cap_rate_on_all_in_cost_pct": noi_yearly / all_in_cost * 100 if all_in_cost else None,
            "gross_yield_pct": gross_yearly / a.price * 100 if a.price else None,
            "cash_on_cash_pct": cash_flow_yearly / cash_in * 100 if cash_in > 0 else None,
            "dscr": (noi_yearly / (pi * 12)) if pi > 0 else None,
            "gross_rent_multiplier": a.price / gross_yearly if gross_yearly else None,
            "rent_to_price_pct": a.rent / a.price * 100 if a.price else None,
            "expense_ratio_pct": opex_monthly / gross_monthly * 100 if gross_monthly else None,
        },
    }
    # Rent at which monthly cash flow is zero, holding the other inputs.
    share_left = 1 - (a.vacancy + a.repairs + a.capex + a.management) / 100.0
    r["ratios"]["break_even_rent"] = ((fixed_monthly + pi) / share_left - a.other_income) if share_left > 0 else None

    if a.arv:
        refi_rate = a.refi_rate if a.refi_rate is not None else a.rate
        if refi_rate is None:
            p.error("give --refi-rate (or --rate) for the BRRRR refinance")
        new_loan = a.arv * a.refi_ltv / 100.0
        refi_costs = new_loan * a.refi_costs / 100.0
        cash_out = new_loan - loan - refi_costs
        left_in = cash_in - cash_out
        new_pi = payment(new_loan, refi_rate, a.refi_term)
        cf_after = gross_monthly - opex_monthly - new_pi
        r["brrrr"] = {
            "arv": a.arv, "refi_ltv_pct": a.refi_ltv, "refi_rate_pct": refi_rate,
            "new_loan": new_loan, "refi_costs": refi_costs,
            "cash_out_at_refi": cash_out, "cash_left_in_deal": left_in,
            "new_mortgage_payment": new_pi, "cash_flow_monthly_after_refi": cf_after,
            "cash_on_cash_after_refi_pct": (cf_after * 12 / left_in * 100) if left_in > 0 else None,
            "all_cash_returned": left_in <= 0,
            "dscr_after_refi": (noi_yearly / (new_pi * 12)) if new_pi > 0 else None,
        }

    if a.json:
        print(json.dumps(r, indent=2))
        return 0

    m, y, pu, ra = r["monthly"], r["yearly"], r["purchase"], r["ratios"]
    out = []
    out.append("PURCHASE")
    out.append("  Price %s | Loan %s | Down %s | Closing %s | Rehab %s" % (
        money(a.price), money(loan), money(down), money(closing), money(a.rehab)))
    out.append("  Cash invested %s" % money(cash_in))
    out.append("MONTHLY")
    out.append("  Gross income %s" % money(m["gross_income"]))
    out.append("  Vacancy + repairs + capex + management (%.0f%%+%.0f%%+%.0f%%+%.0f%%) %s" % (
        a.vacancy, a.repairs, a.capex, a.management, money(m["vacancy_repairs_capex_management"])))
    out.append("  Taxes %s | Insurance %s | HOA %s | Utilities/other %s" % (
        money(m["taxes"]), money(m["insurance"]), money(m["hoa"]), money(m["utilities_and_other"])))
    out.append("  Mortgage (P&I) %s" % money(pi))
    out.append("  Cash flow %s per month, %s per year" % (money(cash_flow_monthly), money(cash_flow_yearly)))
    out.append("RATIOS")
    out.append("  NOI %s/yr | Cap rate %s | Gross yield %s | Cash-on-cash %s" % (
        money(noi_yearly), pct(ra["cap_rate_pct"]), pct(ra["gross_yield_pct"]), pct(ra["cash_on_cash_pct"])))
    out.append("  DSCR %s | GRM %s | Rent-to-price %s | Break-even rent %s" % (
        "n/a" if ra["dscr"] is None else "%.2f" % ra["dscr"],
        "n/a" if ra["gross_rent_multiplier"] is None else "%.1f" % ra["gross_rent_multiplier"],
        pct(ra["rent_to_price_pct"]),
        "n/a" if ra["break_even_rent"] is None else money(ra["break_even_rent"])))
    if "brrrr" in r:
        b = r["brrrr"]
        out.append("BRRRR REFINANCE")
        out.append("  New loan %s (%.0f%% of ARV %s) | Refi costs %s" % (
            money(b["new_loan"]), a.refi_ltv, money(a.arv), money(b["refi_costs"])))
        out.append("  Cash out %s | Cash left in deal %s%s" % (
            money(b["cash_out_at_refi"]), money(b["cash_left_in_deal"]),
            " (all cash back)" if b["all_cash_returned"] else ""))
        out.append("  New payment %s | Cash flow after refi %s/month | Cash-on-cash after refi %s" % (
            money(b["new_mortgage_payment"]), money(b["cash_flow_monthly_after_refi"]),
            pct(b["cash_on_cash_after_refi_pct"])))
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
