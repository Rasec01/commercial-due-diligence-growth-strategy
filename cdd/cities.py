"""Where in Portugal the first clubs could go. INE population at the end of 2025, 20 largest municipalities.

Local gym members aren't published, so each place gets the national rate: members per
person aged 15 to 64. Rivals' clubs and commuters are not in this figure."""
from . import competitors as c, data as d, economics as e


def places():
    rows = c.table("pt_municipalities.csv")
    rate = d.facts()["pt_members"]["value"] * 1e6 / int(rows[0]["aged_15_64"])
    return rate, [{"name": r["municipality"], "area": r["area"], "aged_15_64": int(r["aged_15_64"]),
                   "members": int(r["aged_15_64"]) * rate} for r in rows[1:]]


def cluster(area, clubs=10):
    """Share of an area's present gym members that the first clubs would need."""
    group = [p for p in places()[1] if p["area"] == area]
    members = sum(p["members"] for p in group)
    return {"municipalities": len(group), "aged_15_64": sum(p["aged_15_64"] for p in group), "members": members,
            "share_needed": clubs * e.club("PT")["members"] / members}


def summary():
    rate, rows = places()
    return {"members_per_person_15_64": rate, "one_club_share": {p["name"]: e.club("PT")["members"] / p["members"] for p in rows[:12]},
            "ten_clubs": {a: cluster(a) for a in ("Lisbon", "Porto")}}
