"""Register rows for Part 50, *Hospitals and Doctors*.  Checked 2026-12-01.

CMS's National Health Expenditure Accounts (released December 2025) and its 2015-2025 projections (July 2016); MedPAC's
March 2026 report to the Congress; Cooper, Craig, Gaynor and Van Reenen's study of hospital prices; the 2025 Forms 10-K of
HCA, Tenet, Community Health Systems, DaVita and AMN Healthcare; Blue Cross and Blue Shield of Texas's account of the Baylor
plan; the BLS's fact sheet on the scope of the CPI's medical indexes; and the World Bank's health spending and life
expectancy.  Series are the Filing Room's CMS, SEC, FRED and World Bank
extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (50,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
HCA = SEC + "860730/000119312526044769/hca-20251231.htm"
THC = SEC + "70318/000007031826000012/thc-20251231.htm"
CYH = SEC + "1108109/000119312526059509/cyh-20251231.htm"
DVA = SEC + "927066/000092706626000012/dva-20251231.htm"
AMN = SEC + "1142750/000162828026009918/amn-20251231.htm"
NHE = "https://www.cms.gov/files/zip/nhe-tables.zip"
NHE_S = "CMS Office of the Actuary, National Health Expenditure Accounts, 1960-2024 (released December 2025)"
PROJ = ("https://www.cms.gov/Research-Statistics-Data-and-Systems/Statistics-Trends-and-reports/NationalHealthExpendData/"
        "Downloads/Proj2015.pdf")
MEDPAC = "https://www.medpac.gov/wp-content/uploads/2026/03/Mar26_Ch3_MedPAC_Report_To_Congress_SEC.pdf"
MEDPAC_S = "MedPAC, Report to the Congress: Medicare Payment Policy, March 2026, chapter 3 (hospital inpatient and outpatient services)"
COOPER = "https://cowles.yale.edu/sites/default/files/2023-01/Updated_the_price_aint_right_qje.pdf"
COOPER_S = ("Cooper, Craig, Gaynor and Van Reenen, 'The Price Ain't Right? Hospital Prices and Health Spending on the Privately "
            "Insured', Quarterly Journal of Economics 134(1), 2019")
BCBS = "https://www.texastribune.org/2019/12/16/blue-cross-and-blue-shield-texas-90-years-service-began-teachers/"
BCBS_NR = "https://bcbstx.com/newsroom/news-releases/2024/95-years-strong-celebrates-milestone-anniversary"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def hca(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "HCA Healthcare, Form 10-K for 2025", HCA, fact)


def bcbs(key, value, unit, definition):
    return r(key, value, unit, definition, "Blue Cross and Blue Shield of Texas, '90 years of service began with teachers' (Texas Tribune, "
             "2019)", BCBS, "1929-12", kind="press", note="the insurer's own account of its origin: sponsor content written by a "
             "BCBSTX executive and placed on the Texas Tribune's site, not the Tribune's reporting; checked 2026-12-03")


def bcbs_nr(key, value, unit, definition):
    return r(key, value, unit, definition, "Blue Cross and Blue Shield of Texas, news release '95 years strong' (20 December 2024)",
             BCBS_NR, "1929-12-20", kind="filing", note="the insurer's own account of its origin; checked 2026-12-03")


def nhe(key, value, unit, definition, fact="2024"):
    return r(key, value, unit, definition, NHE_S, NHE, fact, kind="official")


def medpac(key, value, unit, definition, fact="FY2024"):
    return r(key, value, unit, definition, MEDPAC_S, MEDPAC, fact, kind="official")


def cooper(key, value, unit, definition):
    return r(key, value, unit, definition, COOPER_S, COOPER, "2007-2011 claims", kind="study")


add(
    # the Baylor plan
    bcbs("bc50.1929", 1929, "year", "in December 1929 Justin Ford Kimball, in a new job overseeing Baylor University Hospital in Dallas, "
         "found that many of the unpaid bills were teachers' (the insurer's news release of 2024 dates the plan to 20 December 1929)"),
    bcbs_nr("bc50.cents", 50, "cents a month", "a teacher could prepay 50 cents a month, $6.00 a year, to cover a 21-day stay at a Baylor "
         "hospital (the 2019 account adds: including operating room, anesthesia and laboratory charges)"),
    bcbs_nr("bc50.days", 21, "days", "days of hospital stay covered by the Baylor plan"),
    bcbs("bc50.enrolled", 75, "percent", "share of Dallas educators who enrolled ('some 75%'); the plan grew into Blue Cross and Blue Shield "
         "of Texas"),

    # national spending
    nhe("nh50.nhe", 5278.6, "US$ billion", "national health expenditures, 2024 ($27.1bn in 1960)"),
    nhe("nh50.pc", 15474, "US$", "national health expenditures per person, 2024 ($146 in 1960)"),
    nhe("nh50.share", 18.0, "percent", "national health expenditures as a share of GDP, 2024 (5% in 1960)"),
    nhe("nh50.hosp", 1634.7, "US$ billion", "hospital care expenditures, 2024: out of pocket $40.6bn, private health insurance $558.9bn, "
        "Medicare $439.8bn, Medicaid $318.9bn, other health insurance programs $103.3bn, other third-party payers $173.2bn"),
    nhe("nh50.hosp_oop", 40.6, "US$ billion", "hospital care paid out of pocket, 2024 ($2.4bn of $27.2bn in 1970)"),
    nhe("nh50.phys", 1109.7, "US$ billion", "physician and clinical services, 2024"),
    nhe("nh50.drugs", 467.0, "US$ billion", "retail prescription drugs, 2024"),

    # the forecast scored
    r("pj50.growth", 5.8, "percent a year", "projected average growth of national health spending, 2015-2025", "CMS Office of the Actuary, "
      "National Health Expenditure Projections 2015-2025, Forecast Summary (July 2016)", PROJ, "2016-07", kind="official"),
    r("pj50.share25", 20.1, "percent", "projected health share of GDP in 2025, 'from 17.5 percent in 2014'", "CMS Office of the Actuary, "
      "National Health Expenditure Projections 2015-2025, Forecast Summary (July 2016)", PROJ, "2016-07", kind="official"),
    r("pj50.share14", 17.5, "percent", "the health share of GDP in 2014, as then estimated", "CMS Office of the Actuary, National Health "
      "Expenditure Projections 2015-2025, Forecast Summary (July 2016)", PROJ, "2016-07", kind="official"),

    # MedPAC
    medpac("mp50.allpayer", 6.5, "percent", "hospitals' all-payer operating margin, FY2024 (up 1.3 points from 2023)"),
    medpac("mp50.ffs", -12.1, "percent", "hospitals' fee-for-service Medicare margin, FY2024"),
    medpac("mp50.efficient", -1, "percent", "the FFS Medicare margin of the median relatively efficient hospital, FY2024 (-2% a year earlier)"),
    medpac("mp50.proj26", -10, "percent", "projected FFS Medicare margin for 2026 ('about -10 percent'; 1 percent for the median relatively "
           "efficient hospital)", "2026"),
    medpac("mp50.1983", 1983, "year", "'Since 1983, when Medicare moved from paying hospitals on the basis of their costs to paying' a "
           "price per case", "1983"),

    r("bls50.scope", 2, "payer types", "payers whose payments the CPI's medical indexes leave out: Medicaid and fully tax-funded Medicare "
      "Part A (traditional Medicare's hospital insurance); payments by private insurers and Medicare Parts B, C and D on behalf of "
      "consumers are in", "U.S. Bureau of Labor Statistics, Measuring Price Change in the CPI: Medical care",
      "https://www.bls.gov/cpi/factsheets/medical-care.htm", "fact sheet", kind="official"),

    # prices
    cooper("co50.three", 3, "times", "spending per privately insured person differs by a factor of three across areas"),
    cooper("co50.corr", 0.044, "correlation", "correlation across areas between spending per privately insured person and per Medicare "
           "beneficiary"),
    cooper("co50.half", 50, "percent", "share of the variation in private spending across areas that comes from prices (the other half "
           "from quantities)"),
    cooper("co50.within", 20, "percent", "about a fifth of the case-level price variation of a lower-limb MRI occurs within a single hospital"),
    cooper("co50.monopoly", 12, "percent", "prices at monopoly hospitals are 12% higher than in markets with four or more rivals"),

    # HCA
    hca("hc50.rev", 75.600, "US$ billion", "revenues, 2025 ($70,603m in 2024; $64,968m in 2023)"),
    hca("hc50.salaries", 32.859, "US$ billion", "salaries and benefits, 2025: 43.5% of revenues"),
    hca("hc50.supplies", 11.367, "US$ billion", "supplies, 2025: 15.0% of revenues"),
    hca("hc50.other", 15.886, "US$ billion", "other operating expenses, 2025: 21.0% of revenues"),
    hca("hc50.da", 3.523, "US$ billion", "depreciation and amortization, 2025: 4.6% of revenues"),
    hca("hc50.interest", 2.248, "US$ billion", "interest expense, 2025: 3.0% of revenues"),
    hca("hc50.pretax", 9.832, "US$ billion", "income before income taxes, 2025"),
    hca("hc50.medicare", 11.273, "US$ billion", "revenues from Medicare, 2025 (14.9%)"),
    hca("hc50.mmedicare", 13.435, "US$ billion", "revenues from managed Medicare, 2025 (17.8%)"),
    hca("hc50.medicaid", 5.909, "US$ billion", "revenues from Medicaid, 2025 (7.8%)"),
    hca("hc50.mmedicaid", 3.693, "US$ billion", "revenues from managed Medicaid, 2025 (4.9%)"),
    hca("hc50.private", 36.968, "US$ billion", "revenues from managed care and other insurers, 2025 (48.9%)"),
    hca("hc50.intl", 1.864, "US$ billion", "revenues from international managed care and other insurers, 2025 (2.5%)"),
    hca("hc50.otherpay", 2.458, "US$ billion", "other revenues, 2025 (3.2%), including the uninsured"),
    hca("hc50.hospitals", 190, "hospitals", "hospitals at the end of 2025 (and 121 freestanding outpatient surgery centres)"),
    hca("hc50.beds", 50436, "beds", "licensed beds at the end of 2025"),
    hca("hc50.admissions", 2.297065, "million", "admissions, 2025 (equivalent admissions, counting outpatient work, 4.107 million)"),
    hca("hc50.eqadm", 4.107, "million", "equivalent admissions, 2025: inpatient admissions adjusted to count outpatient revenue"),
    hca("hc50.alos", 4.8, "days", "average length of stay, 2025"),
    hca("hc50.occupancy", 73, "percent", "occupancy rate, 2025"),
    hca("hc50.er", 9.946962, "million", "emergency room visits, 2025"),
    hca("hc50.staff", 320000, "people", "approximately 320,000 employees at 31 December 2025, including about 90,000 part-time and PRN"),
    hca("hc50.ctc", 9.6, "percent", "cost-to-charges ratio: patient care costs as a percentage of gross patient charges, 2025 (10.1% in 2024, "
        "10.5% in 2023)"),
    hca("hc50.care_costs", 63.635, "US$ billion", "patient care costs (salaries and benefits, supplies, other operating expenses and "
        "depreciation and amortization), 2025"),
    hca("hc50.uncomp", 47.966, "US$ billion", "total uncompensated care at gross charges, 2025, whose estimated cost was $4,605m"),
    hca("hc50.uncomp_cost", 4.605, "US$ billion", "estimated cost of total uncompensated care, 2025"),

    # Tenet, CYH, DaVita, AMN
    r("tn50.rev", 21.310, "US$ billion", "net operating revenues, 2025: Hospital Operations $16,138m, Ambulatory Care $5,172m", "Tenet Healthcare, "
      "Form 10-K for 2025", THC, "FY2025"),
    r("tn50.amb", 5.172, "US$ billion", "Ambulatory Care (USPI) net operating revenues, 2025 ($4,534m in 2024)", "Tenet Healthcare, Form 10-K "
      "for 2025", THC, "FY2025"),
    r("tn50.amb24", 4.534, "US$ billion", "Ambulatory Care (USPI) net operating revenues, 2024", "Tenet Healthcare, Form 10-K for 2025", THC,
      "FY2024"),
    r("tn50.cases", 512778, "cases", "consolidated ambulatory care cases, 2025 (475,900 in 2024)", "Tenet Healthcare, Form 10-K for 2025", THC,
      "FY2025"),
    r("cy50.rev", 12.485, "US$ billion", "net operating revenues, 2025", "Community Health Systems, Form 10-K for 2025", CYH, "FY2025"),
    r("dv50.rev_share", 26, "percent", "share of US dialysis patient service revenues from non-hospital commercial payors, 2025", "DaVita, Form "
      "10-K for 2025", DVA, "FY2025"),
    r("dv50.pat_share", 11, "percent", "share of US dialysis patients with non-hospital commercial payors, 2025", "DaVita, Form 10-K for 2025",
      DVA, "FY2025"),
    r("dv50.per_tx", 409.56, "US$", "average patient service revenue per treatment, 2025 ($391.32 in 2024)", "DaVita, Form 10-K for 2025", DVA,
      "FY2025"),
    r("dv50.tx", 28.73398, "million", "US dialysis treatments, 2025", "DaVita, Form 10-K for 2025", DVA, "FY2025"),
    r("dv50.patients", 200500, "patients", "approximately 200,500 US dialysis patients at the end of 2025 (over 557,000 Americans on dialysis, "
      "per the US Renal Data System)", "DaVita, Form 10-K for 2025", DVA, "2025-12-31"),
    r("am50.rev", 2.7304, "US$ billion", "revenue, 2025 ($2,983.8m in 2024; $3,789.3m in 2023)", "AMN Healthcare, Form 10-K for 2025", AMN,
      "FY2025"),

    # the Works
    wk("wk50.beds", 300, "beds", "the Works' hospital", 100, 800),
    wk("wk50.staff_day", 1650, "US$ per occupied bed-day", "staff cost per occupied bed-day", 1200, 2400),
    wk("wk50.supplies", 3000, "US$ per case", "supplies, drugs and devices per admission", 1500, 6000),
    wk("wk50.fixed", 125, "US$ million a year", "buildings, equipment and administration", 80, 200),
    wk("wk50.p_medicare", 15900, "US$ per case", "Medicare's price per admission", 12000, 20000),
    wk("wk50.p_medicaid", 14300, "US$ per case", "Medicaid's price per admission", 9000, 18000),
    wk("wk50.p_comm", 28500, "US$ per case", "private insurers' negotiated price per admission", 20000, 40000),
    wk("wk50.wages", 5, "percent a year", "growth of staff cost per day in Run it", 2, 8),
)


# The landscape abroad, added 2026-12-03: the leading private groups' own results (converted at the 2025 average rates in
# rows_p46, fx46.*) and the official hospital counts of China and Japan.
C2 = "2026-12-03"
FSE = "https://www.fresenius.com/sites/default/files/2026-02/20260225_fse_presserelease_q4_2025.pdf"
APOLLO = "https://archives.nseindia.com/corporate/APOLLOHOSP_20052026181700_SE_outcome_Board_Meeting.pdf"
NHC = ("https://www.nhc.gov.cn/guihuaxxs/c100133/202512/f1c3a3c617484a27a1a26a468afbaeee/files/"
       "2024%E5%B9%B4%E6%88%91%E5%9B%BD%E5%8D%AB%E7%94%9F%E5%81%A5%E5%BA%B7%E4%BA%8B%E4%B8%9A%E5%8F%91%E5%B1%95%E7%BB%9F%E8%AE%A1"
       "%E5%85%AC%E6%8A%A5-20251201161542231.pdf")
NHC_S = "National Health Commission of China, Statistical Bulletin on the Development of Health in China, 2024 (December 2025)"
MHLW = "https://www.mhlw.go.jp/toukei/saikin/hw/iryosd/24/dl/02sisetu06.pdf"
MHLW_S = "Ministry of Health, Labour and Welfare of Japan, Survey of Medical Institutions 2024, summary of results (tables 3 and 6)"


def w(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P)


add(
    w("fse50.rev", 13550, "EUR million", "Fresenius Helios revenue, 2025 (Helios Germany EUR 8,121m, Helios Spain EUR 5,429m)",
      "Fresenius, press release on Q4 and full-year 2025 (25 February 2026)", FSE, "FY2025"),
    w("fse50.ebit", 1328, "EUR million", "Fresenius Helios EBIT before special items, 2025: a 9.8% margin (Germany 8.2%, Spain 12.3%)",
      "Fresenius, press release on Q4 and full-year 2025", FSE, "FY2025"),
    w("fse50.hospitals", 140, "hospitals", "'With around 140 hospitals and countless outpatient facilities, Fresenius Helios is the "
      "leading private hospital operator in Germany and Spain, treating around 27 million patients every year'", "Fresenius, press "
      "release on Q4 and full-year 2025", FSE, "2026-02"),
    w("apl50.rev", 12555, "INR crore", "Apollo Hospitals Enterprise, healthcare services (hospitals) revenue, year to 31 March 2026 "
      "(INR 11,147 crore a year earlier); the group's consolidated revenue was INR 25,229 crore", "Apollo Hospitals Enterprise, "
      "results release for Q4 FY2026, filed with the National Stock Exchange of India (20 May 2026)", APOLLO,
      "FY2026 (to 2026-03-31)"),
    w("apl50.ebitda", 24.4, "percent", "Apollo's healthcare services EBITDA margin, year to 31 March 2026 (EBITDA INR 3,069 crore)",
      "Apollo Hospitals Enterprise, results release for Q4 FY2026", APOLLO, "FY2026 (to 2026-03-31)"),
    w("apl50.beds", 8131, "beds", "Apollo's operating beds at 31 March 2026 (excluding AHLL and managed beds); occupancy 68% in the "
      "quarter to March 2026", "Apollo Hospitals Enterprise, results release for Q4 FY2026", APOLLO, "2026-03-31"),
    w("nhc50.public_n", 11754, "hospitals", "public hospitals in China, end of 2024 (11,772 a year earlier)", NHC_S, NHC, "2024-12-31",
      kind="official"),
    w("nhc50.private_n", 26956, "hospitals", "private (non-public) hospitals in China, end of 2024", NHC_S, NHC, "2024-12-31",
      kind="official"),
    w("nhc50.public_beds", 69.0, "percent", "public hospitals' share of hospital beds in China, end of 2024", NHC_S, NHC, "2024-12-31",
      kind="official"),
    w("nhc50.public_adm", 82.3, "percent", "public hospitals' share of hospital admissions in China, 2024 (209.596 million of them; "
      "private hospitals 45.024 million)", NHC_S, NHC, "2024", kind="official"),
    w("mhlw50.n", 8060, "hospitals", "hospitals in Japan, 1 October 2024 (8,122 a year earlier)", MHLW_S, MHLW, "2024-10-01",
      kind="official"),
    w("mhlw50.mc_n", 5626, "hospitals", "hospitals run by medical corporations (iryo hojin), 1 October 2024: 69.8% of all hospitals",
      MHLW_S, MHLW, "2024-10-01", kind="official"),
    w("mhlw50.mc_beds", 56.3, "percent", "medical corporations' share of hospital beds, 1 October 2024 (827,323 of 1,469,845)", MHLW_S,
      MHLW, "2024-10-01", kind="official"),
    w("mhlw50.public_n", 1546, "hospitals", "hospitals run by the state (317), public medical institutions (1,182) and social "
      "insurance bodies (47), 1 October 2024", MHLW_S, MHLW, "2024-10-01", kind="official"),
    w("mhlw50.public_beds", 29.8, "percent", "their share of hospital beds (8.3% + 20.5% + 1.0%), 1 October 2024", MHLW_S, MHLW,
      "2024-10-01", kind="official"),
    w("mhlw50.beds", 1469845, "beds", "hospital beds in Japan, 1 October 2024", MHLW_S, MHLW, "2024-10-01", kind="official"),
)
