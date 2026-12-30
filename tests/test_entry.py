import pytest
from cdd import data as d, economics as e, entry as n


def test_deal_prices():
    x = n.deals()
    assert x["RSG Spain"]["per_club_low"] == pytest.approx(738.1, abs=0.1)
    assert x["Be-Fit"]["per_club_high"] == 4100


def test_paying_the_ceiling_leaves_nothing():
    b = n.buy("ES")
    assert b["running_club_value"] - b["conversion"] - b["ceiling"] == pytest.approx(0)
    assert b["ceiling"] - b["price_that_ties_with_building"] == pytest.approx(e.summary("ES")["npv"])


def test_be_fit_price_is_above_the_ceiling_even_with_a_long_life():
    assert n.deals()["Be-Fit"]["per_club_low"] > n.buy("PT")["ceiling_if_club_lasts_30_years"]


def test_royalty_leaves_the_franchisee_with_93_percent():
    f, k = n.franchise("ES"), e.club("ES")
    flow = e.cash_flows("ES", price=1 - 0.07 / (1 - k["marketing_share"]))
    assert f["franchisee_npv"] == pytest.approx(e.npv(flow, f["discount_rate"]))
    assert f["franchisee_irr"] < f["owner_irr_without_royalty"]


def test_bearable_royalty_brings_the_franchisee_to_zero():
    x = n.franchise("ES")["highest_royalty_franchisee_can_bear"]
    assert x < d.facts()["bf_royalty"]["value"] / 100
    assert n.franchise("ES", royalty=x)["franchisee_npv"] == pytest.approx(0, abs=0.5)


def test_readme_matches_the_entry_model():
    text = (d.ROOT / "README.md").read_text(encoding="utf-8")
    for g in ("ES", "PT"):
        b = n.buy(g)
        for key in ("ceiling", "price_that_ties_with_building", "ceiling_if_club_lasts_30_years"):
            assert f"€{b[key] / 1000:.2f}m" in text
    for g in e.COUNTRIES:
        f = n.franchise(g, 30)
        assert f"{f['franchisee_irr']:.1%} vs {f['discount_rate']:.1%}" in text
    r = n.portugal_room()
    assert f"{r['share_of_2024_members']:.0%} of the 2024 total" in text
