"""Register rows for Part 56, *The Energy Transition*.  Checked 2026-12-01.

First Solar's, GE Vernova's, Southern Company's, Albemarle's and NextEra's Forms 10-K for 2025; JinkoSolar's and Daqo's
Forms 20-F for 2025; 26 U.S.C. 45Y as amended in July 2025 (via Cornell's Legal Information Institute); and the
assumptions of the Works' technologies, power plants and electrolyser.  Series are the Filing Room's OWID, DOE, EIA,
SEC and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (56,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
FSLR = SEC + "1274494/000127449426000021/fslr-20251231.htm"
FSLR_S = "First Solar, Inc., Form 10-K for 2025"
GEV = SEC + "1996810/000199681026000015/gev-20251231.htm"
GEV_S = "GE Vernova Inc., Form 10-K for 2025"
SO = SEC + "92122/000009212226000006/so-20251231.htm"
SO_S = "The Southern Company, Form 10-K for 2025 (Georgia Power)"
DQ = SEC + "1477641/000110465926045134/dq-20251231x20f.htm"
DQ_S = "Daqo New Energy Corp., Form 20-F for 2025"
JKS = SEC + "1481513/000110465926050737/jks-20251231x20f.htm"
JKS_S = "JinkoSolar Holding Co., Ltd., Form 20-F for 2025"
ALB = SEC + "915913/000091591326000018/alb-20251231.htm"
ALB_S = "Albemarle Corporation, Form 10-K for 2025"
LAW = "https://www.law.cornell.edu/uscode/text/26/45Y"
LAW_S = "26 U.S.C. 45Y as amended by Pub. L. 119-21 (4 July 2025), with its effective-date note (Cornell's Legal Information Institute)"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # First Solar and the manufacturing credit
    r("fs56.sold", 17.5, "GW", "First Solar's module sales, 2025 (it produced 16.1 GW)", FSLR_S, FSLR, "FY2025"),
    r("fs56.produced", 16.1, "GW", "First Solar's module production, 2025", FSLR_S, FSLR, "FY2025"),
    r("fs56.lifetime", 93, "GW", "modules First Solar has sold worldwide, 'more than'", FSLR_S, FSLR, "2025-12-31"),
    r("fs56.credit1", 701.9, "US$ million", "Section 45X credits generated in 2025 sold in June and July 2025 (for $668.1m of cash)", FSLR_S, FSLR,
      "FY2025"),
    r("fs56.credit2", 699.7, "US$ million", "Section 45X credits generated in 2025 sold in October 2025 (for $668.2m)", FSLR_S, FSLR, "FY2025"),
    r("law56.cell", 4, "US cents per watt", "the 45X credit for a solar cell made in the United States", FSLR_S, FSLR, "current"),
    r("law56.module", 7, "US cents per watt", "the 45X credit for a solar module made in the United States", FSLR_S, FSLR, "current"),
    r("law56.wafer", 12, "US$ per square metre", "the 45X credit for a solar wafer made in the United States", FSLR_S, FSLR, "current"),
    r("law56.term", 2027, "year", "wind and solar facilities placed in service after 31 December 2027 lose the clean electricity production "
      "credit, if their construction began after 4 July 2026", LAW_S, LAW, "2025-07-04", kind="official"),
    r("law56.ira", 2022, "year", "year of the Inflation Reduction Act (Pub. L. 117-169, 16 August 2022), which created the credit",
      LAW_S, LAW, "2022-08-16", kind="official"),

    r("wright56.year", 1936, "year", "T. P. Wright, 'Factors Affecting the Cost of Airplanes', Journal of the Aeronautical Sciences "
      "3(4): cost falls by a constant share with each doubling of cumulative output", "Wright (1936)", "https://doi.org/10.2514/8.155",
      "1936-02", kind="study"),

    # the Chinese chain
    r("jk56.rev23", 118.68, "RMB billion", "JinkoSolar's total revenues, 2023", JKS_S, JKS, "FY2023"),
    r("jk56.rev24", 92.26, "RMB billion", "JinkoSolar's total revenues, 2024", JKS_S, JKS, "FY2024"),
    r("jk56.rev25", 65.50, "RMB billion", "JinkoSolar's total revenues, 2025", JKS_S, JKS, "FY2025"),
    r("jk56.ship", 86.8, "GW", "JinkoSolar's module shipments, 2025 (approximately)", JKS_S, JKS, "FY2025"),
    r("jk56.cum", 300, "GW", "JinkoSolar's accumulated module shipments by the end of 2024, 'exceeded'", JKS_S, JKS, "2024-12-31"),
    r("dq56.asp23", 11.48, "US$ per kg", "Daqo's average selling price of polysilicon, 2023", DQ_S, DQ, "FY2023"),
    r("dq56.asp24", 5.66, "US$ per kg", "Daqo's average selling price of polysilicon, 2024", DQ_S, DQ, "FY2024"),
    r("dq56.asp25", 5.25, "US$ per kg", "Daqo's average selling price of polysilicon, 2025", DQ_S, DQ, "FY2025"),
    r("dq56.vol23", 200002, "tonnes", "Daqo's external polysilicon sales volume, 2023", DQ_S, DQ, "FY2023"),
    r("dq56.vol24", 181362, "tonnes", "Daqo's polysilicon sales volume, 2024", DQ_S, DQ, "FY2024"),
    r("dq56.vol25", 126707, "tonnes", "Daqo's polysilicon sales volume, 2025", DQ_S, DQ, "FY2025"),

    # GE Vernova
    r("gev56.wind25", 9110, "US$ million", "GE Vernova's Wind segment revenues, 2025 (9,701 in 2024, 9,826 in 2023)", GEV_S, GEV, "FY2025"),
    r("gev56.wind24", 9701, "US$ million", "Wind segment revenues, 2024", GEV_S, GEV, "FY2024"),
    r("gev56.wind23", 9826, "US$ million", "Wind segment revenues, 2023", GEV_S, GEV, "FY2023"),
    r("gev56.windeb25", -598, "US$ million", "Wind segment EBITDA, 2025", GEV_S, GEV, "FY2025"),
    r("gev56.windeb24", -588, "US$ million", "Wind segment EBITDA, 2024", GEV_S, GEV, "FY2024"),
    r("gev56.windeb23", -1033, "US$ million", "Wind segment EBITDA, 2023", GEV_S, GEV, "FY2023"),
    r("gev56.offshore25", 652, "US$ million", "Offshore Wind revenues, 2025 (1,377 in 2024, 1,455 in 2023)", GEV_S, GEV, "FY2025"),
    r("gev56.offshore23", 1455, "US$ million", "Offshore Wind revenues, 2023", GEV_S, GEV, "FY2023"),
    r("gev56.grid25", 6620, "US$ million", "Grid Solutions revenues, 2025 (4,957 in 2024, 3,955 in 2023)", GEV_S, GEV, "FY2025"),
    r("gev56.grid23", 3955, "US$ million", "Grid Solutions revenues, 2023", GEV_S, GEV, "FY2023"),
    r("gev56.poweb25", 2902, "US$ million", "Power segment EBITDA (gas turbines, nuclear, hydro), 2025", GEV_S, GEV, "FY2025"),
    r("gev56.eleceb25", 1433, "US$ million", "Electrification segment EBITDA, 2025 (234 in 2023)", GEV_S, GEV, "FY2025"),

    # Vogtle
    r("so56.invest", 10.67, "US$ billion", "Georgia Power's final net investment in Plant Vogtle Units 3 and 4, excluding about $0.44bn of "
      "capitalized financing costs", SO_S, SO, "2025-12-31"),
    r("so56.share", 45.7, "percent", "Georgia Power's ownership of Vogtle Units 3 and 4", SO_S, SO, "2025-12-31"),
    r("so56.mw", 553, "MW", "Georgia Power's share of each unit (553 MW each at 45.7%)", SO_S, SO, "2025-12-31"),
    r("so56.u3", 2023, "year", "Unit 3 placed in service on 31 July 2023 (Unit 4 on 29 April 2024)", SO_S, SO, "2023-07-31"),

    # lithium
    r("alb56.es25", 2710.0, "US$ million", "Albemarle's Energy Storage (lithium) net sales, 2025 (3,015.1 in 2024)", ALB_S, ALB, "FY2025"),
    r("alb56.es24", 3015.1, "US$ million", "Albemarle's Energy Storage net sales, 2024", ALB_S, ALB, "FY2024"),

    # the Works: five technologies to buy down
    wk("wk56.off_cost", 3500, "US$ per kW", "offshore wind's installed cost today", 2500, 5000),
    wk("wk56.off_target", 2800, "US$ per kW", "the cost at which offshore wind competes unaided", 2000, 3200),
    wk("wk56.off_cum", 85, "GW", "offshore wind built worldwide", 70, 100),
    wk("wk56.off_rate", 10, "percent", "offshore wind's learning rate", 5, 15),
    wk("wk56.bat_cost", 250, "US$ per kWh", "a grid battery system's installed cost today", 150, 400),
    wk("wk56.bat_target", 190, "US$ per kWh", "the cost at which grid batteries compete with gas peakers unaided", 120, 250),
    wk("wk56.bat_cum", 1500, "GWh", "lithium-ion batteries made so far, all uses", 1000, 4000),
    wk("wk56.bat_rate", 18, "percent", "batteries' learning rate", 12, 25),
    wk("wk56.ely_cost", 2000, "US$ per kW", "an electrolyser system's installed cost today", 1000, 3000),
    wk("wk56.ely_target", 500, "US$ per kW", "the cost at which electrolytic hydrogen competes", 300, 800),
    wk("wk56.ely_cum", 3, "GW", "electrolysers built so far", 1, 10),
    wk("wk56.ely_rate", 18, "percent", "electrolysers' learning rate", 10, 25),
    wk("wk56.smr_cost", 10000, "US$ per kW", "a first small modular reactor's cost", 7000, 15000),
    wk("wk56.smr_target", 6000, "US$ per kW", "the cost at which small reactors compete", 4000, 8000),
    wk("wk56.smr_cum", 0.5, "GW", "small reactors built so far", 0.1, 2),
    wk("wk56.smr_rate", 8, "percent", "small reactors' learning rate, if they learn at all", 0, 15),
    wk("wk56.budget", 100, "US$ billion", "the Run it subsidy budget", 50, 500),

    # the Works: plants and the cost of capital
    wk("wk56.sol_capex", 1100, "US$ per kW", "a utility solar farm's installed cost", 700, 1600),
    wk("wk56.sol_om", 20, "US$ per kW a year", "a solar farm's fixed operating cost", 10, 30),
    wk("wk56.gas_capex", 1100, "US$ per kW", "a combined-cycle gas plant's installed cost", 800, 2000),
    wk("wk56.gas_om", 15, "US$ per kW a year", "a gas plant's fixed operating cost", 10, 30),
    wk("wk56.gas_cf", 55, "percent", "a combined-cycle plant's capacity factor", 40, 70),
    wk("wk56.gas_heat", 6.5, "MMBtu per MWh", "a combined-cycle plant's heat rate", 6.2, 7.5),
    wk("wk56.gas_price", 3.5, "US$ per MMBtu", "the price of gas the plant burns", 2, 8),
    wk("wk56.life", 30, "years", "a plant's financial life", 20, 40),
    wk("wk56.nuc_om", 130, "US$ per kW a year", "a nuclear plant's fixed operating cost", 100, 180),
    wk("wk56.nuc_fuel", 7, "US$ per MWh", "a nuclear plant's fuel cost", 5, 10),

    # the Works: hydrogen
    wk("wk56.h2_kwh", 52, "kWh per kg", "electricity an electrolyser uses for a kilogram of hydrogen", 48, 60),
    wk("wk56.h2_capex", 2000, "US$ per kW", "an electrolyser's installed cost", 1000, 3000),
    wk("wk56.h2_util", 50, "percent", "an electrolyser's utilization", 20, 95),
    wk("wk56.h2_power", 40, "US$ per MWh", "the electricity price it pays", 15, 80),
    wk("wk56.h2_grey", 1.5, "US$ per kg", "hydrogen made from natural gas, without capture", 1.0, 2.5),

    # this series' call
    wk("wk56.call", 470, "TWh", "the threshold of this series' call on US solar generation in 2026", 430, 520),
)

# The leaders outside America (added at the landscape's widening, 2026-12-03): each company's own annual report or results
# release, converted to dollars at the Federal Reserve's H.10 annual average for 2025 (FRED's AEX series).
C3 = "2026-12-03"
CATL = "https://www.hkexnews.hk/listedco/listconews/sehk/2026/0310/2026031000039.pdf"
CATL_S = "Contemporary Amperex Technology Co., Limited (CATL), Annual Report 2025 (HKEX, 10 March 2026)"
VWS = "https://mb.cision.com/Main/18886/4302973/3918542.pdf"
VWS_S = "Vestas Wind Systems A/S, Annual Report 2025 (5 February 2026), consolidated income statement"
ENR = "https://assets.omterra.com/dam/cefb2e68-55c7-4d86-a913-b3950053facc/Earnings-Release-Q4-FY25-pdf_Original%20file.pdf"
ENR_S = "Siemens Energy AG, Earnings Release Q4 FY 2025 (13 November 2025; fiscal year to 30 September 2025)"
LGES = "https://www.lgensol.com/upload/file/download/2025_LGES_Audit_Report_ConFS_ENG.pdf"
LGES_S = "LG Energy Solution, Ltd., consolidated financial statements for 2025 with the auditor's report (5 March 2026)"
PANA = "https://news.panasonic.com/uploads/tmg_block_page_image/file/38977/en260512-10-1.pdf"
PANA_S = "Panasonic Holdings Corporation, Consolidated Financial Results for Fiscal 2026, ended 31 March 2026 (12 May 2026)"
RNW = SEC + "1848763/000119312526325073/rnw-20260331.htm"
RNW_S = "ReNew Energy Global plc, Form 20-F for the year to 31 March 2026"
FRED = "https://fred.stlouisfed.org/series/"


def r3(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C3, kind, note=note, parts=P)


add(
    r3("catl56.rev25", 423.701834, "RMB billion", "CATL's operating revenue, 2025 (362.0 in 2024)", CATL_S, CATL, "FY2025",
       note="Section II, Financial Highlights, p. 6"),
    r3("catl56.pre25", 89.526545, "RMB billion", "CATL's total profit (profit before income tax), 2025", CATL_S, CATL, "FY2025",
       note="Section IX, Five-Year Financial Highlights, p. 301"),
    r3("vws56.rev25", 18822, "EUR million", "Vestas's revenue, 2025", VWS_S, VWS, "FY2025", note="income statement, p. 135"),
    r3("vws56.pre25", 1039, "EUR million", "Vestas's profit before tax, 2025", VWS_S, VWS, "FY2025", note="income statement, p. 135"),
    r3("enr56.rev25", 39077, "EUR million", "Siemens Energy's revenue, fiscal 2025", ENR_S, ENR, "FY2025 (to 2025-09-30)",
       note="consolidated statements of income; preliminary figures as released"),
    r3("enr56.pre25", 2213, "EUR million", "Siemens Energy's income before income taxes, fiscal 2025", ENR_S, ENR, "FY2025 (to 2025-09-30)"),
    r3("enr56.grid_rev", 11305, "EUR million", "Siemens Energy's Grid Technologies revenue, fiscal 2025 (9,280 in 2024)", ENR_S, ENR,
       "FY2025 (to 2025-09-30)"),
    r3("enr56.grid_pro", 1791, "EUR million", "Grid Technologies' profit before special items, fiscal 2025 (15.8% margin)", ENR_S, ENR,
       "FY2025 (to 2025-09-30)"),
    r3("enr56.sgre_rev", 10375, "EUR million", "Siemens Gamesa's (wind turbines) revenue, fiscal 2025", ENR_S, ENR, "FY2025 (to 2025-09-30)"),
    r3("enr56.sgre_pro", -1364, "EUR million", "Siemens Gamesa's loss before special items, fiscal 2025 (-1,781 in 2024)", ENR_S, ENR,
       "FY2025 (to 2025-09-30)"),
    r3("lges56.rev25", 23671.759, "KRW billion", "LG Energy Solution's revenue, 2025 (25,619.6 in 2024)", LGES_S, LGES, "FY2025",
       note="consolidated statements of profit or loss"),
    r3("lges56.pre25", 414.124, "KRW billion", "LG Energy Solution's profit before income tax, 2025", LGES_S, LGES, "FY2025"),
    r3("lges56.op25", 1346.120, "KRW billion", "LG Energy Solution's operating profit, 2025", LGES_S, LGES, "FY2025"),
    r3("lges56.ampc25", 1646.811, "KRW billion", "other operating income, 2025: the US advanced manufacturing production credit for cells "
       "and modules made and sold in America (note 21)", LGES_S, LGES, "FY2025"),
    r3("pana56.rev", 984.2, "JPY billion", "Panasonic's Energy segment sales (batteries), fiscal 2026 (873.2 a year earlier)", PANA_S, PANA,
       "FY2026 (to 2026-03-31)", note="segment results, p. 7"),
    r3("pana56.op", 69.8, "JPY billion", "Panasonic's Energy segment operating profit, fiscal 2026 (120.2 a year earlier)", PANA_S, PANA,
       "FY2026 (to 2026-03-31)", note="segment results, p. 7; segments report operating profit, not profit before tax"),
    r3("rnw56.rev", 132196, "INR million", "ReNew's revenue, year to 31 March 2026 (97,063 a year earlier)", RNW_S, RNW,
       "FY2026 (to 2026-03-31)", note="consolidated statement of profit or loss"),
    r3("rnw56.pre", 13620, "INR million", "ReNew's profit before tax, year to 31 March 2026", RNW_S, RNW, "FY2026 (to 2026-03-31)"),
    r3("rnw56.fin", 60278, "INR million", "ReNew's finance costs, year to 31 March 2026", RNW_S, RNW, "FY2026 (to 2026-03-31)"),
    r3("rnw56.gw", 12.8, "GW", "ReNew's commissioned capacity of wind and solar farms, 18 May 2026", RNW_S, RNW, "2026-05-18"),
    r3("fx56.eur", 1.1306, "US$ per euro", "annual average, 2025 (Federal Reserve H.10)", "FRED AEXUSEU", FRED + "AEXUSEU", "2025",
       kind="official"),
    r3("fx56.cny", 7.1875, "yuan per US$", "annual average, 2025 (Federal Reserve H.10)", "FRED AEXCHUS", FRED + "AEXCHUS", "2025",
       kind="official"),
    r3("fx56.krw", 1421.3963, "won per US$", "annual average, 2025 (Federal Reserve H.10)", "FRED AEXKOUS", FRED + "AEXKOUS", "2025",
       kind="official"),
    r3("fx56.jpy", 149.5686, "yen per US$", "annual average, 2025 (Federal Reserve H.10); applied to Panasonic's year to March 2026",
       "FRED AEXJPUS", FRED + "AEXJPUS", "2025", kind="official"),
    r3("fx56.inr", 87.1468, "rupees per US$", "annual average, 2025 (Federal Reserve H.10); applied to ReNew's year to March 2026",
       "FRED AEXINUS", FRED + "AEXINUS", "2025", kind="official"),
)
