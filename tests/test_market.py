import csv
import pytest
from cdd import data as d, market as m


def test_facts_have_sources():
    for k, f in d.facts().items():
        assert f["url"].startswith("https://") and f["grade"] in "ABC" and f["period"], k


def test_census_strata_add_up():
    parts = [r for r in d.rows("inegi_ce2024_713943.csv") if r["ID_ESTRATO"]]
    for c in ("UE", "M000A", "H001A"):
        assert sum(float(r[c]) for r in parts) == pytest.approx(d.census(c), rel=1e-4)


def test_mexico_is_the_country_not_the_state():
    total, adults = d.mexico_population()
    assert 125e6 < total < 135e6 and 0.6 < adults / total < 0.75
    states = [r for r in d.rows("inegi_eic2025_population.csv") if r["cve_ent"] != "00"]
    assert len(states) == 32
    assert sum(int(r["pop_private_dwellings"]) for r in states) == pytest.approx(total, rel=1e-5)


def test_portugal_official_matches_industry():
    assert abs(m.reconciliation()["pt_gap"]) < 0.05


def test_mexico_report_is_smaller_than_one_operator():
    r = m.reconciliation()
    assert r["mx_report_2025"] < r["mx_smartfit_2025"] < r["mx_census_2023"]


def test_absorption_by_hand():
    a = m.absorption()
    assert a["PT"]["revenue_needed_eur_m"] == pytest.approx(100 * 2902 * 24.91 * 12 / 1e6)
    assert a["PT"]["share_of_members_low"] == pytest.approx(0.2902 / 0.78013)
    assert a["PT"]["share_of_revenue"] > 3 * a["ES"]["share_of_revenue"]


def test_pick_refuses_ambiguity():
    with pytest.raises(LookupError):
        d.pick(d.eurostat("eurostat_fx.json"), currency="MXN")


def test_no_duplicate_fact_ids():
    with open(d.ROOT / "data" / "facts.csv", encoding="utf-8") as f:
        ids = [r["id"] for r in csv.DictReader(f)]
    assert len(ids) == len(set(ids))


def test_mexico_survey():
    u = m.gym_users_mexico()
    assert u["sample"] > 4000 and 0.08 < u["share"] < 0.13 and 0.002 < u["se"] < 0.02


def test_espana_activa_is_members_times_fee():
    r = m.reconciliation()
    assert r["es_espana_activa_rebuilt"] == pytest.approx(r["es_espana_activa_2025"], rel=0.002)
