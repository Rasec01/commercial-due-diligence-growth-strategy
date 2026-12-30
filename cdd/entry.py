"""Build, buy or franchise. Thousands of euros unless a name says millions."""
from . import competitors as c, data as d, economics as e, market


def running_club(country, years=None, **shift):
    """Value today of one club that is already full: no build cost and no ramp-up.

    The buyer gets no tax relief on the price, as in a purchase of shares."""
    k, a, r = e.club(country), e.assumptions(), e.discount_rate(country)
    tax = d.facts()[f"tax_{country.lower()}"]["value"] / 100
    revenue = k["revenue"] * shift.get("members", 1) * shift.get("price", 1)
    cash = (revenue * (1 - k["marketing_share"]) - k["costs"] - k["maintenance"]) * (1 - tax)
    return sum(cash * (1 + a["inflation"]) ** (t - 1) / (1 + r) ** t for t in range(1, (years or int(a["horizon"])) + 1))


def deals():
    out = {}
    for r in c.table("deals.csv"):
        n = int(r["clubs"])
        out[r["deal"]] = {"country": r["country"], "per_club_low": float(r["price_low_eur_m"]) / n * 1000,
                          "per_club_high": float(r["price_high_eur_m"]) / n * 1000,
                          "all_in": float(r["all_in_per_club_eur_m"]) * 1000 if r["all_in_per_club_eur_m"] else None,
                          "grade": r["grade"]}
    return out


def conversion():
    """Rebranding and refurbishment per club, implied by Basic-Fit's Spanish purchase."""
    x = deals()["RSG Spain"]
    return x["all_in"] - x["per_club_low"]


def buy(country):
    """The most a buyer can pay per club, after conversion, against building."""
    k = e.club(country)
    ceiling = running_club(country) - conversion()
    beats_building = ceiling - max(e.summary(country)["npv"], 0)
    profit = k["revenue"] - k["costs"]
    return {"running_club_value": running_club(country), "conversion": conversion(), "ceiling": ceiling,
            "ceiling_multiple": ceiling / profit, "ceiling_if_club_lasts_30_years": running_club(country, 30) - conversion(), "price_that_ties_with_building": beats_building,
            "tie_multiple": beats_building / profit}


def franchise(country, clubs=100, royalty=None):
    """Royalties to Basic-Fit, and what is left for the franchisee who pays for the clubs."""
    f, a, r = d.facts(), e.assumptions(), e.discount_rate(country)
    rate = f["bf_royalty"]["value"] / 100 if royalty is None else royalty
    k = e.club(country)
    # The franchisee pays the royalty out of revenue that also carries marketing.
    price = 1 - rate / (1 - k["marketing_share"])
    owner = e.cash_flows(country, price=price)
    before = e.cash_flows(country)
    tax = f[f"tax_{country.lower()}"]["value"] / 100
    ramp = {1: a["ramp_year1"], 2: a["ramp_year2"]}
    life, pace = int(a["horizon"]), a["clubs_per_year"]
    one = sum(k["revenue"] * rate * ramp.get(t, 1) * (1 + a["inflation"]) ** (t - 1) * (1 - tax) / (1 + r) ** t
              for t in range(1, life + 1))
    total, left, year = 0, clubs, 0
    while left > 0:
        n = min(pace, left)
        total += n * one * (1 + a["inflation"]) ** year / (1 + r) ** year
        left, year = left - n, year + 1
    per_club = e.overhead("MX", clubs) / a["office_mx"]
    team = per_club * a["franchise_team"] * (1 - tax)
    total -= sum(team * (1 + a["inflation"]) ** (t - 1) / (1 + r) ** t for t in range(1, life + year))
    fair = e.solve(lambda x: e.npv(e.cash_flows(country, price=1 - x / (1 - k["marketing_share"])), r), 0.0, 0.5)
    return {"royalty_per_club": k["revenue"] * rate, "value_to_basic_fit_m": total / 1000,
            "franchisee_irr": e.irr(owner), "owner_irr_without_royalty": e.irr(before),
            "franchisee_npv": e.npv(owner, r), "discount_rate": r, "highest_royalty_franchisee_can_bear": fair}


def portugal_room(own=30, years=4):
    """Members that new clubs need by 2030 against members the market may add."""
    f = d.facts()
    m, per_club = f["pt_members"]["value"] * 1000, f["bf_members_per_club"]["value"] / 1000
    rivals = 100 - 46  # VivaGym's stated plan
    growth = f["pt_member_growth"]["value"] / 100
    need = (own + rivals) * per_club
    return {"members_needed_k": need, "share_of_2024_members": need / m,
            "growth_needed": (1 + need / m) ** (1 / years) - 1, "growth_2024": growth}


def mexico_at_bearable_royalty(clubs=100):
    """The franchisee earns exactly its cost of capital, so this is the best case for Basic-Fit."""
    x = franchise("MX", clubs)["highest_royalty_franchisee_can_bear"]
    return franchise("MX", clubs, x)["value_to_basic_fit_m"]


def summary():
    return {"mexico_at_bearable_royalty_m": {n: mexico_at_bearable_royalty(n) for n in (30, 100)}, "deals": deals(), "buy": {g: buy(g) for g in ("ES", "PT")},
            "franchise": {g: {n: franchise(g, n) for n in (30, 100)} for g in e.COUNTRIES},
            "portugal_room": portugal_room()}
