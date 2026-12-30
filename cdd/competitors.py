"""Competitors and prices on one basis: euros a month, without VAT."""
import csv
import functools

from . import data as d
from .market import gym_users_mexico


@functools.lru_cache(maxsize=None)
def table(name):
    with open(d.ROOT / "data" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fx_months(currency, first, last):
    """Mean of the monthly rates from month first to month last of 2026."""
    rates = [v for k, v in d.eurostat("eurostat_fx_monthly.json")
             if k["currency"] == currency and first <= int(k["time"][-2:]) <= last]
    if len(rates) != last - first + 1:
        raise LookupError(f"{currency}: {len(rates)} months")
    return sum(rates) / len(rates)


def prices():
    f, mxn = d.facts(), fx_months("MXN", 11, 11)
    out = []
    for r in table("prices.csv"):
        c = r["country"].lower()
        month = float(r["price"]) * int(r["periods_per_year"]) / 12
        rate = mxn if r["currency"] == "MXN" else 1
        out.append({"country": r["country"], "chain": r["chain"], "plan": r["plan"], "tier": r["tier"],
                    "month_local": month, "month_eur": month / rate,
                    "net_eur": month / rate / (1 + f[f"{c}_vat"]["value"] / 100),
                    "share_min_wage": month / f[f"{c}_min_wage"]["value"],
                    "promo": r["promo"] == "1", "grade": r["grade"]})
    return out


def find(chain, country, plan):
    return next(p for p in prices() if (p["chain"], p["country"], p["plan"]) == (chain, country, plan))


def basic_fit_abroad():
    """Basic-Fit's Spanish entry price, as a customer would pay it, against the local leader."""
    bf = find("Basic-Fit", "ES", "Comfort")["month_eur"]
    pt, mx = find("VivaGym", "PT", "ONE"), find("Smart Fit", "MX", "Fit")
    black = find("Smart Fit", "MX", "Black")
    pesos = bf * fx_months("MXN", 11, 11)
    return {"spanish_price_eur": bf, "vs_vivagym_pt": bf / pt["month_eur"] - 1,
            "spanish_price_mxn": pesos, "vs_smartfit_fit": pesos / mx["month_local"],
            "vs_smartfit_black": pesos / black["month_local"] - 1}


def shares():
    f = d.facts()
    base = {"ES": f["es_clubs"]["value"], "PT": f["pt_clubs"]["value"], "MX": f["mx_gyms_mf"]["value"]}
    out = {}
    for r in table("operators.csv"):
        out.setdefault(r["country"], {})[r["chain"]] = {"clubs": int(r["clubs"]), "share": int(r["clubs"]) / base[r["country"]]}
    es = out["ES"]
    es["VivaGym + Synergym"] = {k: es["VivaGym"][k] + es["Synergym"][k] for k in ("clubs", "share")}
    return out


def smart_fit_mexico():
    """What Smart Fit actually earns in its own Mexican gyms, January to September 2026.

    Revenue includes check-ins by TotalPass users, who are not counted as members, so
    revenue per member is an upper estimate."""
    f = d.facts()

    def average(stem):
        q = [f[f"{stem}_{p}"]["value"] for p in ("4q25", "1q26", "2q26", "3q26")]
        return (q[0] / 2 + q[1] + q[2] + q[3] / 2) / 3

    clubs, members = average("mx_sf_own_clubs"), average("mx_sf_own_members") * 1000
    rev = f["mx_sf_rev_9m26"]["value"] * 1e6 / fx_months("BRL", 1, 9)
    everyone = f["mx_sf_members_all"]["value"] / 1000
    return {"eur_member_month": rev / members / 9, "eur_club_year": rev / clubs * 12 / 9,
            "members_per_club": members / clubs,
            "share_of_members_high": everyone / f["mx_members_mf"]["value"],
            "share_of_members_low": everyone / gym_users_mexico()["users_m"]}


def basic_fit_group():
    f = d.facts()
    m, y = f["bf_members_per_club"]["value"], f["bf_yield"]["value"]
    return {"eur_member_month": y, "eur_club_year": m * y * 12, "members_per_club": m}
