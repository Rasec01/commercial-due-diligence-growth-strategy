# Commercial due diligence: Basic-Fit's next 100 clubs

Spain, Portugal or Mexico? A market-entry study built on official statistics and company filings.

**Status: steps 1 and 2 of 6, market size, competitors and prices.** No recommendation yet.

## Market size

| | Spain | Portugal | Mexico |
|---|---|---|---|
| Gym revenue, official | €1,254m (2024) | €360m (2024) | €1,358m (2023) |
| Per adult aged 15-64 | €39 | €50 | €15 |
| Growth, latest year | 13% | 15% | n/a |
| Members | 7.1m | 0.78m | 7.2m (trade survey); 11.2m people use a private club or gym (INEGI) |
| Share of today's revenue that 100 mature clubs need | 7% | 24% | 6% |

The last row uses Basic-Fit's group averages (2,902 members per club, €24.91 a month) in every country, so it compares market size only. It says nothing about price or cost.

Spain's industry report puts the market at €3,235m, more than twice the official figure. On that base, 100 clubs would need 3%. See the design note.

## Competitors and prices

| | Spain | Portugal | Mexico |
|---|---|---|---|
| Local leader's entry plan, as advertised | Basic-Fit, €25.99 every 4 weeks | VivaGym, €30.90 a month | Smart Fit, 299 pesos a month |
| Per month without VAT | €23.27 | €25.12 | €12.32 |
| Share of a monthly minimum wage | 2.0% | 2.9% | 3.1% |
| Largest chains by clubs | VivaGym 234, Basic-Fit 230, Synergym 160 | Fitness UP about 70, VivaGym 42, Solinca 35 | Smart Fit 494, Anytime 117, Planet Fitness 50 |

- **Spain is consolidating.** VivaGym is buying Synergym (cleared on 1 October 2026, not yet closed). Together they had 394 clubs at the end of 2025, against Basic-Fit's 230.
- **Portugal has price room.** Basic-Fit's Spanish price would undercut VivaGym's entry plan by 9%. Some smaller chains are cheaper.
- **Mexico needs a different price.** Basic-Fit's Spanish price is about 589 pesos, twice Smart Fit's entry plan.
- **But Mexican members don't pay the entry price on average.** Smart Fit earned about €23 per member a month in its own Mexican gyms in January to September 2026, close to Basic-Fit's group €24.91. This is an upper estimate, because it includes visits by partner-app users who aren't counted as members.
- A Smart Fit club in Mexico brings in about €0.69m a year. Basic-Fit's group average works out at €0.87m.

Definitions differ between Europe and Mexico: see [docs/DESIGN.md](docs/DESIGN.md).

```
python -m cdd            # rebuild outputs/
python -m pytest         # tests
python scripts/fetch_eurostat.py   # refresh Eurostat inputs
```

Independent student project. Not connected with Basic-Fit. Not investment advice.
