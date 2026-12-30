"""What one new club earns in each country, and what a programme of clubs is worth.

Spain and Portugal: Basic-Fit's own club costs, moved to local wages and prices.
Mexico: Smart Fit's reported Mexican gyms, because no European cost base fits.
All money is in thousands of euros unless a name says otherwise."""
import csv

from . import competitors as c, data as d

COUNTRIES = ("ES", "PT", "MX")


def assumptions():
    with open(d.ROOT / "data" / "assumptions.csv", encoding="utf-8") as f:
        return {r["id"]: float(r["value"]) for r in csv.DictReader(f)}


def group_club():
    """Average Basic-Fit club in 2025, over the average number of clubs in the year."""
    f = d.facts()
    n = (f["bf_clubs_2024"]["value"] + f["bf_clubs_owned"]["value"]) / 2
    return {k: f[f"bf_{k}"]["value"] / n * 1000 for k in ("club_revenue", "personnel", "other_opex", "rent")}


def last_year(stem, full_year=None):
    """Twelve months to June 2026: 2025, less its first half, plus the first half of 2026."""
    f = d.facts()
    return f[full_year or f"{stem}_2025"]["value"] - f[f"{stem}_h1_2025"]["value"] + f[f"{stem}_h1_2026"]["value"]


def average_clubs(start, middle, end):
    f = d.facts()
    return (f[start]["value"] / 2 + f[middle]["value"] + f[end]["value"] / 2) / 2


def region():
    """Clubs in Basic-Fit's France, Spain and Germany segment, the one that contains Spain."""
    return {g: average_clubs(f"bf_clubs_{g}_jun25", f"bf_clubs_{g}", f"bf_clubs_{g}_jun26") for g in ("fr", "es", "de")}


def owned_clubs():
    return average_clubs("bf_owned_jun25", "bf_owned_dec25", "bf_owned_jun26")


def region_club():
    """Average club in that segment. Its reported costs, less marketing and country overhead."""
    f, n = d.facts(), sum(region().values())
    revenue = last_year("bf_seg_revenue") / n * 1000
    everything = revenue - last_year("bf_seg_ebitda") / n * 1000
    country = (last_year("bf_overhead_h", "bf_overhead") - last_year("bf_corporate")) / owned_clubs() * 1000
    return {"revenue": revenue, "costs": everything - revenue * f["bf_marketing"]["value"] / 100 - country,
            "country_overhead": country}


def relative(measure, country, weights=None):
    """Local level against an average weighted by clubs: the whole group, or `weights`."""
    f = d.facts()
    if weights is None:
        weights = {g: f[f"bf_clubs_{g}"]["value"] for g in ("be", "lu", "fr", "de", "es")}
        weights["nl"] = f["bf_clubs_owned"]["value"] - sum(weights.values())
    mean = sum(n * f[f"{measure}_{g}"]["value"] for g, n in weights.items()) / sum(weights.values())
    return f[f"{measure}_{country.lower()}"]["value"] / mean


def club_costs(country):
    """Segment costs moved to one country: gym pay for staff, half the price gap for the rest."""
    g, w = group_club(), region()
    staff_share = g["personnel"] / (g["personnel"] + g["other_opex"] + g["rent"])
    total = region_club()["costs"]
    prices = 1 + assumptions()["cost_pass_through"] * (relative("price_level", country, w) - 1)
    return total * staff_share * relative("gym_pay", country, w), total * (1 - staff_share) * prices


def mature_uplift():
    """Extra revenue that takes the average Basic-Fit club to its reported mature profit.

    A new club ramps up and then becomes a mature club, not an average one. Averages
    already include young clubs, so using them with a ramp-up would count youth twice."""
    g = group_club()
    average = g["club_revenue"] - g["personnel"] - g["other_opex"] - g["rent"]
    return (d.facts()["bf_mature_profit"]["value"] - average) / g["club_revenue"]


def spain_yield():
    """Revenue per member a month in Spain, twelve months to June 2026."""
    revenue = last_year("bf_es_revenue_h", "bf_es_revenue") * 1e6
    return revenue / region()["es"] / d.facts()["bf_members_per_club_h1_2026"]["value"] / 12


def club(country):
    """One club once it is mature."""
    f, a, up = d.facts(), assumptions(), 1 + mature_uplift()
    if country == "MX":
        s = c.smart_fit_mexico()
        rate = d.fx("BRL", 2025)
        average = s["eur_club_year"] / 1000
        return {"members": s["members_per_club"] * up, "yield": s["eur_member_month"], "revenue": average * up,
                "costs": average * (1 - f["mx_sf_gross_margin"]["value"] / 100),
                "marketing_share": f["sf_selling"]["value"] / 100,
                "maintenance": average * f["sf_maintenance"]["value"] / 100,
                "capex": f["sf_capex_gym"]["value"] * 1000 / rate}
    y = spain_yield()
    if country == "PT":
        # Same price to the customer as in Spain, less Portugal's higher VAT.
        y *= (1 + f["es_vat"]["value"] / 100) / (1 + f["pt_vat"]["value"] / 100)
    m = f["bf_members_per_club_h1_2026"]["value"] * up
    share, t = a["fit_out_share"], a["cost_pass_through"]
    build = share * (1 + t * (relative("construction", country) - 1)) + (1 - share) * relative("machinery", country)
    staff, other = club_costs(country)
    return {"members": m, "yield": y, "revenue": m * y * 12 / 1000,
            "costs": staff + other, "staff": staff, "other": other,
            "marketing_share": f["bf_marketing"]["value"] / 100, "maintenance": f["bf_maintenance"]["value"],
            "capex": f["bf_capex_h1_2026"]["value"] * 1000 * build}


def france():
    """The same method applied to France, to compare margins."""
    revenue = last_year("bf_fr_revenue_h", "bf_fr_revenue") / region()["fr"] * 1000 * (1 + mature_uplift())
    costs = sum(club_costs("FR"))
    return {"revenue": revenue, "costs": costs, "margin": 1 - costs / revenue}


def costs_at_french_margin(country="ES"):
    """How much higher costs must be for the country to earn France's margin."""
    k = club(country)
    return k["revenue"] * (1 - france()["margin"]) / k["costs"]


def built_up_rate(country):
    f, a = d.facts(), assumptions()
    equity = (f["bund_10y"]["value"] + a["beta"] * f["erp"]["value"] + f[f"crp_{country.lower()}"]["value"]) / 100
    tax = f[f"tax_{country.lower()}"]["value"] / 100
    return a["equity_weight"] * equity + (1 - a["equity_weight"]) * a["debt_cost"] * (1 - tax)


def discount_rate(country):
    """Basic-Fit's own rate for Spain, plus the built-up gap between Spain and the country."""
    return d.facts()["bf_wacc_es"]["value"] / 100 + built_up_rate(country) - built_up_rate("ES")


def cash_flows(country, members=1.0, price=1.0, costs=1.0, capex=1.0, overhead=0.0, tax=None, years=None):
    """After-tax cash of one club from the opening year (0) to the end of its life."""
    k, a = club(country), assumptions()
    tax = d.facts()[f"tax_{country.lower()}"]["value"] / 100 if tax is None else tax
    build = k["capex"] * capex
    flows, years = [-build], years or int(a["horizon"])
    for t in range(1, years + 1):
        ramp = {1: a["ramp_year1"], 2: a["ramp_year2"]}.get(t, 1.0)
        up = (1 + a["inflation"]) ** (t - 1)
        revenue = k["revenue"] * members * price * ramp * up
        profit = revenue * (1 - k["marketing_share"]) - (k["costs"] * costs + overhead) * up
        maintenance = k["maintenance"] * up
        # Tax losses are used against the group's other profits in the same country.
        flows.append(profit - maintenance - tax * (profit - maintenance - build / years))
    return flows


def npv(flows, rate):
    return sum(x / (1 + rate) ** t for t, x in enumerate(flows))


def solve(f, low, high):
    if f(low) * f(high) > 0:
        return None
    for _ in range(80):
        mid = (low + high) / 2
        low, high = (mid, high) if f(low) * f(mid) > 0 else (low, mid)
    return (low + high) / 2


def irr(flows):
    return solve(lambda r: npv(flows, r), -0.5, 2.0)


def payback(flows):
    total = 0
    for t, x in enumerate(flows):
        if total + x >= 0 and t:
            return t - 1 + -total / x
        total += x
    return None


def summary(country):
    k, r = club(country), discount_rate(country)
    f = cash_flows(country)
    profit = k["revenue"] - k["costs"]
    return {**k, "profit": profit, "margin": profit / k["revenue"], "roic": profit / k["capex"], "discount_rate": r,
            "npv": npv(f, r), "irr": irr(f), "payback_years": payback(f),
            "break_even_members": k["members"] * solve(lambda m: npv(cash_flows(country, members=m), r), 0.2, 2),
            "break_even_yield": k["yield"] * solve(lambda p: npv(cash_flows(country, price=p), r), 0.2, 2)}


def overhead(country, clubs):
    """Country team per mature club."""
    a = assumptions()
    per_club = last_year("bf_overhead_h", "bf_overhead") / owned_clubs() * 1000
    floor = 0 if country == "ES" else a["office_floor"]
    return per_club * a[f"office_{country.lower()}"] * max(clubs, floor)


def programme(country, clubs=100, rate=None, team_size=1.0, **shift):
    """NPV in millions of opening `clubs` at a steady pace, with the country team on top."""
    a, r = assumptions(), discount_rate(country) if rate is None else rate
    pace, life = a["clubs_per_year"], shift.get("years") or int(a["horizon"])
    tax = d.facts()[f"tax_{country.lower()}"]["value"] / 100
    one = npv(cash_flows(country, **shift), r)
    total, left, year = 0, clubs, 0
    while left > 0:
        n = min(pace, left)
        total += n * one * (1 + a["inflation"]) ** year / (1 + r) ** year
        left, year = left - n, year + 1
    team = overhead(country, clubs) * team_size * (1 - tax)
    total -= sum(team * (1 + a["inflation"]) ** (t - 1) / (1 + r) ** t for t in range(1, life + year))
    return total / 1000


def checks():
    """The model against figures it was not built from."""
    f, es, pt, r = d.facts(), club("ES"), club("PT"), region_club()
    return {"spain_margin": 1 - es["costs"] / es["revenue"], "france_margin": france()["margin"],
            "region_average_margin": 1 - r["costs"] / r["revenue"],
            "synergym_margin_reported": f["es_synergym_margin"]["value"] / 100,
            "mature_members": es["members"], "mature_members_reported": f["bf_members_mature_club"]["value"],
            "spain_capex": es["capex"], "synergym_capex_reported": f["es_synergym_capex"]["value"] * 1000,
            "portugal_capex": pt["capex"], "vivagym_pt_budget_per_club": f["pt_vivagym_plan"]["value"] * 1000 / (100 - 46),
            "cash_break_even_members_spain": es["costs"] * 1000 / es["yield"] / 12,
            "cash_break_even_reported": [f["bf_breakeven_low"]["value"], f["bf_breakeven_high"]["value"]],
            "built_up_rate_spain": built_up_rate("ES"), "basic_fit_rate_spain": f["bf_wacc_es"]["value"] / 100}


def scenarios(country):
    f = d.facts()
    cases = {"base": {}, "average_club_revenue": {"members": 1 / (1 + mature_uplift())}, "members_10_fewer": {"members": 0.9},
             "price_10_lower": {"price": 0.9}, "costs_10_higher": {"costs": 1.1}, "build_20_dearer": {"capex": 1.2}}
    if country in ("ES", "PT"):
        cases["costs_at_french_margin"] = {"costs": costs_at_french_margin()}
    if country == "PT":
        budget = f["pt_vivagym_plan"]["value"] * 1000 / (100 - 46)
        cases["build_at_vivagym_budget"] = {"capex": budget / club("PT")["capex"]}
        cases["vivagym_price"] = {"price": c.find("VivaGym", "PT", "ONE")["month_eur"] / c.find("Basic-Fit", "ES", "Comfort")["month_eur"]}
    if country == "MX":
        cases["tax_35"] = {"tax": 0.35}
    r = discount_rate(country)
    return {k: {"club_npv": npv(cash_flows(country, **v), r), "irr": irr(cash_flows(country, **v)),
                "programme_30": programme(country, 30, **v), "programme_100": programme(country, 100, **v)}
            for k, v in cases.items()}
