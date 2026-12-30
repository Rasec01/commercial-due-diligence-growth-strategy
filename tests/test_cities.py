from cdd import cities, data as d


def test_ten_clubs_need_less_of_the_market_around_lisbon():
    lisbon, porto = cities.cluster("Lisbon"), cities.cluster("Porto")
    assert lisbon["share_needed"] < porto["share_needed"]
    text = (d.ROOT / "README.md").read_text(encoding="utf-8")
    assert f"{lisbon['share_needed']:.0%}" in text and f"{porto['share_needed']:.0%}" in text


def test_nine_of_the_twelve_largest_places_are_around_lisbon():
    assert sum(p["area"] == "Lisbon" for p in cities.places()[1][:12]) == 9
