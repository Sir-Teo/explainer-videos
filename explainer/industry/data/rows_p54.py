"""Register rows for Part 54, *Outsourcing and Staffing*.  Checked 2026-12-01.

Infosys's and Wipro's Forms 20-F for the year to March 2026; the 2025 Forms 10-K of Cognizant, Robert Half,
ManpowerGroup and Upwork; the H-1B limits in 8 U.S.C. 1184(g); Alan Blinder's 2007 paper on offshorable jobs; and the
assumptions of the Works' bid, delivery model and agency.  Series are the Filing Room's SEC, FRED, World Bank and BLS
extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (54,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
INFY = SEC + "1067491/000119312526270520/infy-20260331.htm"
INFY_S = "Infosys Ltd, Form 20-F for the year to 31 March 2026"
WIT = SEC + "1123799/000119312526253514/wit-20260331.htm"
CTSH = SEC + "1058290/000105829026000008/ctsh-20251231.htm"
CTSH_S = "Cognizant Technology Solutions, Form 10-K for 2025"
RHI = SEC + "315213/000031521326000006/rhi-20251231.htm"
MAN = SEC + "871763/000119312526064113/man-20251231.htm"
UPWK = SEC + "1627475/000162747526000012/upwk-20251231.htm"
LAW = "https://www.law.cornell.edu/uscode/text/8/1184"
LAW_S = "8 U.S.C. 1184(g) (via Cornell's Legal Information Institute)"
BL = "https://swh.princeton.edu/~blinder/papers/07ceps142.pdf"
BL_S = "Blinder, 'How Many U.S. Jobs Might Be Offshorable?', CEPS Working Paper 142 (March 2007)"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def bl(key, value, occupation):
    return r(key, value, "index (0-100)", f"Blinder's offshorability index for {occupation}", BL_S, BL, "2007-03", kind="study")


add(
    # Infosys
    r("in54.revenue", 20158, "US$ million", "Infosys revenue, fiscal 2026 (19,277 in fiscal 2025)", INFY_S, INFY, "FY2026"),
    r("in54.revenue22", 16311, "US$ million", "Infosys revenue, fiscal 2022 (a compound 5.4% a year to fiscal 2026)", INFY_S, INFY, "FY2022"),
    r("in54.people22", 314015, "people", "Infosys employees at 31 March 2022 (a compound 1.1% a year to 2026)", INFY_S, INFY, "2022-03-31"),
    r("in54.opprofit", 4085, "US$ million", "Infosys operating profit, fiscal 2026", INFY_S, INFY, "FY2026"),
    r("in54.cos", 14079, "US$ million", "Infosys cost of sales, fiscal 2026 (69.8% of revenue)", INFY_S, INFY, "FY2026"),
    r("in54.staffcost", 9739, "US$ million", "employee benefit costs within Infosys's cost of sales, fiscal 2026", INFY_S, INFY, "FY2026"),
    r("in54.subcon", 1740, "US$ million", "cost of technical sub-contractors, fiscal 2026 (1,530 a year earlier)", INFY_S, INFY, "FY2026"),
    r("in54.travel", 150, "US$ million", "travelling costs within cost of sales, fiscal 2026", INFY_S, INFY, "FY2026"),
    r("in54.people", 328594, "people", "Infosys employees at 31 March 2026", INFY_S, INFY, "2026-03-31"),
    r("in54.delivery", 310887, "people", "Infosys professionals involved in service delivery, including trainees, 31 March 2026", INFY_S, INFY,
      "2026-03-31"),
    r("in54.util", 84.4, "percent", "utilization of billable IT services professionals excluding trainees, fiscal 2026 (85.5% in 2025)",
      INFY_S, INFY, "FY2026"),
    r("in54.util_tr", 81.1, "percent", "utilization including trainees, fiscal 2026 (83.4% in 2025)", INFY_S, INFY, "FY2026"),
    r("in54.onsite", 23.2, "percent", "onsite share of effort expended by IT services professionals, fiscal 2026 (23.9% in 2025)", INFY_S,
      INFY, "FY2026"),
    r("in54.fixed", 54, "percent", "share of revenue from fixed-price, fixed-timeframe projects, fiscal 2025 and 2026", INFY_S, INFY,
      "FY2026"),
    r("in54.na", 56.1, "percent", "share of revenue from North America, fiscal 2026 (57.9% in 2025)", INFY_S, INFY, "FY2026"),
    r("in54.europe", 32.1, "percent", "share of revenue from Europe, fiscal 2026", INFY_S, INFY, "FY2026"),
    r("in54.row", 8.9, "percent", "share of revenue from the rest of the world, fiscal 2026", INFY_S, INFY, "FY2026"),
    r("in54.india", 2.9, "percent", "share of revenue from India, fiscal 2026", INFY_S, INFY, "FY2026"),
    r("in54.fee", 100000, "US$", "the fee on new H-1B petitions imposed by presidential proclamation on 19 September 2025, as Infosys's "
      "20-F describes it", INFY_S, INFY, "2025-09-19"),
    r("wi54.revenue", 926240, "INR million", "Wipro revenue, fiscal 2026 (890,884 in fiscal 2025; US$9,871 million at the 20-F's "
      "convenience rate)", "Wipro Ltd, Form 20-F for the year to 31 March 2026", WIT, "FY2026"),

    # Cognizant
    r("ct54.people", 351600, "people", "Cognizant employees at 31 December 2025", CTSH_S, CTSH, "2025-12-31"),
    r("ct54.india", 256900, "people", "Cognizant employees in India", CTSH_S, CTSH, "2025-12-31"),
    r("ct54.na", 41600, "people", "Cognizant employees in North America", CTSH_S, CTSH, "2025-12-31"),
    r("ct54.europe", 14600, "people", "Cognizant employees in continental Europe", CTSH_S, CTSH, "2025-12-31"),
    r("ct54.uk", 7800, "people", "Cognizant employees in the United Kingdom", CTSH_S, CTSH, "2025-12-31"),
    r("ct54.other", 30700, "people", "Cognizant employees elsewhere", CTSH_S, CTSH, "2025-12-31"),
    r("ct54.promoted", 110000, "people", "Cognizant employees promoted in 2025 (approximately)", CTSH_S, CTSH, "FY2025"),
    r("ct54.attrition", 13.9, "percent", "Cognizant's voluntary attrition in tech services, 2025 (15.9% in 2024)", CTSH_S, CTSH, "FY2025"),

    # staffing and platforms
    r("rh54.gm", 39.0, "percent", "Robert Half's gross margin on contract talent solutions, 2025 (39.2% in 2024)",
      "Robert Half, Form 10-K for 2025", RHI, "FY2025"),
    r("rh54.sga", 39.9, "percent", "Robert Half's selling, general and administrative expenses for contract talent solutions as a share of "
      "their revenue, 2025 (37.3% in 2024)", "Robert Half, Form 10-K for 2025", RHI, "FY2025"),
    r("mp54.gm", 16.7, "percent", "ManpowerGroup's gross profit margin, 2025 (17.3% in 2024)", "ManpowerGroup, Form 10-K for 2025", MAN,
      "FY2025"),
    r("up54.gsv", 4028, "US$ million", "Upwork's gross services volume, 2025 (4,008 in 2024)", "Upwork, Form 10-K for 2025", UPWK, "FY2025"),
    r("up54.take", 18.7, "percent", "Upwork's marketplace take rate, 2025 (18.0% in 2024)", "Upwork, Form 10-K for 2025", UPWK, "FY2025"),

    # the H-1B cap
    r("h154.cap", 65000, "visas a year", "the H-1B cap from fiscal 2004 on (it was 65,000 before 1999)", LAW_S, LAW, "current", kind="official"),
    r("h154.cap99", 115000, "visas a year", "the H-1B cap in fiscal 1999 and 2000", LAW_S, LAW, "current", kind="official"),
    r("h154.cap01", 195000, "visas a year", "the H-1B cap in fiscal 2001, 2002 and 2003", LAW_S, LAW, "current", kind="official"),
    r("h154.masters", 20000, "visas a year", "the additional H-1Bs exempt from the cap for holders of American master's or higher "
      "degrees", LAW_S, LAW, "current", kind="official"),

    # Blinder (2007)
    r("bl54.lo", 22, "percent", "lower end of Blinder's estimate of US jobs 'potentially offshorable within a decade or two'", BL_S, BL,
      "2007-03", kind="study"),
    r("bl54.hi", 29, "percent", "upper end of the same estimate", BL_S, BL, "2007-03", kind="study"),
    bl("bl54.programmers", 100, "computer programmers"),
    bl("bl54.dataentry", 100, "data entry keyers"),
    bl("bl54.transcription", 95, "medical transcriptionists"),
    bl("bl54.telemarketers", 95, "telemarketers"),
    bl("bl54.analysts", 93, "computer systems analysts"),
    bl("bl54.billing", 90, "billing and posting clerks"),
    bl("bl54.bookkeeping", 84, "bookkeeping, accounting and auditing clerks"),
    bl("bl54.software", 74, "computer software engineers (applications and systems)"),
    bl("bl54.accountants", 72, "accountants and auditors"),
    bl("bl54.welders", 70, "welders, cutters, solderers and brazers"),
    bl("bl54.collectors", 65, "bill and account collectors"),
    bl("bl54.machinists", 61, "machinists"),

    # the Works
    wk("wk54.sigma", 20, "percent", "spread of each firm's error in estimating a project's effort (lognormal, unbiased)", 10, 40),
    wk("wk54.rivals", 30, "percent", "the markup over its own cost estimate each rival adds to its fixed-price bid", 15, 50),
    wk("wk54.bidders", 4, "firms", "firms bidding for the contract", 2, 8),
    wk("wk54.cost", 5000, "US$ a person-month", "the bidders' blended cost of a person-month", 3000, 9000),
    wk("wk54.effort", 1000, "person-months", "the project's true effort", 200, 5000),
    wk("wk54.offrate", 30, "US$ an hour", "billing rate for offshore work", 20, 45),
    wk("wk54.onrate", 90, "US$ an hour", "billing rate for onsite work", 60, 140),
    wk("wk54.offcost", 30000, "US$ a year", "an offshore professional's pay and benefits", 15000, 45000),
    wk("wk54.oncost", 110000, "US$ a year", "an onsite professional's pay, benefits, visa and travel", 80000, 160000),
    wk("wk54.wage", 8, "percent a year", "rise in offshore pay in rupees", 4, 12),
    wk("wk54.rates", 2, "percent a year", "rise in billing rates", 0, 5),
    wk("wk54.pay", 40, "US$ an hour", "a temporary worker's pay in the Works' agency", 20, 80),
    wk("wk54.markup", 65, "percent", "the agency's bill rate over pay", 30, 90),
    wk("wk54.burden", 12, "percent", "payroll taxes and benefits as a share of pay", 8, 20),
    wk("wk54.fixed", 850, "US$ million a year", "the agency's offices, recruiters and systems", 400, 1500),
)

# Beyond America (checked 2026-12-03): the latest annual results of the largest staffing, call-centre and IT-services firms
# outside America and India. Converted to dollars in compute.py at the average of the Federal Reserve's H.10 monthly rates over
# each fiscal year (the Filing Room's fred_banks extract).
C3 = "2026-12-03"
RAND = "https://www.randstad.com/press/2026/fy-2025-perform-transform/"
RAND_S = "Randstad N.V., 'FY 2025: perform and transform', results press release (February 2026)"
REC = "https://file.recruit-holdings.com/files/en/Recruit_202603Q4_summary_en.pdf"
REC_S = "Recruit Holdings Co., Ltd., 'Recruit Holdings Announces Full-Year 2025' (15 May 2026), summary table, p. 1"
TP = "https://www.tp.com/media/tcab4o1d/tp-fy-2025-results-presentation.pdf"
TP_S = "Teleperformance SE, FY 2025 results presentation (26 February 2026)"
CSI = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0326/2026032602214.pdf"
CSI_S = ("Chinasoft International Ltd, annual results announcement for the year ended 31 December 2025 (HKEX, 26 March 2026), "
         "'Revenue' and 'Customers'")
OWN = "the company's own announcement of its annual results"


def r3(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C3, kind, note=note, parts=P)


add(
    r3("rand54.revenue", 23077, "EUR million", "Randstad revenues, 2025 ('EUR 23,077m FY 2025 revenues')", RAND_S, RAND,
       "FY2025 (to 2025-12-31)", kind="press", note=OWN),
    r3("rand54.talent", 1.7, "million people", "workers ('talent') Randstad says it supported in 2025 ('over 1.7 million talent')",
       RAND_S, RAND, "2025", kind="press", note=OWN),
    r3("rec54.revenue", 3697.3, "JPY billion", "Recruit Holdings consolidated revenue, year to 31 March 2026 (HR Technology, "
       "including Indeed, 1,458.4; Staffing 1,703.4; Marketing Matching Technologies the rest)", REC_S, REC,
       "FY2025 (to 2026-03-31)"),
    r3("rec54.staffing", 1703.4, "JPY billion", "Recruit's Staffing segment revenue, year to 31 March 2026 (Japan 846.8; Europe, "
       "US and Australia 856.5)", REC_S, REC, "FY2025 (to 2026-03-31)"),
    r3("tp54.revenue", 10209, "EUR million", "Teleperformance group revenue, 2025 ('EUR 10,209 million, up +1.3% like-for-like')",
       TP_S, TP, "FY2025 (to 2025-12-31)", kind="press", note=OWN),
    r3("csi54.revenue", 17027.414, "CNY million", "Chinasoft International revenue, 2025 (16,950.733 in 2024)", CSI_S, CSI,
       "FY2025 (to 2025-12-31)"),
    r3("csi54.people", 78030, "people", "Chinasoft International's employees at the end of 2025", CSI_S, CSI, "2025-12-31"),
    r3("csi54.top5", 57.9, "percent", "share of Chinasoft's service revenue from its five largest customers, 2025 (66.0% from the top "
       "ten); its named clients include Huawei, HSBC, Honor, Tencent, China Mobile and Alibaba", CSI_S, CSI, "FY2025"),
)
