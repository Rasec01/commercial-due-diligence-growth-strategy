"""Load official datasets and sourced facts. Nothing is typed into the model."""
import csv
import functools
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


@functools.lru_cache(maxsize=None)
def facts():
    with open(ROOT / "data" / "facts.csv", encoding="utf-8") as f:
        return {r["id"]: {**r, "value": float(r["value"])} for r in csv.DictReader(f)}


@functools.lru_cache(maxsize=None)
def rows(name):
    with open(RAW / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


@functools.lru_cache(maxsize=None)
def eurostat(name):
    """Return [(dimensions, value)] from a saved Eurostat JSON-stat response."""
    d = json.loads((RAW / name).read_text())
    codes = []
    for i in d["id"]:
        index = d["dimension"][i]["category"]["index"]
        codes.append(sorted(index, key=index.get))
    out = []
    for n, combo in enumerate(itertools.product(*codes)):
        if str(n) in d["value"]:
            out.append((dict(zip(d["id"], combo)), d["value"][str(n)]))
    return out


def pick(data, **where):
    hits = [v for k, v in data if all(k[a] == b for a, b in where.items())]
    if len(hits) != 1:
        raise LookupError(f"{where}: {len(hits)} values")
    return hits[0]


def working_age(geo, year):
    return sum(v for k, v in eurostat("eurostat_pop.json")
               if k["geo"] == geo and k["time"] == str(year) and k["age"] != "TOTAL")


def population(geo, year):
    return pick(eurostat("eurostat_pop.json"), geo=geo, time=str(year), age="TOTAL")


def fx(currency, year):
    """Units of currency per euro, annual average."""
    return pick(eurostat("eurostat_fx.json"), currency=currency, time=str(year))


def turnover(geo, year):
    return pick(eurostat("eurostat_sbs_r9313.json"), geo=geo, time=str(year), indic_sbs="NETTUR_MEUR")


def census(column, stratum=""):
    return float(next(r for r in rows("inegi_ce2024_713943.csv") if r["ID_ESTRATO"] == stratum)[column])


def mexico_population():
    r = next(r for r in rows("inegi_eic2025_population.csv") if r["cve_ent"] == "00")
    return int(r["pop_private_dwellings"]), int(r["pop_15_64"])
