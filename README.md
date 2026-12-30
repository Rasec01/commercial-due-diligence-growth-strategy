# Commercial due diligence: Basic-Fit's next 100 clubs

Spain, Portugal or Mexico? A market-entry study built on official statistics and company filings.

**Status: steps 1 to 5 of 6: market size, competitors and prices, club economics, entry route, sensitivities.** No final recommendation yet.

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
| Largest chains by clubs | VivaGym 234, Basic-Fit 230, Synergym 160 | Fitness UP about 70, VivaGym 46, Solinca 35, Planet Fitness 25 | Smart Fit 494, Anytime 117, Planet Fitness 50 |

- **Spain is consolidating.** VivaGym is buying Synergym (cleared on 1 October 2026, not yet closed). Together they had 394 clubs at the end of 2025, against Basic-Fit's 230.
- **Portugal is getting crowded.** Planet Fitness bought Be-Fit (25 clubs) in October 2026 and will rebrand it. VivaGym plans to go from 46 gyms to 100 by 2030.
- **Portugal has price room.** Basic-Fit's Spanish price would undercut VivaGym's entry plan by 9%. Some smaller chains are cheaper.
- **Mexico needs a different price.** Basic-Fit's Spanish price is about 589 pesos, twice Smart Fit's entry plan.
- **But Mexican members don't pay the entry price on average.** Smart Fit earned about €23 per member a month in its own Mexican gyms in January to September 2026, close to Basic-Fit's group €24.91. This is an upper estimate, because it includes visits by partner-app users who aren't counted as members.
- A Smart Fit club in Mexico brings in about €0.69m a year. Basic-Fit's group average works out at €0.87m.

## What one club earns

| Base case, per club | Spain | Portugal | Mexico |
|---|---|---|---|
| Yearly revenue | €800k | €787k | €690k |
| Profit after rent, before marketing and head office | €339k (42%) | €366k (47%) | €299k (43%) |
| Cost to build | €1.23m | €1.16m | €1.00m |
| Return over 15 years (IRR, after tax) | 11.9% | 15.4% | 11.6% |
| Discount rate | 7.8% | 7.9% | 8.5% |
| Value created (NPV) | €0.41m | €0.74m | €0.23m |
| Drop in members or price that wipes out the value | 8% | 14% | 6% |
| 30 clubs, after paying for a country team | €9m | €11m | -€12m |
| 100 clubs, after paying for a country team | €25m | €42m (but see market size) | -€20m |

- **Portugal earns the most per club**, mainly because wages are lower. The market is too small for 100 clubs, so the 30-club line is the realistic one.
- **Portugal's lead depends on build cost.** VivaGym's announced budget works out at about €1.85m per new club, though it may include other spending. At that cost, 30 clubs would lose €7m.
- **Mexico's clubs are profitable, but not enough to pay for a stand-alone country team.** With half the team, 30 clubs roughly break even.
- **Margins for error are thin everywhere.** 10% fewer members makes all three programmes lose money.
- **The base case is cautious.** It uses average clubs, including young ones, and then adds a ramp-up. With revenue 7% higher, in line with Basic-Fit's mature clubs, 30 clubs are worth €20m in Spain, €22m in Portugal and -€4m in Mexico.

Spain and Portugal start from Basic-Fit's own club costs, moved to local wages and prices. Mexico uses Smart Fit's reported Mexican gyms. The judgement calls are listed in [data/assumptions.csv](data/assumptions.csv).

## Build, buy or franchise

| Value to Basic-Fit (NPV) | Spain | Portugal | Mexico |
|---|---|---|---|
| Build 30 clubs | €9m | €11m | -€12m |
| Franchise 30 clubs at a 7% royalty | €6m | €6m | €4m |
| Franchisee's return, against its discount rate | 8.1% vs 7.8% | 11.5% vs 7.9% | 7.7% vs 8.5% |
| Highest price per club worth paying, before rebranding | €1.09m | €1.40m | not tested |
| Price per club at which buying equals building | €0.68m | €0.66m | not tested |

What chains have sold for, per club:

| Deal | Clubs | Price per club |
|---|---|---|
| Basic-Fit bought McFit Spain, 2024 | 42 kept | €0.74m, about €1.4m with rebranding |
| Basic-Fit bought Speedfit and Kraftwerk, 2026 | 26 | €1.00m |
| Basic-Fit bought wellyou, Germany, 2026 | 41 | €1.27m (5.3x club EBITDA) |
| VivaGym is buying Synergym, Spain | 160 | €1.0m to €1.4m (press estimate) |
| Planet Fitness bought Be-Fit, Portugal, 2026 | 25 | €4.0m to €4.1m |

- **Building beats buying at recent prices.** Only the McFit deal comes close to the price where the two are equal.
- **Buying in Portugal looks expensive.** Planet Fitness paid about three times the most this model can justify.
- **This depends on how long a club lasts.** Over 30 years instead of 15, the most worth paying rises to €1.86m in Spain and €2.28m in Portugal. That covers most deals, but not Be-Fit's price. Building would gain from a longer life too.
- **Franchising is the only route that makes money for Basic-Fit in Mexico, but franchisees would lose.** They can afford a royalty of about 5.5%, not 7%. At 5.5%, 30 clubs are worth €2m to Basic-Fit and franchisees only just cover their cost of capital.
- **Franchising in Spain needs none of Basic-Fit's own building money**, but leaves franchisees almost no margin for error.
- **Portugal has room for 30 clubs, not for everyone's plans.** Those 30 plus VivaGym's 54 need about 244,000 members, 31% of the 2024 total. Membership would have to grow 7% a year for four years. It grew 10% in 2024.

## What would change the answer

| 30 clubs | Spain | Portugal | Mexico |
|---|---|---|---|
| Value in the base case | €9m | €11m | -€12m |
| Change in members that brings value to zero | -6% | -7% | +10% |
| Rise in build cost that brings value to zero | 29% | 36% | loses already |
| Share of 20,000 test cases that make money | 54% | 49% | 14% |
| Same, with Spain and Portugal at Basic-Fit's latest members per club | 72% | 65% | 14% |

The test cases move members, prices, costs, build cost, team size, discount rate and club life together, evenly across the ranges in [data/ranges.csv](data/ranges.csv). Many of those ranges are judgement, so these are shares of cases, not probabilities.

- **Members matter most.** They outweigh every other input in all three countries. The latest figure, 3,035 per club against 2,902 in the base case, lifts 30 clubs to €16m in Spain and €18m in Portugal.
- **Spain and Portugal are close to a tie.** Portugal's lead disappears with 1% fewer members or a 6% dearer build.
- **Spain's hidden risk is its own clubs.** If 5.8% of a new club's members come from another Basic-Fit club, the gain is gone. The base case ignores this, and Basic-Fit publishes no figure.
- **Mexico stays negative in most cases.** It needs about 10% more members, or a country team at 37% of full size.

### Price

No study found measures a European low-cost gym. The nearest ones ([data/elasticity.csv](data/elasticity.csv)) run from -0.3 to -2.5, so the model tests that whole range. An elasticity of -1 means a 10% price rise loses about 10% of members.

| Value of 30 clubs after a 10% price rise | Spain | Portugal |
|---|---|---|
| Members barely react (-0.3) | €20m | €22m |
| Members react in proportion (-1) | €9m | €11m |
| Members react strongly (-2) | -€5m | -€4m |
| Strongest reaction before value reaches zero | -1.6 | -1.7 |

The evidence can't say whether a price rise or a price cut would pay, so the case for entry shouldn't rest on either.

Definitions differ between Europe and Mexico: see [docs/DESIGN.md](docs/DESIGN.md).

```
python -m cdd            # rebuild outputs/
python -m pytest         # tests
python scripts/fetch_eurostat.py   # refresh Eurostat inputs
```

Independent student project. Not connected with Basic-Fit. Not investment advice.
