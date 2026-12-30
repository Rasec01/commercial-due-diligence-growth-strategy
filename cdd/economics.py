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


def relative(measure, country):
    """Local level against the average of Basic-Fit's countries, weighted by clubs."""
    f = d.facts()
    w = {g: f[f"bf_clubs_{g}"]["value"] for g in ("be", "lu", "fr", "de", "es")}
    w["nl"] = f["bf_clubs_owned"]["value"] - sum(w.values())
    mean = sum(n * f[f"{measure}_{g}"]["value"] for g, n in w.items()) / sum(w.values())
    return f[f"{measure}_{country.lower()}"]["value"] / mean


def spain_yield():
    """Realised revenue per member a month in Spain, from 2025 revenue and average clubs."""
    f = d.facts()
    clubs = (f["bf_clubs_es_2024"]["value"] + f["bf_clubs_es"]["value"]) / 2
    return f["bf_es_revenue"]["value"] * 1e6 / clubs / f["bf_members_per_club"]["value"] / 12


def club(country):
    f, a = d.facts(), assumptions()
    if country == "MX":
        s = c.smart_fit_mexico()
        rate = d.fx("BRL", 2025)
        revenue = s["eur_club_year"] / 1000
        return {"members": s["members_per_club"], "yield": s["eur_member_month"], "revenue": revenue,
                "costs": revenue * (1 - f["mx_sf_gross_margin"]["value"] / 100),
                "marketing_share": f["sf_selling"]["value"] / 100,
                "maintenance": revenue * f["sf_maintenance"]["value"] / 100,
                "capex": f["sf_capex_gym"]["value"] * 1000 / rate}
    g, t = group_club(), a["cost_pass_through"]
    prices = 1 + t * (relative("price_level", country) - 1)
    staff = g["personnel"] * relative("labour", country)
    y = spain_yield()
    if country == "PT":
        # Same price to the customer as in Spain, less Portugal's higher VAT.
        y *= (1 + f["es_vat"]["value"] / 100) / (1 + f["pt_vat"]["value"] / 100)
    m = f["bf_members_per_club"]["value"]
    share = a["fit_out_share"]
    build = share * (1 + t * (relative("construction", country) - 1)) + (1 - share) * relative("machinery", country)
    return {"members": m, "yield": y, "revenue": m * y * 12 / 1000,
            "costs": staff + (g["other_opex"] + g["rent"]) * prices,
            "staff": staff, "other": g["other_opex"] * prices, "rent": g["rent"] * prices,
            "marketing_share": f["bf_marketing"]["value"] / 100, "maintenance": f["bf_maintenance"]["value"],
            "capex": f["bf_capex_new_club"]["value"] * 1000 * build}


def discount_rate(country):
    f, a = d.facts(), assumptions()
    equity = (f["bund_10y"]["value"] + a["beta"] * f["erp"]["value"] + f[f"crp_{country.lower()}"]["value"]) / 100
    tax = f[f"tax_{country.lower()}"]["value"] / 100
    return a["equity_weight"] * equity + (1 - a["equity_weight"]) * a["debt_cost"] * (1 - tax)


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
    f, a = d.facts(), assumptions()
    per_club = f["bf_overhead"]["value"] * 1000 / ((f["bf_clubs_2024"]["value"] + f["bf_clubs_owned"]["value"]) / 2)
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
    f, g = d.facts(), group_club()
    costs = g["personnel"] + g["other_opex"] + g["rent"]
    return {"group_profit": g["club_revenue"] - costs, "mature_profit_reported": f["bf_mature_profit"]["value"],
            "group_margin": 1 - costs / g["club_revenue"],
            "spain_margin": summary("ES")["margin"], "synergym_margin_reported": f["es_synergym_margin"]["value"] / 100,
            "spain_capex": club("ES")["capex"], "synergym_capex_reported": f["es_synergym_capex"]["value"] * 1000,
            "portugal_capex": club("PT")["capex"],
            "vivagym_pt_budget_per_club": f["pt_vivagym_plan"]["value"] * 1000 / (100 - 46),
            "cash_break_even_members_spain": club("ES")["costs"] * 1000 / club("ES")["yield"] / 12,
            "cash_break_even_reported": [f["bf_breakeven_low"]["value"], f["bf_breakeven_high"]["value"]]}


def mature_uplift():
    """Extra revenue that lifts the average Basic-Fit club to its reported mature profit.

    The base case uses all-club averages and then adds a ramp-up, so it counts young
    clubs twice. This is the size of that caution."""
    g = group_club()
    average = g["club_revenue"] - g["personnel"] - g["other_opex"] - g["rent"]
    return (d.facts()["bf_mature_profit"]["value"] - average) / g["club_revenue"]


def scenarios(country):
    f = d.facts()
    up = 1 + mature_uplift()
    cases = {"base": {}, "mature_club_revenue": {"members": up}, "members_10_fewer": {"members": 0.9},
             "price_10_lower": {"price": 0.9}, "costs_10_higher": {"costs": 1.1}, "build_20_dearer": {"capex": 1.2}}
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
