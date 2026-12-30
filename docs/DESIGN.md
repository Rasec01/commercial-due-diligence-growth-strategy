# Design

**Question.** Where should Basic-Fit put its next 100 clubs: Spain, Portugal or Mexico? "None of them" and "fewer than 100" are allowed answers.

Independent student project from public information. Not commissioned by or connected with Basic-Fit.

## Steps
1. Sourced data and market size (done)
2. Competitors and prices
3. Club economics by country, with ramp-up
4. Entry route: build, buy or franchise
5. Sensitivities, including price elasticity as an assumed range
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

## Known limits
- DENUE lists 329 Smart Fit gyms; the company reports 465. The register misses gyms, so it can't be used as a full competitor map.
- No reliable price elasticity for gym memberships was found. It will be an assumption tested over a range.
- Mexico's members: a 2024 trade survey gives 7.2m, but its scaling isn't published. INEGI's 2025 sports survey (4,235 people aged 12+) gives 10.2% exercising mainly in a private club or gym, 11.2m people, 95% range 9.0% to 11.4%. That counts users, not paying members, and includes sports clubs, so it is the upper end.
- Spain has two market sizes that scope doesn't explain. España Activa / Deloitte (€3,235m, 2025) covers private centres only, without VAT, excluding municipal and boutique centres. It equals 7.053m members x €38.2 x 12, scaled up from operator answers covering 50% of chain centres. Official turnover (€1,254m, 2024) counts only firms whose main activity is fitness. The official figure is the base case because it is measured, not extrapolated; the industry figure is the high case.
