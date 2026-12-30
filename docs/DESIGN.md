# Design

**Question.** Where should Basic-Fit put its next 100 clubs: Spain, Portugal or Mexico? "None of them" and "fewer than 100" are allowed answers.

Independent student project from public information. Not commissioned by or connected with Basic-Fit.

## Steps
1. Sourced data and market size (done)
2. Competitors and prices (done)
3. Club economics by country, with ramp-up (done)
4. Entry route: build, buy or franchise (done)
5. Sensitivities, including price elasticity as an assumed range (done)
6. Excel model and consulting deck (done; `scripts/build_workbook.py` writes the workbook)

## Source grades
- **A**: official statistics and company filings
- **B**: industry body or established research firm, sometimes read through press or a journal
- **C**: press or commercial report with no published method. Never used alone for a conclusion

## Definitions that differ
- Spain and Portugal: enterprises whose main activity is NACE R93.13 (fitness facilities), net turnover, 2024. Municipal centres and clubs classed elsewhere are outside.
- Mexico: SCIAN 713943, private fitness centres, revenue from goods and services, 2023. The class also covers private courts and pools, so it overstates gyms.
- Mexico's population is INEGI's 2025 survey (private dwellings); its revenue is 2023, so spend per adult is slightly understated by the year gap.
- Portugal's population was revised up in 2026. On the new base, penetration in 2025 is 7.5%, not the 8.2% the industry reports.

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
- **Period**: twelve months to June 2026, built as 2025 less its first half plus the first half of 2026.
- **Spain's revenue per club** is Basic-Fit's reported Spanish revenue over the average number of clubs. Members per club are the group average, so revenue per member is derived, not reported.
- **Costs** start from the France, Spain and Germany segment: revenue less underlying EBITDA less rent, less marketing at 4.8% and country overhead at €23k per club. Country overhead is group overhead less corporate costs, spread over all owned clubs.
- **Staff** are 29% of those costs, the group's share, because the segment doesn't publish the split. They move with gym pay per hour (Eurostat, NACE R93.13, 2024).
- **Other costs and rent** move half of the local price gap, because no public source gives gym rents by country.
- **A mature club** earns 7% more revenue than the average one. That is what closes the gap between the average Basic-Fit club's profit and the €369k reported for mature clubs. The same uplift is used for Mexico, as a judgement.
- **Portugal** charges the Spanish customer price; the higher VAT comes out of revenue.
- **Mexico** uses Smart Fit's build cost for all its countries, because it gives none for Mexico.
- **Build cost** is €1.47m, the first-half 2026 figure. First halves have run a little above full years.
- **Discount rates**: 8.7% for Spain is Basic-Fit's own. Other countries add the gap given by country risk and tax.
- Not included: resale value, tax on dividends, currency moves, members lost by nearby Basic-Fit clubs in Spain.

## Entry route
- **Buying**: a bought club is assumed to reach Basic-Fit's own economics at once. That favours buying. It runs 15 more years with no resale value, which counts against it.
- **Rebranding** costs €0.66m per club: Basic-Fit's €1.4m all-in figure for McFit Spain, less the price net of cash (€31m) over the 42 clubs it kept. The €31m covered 47 clubs, so the split is approximate.
- **Building** already includes a country team in the programme figures. Buying is compared per club, without one.
- **Franchising**: Basic-Fit's stated 7% royalty, less a support team at a quarter of a stand-alone one (judgement). Entry fees, the local marketing charge and the franchisee's own head office are left out, so real franchisee returns would be lower.
- **Synergym's price isn't public.** The range is 2Playbook's estimate, about 8 to 11 times 2025 EBITDA.
- **Be-Fit's profit isn't public**, so its price can't be shown as a multiple. The price may include property or growth sites that weren't disclosed.
- **Growth in Portugal** is computed from Portugal Activo's 2024 and 2025 member totals. The four years to fill new clubs are counted from the 2025 total.
- Smart Fit's Mexican franchise terms (7% royalty, 3% advertising) come from a franchise directory and are used only for context.

## First clubs in Portugal
- Population by municipality is INE's revised table for the end of 2025 (Quadro 3.1), 20 largest municipalities by people aged 15 to 64.
- Lisbon's area is the 10 of those 20 in Greater Lisbon and the Setúbal peninsula. Porto's is the 5 in its metropolitan area.
- Members are from 2025 and population from the end of 2025.

## Sensitivities
- **Elasticity evidence is indirect.** German running clubs: -1.06 to -2.52, from what members said they would pay. England: -0.29 for workouts, but per visit and including home exercise. US gyms: about -1, our calculation from a trade group's survey whose text and chart disagree. The lower customer figure is used.
- **Spain's 2012 VAT rise isn't used.** The trade body said gyms lost 30% of members when VAT went from 8% to 21%, but Spain was in recession and many gyms absorbed the rise.
- **Club costs stay fixed when members change.** With fixed costs, any elasticity weaker than -1 favours a price rise and any stronger one favours a cut. Real costs and crowding would rise with members, so gains from price cuts are overstated.
- **Members lost from own clubs** count as no new revenue. The 0% to 10% range is judgement.
- **Test cases** share one discount-rate change and one club life across countries. Other inputs move independently. The random seed is fixed.
- **Ranges lean to the downside**, mainly through club costs in Spain and Portugal and Portugal's build cost.

## Checks against figures not used to build the model
- A mature club has 3,208 members in the model. Basic-Fit said 3,200 in October 2026.
- Spain's club margin is 41%. Synergym reports an average above 40%. The same method gives France 31%, and Basic-Fit says the two are similar. See the audit note.
- Spain's build cost is €1.36m. Synergym says close to €1m.
- Spain's club covers its costs at 1,879 members. Basic-Fit says 1,400 to 1,500, so the model's costs may be on the high side.

## Known limits
- Mexico's 2027 tax reform keeps the 30% rate but limits deductions. The model tests a 35% effective rate; the real effect isn't known yet.
- Basic-Fit's own page moved Spanish prices from 24.99, 29.99 and 34.99 to 25.99, 32.99 and 35.99 in December 2026. The revenue used here is from before that rise.
- Fitness UP's site says both "more than 50" and "more than 70" gyms, and counts some that haven't opened.
- DENUE lists 329 Smart Fit gyms; the company reports 465. The register misses gyms, so it can't be used as a full competitor map.
- No price elasticity for a European low-cost gym was found. See Sensitivities.
- Mexico's members: a 2024 trade survey gives 7.2m, but its scaling isn't published. INEGI's 2025 sports survey (4,235 people aged 12+) gives 10.2% exercising mainly in a private club or gym, 11.2m people, 95% range 9.0% to 11.4%. That counts users, not paying members, and includes sports clubs, so it is the upper end.
- Spain has two market sizes that scope doesn't explain. España Activa / Deloitte (€3,235m, 2025) covers private centres only, without VAT, excluding municipal and boutique centres. It equals 7.053m members x €38.2 x 12, scaled up from operator answers covering 50% of chain centres. Official turnover (€1,254m, 2024) counts only firms whose main activity is fitness. The official figure is the base case because it is measured, not extrapolated; the industry figure is the high case.
