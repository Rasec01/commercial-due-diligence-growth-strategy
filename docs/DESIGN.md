# Design

**Question.** Where should Basic-Fit put its next 100 clubs: Spain, Portugal or Mexico? "None of them" and "fewer than 100" are allowed answers.

Independent student project from public information. Not commissioned by or connected with Basic-Fit.

## Steps
1. Sourced data and market size (done)
2. Competitors and prices (done)
3. Club economics by country, with ramp-up (done)
4. Entry route: build, buy or franchise (done)
5. Sensitivities, including price elasticity as an assumed range (done)
6. Excel model and consulting deck

## Source grades
- **A**: official statistics and company filings
- **B**: industry body or established research firm, sometimes read through press or a journal
- **C**: press or commercial report with no published method. Never used alone for a conclusion

## Definitions that differ
- Spain and Portugal: enterprises whose main activity is NACE R93.13 (fitness facilities), net turnover, 2024. Municipal centres and clubs classed elsewhere are outside.
- Mexico: SCIAN 713943, private fitness centres, revenue from goods and services, 2023. The class also covers private courts and pools, so it overstates gyms.
- Mexico's population is INEGI's 2025 survey (private dwellings); its revenue is 2023, so spend per adult is slightly understated by the year gap.
- Portugal's population was revised up in 2026. On the new base, penetration is 6.9%, not the 7.6% the industry reports.

## INEGI files
- MOPRADEF 2025: `contenidos/programas/mopradef/datosabiertos/conjunto_de_datos_mopradef_2025_csv.zip`, summed by design stratum
- Economic Census 2024: `contenidos/programas/ce/2024/datosabiertos/conjunto_de_datos_ce_nac_2024_csv.zip`, filtered to class 713943
- DENUE November 2026: `contenidos/masiva/denue/denue_00_71_csv.zip`, counted by state
- Encuesta Intercensal 2025: `contenidos/programas/eic/2025/datosabiertos/conjunto_de_datos_eic2025_105_csv.zip`, nation and states

## Price basis
- Every price becomes a monthly figure: 13 payments a year for four-weekly plans, 52 for weekly ones, divided by 12. VAT comes off at 21% (Spain), 23% (Portugal) and 16% (Mexico). Joining and annual fees are left out.
- Pesos convert at the November 2026 average. Smart Fit's reais convert at the January to September 2026 average.
- Campaign prices are marked `promo` and not used in comparisons.
- Smart Fit's page doesn't say whether VAT is included. The model assumes it is.
- Grade C prices are the lowest found by third parties at some clubs, not national prices.

## Club economics
- **Spain's revenue per club** is Basic-Fit's 2025 Spanish revenue (2Playbook, via BDO) over the average number of clubs. Members per club are the group average, so revenue per member is derived, not reported.
- **Staff costs** scale fully with hourly labour costs. **Rent and other costs** move half of the local price gap, because no public source gives gym rents by country. Moving that from none to all shifts both countries but keeps Portugal ahead.
- **Portugal** charges the Spanish customer price; the higher VAT comes out of revenue.
- **Mexico** uses Smart Fit's build cost for all its countries, because it gives none for Mexico.
- **Discount rates** are in euros: German ten-year yield, equity premium, country premium and debt cost, weighted 65/35.
- Not included: resale value, tax on dividends, currency moves, members lost by nearby Basic-Fit clubs in Spain.

## Entry route
- **Buying**: a bought club is assumed to reach Basic-Fit's own economics at once. That favours buying. It runs 15 more years with no resale value, which counts against it.
- **Rebranding** costs €0.66m per club: Basic-Fit's €1.4m all-in figure for McFit Spain, less the price net of cash (€31m) over the 42 clubs it kept. The €31m covered 47 clubs, so the split is approximate.
- **Building** already includes a country team in the programme figures. Buying is compared per club, without one.
- **Franchising**: Basic-Fit's stated 7% royalty, less a support team at a quarter of a stand-alone one (judgement). Entry fees, the local marketing charge and the franchisee's own head office are left out, so real franchisee returns would be lower.
- **Synergym's price isn't public.** The range is 6 to 8 times 2025 EBITDA, a press estimate.
- **Be-Fit's profit isn't public**, so its price can't be shown as a multiple. The price may include property or growth sites that weren't disclosed.
- **Growth in Portugal** is computed from two yearly totals read through a secondary source.
- Smart Fit's Mexican franchise terms (7% royalty, 3% advertising) come from a franchise directory and are used only for context.

## Sensitivities
- **Elasticity evidence is indirect.** German running clubs: -1.06 to -2.52, from what members said they would pay. England: -0.29 for workouts, but per visit and including home exercise. US gyms: about -1, our calculation from a trade group's survey whose text and chart disagree. The lower customer figure is used.
- **Spain's 2012 VAT rise isn't used.** The trade body said gyms lost 30% of members when VAT went from 8% to 21%, but Spain was in recession and many gyms absorbed the rise.
- **Club costs stay fixed when members change.** With fixed costs, any elasticity weaker than -1 favours a price rise and any stronger one favours a cut. Real costs and crowding would rise with members, so gains from price cuts are overstated.
- **Members lost from own clubs** count as no new revenue. The 0% to 10% range is judgement.
- **Test cases** share one discount-rate change and one club life across countries. Other inputs move independently. The random seed is fixed.
- **Ranges lean to the downside**, mainly through Portugal's build cost and Spain's own-club losses.
- **Latest members per club** comes from the Q3 2026 call. The base case stays on 2025 so that members, revenue and costs cover the same year.

## Checks against figures not used to build the model
- Spain's club margin is 42%. Synergym reports an average above 40%.
- Spain's build cost is €1.23m. Synergym says close to €1m.
- Spain's club covers its costs at 1,670 members. Basic-Fit says 1,400 to 1,500, so the model's costs are on the high side.
- The average Basic-Fit club makes €309k in the model. Basic-Fit reports €369k for mature clubs.

## Known limits
- Mexico's 2027 tax reform keeps the 30% rate but limits deductions. The model tests a 35% effective rate; the real effect isn't known yet.
- Basic-Fit's own page moved Spanish prices from 24.99, 29.99 and 34.99 to 25.99, 32.99 and 35.99 in December 2026. Its 2025 revenue per member is from before that rise.
- Fitness UP's site says both "more than 50" and "more than 70" gyms, and counts some that haven't opened.
- DENUE lists 329 Smart Fit gyms; the company reports 465. The register misses gyms, so it can't be used as a full competitor map.
- No price elasticity for a European low-cost gym was found. See Sensitivities.
- Mexico's members: a 2024 trade survey gives 7.2m, but its scaling isn't published. INEGI's 2025 sports survey (4,235 people aged 12+) gives 10.2% exercising mainly in a private club or gym, 11.2m people, 95% range 9.0% to 11.4%. That counts users, not paying members, and includes sports clubs, so it is the upper end.
- Spain has two market sizes that scope doesn't explain. España Activa / Deloitte (€3,235m, 2025) covers private centres only, without VAT, excluding municipal and boutique centres. It equals 7.053m members x €38.2 x 12, scaled up from operator answers covering 50% of chain centres. Official turnover (€1,254m, 2024) counts only firms whose main activity is fitness. The official figure is the base case because it is measured, not extrapolated; the industry figure is the high case.
