"""How far things can move before the answer changes. Values are millions of euros for 30 clubs."""
import random

from . import competitors as c, data as d, economics as e

CLUBS = 30
ELASTICITIES = (0.0, -0.3, -0.5, -1.0, -1.5, -2.0, -2.5)


def ranges(country):
    return {r["lever"]: (float(r["low"]), float(r["high"])) for r in c.table("ranges.csv")
            if r["country"] in (country, "ALL")}


def value(country, clubs=CLUBS, own_members_lost=0.0, rate=0.0, members=1.0, years=None, **shift):
    """`rate` is a change in the discount rate. Members taken from the chain's own clubs bring no new revenue."""
    return e.programme(country, clubs, rate=e.discount_rate(country) + rate, members=members * (1 - own_members_lost),
                       years=int(years) if years else None, **shift)


def one_at_a_time(country):
    out = {k: {"low": value(country, **{k: low}), "high": value(country, **{k: high})}
           for k, (low, high) in ranges(country).items()}
    return dict(sorted(out.items(), key=lambda x: -abs(x[1]["high"] - x[1]["low"])))


def break_even(country):
    """The single change that takes 30 clubs to zero, everything else at base."""
    out = {k: e.solve(lambda x: value(country, **{k: x}), 0.3, 3.0) for k in ("members", "costs", "capex")}
    out["own_members_lost"] = max(1 - out["members"], 0) if country == "ES" else None
    out["team_size"] = e.solve(lambda x: value(country, team_size=x), 0.0, 20.0)
    return out


def portugal_against_spain():
    spain = value("ES")
    return {k: e.solve(lambda x: value("PT", **{k: x}) - spain, 0.3, 3.0) for k in ("members", "capex")}


def price_change(country, change):
    """Value after a price change, for each assumed elasticity. Club costs stay fixed."""
    return {str(x): value(country, price=1 + change, members=(1 + change) ** x) for x in ELASTICITIES}


def bearable_elasticity(country, change):
    """How strongly members may react to a price rise before 30 clubs are worth nothing."""
    if value(country) <= 0:
        return None
    return e.solve(lambda x: value(country, price=1 + change, members=(1 + change) ** x), -6.0, 0.0)


def linear(country, rate, years):
    """The programme is linear in revenue, costs, building and team, so many draws are cheap."""
    f = lambda **k: value(country, rate=rate, years=years, **k)
    base = f()
    return base, {k: f(**{k: 2.0}) - base for k in ("members", "costs", "capex", "team_size")}


def latest_members():
    """Basic-Fit's members per club in Q3 2026 against the 2025 average used in the base case."""
    f = d.facts()
    return f["bf_members_per_club_q3_2026"]["value"] / f["bf_members_per_club"]["value"]


def many_cases(draws=20000, seed=7, europe_members=1.0):
    """All levers move together, evenly across their ranges. Shares of cases, not probabilities."""
    rng = random.Random(seed)
    span = {g: ranges(g) for g in e.COUNTRIES}
    table = {(g, r, y): linear(g, r, y) for g in e.COUNTRIES for r in (-0.01, 0.0, 0.01) for y in (12, 15, 20)}
    values, best = {g: [] for g in e.COUNTRIES}, {g: 0 for g in (*e.COUNTRIES, "none")}
    for _ in range(draws):
        r, y = rng.choice((-0.01, 0.0, 0.01)), rng.choice((12, 15, 20))
        now = {}
        for g in e.COUNTRIES:
            x = {k: rng.uniform(*span[g][k]) for k in ("members", "price", "costs", "capex", "team_size")}
            x["members"] *= 1 if g == "MX" else europe_members
            lost = rng.uniform(*span[g]["own_members_lost"]) if g == "ES" else 0
            base, slope = table[g, r, y]
            now[g] = (base + slope["members"] * (x["members"] * x["price"] * (1 - lost) - 1)
                      + sum(slope[k] * (x[k] - 1) for k in ("costs", "capex", "team_size")))
            values[g].append(now[g])
        top = max(now, key=now.get)
        best[top if now[top] > 0 else "none"] += 1
    out = {}
    for g, v in values.items():
        v.sort()
        out[g] = {"share_positive": sum(x > 0 for x in v) / draws, "p10": v[draws // 10], "median": v[draws // 2],
                  "p90": v[draws * 9 // 10]}
    return {"countries": out, "share_best": {g: n / draws for g, n in best.items()}, "draws": draws}


def summary():
    return {"clubs": CLUBS, "base": {g: value(g) for g in e.COUNTRIES},
            "one_at_a_time": {g: one_at_a_time(g) for g in e.COUNTRIES},
            "break_even": {g: break_even(g) for g in e.COUNTRIES},
            "portugal_equals_spain_at": portugal_against_spain(),
            "price": {g: {str(p): price_change(g, p) for p in (-0.1, 0.1)} for g in e.COUNTRIES},
            "bearable_elasticity_10_percent_rise": {g: bearable_elasticity(g, 0.1) for g in e.COUNTRIES},
            "latest_members": {"uplift": latest_members(), **{g: value(g, members=latest_members()) for g in ("ES", "PT")}},
            "many_cases": many_cases(), "many_cases_latest_members": many_cases(europe_members=latest_members())}
