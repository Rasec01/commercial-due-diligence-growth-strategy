import json
from . import cities, competitors, data, economics, entry, market, sensitivity


def rounded(x):
    if isinstance(x, dict):
        return {k: rounded(v) for k, v in x.items()}
    if isinstance(x, list):
        return [rounded(v) for v in x]
    return round(x, 4) if isinstance(x, float) else x


def main():
    steps = {
        "market.json": {"official": market.official(), "members_m": market.members(),
                        "absorption": market.absorption(), "reconciliation": market.reconciliation()},
        "competitors.json": rounded({"prices": competitors.prices(), "shares": competitors.shares(),
                             "basic_fit_abroad": competitors.basic_fit_abroad(),
                             "smart_fit_mexico": competitors.smart_fit_mexico(),
                             "basic_fit_group": competitors.basic_fit_group()}),
        "economics.json": rounded({"clubs": {g: economics.summary(g) for g in economics.COUNTRIES},
                                   "scenarios": {g: economics.scenarios(g) for g in economics.COUNTRIES},
                                   "checks": economics.checks()}),
        "entry.json": rounded(entry.summary()),
        "sensitivity.json": rounded(sensitivity.summary()),
        "cities.json": rounded(cities.summary()),
    }
    for name, out in steps.items():
        (data.ROOT / "outputs" / name).write_text(json.dumps(out, indent=1, ensure_ascii=False))
        print(name, json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
