import pytest
from cdd import data as d, economics as e, sensitivity as s


def test_base_matches_the_programme():
    for g in e.COUNTRIES:
        assert s.value(g) == pytest.approx(e.programme(g, 30))


def test_shortcut_equals_the_full_model():
    base, slope = s.linear("PT", 0.01, 20)
    fast = base + slope["members"] * (0.9 * 1.05 - 1) + slope["capex"] * 0.3 + slope["costs"] * -0.04 + slope["team_size"] * 0.5
    assert fast == pytest.approx(s.value("PT", rate=0.01, years=20, members=0.9, price=1.05, capex=1.3, costs=0.96, team_size=1.5))


def test_break_even_brings_the_value_to_zero():
    x = s.break_even("ES")
    assert s.value("ES", members=x["members"]) == pytest.approx(0, abs=1e-6)
    assert s.value("ES", own_members_lost=x["own_members_lost"]) == pytest.approx(0, abs=1e-6)


def test_elasticity_of_one_leaves_revenue_alone():
    assert s.price_change("ES", 0.1)["-1.0"] == pytest.approx(s.value("ES"))
    assert s.price_change("ES", 0.1)["-0.3"] > s.value("ES") > s.price_change("ES", 0.1)["-2.0"]


def test_draws_repeat_and_shares_add_up():
    a = s.many_cases(500)
    assert a == s.many_cases(500)
    assert sum(a["share_best"].values()) == pytest.approx(1)


def test_readme_matches_the_sensitivities():
    text = (d.ROOT / "README.md").read_text(encoding="utf-8")
    x, y = s.many_cases(), s.many_cases(europe_members=s.latest_members())
    row = lambda m: " | ".join(f"{m['countries'][g]['share_positive']:.0%}" for g in e.COUNTRIES)
    assert row(x) in text and row(y) in text
    assert f"{s.break_even('ES')['own_members_lost']:.1%}" in text
    for g in e.COUNTRIES:
        assert f"{s.break_even(g)['members'] - 1:+.0%}" in text
    assert f"{s.bearable_elasticity('ES', 0.1):.1f}" in text and f"{s.bearable_elasticity('PT', 0.1):.1f}" in text
