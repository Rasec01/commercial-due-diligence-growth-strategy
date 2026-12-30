import pytest
from cdd import competitors as c, data as d


def test_every_price_and_operator_has_a_source():
    for r in c.table("prices.csv") + c.table("operators.csv"):
        assert r["url"].startswith("https://") and r["grade"] in "ABC"


def test_four_weekly_price_by_hand():
    p = c.find("Basic-Fit", "ES", "Comfort")
    assert p["month_eur"] == pytest.approx(25.99 * 13 / 12)
    assert p["net_eur"] == pytest.approx(25.99 * 13 / 12 / 1.21)


def test_price_is_never_above_the_top_plan():
    for chain, country in (("Basic-Fit", "ES"), ("VivaGym", "PT"), ("Smart Fit", "MX")):
        ps = {p["tier"]: p["net_eur"] for p in c.prices() if (p["chain"], p["country"]) == (chain, country)}
        assert ps["entry"] < ps["top"]


def test_leaders_use_official_prices():
    for chain, country, plan in (("Basic-Fit", "ES", "Comfort"), ("VivaGym", "PT", "ONE"), ("Smart Fit", "MX", "Fit")):
        assert c.find(chain, country, plan)["grade"] == "A"


def test_smart_fit_by_hand():
    s = c.smart_fit_mexico()
    members = (1007 / 2 + 1103 + 1156 + 1173 / 2) / 3 * 1000
    rate = c.fx_months("BRL", 1, 9)
    assert s["eur_member_month"] == pytest.approx(1378.9e6 / rate / members / 9)
    assert s["eur_club_year"] == pytest.approx(s["eur_member_month"] * s["members_per_club"] * 12)


def test_missing_months_are_refused():
    with pytest.raises(LookupError):
        c.fx_months("MXN", 11, 12)
