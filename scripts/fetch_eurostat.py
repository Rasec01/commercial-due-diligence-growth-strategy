"""Re-download the Eurostat inputs. INEGI files are described in docs/DESIGN.md."""
import json
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
AGES = ["TOTAL"] + [f"Y{i}" for i in range(15, 65)]
QUERIES = {
    "eurostat_sbs_r9313.json": ("sbs_ovw_act", {"geo": ["ES", "PT"], "nace_r2": "R9313", "indic_sbs": "NETTUR_MEUR", "sinceTimePeriod": 2021}),
    "eurostat_fx.json": ("ert_bil_eur_a", {"currency": ["MXN", "BRL", "USD"], "statinfo": "AVG", "unit": "NAC", "sinceTimePeriod": 2022}),
    "eurostat_fx_monthly.json": ("ert_bil_eur_m", {"currency": ["MXN", "BRL"], "statinfo": "AVG", "unit": "NAC", "sinceTimePeriod": "2026-01"}),
    "eurostat_pop.json": ("demo_pjan", {"geo": ["ES", "PT"], "sex": "T", "age": AGES, "time": [2024, 2025]}),
}

if __name__ == "__main__":
    for name, (dataset, params) in QUERIES.items():
        url = BASE + dataset + "?" + urllib.parse.urlencode(params, doseq=True)
        with urllib.request.urlopen(url, timeout=90) as r:
            data = json.load(r)
        keep = {k: data[k] for k in ("label", "updated", "id", "size", "value")}
        keep["dimension"] = {i: {"category": {"index": data["dimension"][i]["category"]["index"]}} for i in data["id"]}
        (RAW / name).write_text(json.dumps({"url": url, **keep}, separators=(",", ":")))
        print(name)
