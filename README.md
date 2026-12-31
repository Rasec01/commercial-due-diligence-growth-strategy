# Commercial due diligence: Basic-Fit's next 100 clubs

Spain, Portugal or Mexico? A market-entry study built on official statistics and company filings.

**[Slide deck (PDF)](Basic-Fit_market_entry_deck.pdf)** · **[Excel model](Basic-Fit_market_entry_model.xlsx)**

**Recommendation: approve a staged entry into Portugal, not 100 clubs at once.**

- **Portugal**: build 10 clubs first, around Lisbon, then go to 30 if members, build cost and margin hold. 30 clubs are worth about €15m.
- **Spain**: check the margin of mature Spanish clubs before approving more. Below about 38%, new clubs lose value.
- **Mexico**: don't build. A franchise partner is the one route that paid in the tests; buying a chain wasn't tested.

## Market size

| | Spain | Portugal | Mexico |
|---|---|---|---|
| Gym revenue, official | €1,254m (2024) | €360m (2024) | €1,358m (2023) |
| Per adult aged 15-64 | €39 | €50 | €15 |
| Growth, latest year | 13% | 15% | n/a |
| Members | 7.1m | 0.85m | 7.2m (trade survey); 11.2m people use a private club or gym (INEGI) |
| Share of today's revenue that 100 mature clubs need | 7% | 24% | 6% |

The last row uses Basic-Fit's group averages (2,902 members per club, €24.91 a month) in every country, so it compares market size only. It says nothing about price or cost.

Spain's industry report puts the market at €3,235m, more than twice the official figure. On that base, 100 clubs would need 3%. See the design note.

## Competitors and prices

| | Spain | Portugal | Mexico |
|---|---|---|---|
| Local leader's entry plan, as advertised | Basic-Fit, €25.99 every 4 weeks | VivaGym, €30.90 a month | Smart Fit, 299 pesos a month |
| Per month without VAT | €23.27 | €25.12 | €12.32 |
| Share of a monthly minimum wage | 2.0% | 2.9% | 3.1% |
| Largest chains by clubs | VivaGym 234, Basic-Fit 230, Synergym 160 | Fitness UP about 70, VivaGym 46, Solinca 35, Planet Fitness 25 | Smart Fit 494, Anytime 117, Planet Fitness 50 |

- **Spain is consolidating.** VivaGym is buying Synergym (cleared on 1 October 2026, not yet closed). Together they had 394 clubs at the end of 2025, against Basic-Fit's 230.
- **Portugal is getting crowded.** Planet Fitness bought Be-Fit (25 clubs) in October 2026 and will rebrand it. VivaGym plans to go from 46 gyms to 100 by 2030.
- **Portugal has price room.** Basic-Fit's Spanish price would undercut VivaGym's entry plan by 9%. Some smaller chains are cheaper.
- **Mexico needs a different price.** Basic-Fit's Spanish price is about 589 pesos, twice Smart Fit's entry plan.
- **But Mexican members don't pay the entry price on average.** Smart Fit earned about €23 per member a month in its own Mexican gyms in January to September 2026, close to Basic-Fit's group €24.91. This is an upper estimate, because it includes visits by partner-app users who aren't counted as members.
- A Smart Fit club in Mexico brings in about €0.69m a year. Basic-Fit's group average works out at €0.87m.

## What one club earns

| A mature club | Spain | Portugal | Mexico |
|---|---|---|---|
| Yearly revenue | €892k | €877k | €738k |
| Profit after rent, before marketing and head office | €370k (41%) | €424k (48%) | €347k (47%) |
| Cost to build | €1.36m | €1.28m | €1.00m |
| Return over 15 years (IRR, after tax) | 11.9% | 17.0% | 14.8% |
| Discount rate | 8.7% | 8.8% | 9.4% |
| Value created (NPV) | €0.34m | €0.87m | €0.42m |
| 30 clubs, after paying for a country team | €7m | €15m | -€6m |
| 100 clubs, after paying for a country team | €19m | €53m (but see market size) | -€4m |

- **Portugal earns the most per club**, because wages and building costs are lower. The market is too small for 100 clubs, so the 30-club line is the realistic one.
- **Portugal's lead depends on build cost.** VivaGym's announced budget works out at about €1.85m per new club, though it may include other spending. At that cost, 30 clubs roughly break even.
- **Spain depends on a margin that needs checking.** The model gives a mature Spanish club 41% and a French one 31%. Basic-Fit says the two are similar. At France's margin, 30 Spanish clubs lose €13m.
- **Mexico's clubs are profitable, but not enough to pay for a stand-alone country team.** The model also assumes a newcomer matches Smart Fit, which has 494 gyms there.
- **Margins for error are thin.** 10% fewer members makes 30 clubs lose money in all three countries.

Spain and Portugal start from the reported costs of Basic-Fit's France, Spain and Germany segment for the twelve months to June 2026, moved to local gym pay and prices. Mexico uses Smart Fit's reported Mexican gyms. The judgement calls are listed in [data/assumptions.csv](data/assumptions.csv), and [docs/AUDIT.md](docs/AUDIT.md) records what changed after the audit.

## Build, buy or franchise

| Value to Basic-Fit (NPV) | Spain | Portugal | Mexico |
|---|---|---|---|
| Build 30 clubs | €7m | €15m | -€6m |
| Franchise 30 clubs at a 7% royalty | €7m | €7m | €4m |
| Franchisee's return, against its discount rate | 8.1% vs 8.7% | 13.3% vs 8.8% | 11.0% vs 9.4% |
| Highest price per club worth paying, before rebranding | €1.17m | €1.68m | not tested |
| Price per club at which buying equals building | €0.83m | €0.80m | not tested |

What chains have sold for, per club:

| Deal | Clubs | Price per club |
|---|---|---|
| Basic-Fit bought McFit Spain, 2024 | 42 kept | €0.74m, about €1.4m with rebranding |
| Basic-Fit bought Speedfit and Kraftwerk, 2026 | 26 | €1.00m |
| Basic-Fit bought wellyou, Germany, 2026 | 41 | €1.27m (5.3x club EBITDA) |
| VivaGym is buying Synergym, Spain | 160 | €1.3m to €1.9m (press estimate) |
| Planet Fitness bought Be-Fit, Portugal, 2026 | 25 | €4.0m to €4.1m |

- **In Spain, buy only when it is cheap.** McFit's price beat building. The others didn't.
- **In Portugal, build.** Planet Fitness paid more than twice the most this model can justify.
- **This depends on how long a club lasts.** Over 30 years instead of 15, the most worth paying rises to €1.88m in Spain and €2.57m in Portugal. That covers most deals, but not Be-Fit's price. Building would gain from a longer life too.
- **In Mexico, franchising makes money for Basic-Fit and building does not.** Buying a chain was not tested. It works for franchisees only if they match Smart Fit's clubs.
- **Franchising in Spain doesn't pay franchisees enough.** They can afford a royalty of about 5.9%, not 7%.
- **Portugal has room for 30 clubs, not for everyone's plans.** Those 30 plus VivaGym's 54 need about 269,000 members, 32% of the 2025 total. Membership would have to grow 7% a year for four years. It grew 9% in 2025.

## Where the first 10 clubs could go

**Around Lisbon.** It holds 9 of Portugal's 12 largest municipalities. At the national rate of gym membership, 10 clubs would need 15% of the members there today, against 39% around Porto.

| Municipality | People aged 15 to 64 | Share of local gym members one club needs |
|---|---|---|
| Lisboa | 441,000 | 6% |
| Sintra | 310,000 | 9% |
| Vila Nova de Gaia | 210,000 | 13% |
| Porto | 180,000 | 15% |
| Loures | 156,000 | 18% |
| Cascais | 156,000 | 18% |

Local membership isn't published, so every place gets the national rate. Rivals' clubs and commuters are not counted, so this is a starting list and not a site plan.

## What would change the answer

| 30 clubs | Spain | Portugal | Mexico |
|---|---|---|---|
| Value in the base case | €7m | €15m | -€6m |
| Change in members that brings value to zero | -4% | -9% | +6% |
| Rise in club costs that brings value to zero | 7% | 15% | loses already |
| Rise in build cost that brings value to zero | 20% | 44% | loses already |
| Share of 20,000 test cases that make money | 35% | 49% | 27% |

The test cases move members, prices, costs, build cost, team size, discount rate and club life together, evenly across the ranges in [data/ranges.csv](data/ranges.csv). Many of those ranges are judgement and they lean to the downside, so these are shares of cases, not probabilities.

- **Members and club costs matter most.** In Spain, costs run up to the level that would give it France's margin.
- **Spain's other risk is its own clubs.** If 4.3% of a new club's members come from another Basic-Fit club, the gain is gone. The base case ignores this, and Basic-Fit publishes no figure.
- **Portugal can absorb more bad news than Spain**, but not everything at once.
- **Mexico needs about 6% more members than Smart Fit's own clubs, or a country team at about two thirds of full size.**

### Price

No study found measures a European low-cost gym. The nearest ones ([data/elasticity.csv](data/elasticity.csv)) run from -0.3 to -2.5, so the model tests that whole range. An elasticity of -1 means a 10% price rise loses about 10% of members.

| Value of 30 clubs after a 10% price rise | Spain | Portugal |
|---|---|---|
| Members barely react (-0.3) | €18m | €26m |
| Members react in proportion (-1) | €7m | €15m |
| Members react strongly (-2) | -€8m | -€1m |
| Strongest reaction before value reaches zero | -1.5 | -2.0 |

The evidence can't say whether a price rise or a price cut would pay, so the case for entry shouldn't rest on either.

Definitions differ between Europe and Mexico: see [docs/DESIGN.md](docs/DESIGN.md).

```
python -m cdd            # rebuild outputs/
python -m pytest         # tests
python scripts/fetch_eurostat.py   # refresh Eurostat inputs
pip install openpyxl && python scripts/build_workbook.py model.xlsx   # Excel version with live formulas
```

The code is under the [MIT licence](LICENSE). The data keep their publishers' terms: Eurostat, INE, INEGI and the companies and associations named in `data/`.

Independent student project by Cesar A. Gonzalez. Not connected with Basic-Fit. Not investment advice.
