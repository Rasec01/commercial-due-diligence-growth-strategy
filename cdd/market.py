"""Market size, reconciliation and the 100-club absorption test."""
from . import data as d

NEW_CLUBS = 100
NAMES = {"ES": "Spain", "PT": "Portugal", "MX": "Mexico"}


def official():
    """Official gym revenue. Spain and Portugal 2024 (NACE R93.13); Mexico 2023 (SCIAN 713943)."""
    out = {}
    for g in ("ES", "PT"):
        rev, adults = d.turnover(g, 2024), d.working_age(g, 2024)
        out[g] = {"revenue_eur_m": rev, "year": 2024, "adults_m": adults / 1e6,
                  "eur_per_adult": rev * 1e6 / adults,
                  "growth_last_year": rev / d.turnover(g, 2023) - 1}
    rev = d.census("M000A") / d.fx("MXN", 2023)
    adults = d.mexico_population()[1]
    out["MX"] = {"revenue_eur_m": rev, "year": 2023, "adults_m": adults / 1e6,
                 "eur_per_adult": rev * 1e6 / adults, "growth_last_year": None}
    return out


def gym_users_mexico():
    """People aged 12+ who exercise mainly in a private club or gym (INEGI MOPRADEF 2025).

    The file holds, per design stratum, the sums over sampling units of the survey
    weight (w), the gym users' weight (g) and their squares and product. That is all a
    linearised standard error of g / w needs."""
    data = [{k: int(v) for k, v in r.items()} for r in d.rows("inegi_mopradef2025_by_stratum.csv")]
    total = sum(r["w"] for r in data)
    share = sum(r["g"] for r in data) / total
    var = 0
    for r in data:
        k = r["psus"]
        if k > 1:
            z = r["g"] - share * r["w"]
            zz = r["gg"] - 2 * share * r["wg"] + share ** 2 * r["ww"]
            var += k / (k - 1) * (zz - z * z / k)
    return {"share": share, "se": var ** 0.5 / total, "users_m": total * share / 1e6,
            "sample": sum(r["n"] for r in data), "gym_sample": sum(r["n_gym"] for r in data)}


def members():
    """Members in millions as (low, high).

    Mexico: low is the trade survey of members; high is INEGI's count of people who
    exercise mainly in a private club or gym, which includes non-members."""
    f = d.facts()
    return {"ES": (f["es_members"]["value"],) * 2, "PT": (f["pt_members"]["value"],) * 2,
            "MX": (f["mx_members_mf"]["value"], gym_users_mexico()["users_m"])}


def absorption(clubs=NEW_CLUBS, members_per_club=None, yield_eur=None):
    """Share of today's market that the new clubs need at maturity.

    Uses Basic-Fit's group averages everywhere on purpose: it isolates market
    size. Country prices come in the club-economics step."""
    f = d.facts()
    m = members_per_club or f["bf_members_per_club"]["value"]
    y = yield_eur or f["bf_yield"]["value"]
    need_m, need_rev = clubs * m / 1e6, clubs * m * y * 12 / 1e6
    off, mem = official(), members()
    return {g: {"members_needed_m": need_m, "revenue_needed_eur_m": need_rev,
                "share_of_revenue": need_rev / off[g]["revenue_eur_m"],
                "share_of_members_low": need_m / mem[g][1],
                "share_of_members_high": need_m / mem[g][0]} for g in off}


def reconciliation():
    f = d.facts()
    sf = f["mx_smartfit_revenue"]["value"] / d.fx("BRL", 2025)
    return {
        "es_official_2024": d.turnover("ES", 2024),
        "es_dbk_2024": f["es_market_dbk_2024"]["value"],
        "es_espana_activa_2025": f["es_market_ea"]["value"],
        "es_espana_activa_rebuilt": f["es_members"]["value"] * f["es_fee"]["value"] * 12,
        "es_share_if_espana_activa": absorption()["ES"]["revenue_needed_eur_m"] / f["es_market_ea"]["value"],
        "mx_mxn_month_per_member": d.census("M000A") / f["mx_members_mf"]["value"] / 12,
        "mx_mxn_month_per_user": d.census("M000A") / gym_users_mexico()["users_m"] / 12,
        "mx_users": gym_users_mexico(),
        "pt_official_2024": d.turnover("PT", 2024),
        "pt_industry_2024": f["pt_market_pa"]["value"],
        "pt_gap": d.turnover("PT", 2024) / f["pt_market_pa"]["value"] - 1,
        "pt_penetration": f["pt_members"]["value"] * 1e6 / d.population("PT", 2025),
        "mx_census_2023": d.census("M000A") / d.fx("MXN", 2023),
        "mx_report_2025": f["mx_market_report"]["value"] / d.fx("USD", 2025),
        "mx_smartfit_2025": sf,
        # Year-end members understate a growing base's average revenue per member slightly.
        "mx_smartfit_eur_member_month": sf / f["mx_smartfit_members_own"]["value"] / 12,
        "mx_denue_smartfit": sum(int(r["smart_fit"]) for r in d.rows("inegi_denue_nov2026_gyms_by_state.csv")),
        "mx_smartfit_reported": f["mx_smartfit_gyms"]["value"],
        "mx_denue_gyms": sum(int(r["gyms"]) for r in d.rows("inegi_denue_nov2026_gyms_by_state.csv")),
        "mx_small_share_revenue": d.census("M000A", "1") / d.census("M000A"),
        "mx_small_share_units": d.census("UE", "1") / d.census("UE"),
    }
