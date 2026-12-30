import pytest
from cdd import economics as e


def test_npv_irr_and_payback_by_hand():
    flows = [-100, 60, 60]
    assert e.npv(flows, 0.1) == pytest.approx(-100 + 60 / 1.1 + 60 / 1.21)
    assert e.npv(flows, e.irr(flows)) == pytest.approx(0, abs=1e-6)
    assert e.payback(flows) == pytest.approx(1 + 40 / 60)


def test_group_club_by_hand():
    g = e.group_club()
    assert g["club_revenue"] == pytest.approx(1398.8e3 / 1617.5)


def test_last_year_and_segment_costs_by_hand():
    assert e.last_year("bf_es_revenue_h", "bf_es_revenue") == pytest.approx(175.5 - 84.0 + 101.1)
    assert sum(e.region().values()) == pytest.approx(893.25 + 231 + 44.25)
    r = e.region_club()
    assert r["revenue"] * (1 - 0.048) - r["costs"] - r["country_overhead"] == pytest.approx(174.5e3 / 1168.5)


def test_mature_club_has_the_reported_members():
    c = e.checks()
    assert c["mature_members"] == pytest.approx(c["mature_members_reported"], rel=0.01)


def test_spain_uses_basic_fits_own_rate():
    assert e.discount_rate("ES") == pytest.approx(0.087)
    assert e.discount_rate("MX") > e.discount_rate("PT") > e.discount_rate("ES")


def test_french_margin_costs():
    k = e.club("ES")
    assert 1 - k["costs"] * e.costs_at_french_margin() / k["revenue"] == pytest.approx(e.france()["margin"])


def test_break_even_gives_zero_value():
    for g in e.COUNTRIES:
        s = e.summary(g)
        f = e.cash_flows(g, members=s["break_even_members"] / s["members"])
        assert e.npv(f, s["discount_rate"]) == pytest.approx(0, abs=1e-3)


def test_first_year_cash_by_hand():
    k, a = e.club("ES"), e.assumptions()
    before = k["revenue"] * a["ramp_year1"] * (1 - k["marketing_share"]) - k["costs"] - k["maintenance"]
    assert e.cash_flows("ES")[1] == pytest.approx(before - 0.25 * (before - k["capex"] / 15))


def test_margin_agrees_with_synergym():
    c = e.checks()
    assert abs(c["spain_margin"] - c["synergym_margin_reported"]) < 0.05


def test_portugal_leads_whatever_the_cost_assumption(monkeypatch):
    base = e.assumptions()
    for t in (0, 0.5, 1):
        monkeypatch.setattr(e, "assumptions", lambda t=t: {**base, "cost_pass_through": t})
        assert e.summary("PT")["npv"] > e.summary("ES")["npv"]


def test_small_programme_still_pays_for_a_team():
    assert e.overhead("PT", 10) == e.overhead("PT", 50) < e.overhead("PT", 100)


def test_readme_matches_the_model():
    text = (e.d.ROOT / "README.md").read_text(encoding="utf-8")
    for g in e.COUNTRIES:
        assert f"{e.summary(g)['irr']:.1%}" in text
        assert f"€{e.summary(g)['npv'] / 1000:.2f}m" in text
        assert f"€{abs(e.programme(g, 30)):.0f}m" in text and f"€{abs(e.programme(g, 100)):.0f}m" in text
