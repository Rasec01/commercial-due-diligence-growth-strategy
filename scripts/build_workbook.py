"""Excel version of the model with live formulas. Needs openpyxl. Usage: python scripts/build_workbook.py out.xlsx"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

from cdd import competitors as c, data as d, economics as e, entry, market, sensitivity

F, A, G = d.facts(), e.assumptions(), e.COUNTRIES
NAME, COL = {"ES": "Spain", "PT": "Portugal", "MX": "Mexico"}, {"ES": "C", "PT": "D", "MX": "E"}
BLUE, BLACK, GREEN = "0000FF", "000000", "008000"
HEAD, KEY, SOFT = (PatternFill("solid", fgColor=x) for x in ("1F3A4D", "FFFF00", "EAF0F3"))
K, M, P, N, X = '#,##0;(#,##0);"-"', '#,##0.00;(#,##0.00);"-"', '0.0%;(0.0%);"-"', "#,##0.00", '0.000'
wb = Workbook()


def sheet(name, title, widths, note=None):
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[L(i)].width = w
    ws["A1"] = title
    ws["A1"].font = Font(name="Arial", size=14, bold=True)
    if note:
        ws["A2"] = note
        ws["A2"].font = Font(name="Arial", size=10, italic=True, color="555555")
    return ws


def put(ws, ref, v, fmt=None, color=None, bold=False, fill=None, wrap=False):
    x = ws[ref]
    x.value = v
    if color is None:
        color = BLACK if not (isinstance(v, str) and v.startswith("=") and "!" in v) else GREEN
    x.font = Font(name="Arial", size=10, bold=bold, color=color)
    if fmt:
        x.number_format = fmt
    if fill:
        x.fill = fill
    text = isinstance(v, str) and not v.startswith("=") and not ref.startswith("A")
    x.alignment = Alignment(wrap_text=wrap, vertical="top" if wrap else "center", horizontal="left" if text else None, indent=1 if text else 0)
    return x


def header(ws, row, labels):
    for i, t in enumerate(labels, 1):
        x = put(ws, f"{L(i)}{row}", t, bold=True, color="FFFFFF", fill=HEAD, wrap=True)
        x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 1 else "center")


wb.remove(wb.active)
summary = sheet("Summary", "Basic-Fit: where should the next clubs go?", [54, 14, 14, 14, 14, 46],
                "Value to Basic-Fit in EUR million. Everything here recalculates when you change a yellow cell on Levers.")
levers = sheet("Levers", "Levers: change the yellow cells", [46, 12, 14, 14, 14, 60],
               "1.00 means the base case. Example: 0.90 for members means 10% fewer members.")
inputs = sheet("Inputs", "Inputs and sources", [58, 14, 16, 12, 46, 70],
               "Blue = typed from a source or a stated judgement. Nothing is typed into the calculation sheets.")
clubs = sheet("Club", "One mature club", [58, 4, 15, 15, 15, 58], "EUR thousand a year unless stated")
cash = sheet("Cash flows", "Cash flow of one club and of the programme", [46, 12] + [10.5] * 25, "EUR thousand")
route = sheet("Entry route", "Build, buy or franchise", [58, 4, 15, 15, 15, 50], "EUR thousand per club unless stated")
sens = sheet("Sensitivities", "One change at a time", [44, 13, 13, 13, 13, 13, 13, 40],
             "EUR million for the number of clubs set on Levers. These are live formulas on top of the levers.")
mkt = sheet("Market", "Market size and room for new clubs", [58, 4, 15, 15, 15, 50])
checks = sheet("Checks", "Checks", [66, 16, 16, 14, 40], "The Python model in the repository and this workbook must agree when every lever is at base.")

# ---------- inputs
ref, row = {}, 4
header(inputs, 3, ["Input", "Value", "Unit", "Period", "Source", "Link or reason"])


def section(t):
    global row
    row += 1
    put(inputs, f"A{row}", t, bold=True, fill=SOFT)
    for col in "BCDEF":
        inputs[f"{col}{row}"].fill = SOFT
    row += 1


def add(key, label, value, unit, period, source, link, fmt=None, fill=None):
    global row
    put(inputs, f"A{row}", label)
    put(inputs, f"B{row}", value, fmt or ("#,##0.00" if abs(value) < 100 and value != int(value) else "#,##0"), BLUE, fill=fill)
    for col, v in zip("CDEF", (unit, period, source, link)):
        put(inputs, f"{col}{row}", v)
    ref[key] = f"Inputs!$B${row}"
    row += 1


def fact(key, label, pct=False):
    f = F[key]
    add(key, label, f["value"] / 100 if pct else f["value"], "%" if pct else f["unit"], f["period"],
        f"{f['source']} ({f['grade']})", f["url"], "0.0%" if pct else None)


section("Basic-Fit: France, Spain and Germany segment")
for k, t in (("bf_seg_revenue", "Segment revenue"), ("bf_seg_ebitda", "Segment underlying EBITDA less rent"), ("bf_corporate", "Corporate costs not in segments")):
    for s, u in (("2025", "2025"), ("h1_2025", "first half 2025"), ("h1_2026", "first half 2026")):
        fact(f"{k}_{s}", f"{t}, {u}")
fact("bf_overhead", "Overhead excluding marketing, 2025")
fact("bf_overhead_h_h1_2025", "Overhead excluding marketing, first half 2025")
fact("bf_overhead_h_h1_2026", "Overhead excluding marketing, first half 2026")
fact("bf_es_revenue", "Spain revenue, 2025")
fact("bf_es_revenue_h_h1_2025", "Spain revenue, first half 2025")
fact("bf_es_revenue_h_h1_2026", "Spain revenue, first half 2026")
fact("bf_fr_revenue", "France revenue, 2025")
fact("bf_fr_revenue_h_h1_2025", "France revenue, first half 2025")
fact("bf_fr_revenue_h_h1_2026", "France revenue, first half 2026")
section("Basic-Fit: clubs")
for g, t in (("fr", "France"), ("es", "Spain"), ("de", "Germany")):
    fact(f"bf_clubs_{g}_jun25", f"{t} clubs, June 2025")
    fact(f"bf_clubs_{g}", f"{t} clubs, December 2025")
    fact(f"bf_clubs_{g}_jun26", f"{t} clubs, June 2026")
for k, t in (("bf_owned_jun25", "All owned clubs, June 2025"), ("bf_owned_dec25", "All owned clubs, December 2025"), ("bf_owned_jun26", "All owned clubs, June 2026"),
             ("bf_clubs_2024", "Basic-Fit clubs, December 2024"), ("bf_clubs_owned", "Basic-Fit clubs, December 2025"),
             ("bf_clubs_be", "Belgium clubs, December 2025"), ("bf_clubs_lu", "Luxembourg clubs, December 2025")):
    fact(k, t)
section("Basic-Fit: club accounts")
for k, t in (("bf_club_revenue", "Club revenue, 2025"), ("bf_personnel", "Club personnel costs, 2025"), ("bf_other_opex", "Other club costs, 2025"), ("bf_rent", "Club rent, 2025"),
             ("bf_mature_profit", "Profit of a mature club"), ("bf_members_per_club_h1_2026", "Members per club, first half 2026"), ("bf_capex_h1_2026", "Build cost per new club"), ("bf_maintenance", "Yearly maintenance per club")):
    fact(k, t)
for k, t in (("bf_marketing", "Marketing, share of revenue"), ("bf_wacc_es", "Basic-Fit's own discount rate for Spain"), ("bf_royalty", "Basic-Fit franchise royalty")):
    fact(k, t, True)
section("Smart Fit in Mexico")
S = c.smart_fit_mexico()
q = ("4q25", "1q26", "2q26", "3q26")
for x in q:
    fact(f"mx_sf_own_clubs_{x}", f"Own clubs, end {x.upper()}")
for x in q:
    fact(f"mx_sf_own_members_{x}", f"Members in own clubs, end {x.upper()}")
fact("mx_sf_rev_9m26", "Revenue in Mexico, January to September 2026")
add("brl26", "Reais per euro, January to September 2026", c.fx_months("BRL", 1, 9), "BRL", "2026", "Eurostat ert_bil_eur_m (A)", "data/raw/eurostat_fx_monthly.json", "0.0000")
add("brl25", "Reais per euro, 2025", d.fx("BRL", 2025), "BRL", "2025", "Eurostat ert_bil_eur_a (A)", "data/raw", "0.0000")
fact("sf_capex_gym", "Build cost per own gym, all countries")
for k, t in (("mx_sf_gross_margin", "Club margin after rent"), ("sf_selling", "Selling costs, share of revenue"), ("sf_maintenance", "Maintenance, share of revenue")):
    fact(k, t, True)
section("Country levels")
for m_, t in (("gym_pay", "Gym staff cost per hour"), ("price_level", "Price level"), ("construction", "Construction price level"), ("machinery", "Machinery price level")):
    for g in ("es", "pt", "fr", "de") + (("nl", "be", "lu") if m_ in ("construction", "machinery") else ()):
        fact(f"{m_}_{g}", f"{t}, {g.upper()}")
for g in G:
    fact(f"tax_{g.lower()}", f"Corporate tax, {NAME[g]}", True)
for g in G:
    fact(f"crp_{g.lower()}", f"Country risk premium, {NAME[g]}", True)
fact("bund_10y", "German ten-year yield", True)
fact("erp", "Equity premium", True)
fact("es_vat", "VAT, Spain", True)
fact("pt_vat", "VAT, Portugal", True)
section("Judgements")
import csv
why = {r["id"]: r for r in csv.DictReader(open(d.ROOT / "data" / "assumptions.csv", encoding="utf-8"))}
for k, t in (("ramp_year1", "Members in year 1, share of mature"), ("ramp_year2", "Members in year 2, share of mature"), ("horizon", "Club life, years (20 at most)"), ("inflation", "Yearly rise in prices and costs"),
             ("fit_out_share", "Building work, share of build cost"), ("cost_pass_through", "Rent and other costs, share of price gap passed on"), ("beta", "Beta"), ("equity_weight", "Equity weight"), ("debt_cost", "Debt cost"),
             ("clubs_per_year", "Clubs opened a year"), ("office_es", "Country team, Spain"), ("office_pt", "Country team, Portugal"), ("office_mx", "Country team, Mexico"), ("office_floor", "Clubs' worth of team a new country pays at least"), ("franchise_team", "Franchise support team, share of a full one")):
    add(k, t, A[k], why[k]["unit"], "", "Judgement", why[k]["why"], "0.0%" if k in ("inflation", "debt_cost") else ("0" if A[k] >= 2 else "0.00"), KEY)
section("Deals")
for r in c.table("deals.csv"):
    lo, hi = float(r["price_low_eur_m"]), float(r["price_high_eur_m"])
    add("deal_n_" + r["deal"], f"{r['deal']}: clubs", int(r["clubs"]), "clubs", r["closed"], f"{r['buyer']} ({r['grade']})", r["url"])
    add("deal_lo_" + r["deal"], f"{r['deal']}: price, low", lo, "EUR m", r["closed"], f"{r['buyer']} ({r['grade']})", r["note"], "#,##0.0")
    add("deal_hi_" + r["deal"], f"{r['deal']}: price, high", hi, "EUR m", r["closed"], f"{r['buyer']} ({r['grade']})", r["note"], "#,##0.0")
add("mcfit_all_in", "RSG Spain: price plus rebranding per club", 1.4, "EUR m", "2024", "Basic-Fit half-year 2024 (A)", c.table("deals.csv")[0]["url"])
section("Market")
off, mem = market.official(), market.members()
for g in G:
    add(f"mkt_{g}", f"Official gym revenue, {NAME[g]}", off[g]["revenue_eur_m"], "EUR m", str(off[g]["year"]), "Eurostat sbs_ovw_act (A)" if g != "MX" else "INEGI Economic Census 2024 (A)", "Mexico converted at the 2023 average rate" if g == "MX" else "NACE R93.13 net turnover")
for g in G:
    add(f"mem_{g}", f"Members, {NAME[g]}", mem[g][0], "m", "2024" if g == "MX" else "2025", {"ES": "España Activa / Deloitte (B)", "PT": "Portugal Activo (B)", "MX": "Mercado Fitness (B)"}[g], {"ES": "", "PT": "", "MX": "INEGI counts 11.2m users of private clubs and gyms"}[g], "0.00")
fact("bf_members_per_club", "Members per club, group, 2025")
fact("bf_yield", "Revenue per member a month, group, 2025")
fact("pt_member_growth", "Portugal, growth in members in 2025", True)
add("vg_plan", "VivaGym's planned new clubs in Portugal by 2030", 54, "clubs", "2026-2030", "VivaGym via Jornal Económico (B)", F["pt_vivagym_plan"]["url"])
inputs.freeze_panes = "B4"
R = ref

# ---------- levers
header(levers, 4, ["Lever", "", "Spain", "Portugal", "Mexico", "What it does"])
lev = {}
for i, (k, t, v, fmt, w) in enumerate((("members", "Members per club", 1, "0.00", "Multiplies members"), ("price", "Price per member", 1, "0.00", "Multiplies revenue per member"), ("costs", "Club costs", 1, "0.00", "For Spain, about 1.18 gives the same margin as France"),
                                       ("capex", "Build cost", 1, "0.00", "For Portugal, about 1.45 equals VivaGym's budget per club"), ("team", "Country team", 1, "0.00", "Multiplies the size of the country team"),
                                       ("own", "Members taken from own clubs", 0, "0.0%", "Share of a new club's members who leave another Basic-Fit club"), ("rate", "Discount rate, change", 0, "0.0%", "Points added to the rate")), 5):
    put(levers, f"A{i}", t)
    for g in G:
        put(levers, f"{COL[g]}{i}", v, fmt, BLUE, fill=KEY)
        lev[k, g] = f"Levers!${COL[g]}${i}"
    put(levers, f"F{i}", w)
put(levers, "A13", "Number of clubs in the programme (100 at most)")
put(levers, "C13", 30, "0", BLUE, fill=KEY)
NC = "Levers!$C$13"

# ---------- club
header(clubs, 4, ["", "", "Spain", "Portugal", "Mexico", "How it is worked out"])
cr = {}


def line(ws, store, r, key, label, formulas, fmt=K, note="", bold=False):
    put(ws, f"A{r}", label, bold=bold)
    for g, f in formulas.items():
        put(ws, f"{COL[g]}{r}", f, fmt, bold=bold)
        store[key, g] = f"${COL[g]}${r}"
    put(ws, f"F{r}", note, color="555555")


def same(f):
    return {g: f(g) for g in G}


avg = lambda a, b, c_: f"(({R[a]}+{R[c_]})/2+{R[b]})/2"
reg = {g: avg(f"bf_clubs_{g}_jun25", f"bf_clubs_{g}", f"bf_clubs_{g}_jun26") for g in ("fr", "es", "de")}
ltm = lambda a, b, c_: f"({R[a]}-{R[b]}+{R[c_]})"
put(clubs, "A5", "Shared steps", bold=True, fill=SOFT)
steps = [("n_fr", "Average clubs, France", "=" + reg["fr"], N, "Mid-points of June 2025, December 2025 and June 2026"), ("n_es", "Average clubs, Spain", "=" + reg["es"], N, ""), ("n_de", "Average clubs, Germany", "=" + reg["de"], N, "Clever Fit clubs left out"),
         ("n", "Average clubs, segment", "=C6+C7+C8", N, ""), ("own", "Average owned clubs, group", "=" + avg("bf_owned_jun25", "bf_owned_dec25", "bf_owned_jun26"), N, ""),
         ("srev", "Segment revenue per club", f"={ltm('bf_seg_revenue_2025', 'bf_seg_revenue_h1_2025', 'bf_seg_revenue_h1_2026')}/C9*1000", K, "Twelve months to June 2026: 2025, less its first half, plus first half 2026"),
         ("sprof", "Segment profit per club", f"={ltm('bf_seg_ebitda_2025', 'bf_seg_ebitda_h1_2025', 'bf_seg_ebitda_h1_2026')}/C9*1000", K, "Underlying EBITDA less rent"),
         ("ovh", "Group overhead per club", f"={ltm('bf_overhead', 'bf_overhead_h_h1_2025', 'bf_overhead_h_h1_2026')}/C10*1000", K, "Without marketing"),
         ("covh", "Country overhead per club", f"=C13-{ltm('bf_corporate_2025', 'bf_corporate_h1_2025', 'bf_corporate_h1_2026')}/C10*1000", K, "Group overhead less corporate costs"),
         ("scost", "Segment club costs per club", f"=C11-C12-C11*{R['bf_marketing']}-C14", K, "Rent included; marketing and country overhead taken out"),
         ("staff", "Staff, share of club costs", f"={R['bf_personnel']}/({R['bf_personnel']}+{R['bf_other_opex']}+{R['bf_rent']})", P, "Group share, because the segment does not publish it"),
         ("up", "Mature club against average club, revenue", f"=({R['bf_mature_profit']}/1000*({R['bf_clubs_2024']}+{R['bf_clubs_owned']})/2-({R['bf_club_revenue']}-{R['bf_personnel']}-{R['bf_other_opex']}-{R['bf_rent']}))/{R['bf_club_revenue']}", P, "Extra revenue that lifts the average club to the reported mature profit")]
for i, (k, t, f, fmt, w) in enumerate(steps, 6):
    put(clubs, f"A{i}", t)
    put(clubs, f"C{i}", f, fmt)
    put(clubs, f"F{i}", w, color="555555")
nl = f"({R['bf_clubs_owned']}-{R['bf_clubs_be']}-{R['bf_clubs_lu']}-{R['bf_clubs_fr']}-{R['bf_clubs_de']}-{R['bf_clubs_es']})"
seg = lambda m_, g: f"{R[f'{m_}_{g.lower()}']}/((C6*{R[m_ + '_fr']}+C7*{R[m_ + '_es']}+C8*{R[m_ + '_de']})/C9)".replace("C6", "$C$6").replace("C7", "$C$7").replace("C8", "$C$8").replace("C9", "$C$9")
grp = lambda m_, g: f"{R[f'{m_}_{g.lower()}']}*{R['bf_clubs_owned']}/(" + "+".join(f"{R['bf_clubs_' + x]}*{R[f'{m_}_{x}']}" for x in ("be", "lu", "fr", "de", "es")) + f"+{nl}*{R[m_ + '_nl']})"
put(clubs, "A19", "By country", bold=True, fill=SOFT)
EU = ("ES", "PT")
eu = lambda f: {g: f(g) for g in EU}
sfc = "((" + R["mx_sf_own_clubs_4q25"] + "+" + R["mx_sf_own_clubs_3q26"] + ")/2+" + R["mx_sf_own_clubs_1q26"] + "+" + R["mx_sf_own_clubs_2q26"] + ")/3"
sfm = sfc.replace(R["mx_sf_own_clubs_4q25"], R["mx_sf_own_members_4q25"]).replace(R["mx_sf_own_clubs_3q26"], R["mx_sf_own_members_3q26"]).replace(R["mx_sf_own_clubs_1q26"], R["mx_sf_own_members_1q26"]).replace(R["mx_sf_own_clubs_2q26"], R["mx_sf_own_members_2q26"])
line(clubs, cr, 20, "pay", "Gym pay against the segment", eu(lambda g: "=" + seg("gym_pay", g)), X)
line(clubs, cr, 21, "pli", "Prices against the segment", eu(lambda g: "=" + seg("price_level", g)), X)
line(clubs, cr, 22, "con", "Construction prices against the group", eu(lambda g: "=" + grp("construction", g)), X)
line(clubs, cr, 23, "mac", "Equipment prices against the group", eu(lambda g: "=" + grp("machinery", g)), X)
line(clubs, cr, 24, "members", "Members", {**eu(lambda g: f"={R['bf_members_per_club_h1_2026']}*(1+$C$17)*{lev['members', g]}*(1-{lev['own', g]})"), "MX": f"=({sfm})*1000/({sfc})*(1+$C$17)*{lev['members', 'MX']}*(1-{lev['own', 'MX']})"}, K, "Spain and Portugal: group average, made mature. Mexico: Smart Fit's own clubs")
esrev = ltm("bf_es_revenue", "bf_es_revenue_h_h1_2025", "bf_es_revenue_h_h1_2026")
line(clubs, cr, 25, "yield", "Revenue per member a month, EUR", {"ES": f"={esrev}*1000000/$C$7/{R['bf_members_per_club_h1_2026']}/12*{lev['price', 'ES']}", "PT": f"={esrev}*1000000/$C$7/{R['bf_members_per_club_h1_2026']}/12*(1+{R['es_vat']})/(1+{R['pt_vat']})*{lev['price', 'PT']}",
     "MX": f"={R['mx_sf_rev_9m26']}*1000000/{R['brl26']}/(({sfm})*1000)/9*{lev['price', 'MX']}"}, N, "Portugal: Spanish customer price, less the higher VAT")
line(clubs, cr, 26, "rev", "Revenue", same(lambda g: f"={COL[g]}24*{COL[g]}25*12/1000"), K, "", True)
line(clubs, cr, 27, "staff", "Staff", eu(lambda g: f"=$C$15*$C$16*{COL[g]}20*{lev['costs', g]}"), K, "Moves with gym pay")
line(clubs, cr, 28, "other", "Rent and other costs", eu(lambda g: f"=$C$15*(1-$C$16)*(1+{R['cost_pass_through']}*({COL[g]}21-1))*{lev['costs', g]}"), K, "Moves with part of the price gap")
sfrev = f"{R['mx_sf_rev_9m26']}*1000/{R['brl26']}/({sfc})*12/9"
line(clubs, cr, 29, "costs", "Club costs, rent included", {**eu(lambda g: f"={COL[g]}27+{COL[g]}28"), "MX": f"={sfrev}*(1-{R['mx_sf_gross_margin']})*{lev['costs', 'MX']}"}, K, "Mexico: from Smart Fit's reported margin on its average club")
line(clubs, cr, 30, "profit", "Profit after rent, before marketing and head office", same(lambda g: f"={COL[g]}26-{COL[g]}29"), K, "", True)
line(clubs, cr, 31, "margin", "Margin", same(lambda g: f"={COL[g]}30/{COL[g]}26"), P)
line(clubs, cr, 32, "mkt", "Marketing, share of revenue", {**eu(lambda g: "=" + R["bf_marketing"]), "MX": "=" + R["sf_selling"]}, P)
line(clubs, cr, 33, "maint", "Yearly maintenance", {**eu(lambda g: "=" + R["bf_maintenance"]), "MX": f"={sfrev}*{R['sf_maintenance']}"}, K)
line(clubs, cr, 34, "capex", "Cost to build", {**eu(lambda g: f"={R['bf_capex_h1_2026']}*1000*({R['fit_out_share']}*(1+{R['cost_pass_through']}*({COL[g]}22-1))+(1-{R['fit_out_share']})*{COL[g]}23)*{lev['capex', g]}"), "MX": f"={R['sf_capex_gym']}*1000/{R['brl25']}*{lev['capex', 'MX']}"}, K)
line(clubs, cr, 35, "built", "Built-up discount rate", same(lambda g: f"={R['equity_weight']}*({R['bund_10y']}+{R['beta']}*{R['erp']}+{R['crp_' + g.lower()]})+(1-{R['equity_weight']})*{R['debt_cost']}*(1-{R['tax_' + g.lower()]})"), P, "Only used for the gap between countries")
line(clubs, cr, 36, "rate", "Discount rate used", same(lambda g: f"={R['bf_wacc_es']}+{COL[g]}35-$C$35+{lev['rate', g]}"), '0.00%', "Basic-Fit's own rate for Spain, plus the gap")
line(clubs, cr, 37, "tax", "Tax", same(lambda g: "=" + R["tax_" + g.lower()]), P)
line(clubs, cr, 38, "team", "Country team a year, whole programme", same(lambda g: f"=$C$13*{R['office_' + g.lower()]}*" + (NC if g == "ES" else f"MAX({NC},{R['office_floor']})") + f"*{lev['team', g]}"), K)
frr = f"{ltm('bf_fr_revenue', 'bf_fr_revenue_h_h1_2025', 'bf_fr_revenue_h_h1_2026')}*1000/$C$6*(1+$C$17)"
put(clubs, "A40", "France's margin with the same method")
put(clubs, "C40", f"=1-$C$15*($C$16*{seg('gym_pay', 'FR')}+(1-$C$16)*(1+{R['cost_pass_through']}*({seg('price_level', 'FR')}-1)))/({frr})", P)
put(clubs, "F40", "Basic-Fit says mature clubs in France and Spain have similar margins", color="555555")
put(clubs, "A41", "Costs in Spain that would give France's margin, against base")
put(clubs, "C41", f"=C26*(1-C40)/(C29/{lev['costs', 'ES']})", X)
C = {k: "Club!" + v for k, v in cr.items()}

# ---------- cash flows
r0, nv = 4, {}
for g in G:
    put(cash, f"A{r0}", NAME[g], bold=True, color="FFFFFF", fill=HEAD)
    for t in range(0, 25):
        put(cash, f"{L(3 + t)}{r0}", t, "0", "FFFFFF", True, HEAD)
    put(cash, f"B{r0}", "Year", color="FFFFFF", bold=True, fill=HEAD)
    y = {k: r0 + 1 + i for i, k in enumerate(("open", "ramp", "infl", "rev", "mk", "cost", "maint", "build", "tax", "flow", "disc", "openings", "team"))}
    for k, t in zip(y, ("Club open (1 = yes)", "Members against mature", "Price and cost index", "Revenue", "Marketing", "Club costs", "Maintenance", "Build cost", "Tax", "Cash flow of one club", "Discount factor", "Clubs opened", "Country team after tax")):
        put(cash, f"A{y[k]}", t, bold=k == "flow")
    for t in range(0, 25):
        x = L(3 + t)
        z = lambda k: f"{x}{y[k]}"
        yr = f"{x}${r0}"
        w = {"open": f"=IF(AND({yr}>=1,{yr}<={R['horizon']}),1,0)", "ramp": f"=IF({yr}=0,0,IF({yr}=1,{R['ramp_year1']},IF({yr}=2,{R['ramp_year2']},1)))", "infl": f"=IF({yr}=0,1,(1+{R['inflation']})^({yr}-1))",
             "rev": f"={C['rev', g]}*{z('open')}*{z('ramp')}*{z('infl')}", "mk": f"=-{z('rev')}*{C['mkt', g]}", "cost": f"=-{C['costs', g]}*{z('open')}*{z('infl')}", "maint": f"=-{C['maint', g]}*{z('open')}*{z('infl')}",
             "build": f"=IF({yr}=0,-{C['capex', g]},0)", "tax": f"=-{C['tax', g]}*(SUM({x}{y['rev']}:{x}{y['maint']})-{C['capex', g]}/{R['horizon']}*{z('open')})",
             "flow": f"=SUM({x}{y['rev']}:{x}{y['tax']})", "disc": f"=1/(1+{C['rate', g]})^{yr}", "openings": f"=MAX(0,MIN({R['clubs_per_year']},{NC}-{R['clubs_per_year']}*{yr}))",
             "team": f"=IF(AND({yr}>=1,{yr}<={R['horizon']}-1+ROUNDUP({NC}/{R['clubs_per_year']},0)),-{C['team', g]}*(1+{R['inflation']})^({yr}-1)*(1-{C['tax', g]}),0)"}
        for k, f in w.items():
            put(cash, f"{x}{y[k]}", f, K if k in ("rev", "mk", "cost", "maint", "build", "tax", "flow", "team") else ("0.000" if k in ("ramp", "infl", "disc") else "0"), bold=k == "flow")
    e_ = r0 + 15
    rng = lambda k: f"$C${y[k]}:$AA${y[k]}"
    for i, (k, t, f, fmt) in enumerate((("npv", "Value of one club (NPV)", f"=SUMPRODUCT({rng('flow')},{rng('disc')})", K), ("irr", "Return (IRR)", f"=IRR($C${y['flow']}:$V${y['flow']},0.1)", P),
                                        ("waves", "Clubs opened, in today's value", f"=SUMPRODUCT({rng('openings')},{rng('disc')},(1+{R['inflation']})^$C${r0}:$AA${r0})", N), ("teampv", "Country team in today's value", f"=SUMPRODUCT({rng('team')},{rng('disc')})", K),
                                        ("prog", "Value of the programme, EUR million", f"=(B{e_}*B{e_ + 2}+B{e_ + 3})/1000", M),
                                        ("arev", "Value today of 1 of mature revenue a year", f"=SUMPRODUCT({rng('open')},{rng('ramp')},{rng('infl')},{rng('disc')})", X), ("afull", "Value today of 1 of cost a year", f"=SUMPRODUCT({rng('open')},{rng('infl')},{rng('disc')})", X),
                                        ("adep", "Value today of 1 of build cost written off", f"=SUMPRODUCT({rng('open')},{rng('disc')})/{R['horizon']}", X))):
        put(cash, f"A{e_ + i}", t, bold=k in ("npv", "prog"))
        put(cash, f"B{e_ + i}", f, fmt, bold=k in ("npv", "prog"))
        nv[k, g] = f"'Cash flows'!$B${e_ + i}"
    r0 = e_ + 10
cash.freeze_panes = "C4"

# value of the programme with changes on top of the levers (the model is linear in these)
prog = lambda g, rv="1", cs="1", cp="1", tm="1": (f"((({C['rev', g]}*{rv}*(1-{C['mkt', g]})*{nv['arev', g]}-({C['costs', g]}*{cs}+{C['maint', g]})*{nv['afull', g]})*(1-{C['tax', g]})"
                                              f"-{C['capex', g]}*{cp}*(1-{C['tax', g]}*{nv['adep', g]}))*{nv['waves', g]}/1000+{nv['teampv', g]}*{tm}/1000)")

# ---------- entry route
er = {}
header(route, 4, ["", "", "Spain", "Portugal", "Mexico", "How it is worked out"])
put(route, "A5", "Buy", bold=True, fill=SOFT)
line(route, er, 6, "run", "Value today of a club that is already full", eu(lambda g: f"=({C['rev', g]}*(1-{C['mkt', g]})-{C['costs', g]}-{C['maint', g]})*(1-{C['tax', g]})*{nv['afull', g]}"), K, "No build cost, no ramp-up, 15 more years")
line(route, er, 7, "conv", "Rebranding per club", eu(lambda g: f"=({R['mcfit_all_in']}-{R['deal_lo_RSG Spain']}/{R['deal_n_RSG Spain']})*1000"), K, "Implied by Basic-Fit's McFit purchase")
line(route, er, 8, "max", "Highest price worth paying", eu(lambda g: f"={COL[g]}6-{COL[g]}7"), K, "", True)
line(route, er, 9, "tie", "Price at which buying equals building", eu(lambda g: f"={COL[g]}8-MAX({nv['npv', g]},0)"), K, "", True)
put(route, "A11", "What chains sold for, per club", bold=True, fill=SOFT)
put(route, "C11", "Low", bold=True)
put(route, "D11", "High", bold=True)
for i, r in enumerate(c.table("deals.csv"), 12):
    put(route, f"A{i}", f"{r['deal']} ({r['buyer']}, {r['country']})")
    for col, z in (("C", "lo"), ("D", "hi")):
        put(route, f"{col}{i}", f"={R[f'deal_{z}_' + r['deal']]}/{R['deal_n_' + r['deal']]}*1000", K)
    put(route, f"F{i}", r["note"], color="555555")
put(route, "A19", "Franchise", bold=True, fill=SOFT)
line(route, er, 20, "roy", "Royalty per mature club a year", same(lambda g: f"={C['rev', g]}*{R['bf_royalty']}"), K)
line(route, er, 21, "fown", "Franchisee's value per club (NPV)", same(lambda g: f"={nv['npv', g]}-{C['rev', g]}*{R['bf_royalty']}*(1-{C['tax', g]})*{nv['arev', g]}"), K, "Below zero means the franchisee earns less than the discount rate")
line(route, er, 22, "best", "Highest royalty the franchisee can afford", same(lambda g: f"={nv['npv', g]}/({C['rev', g]}*(1-{C['tax', g]})*{nv['arev', g]})"), P)
line(route, er, 23, "fval", "Value to Basic-Fit, EUR million", same(lambda g: f"=({C['rev', g]}*{R['bf_royalty']}*(1-{C['tax', g]})*{nv['arev', g]}*{nv['waves', g]}+{nv['teampv', g]}/{C['team', g]}*Club!$C$13*MAX({NC},{R['office_floor']})*{R['franchise_team']})/1000"), M, "Royalties less a small support team", True)
line(route, er, 24, "bval", "Value of building, EUR million", same(lambda g: "=" + nv["prog", g]), M, "For comparison", True)

# ---------- sensitivities
header(sens, 4, ["Change", "Spain low", "Spain high", "Portugal low", "Portugal high", "Mexico low", "Mexico high", "Range tested (data/ranges.csv)"])
rg = {g: sensitivity.ranges(g) for g in G}
for i, (k, t) in enumerate((("members", "Members"), ("price", "Price"), ("costs", "Club costs"), ("capex", "Build cost"), ("team_size", "Country team")), 5):
    put(sens, f"A{i}", t)
    for j, g in enumerate(G):
        for h in (0, 1):
            cell, col = f"{L(10 + j * 2 + h)}{i}", L(2 + j * 2 + h)
            put(sens, cell, rg[g][k][h], "0.00", BLUE)
            put(sens, f"{col}{i}", "=" + prog(g, **{{"members": "rv", "price": "rv", "costs": "cs", "capex": "cp", "team_size": "tm"}[k]: cell}), M)
    put(sens, f"H{i}", "Multipliers in columns J to O", color="555555")
put(sens, "J4", "Multipliers used", bold=True)
put(sens, "A11", "Change that brings the programme to zero", bold=True, fill=SOFT)
for col, g in zip("BDF", G):
    put(sens, f"{col}11", NAME[g], bold=True, fill=SOFT)
for i, (t, k) in enumerate((("Members", "rv"), ("Club costs", "cs"), ("Build cost", "cp")), 12):
    put(sens, f"A{i}", t)
    for col, g in zip("BDF", G):
        put(sens, f"{col}{i}", f"=-{nv['prog', g]}/({prog(g, **{k: '2'})}-{prog(g)})", '+0.0%;-0.0%')
put(sens, "A16", "Value after a price change", bold=True, fill=SOFT)
put(sens, "B16", 0.1, "0%", BLUE, fill=KEY)
put(sens, "C16", "Price change: edit the yellow cell", color="555555")
header(sens, 17, ["How strongly members react (elasticity)", "Elasticity", "Spain", "Portugal", "Mexico"])
for i, x in enumerate(sensitivity.ELASTICITIES, 18):
    put(sens, f"A{i}", "No reaction" if x == 0 else ("Weakest study" if x == -0.3 else ("In proportion" if x == -1 else ("Strongest study" if x == -2.5 else ""))))
    put(sens, f"B{i}", x, "0.0;-0.0;0.0", BLUE)
    for col, g in zip("CDE", G):
        put(sens, f"{col}{i}", "=" + prog(g, rv=f"((1+$B$16)*(1+$B$16)^$B{i})"), M)
put(sens, "A26", "Club costs are held fixed when members change, so gains from price cuts are overstated.", color="555555")

# ---------- market
header(mkt, 4, ["", "", "Spain", "Portugal", "Mexico", "Note"])
mr = {}
line(mkt, mr, 5, "rev", "Official gym revenue, EUR million", same(lambda g: "=" + R["mkt_" + g]), K, "2024; Mexico 2023")
line(mkt, mr, 6, "mem", "Members, million", same(lambda g: "=" + R["mem_" + g]), N, "")
line(mkt, mr, 7, "need", "Revenue the programme needs, EUR million", same(lambda g: f"={NC}*{R['bf_members_per_club']}*{R['bf_yield']}*12/1000000"), K, "Group averages everywhere, so it compares market size only")
line(mkt, mr, 8, "share", "Share of today's market", same(lambda g: f"={COL[g]}7/{COL[g]}5"), P, "", True)
put(mkt, "A10", "Room in Portugal", bold=True, fill=SOFT)
put(mkt, "A11", "Members needed by the programme and VivaGym's plan, thousand")
put(mkt, "D11", f"=({NC}+{R['vg_plan']})*{C['members', 'PT']}/1000", K)
put(mkt, "A12", "Share of 2025 members")
put(mkt, "D12", f"=D11/(D6*1000)", P)
put(mkt, "A13", "Yearly growth needed over four years")
put(mkt, "D13", "=(1+D12)^(1/4)-1", P)
put(mkt, "A14", "Growth in 2025")
put(mkt, "D14", "=" + R["pt_member_growth"], P)

# ---------- summary
header(summary, 4, ["", "", "Spain", "Portugal", "Mexico", "Comment"])
su = {}
line(summary, su, 5, "b", "Build: value of the programme", same(lambda g: "=" + nv["prog", g]), M, "Number of clubs is set on Levers", True)
line(summary, su, 6, "f", "Franchise: value of the programme", same(lambda g: "='Entry route'!" + er["fval", g]), M)
line(summary, su, 7, "n", "Value of one club, EUR thousand", same(lambda g: "=" + nv["npv", g]), K, "Before the country team")
line(summary, su, 8, "i", "Return on one club (IRR)", same(lambda g: "=" + nv["irr", g]), P)
line(summary, su, 9, "r", "Discount rate", same(lambda g: "=" + C["rate", g]), P)
line(summary, su, 10, "m", "Club margin", same(lambda g: "=" + C["margin", g]), P, "Spain against France's 31% is the main open question")
line(summary, su, 11, "c", "Build cost of the programme, EUR million", same(lambda g: f"={C['capex', g]}*{NC}/1000"), M, "At today's prices")
line(summary, su, 12, "s", "Share of today's market it needs", same(lambda g: "=Market!" + mr["share", g]), P)
put(summary, "A14", "Spain if its clubs earn France's margin, EUR million", bold=True)
put(summary, "C14", "=" + prog("ES", cs=f"(Club!$C$41/{lev['costs', 'ES']})"), M, bold=True)
put(summary, "A16", "Workbook agrees with the Python model")
put(summary, "C16", '=IF(Checks!$D$4="All levers at base",Checks!$D$5,"Levers moved")', bold=True)
for i, t in enumerate(("How to use it", "Change a yellow cell on Levers or a judgement on Inputs. Every sheet recalculates.", "Blue text is an input, black is a calculation, green links to another sheet.",
                       "Source grades: A = official statistics or company reports, B = industry body or research firm, C = press or commercial site.", "Independent student project from public information. Not connected with Basic-Fit. Not investment advice."), 18):
    put(summary, f"A{i}", t, bold=i == 18)

# ---------- checks
header(checks, 7, ["Check", "Workbook", "Python model", "Result", ""])
put(checks, "A4", "Lever position")
put(checks, "D4", "=IF(AND(" + ",".join(f"{lev[k, g]}={v}" for k, v in (("members", 1), ("price", 1), ("costs", 1), ("capex", 1), ("team", 1), ("own", 0), ("rate", 0)) for g in G) + f",{NC}=30),\"All levers at base\",\"Levers moved\")")
rows_ = [(f"{NAME[g]}: {t}", f, v) for g in G for t, f, v in (("revenue per club", "=" + C["rev", g], e.club(g)["revenue"]), ("club costs", "=" + C["costs", g], e.club(g)["costs"]), ("build cost", "=" + C["capex", g], e.club(g)["capex"]),
         ("discount rate", "=" + C["rate", g], e.discount_rate(g)), ("value of one club", "=" + nv["npv", g], e.summary(g)["npv"]), ("return", "=" + nv["irr", g], e.summary(g)["irr"]), ("30 clubs, EUR million", "=" + nv["prog", g], e.programme(g, 30)),
         ("franchise, EUR million", "='Entry route'!" + er["fval", g], entry.franchise(g, 30)["value_to_basic_fit_m"]), ("highest royalty", "='Entry route'!" + er["best", g], entry.franchise(g)["highest_royalty_franchisee_can_bear"]),
         ("shortcut formula equals the yearly cash flows", "=" + prog(g), e.programme(g, 30)))]
rows_ += [(f"{NAME[g]}: highest price worth paying", "='Entry route'!" + er["max", g], entry.buy(g)["ceiling"]) for g in EU]
rows_ += [("Spain at France's margin, EUR million", "=Summary!$C$14", e.scenarios("ES")["costs_at_french_margin"]["programme_30"]), ("Spain: members low case", "=Sensitivities!$B$5", sensitivity.one_at_a_time("ES")["members"]["low"]),
          ("Portugal: price up 10%, elasticity -2", "=Sensitivities!$D$23", sensitivity.price_change("PT", 0.1)["-2.0"]), ("Portugal: share of members needed", "=Market!$D$12", entry.portugal_room()["share_of_2025_members"])]
rows_ += [(f"{NAME[g]}: change in {t} that brings value to zero", f"=Sensitivities!${col}${r}", sensitivity.break_even(g)[k] - 1) for g, col in zip(G, "BDF") for r, t, k in ((12, "members", "members"), (13, "club costs", "costs"), (14, "build cost", "capex"))]
for i, (t, f, v) in enumerate(rows_, 8):
    put(checks, f"A{i}", t)
    put(checks, f"B{i}", f, "#,##0.0000")
    put(checks, f"C{i}", v, "#,##0.0000", BLUE)
    put(checks, f"D{i}", f'=IF(ABS(B{i}-C{i})<0.0001*MAX(1,ABS(C{i})),"OK","Different")').alignment = Alignment(horizontal="center")
last = 7 + len(rows_)
put(checks, "A5", "Checks passed")
put(checks, "D5", f'=COUNTIF(D8:D{last},"OK")&" of {len(rows_)}"', bold=True)
for ws in wb:
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
out = sys.argv[1] if len(sys.argv) > 1 else "basic_fit_market_entry_model.xlsx"
wb.save(out)
print(out, len(rows_), "checks")
