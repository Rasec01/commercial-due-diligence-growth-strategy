# Commercial due diligence: Basic-Fit's next 100 clubs

Spain, Portugal or Mexico? A market-entry study built on official statistics and company filings.

**Status: step 1 of 6, market size.** No recommendation yet.

| | Spain | Portugal | Mexico |
|---|---|---|---|
| Gym revenue, official | €1,254m (2024) | €360m (2024) | €1,358m (2023) |
| Per adult aged 15-64 | €39 | €50 | €15 |
| Growth, latest year | 13% | 15% | n/a |
| Members | 7.1m | 0.78m | 7.2m (trade survey); 11.2m people use a private club or gym (INEGI) |
| Share of today's revenue that 100 mature clubs need | 7% | 24% | 6% |

The last row uses Basic-Fit's group averages (2,902 members per club, €24.91 a month) in every country, so it compares market size only. Prices by country come in step 3.

Spain's industry report puts the market at €3,235m, more than twice the official figure. On that base, 100 clubs would need 3%. See the design note.

Definitions differ between Europe and Mexico: see [docs/DESIGN.md](docs/DESIGN.md).

```
python -m cdd            # rebuild outputs/market.json
python -m pytest         # tests
python scripts/fetch_eurostat.py   # refresh Eurostat inputs
```

Independent student project. Not connected with Basic-Fit. Not investment advice.
