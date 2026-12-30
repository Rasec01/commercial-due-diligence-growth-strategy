import json
from . import data, market

def main():
    out = {"official": market.official(), "members_m": market.members(),
           "absorption": market.absorption(), "reconciliation": market.reconciliation()}
    path = data.ROOT / "outputs" / "market.json"
    path.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
