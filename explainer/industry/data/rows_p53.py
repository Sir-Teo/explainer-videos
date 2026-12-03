"""Register rows for Part 53, *Professional Services*.  Checked 2026-12-01.

Clifford Chance LLP's group accounts for the year to 30 April 2025 (Companies House, a scanned filing read page by page);
the Big Four's own announcements of their networks' aggregated revenue and headcount (Deloitte, PwC and EY for fiscal 2026,
KPMG for fiscal 2025); Accenture's and Booz Allen Hamilton's 2026 Forms 10-K; Frey and Osborne's 2013 paper; the Supreme
Court's opinion in *Arthur Andersen LLP v. United States*; Cravath's account of its own system; and the assumptions of the
Works' partnership.  Series are the Filing Room's SEC, FRED, BLS and PCAOB extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (53,)
CH = ("https://find-and-update.company-information.service.gov.uk/company/OC323571/filing-history/"
      "MzQ5NTk2MDAyN2FkaXF6a2N4/document?format=pdf&download=0")
CH_S = "Clifford Chance LLP, annual report and financial statements for the year ended 30 April 2025 (Companies House, OC323571)"
SEC = "https://www.sec.gov/Archives/edgar/data/"
ACN = SEC + "1467373/000146737326000049/acn-20260831.htm"
BAH = SEC + "1443646/000162828026037521/bah-20260331.htm"
DTT = "https://www.deloitte.com/global/en/about/press-room/global-revenue-announcement.html"
PWC = ("https://assets.pwc.com/adobe/assets/urn:aaid:aem:cf34e30d-8cd3-4590-a7fe-d277d1a6cd71/original/as/"
       "global-annual-review-2026.pdf")
EY = ("https://www.ey.com/en_gl/newsroom/2026/10/"
      "ey-global-revenue-increases-4-point-7-percent-to-us-dollars-57b-for-fiscal-year-2026")
KPMG = "https://kpmg.com/xx/en/media/press-releases/2025/12/kpmg-delivers-rise-in-global-revenue.html"
KPMG24 = ("https://kpmg.com/xx/en/media/press-releases/2024/12/"
          "robust-growth-for-kpmg-as-global-revenues-rise-5-percent-to-us-dollar-38-point-4-billion.html")
NET = ("the network's own announcement of the aggregated, unaudited revenue of independent member firms, which do not "
       "consolidate; fiscal years end in different months")
FO = "https://www.oxfordmartin.ox.ac.uk/downloads/academic/The_Future_of_Employment.pdf"
FO_S = "Frey and Osborne, 'The Future of Employment: How Susceptible are Jobs to Computerisation?' (17 September 2013), appendix"
AA = "https://www.law.cornell.edu/supct/html/04-368.ZO.html"
CRAV = "https://www.cravath.com/the-cravath-system/the-system-s-history.html"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def big(key, value, unit, definition, source, url, fact):
    return r(key, value, unit, definition, source, url, fact, kind="press", note=NET)


def fo(key, value, occupation, soc):
    return r(key, value, "probability", f"Frey and Osborne's probability of computerisation for {occupation} (SOC {soc})", FO_S, FO,
             "2013-09-17", kind="study")


add(
    # Clifford Chance LLP, year to 30 April 2025 (GBP million unless stated)
    r("cc53.revenue", 2413, "GBP million", "Clifford Chance group revenue, year to 30 April 2025 (2,245 a year earlier)", CH_S, CH, "FY2025"),
    r("cc53.revenue24", 2245, "GBP million", "Clifford Chance group revenue, year to 30 April 2024", CH_S, CH, "FY2024"),
    r("cc53.staff", 1103, "GBP million", "staff and related costs (associates, trainees and support staff; not members)", CH_S, CH, "FY2025"),
    r("cc53.other", 336, "GBP million", "other operating costs", CH_S, CH, "FY2025"),
    r("cc53.impair", 18, "GBP million", "net impairment losses on financial assets", CH_S, CH, "FY2025"),
    r("cc53.opprofit", 956, "GBP million", "operating profit", CH_S, CH, "FY2025"),
    r("cc53.pbt", 911, "GBP million", "profit before tax available for profit share among members (829 a year earlier)", CH_S, CH, "FY2025"),
    r("cc53.pbt24", 829, "GBP million", "profit before tax available for profit share among members, year to 30 April 2024", CH_S, CH,
      "FY2024"),
    r("cc53.members", 543, "people", "monthly average number of members of the LLP (518 a year earlier)", CH_S, CH, "FY2025"),
    r("cc53.members24", 518, "people", "monthly average number of members of the LLP, year to 30 April 2024", CH_S, CH, "FY2024"),
    r("cc53.top", 7.17, "GBP million", "profit attributable to the member with the largest entitlement (6.01 a year earlier)", CH_S, CH,
      "FY2025"),
    r("cc53.partners", 649, "people", "monthly average number of partners, group (members and partners of other group entities)", CH_S,
      CH, "FY2025"),
    r("cc53.fee", 2595, "people", "monthly average number of associates and other fee earners, group", CH_S, CH, "FY2025"),
    r("cc53.trainees", 613, "people", "monthly average number of trainees, group", CH_S, CH, "FY2025"),
    r("cc53.support", 2950, "people", "monthly average number of administrative and support staff, group", CH_S, CH, "FY2025"),
    r("cc53.europe", 1589, "GBP million", "revenue from Europe", CH_S, CH, "FY2025"),
    r("cc53.apac", 337, "GBP million", "revenue from Asia Pacific", CH_S, CH, "FY2025"),
    r("cc53.americas", 385, "GBP million", "revenue from the Americas", CH_S, CH, "FY2025"),
    r("cc53.mideast", 102, "GBP million", "revenue from the Middle East and Turkey", CH_S, CH, "FY2025"),

    # the Big Four
    big("b453.deloitte", 74.5, "US$ billion", "Deloitte's aggregate global revenue, fiscal year to 31 May 2026",
        "Deloitte Global, 'Deloitte reports FY2026 revenue' (24 September 2026)", DTT, "FY2026"),
    big("b453.deloitte_people", 500000, "people", "Deloitte's workforce, 'nearly 500,000 globally'",
        "Deloitte Global, 'Deloitte reports FY2026 revenue' (24 September 2026)", DTT, "FY2026"),
    big("b453.pwc", 60.226, "US$ billion", "PwC firms' aggregate gross revenues, fiscal year to 30 June 2026 (56.968 a year earlier)",
        "PwC, Global Annual Review 2026", PWC, "FY2026"),
    big("b453.pwc_people", 369945, "people", "PwC's total headcount at 30 June 2026", "PwC, Global Annual Review 2026", PWC, "2026-06-30"),
    big("b453.pwc_countries", 136, "countries", "countries with PwC locations", "PwC, Global Annual Review 2026", PWC, "FY2026"),
    big("b453.pwc_adv", 25.832, "US$ billion", "PwC gross revenues from Advisory, FY2026", "PwC, Global Annual Review 2026", PWC, "FY2026"),
    big("b453.pwc_ass", 20.542, "US$ billion", "PwC gross revenues from Assurance, FY2026", "PwC, Global Annual Review 2026", PWC, "FY2026"),
    big("b453.pwc_tax", 13.852, "US$ billion", "PwC gross revenues from Tax and Legal Services, FY2026", "PwC, Global Annual Review 2026",
        PWC, "FY2026"),
    big("b453.ey", 56.969, "US$ billion", "EY combined global revenues, fiscal year to June 2026 (53.219 a year earlier)",
        "EY, 'EY global revenue increases 4.7% to US$57b for fiscal year 2026' (October 2026)", EY, "FY2026"),
    big("b453.ey_people", 415182, "people", "EY's total headcount, FY2026", "EY, FY26 global revenue release (October 2026)", EY, "FY2026"),
    big("b453.ey_ass", 18.905, "US$ billion", "EY revenue from Assurance, FY2026", "EY, FY26 global revenue release", EY, "FY2026"),
    big("b453.ey_tax", 13.798, "US$ billion", "EY revenue from Tax, FY2026", "EY, FY26 global revenue release", EY, "FY2026"),
    big("b453.ey_con", 17.430, "US$ billion", "EY revenue from Consulting, FY2026", "EY, FY26 global revenue release", EY, "FY2026"),
    big("b453.ey_par", 6.836, "US$ billion", "EY revenue from EY-Parthenon (strategy and transactions), FY2026",
        "EY, FY26 global revenue release", EY, "FY2026"),
    big("b453.ey_ass_people", 130279, "people", "EY's Assurance headcount, FY2026", "EY, FY26 global revenue release", EY, "FY2026"),
    big("b453.ey_ai", 49, "percent", "growth in EY's sales of AI services in FY2026", "EY, FY26 global revenue release", EY, "FY2026"),
    big("b453.kpmg", 39.8, "US$ billion", "KPMG firms' globally aggregated revenues, year to 30 September 2025 (continued operations)",
        "KPMG International, 'KPMG delivers 5.1% rise in global revenue' (16 December 2025)", KPMG, "FY2025"),
    big("b453.kpmg_people", 276030, "people", "KPMG's global headcount at 30 September 2025",
        "KPMG International, 'KPMG delivers 5.1% rise in global revenue' (16 December 2025)", KPMG, "2025-09-30"),
    big("b453.kpmg_audit24", 13.4, "US$ billion", "KPMG revenue from Audit, year to 30 September 2024",
        "KPMG International, press release of 17 December 2024", KPMG24, "FY2024"),
    big("b453.kpmg_tax24", 8.7, "US$ billion", "KPMG revenue from Tax & Legal Services, year to 30 September 2024",
        "KPMG International, press release of 17 December 2024", KPMG24, "FY2024"),
    big("b453.kpmg_adv24", 16.3, "US$ billion", "KPMG revenue from Advisory, year to 30 September 2024",
        "KPMG International, press release of 17 December 2024", KPMG24, "FY2024"),
    big("b453.kpmg_invest", 4.2, "US$ billion", "KPMG's three-year investment plan announced in 2023 (technology, talent, sustainability)",
        "KPMG International, 'KPMG delivers 5.1% rise in global revenue' (16 December 2025)", KPMG, "2023"),
    big("b453.deloitte_invest", 3.0, "US$ billion", "Deloitte's investment through 2030 to modernize delivery and operations",
        "Deloitte Global, 'Deloitte reports FY2026 revenue' (24 September 2026)", DTT, "FY2026"),

    # Accenture and Booz Allen
    r("acn53.people", 814000, "people", "Accenture's people at 31 August 2026 (about 779,000 a year earlier)", "Accenture plc, Form 10-K for "
      "fiscal 2026", ACN, "2026-08-31"),
    r("acn53.people25", 779000, "people", "Accenture's people at 31 August 2025", "Accenture plc, Form 10-K for fiscal 2026", ACN,
      "2025-08-31"),
    r("acn53.util", 93, "percent", "Accenture's utilization, fiscal 2026 (92% in fiscal 2025)", "Accenture plc, Form 10-K for fiscal 2026",
      ACN, "FY2026"),
    r("acn53.attrition", 13, "percent", "Accenture's voluntary attrition, fiscal 2026 (14% in fiscal 2025)",
      "Accenture plc, Form 10-K for fiscal 2026", ACN, "FY2026"),
    r("acn53.promoted", 124000, "people", "people Accenture promoted in fiscal 2026 (approximately)", "Accenture plc, Form 10-K for fiscal "
      "2026", ACN, "FY2026"),
    r("acn53.consulting", 36.9, "US$ billion", "Accenture's consulting revenues, fiscal 2026 (35.1 in fiscal 2025)",
      "Accenture plc, Form 10-K for fiscal 2026", ACN, "FY2026"),
    r("acn53.managed", 37.3, "US$ billion", "Accenture's managed services revenues, fiscal 2026 (34.6 in fiscal 2025)",
      "Accenture plc, Form 10-K for fiscal 2026", ACN, "FY2026"),
    r("acn53.bookings", 84.5, "US$ billion", "Accenture's new bookings, fiscal 2026 (80.6 in fiscal 2025)",
      "Accenture plc, Form 10-K for fiscal 2026", ACN, "FY2026"),
    r("acn53.margin", 15.4, "percent", "Accenture's operating margin, fiscal 2026 (14.7% in fiscal 2025)",
      "Accenture plc, Form 10-K for fiscal 2026", ACN, "FY2026"),
    r("bah53.gov", 98, "percent", "share of Booz Allen's revenue from contracts with US government agencies, fiscal 2024 to 2026",
      "Booz Allen Hamilton, Form 10-K for the year to 31 March 2026", BAH, "FY2026"),
    r("bah53.people", 31500, "people", "Booz Allen's employees at 31 March 2026 (28,800 of them customer staff)",
      "Booz Allen Hamilton, Form 10-K for the year to 31 March 2026", BAH, "2026-03-31"),
    r("bah53.fall", 6, "percent", "fall in Booz Allen's revenue in the year to March 2026, 'primarily driven by the impact of a slowed "
      "procurement and funding environment, including the government shutdown'", "Booz Allen Hamilton, Form 10-K for the year to 31 "
      "March 2026", BAH, "FY2026"),

    # history, law and the forecast
    r("aa53.indicted", 2002, "year", "Arthur Andersen LLP, Enron's auditor, indicted in March 2002 for obstructing justice; a jury "
      "convicted it and the Court of Appeals affirmed", "Arthur Andersen LLP v. United States, 544 U.S. 696 (2005)", AA, "2002-03",
      kind="official"),
    r("aa53.reversed", 2005, "year", "the Supreme Court reversed Andersen's conviction unanimously on 31 May 2005, because the jury "
      "instructions were flawed", "Arthur Andersen LLP v. United States, 544 U.S. 696 (2005)", AA, "2005-05-31", kind="official"),
    r("cr53.system", 1906, "year", "the year Paul Cravath became the presiding partner of the firm whose 'Cravath System' hired top law "
      "graduates, trained them as generalists and promoted the most talented to partner from within", "Cravath, Swaine & Moore, 'The "
      "System's History' (firm website)", CRAV, "1906", kind="press", note="the firm's own account of its history"),
    fo("fo53.lawyers", 0.035, "lawyers", "23-1011"),
    fo("fo53.paralegals", 0.94, "paralegals and legal assistants", "23-2011"),
    fo("fo53.secretaries", 0.98, "legal secretaries", "43-6012"),
    fo("fo53.accountants", 0.94, "accountants and auditors", "13-2011"),
    fo("fo53.tax", 0.99, "tax preparers", "13-2082"),
    fo("fo53.clerks", 0.98, "bookkeeping, accounting and auditing clerks", "43-3031"),
    fo("fo53.analysts", 0.13, "management analysts", "13-1111"),
    fo("fo53.architects", 0.018, "architects", "17-1011"),
    r("fo53.share", 47, "percent", "share of US employment Frey and Osborne put in the high-risk category, 'potentially automatable over "
      "some unspecified number of years, perhaps a decade or two'", FO_S, FO, "2013-09-17", kind="study"),

    # the Works
    wk("wk53.hires", 82, "associates a year", "associates the Works' firm hires each year", 40, 140),
    wk("wk53.years", 8, "years", "years as an associate before the partnership decision", 6, 10),
    wk("wk53.stay", 85, "percent", "share of associates who stay each year of their own accord", 75, 92),
    wk("wk53.promote", 19, "percent", "share of final-year associates made partner", 10, 40),
    wk("wk53.retire", 5, "percent a year", "share of partners who retire each year", 3, 8),
    wk("wk53.hours", 1900, "hours", "target billable hours a lawyer a year", 1600, 2200),
    wk("wk53.rate0", 450, "US$ an hour", "a first-year associate's hourly rate, rising $40 a year", 300, 700),
    wk("wk53.prate", 1100, "US$ an hour", "a partner's hourly rate", 700, 2000),
    wk("wk53.pay0", 250000, "US$ a year", "a first-year associate's pay with benefits, rising $25,000 a year", 150000, 300000),
    wk("wk53.overhead", 330000, "US$ a year", "offices, support staff and systems per lawyer", 200000, 450000),
    wk("wk53.demand", 85, "percent", "clients' demand at the start, as a share of the firm's target hours", 75, 92),
    wk("wk53.growth", 2, "percent a year", "growth of clients' demand", 0, 5),
    wk("wk53.cap", 92, "percent", "the most of its target hours a firm can bill", 85, 95),
)

# Beyond America (checked 2026-12-03): Capgemini's full-year 2025 release, Nomura Research Institute's results for the year to
# March 2026, the Chinese Institute of CPAs' ranking of accounting firms for 2023 (the latest published), the China Securities
# Regulatory Commission's and the Ministry of Finance's announcements of 13 September 2024 on PwC Zhong Tian, and Accenture's
# 2026 Form 10-K on where its people work. Converted to dollars in compute.py at the average of the Federal Reserve's H.10
# monthly rates over each fiscal year (the Filing Room's fred_banks extract).
C3 = "2026-12-03"
CAP = "https://investors.capgemini.com/en/publication/fy-2025-results/"
CAP_S = "Capgemini SE, 'Full-year 2025 results', press release, Paris, 13 February 2026"
CAPN = "the company's own announcement of its full-year results"
NRI = ("https://ir.nri.com/en/ir/library/financial/main/011111114/teaserItems2/05/linkList/02/link/"
       "20260424_financialstatements_e.pdf")
NRI_S = ("Nomura Research Institute, Ltd., Consolidated Financial Results for the Fiscal Year Ended March 31, 2026 (IFRS), "
         "24 April 2026, pp. 1-3")
CICPA = "https://www.cicpa.org.cn/xxfb/news/202411/W020241126541468095453.pdf"
CICPA_S = ("Chinese Institute of Certified Public Accountants, '2023年度会计师事务所综合评价百家排名信息' (ranking of accounting "
           "firms for 2023), 26 November 2024, table, column 'revenue (incl. branches), taxable' in 10,000 yuan")
CSRC = "https://www.csrc.gov.cn/csrc/c100028/c7506541/content.shtml"
MOF = "https://m.mof.gov.cn/tzgg/202409/t20240913_3943763.htm"


def r3(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C3, kind, note=note, parts=P)


add(
    r3("cap53.revenue", 22465, "EUR million", "Capgemini group revenues, 2025 ('Revenues of EUR 22,465 million in 2025, up +1.7%')",
       CAP_S, CAP, "FY2025 (to 2025-12-31)", kind="press", note=CAPN),
    r3("cap53.people", 423400, "people", "Capgemini's total headcount at 31 December 2025 (up 82,300, mainly the integration of WNS)",
       CAP_S, CAP, "2025-12-31", kind="press", note=CAPN),
    r3("cap53.offshore", 279200, "people", "Capgemini's offshore workforce at 31 December 2025 ('66% of the total headcount'); "
       "onshore 144,200", CAP_S, CAP, "2025-12-31", kind="press", note=CAPN),
    r3("nri53.revenue", 814708, "JPY million", "Nomura Research Institute consolidated revenue, year to 31 March 2026 (764,813 a year "
       "earlier)", NRI_S, NRI, "FY2025 (to 2026-03-31)"),
    r3("nri53.fin", 405152, "JPY million", "revenue of NRI's Financial IT Solutions segment (systems for securities, insurance and "
       "banking clients; includes intersegment revenue), year to 31 March 2026", NRI_S, NRI, "FY2025 (to 2026-03-31)"),
    r3("nri53.consulting", 68724, "JPY million", "revenue of NRI's Consulting segment, year to 31 March 2026", NRI_S, NRI,
       "FY2025 (to 2026-03-31)"),
    r3("nri53.margin", 7.2, "percent", "NRI's operating profit over revenue, year to 31 March 2026, after impairment losses on "
       "goodwill in its Australian and North American businesses", NRI_S, NRI, "FY2025 (to 2026-03-31)"),
    r3("nri53.margin24", 17.6, "percent", "NRI's operating profit over revenue, year to 31 March 2025", NRI_S, NRI,
       "FY2024 (to 2025-03-31)"),
    r3("cn53.ey", 6813.9211, "CNY million", "EY Hua Ming's taxable revenue including branches, 2023 (681,392.11 ten-thousand yuan; "
       "first in the ranking)", CICPA_S, CICPA, "2023", kind="official"),
    r3("cn53.lixin", 5002.1771, "CNY million", "BDO China Shu Lun Pan (Lixin)'s taxable revenue including branches, 2023 "
       "(500,217.71 ten-thousand yuan; third in the ranking, the largest firm outside the Big Four's members)", CICPA_S, CICPA,
       "2023", kind="official"),
    r3("cn53.deloitte", 5230.0301, "CNY million", "Deloitte Huayong's taxable revenue including branches, 2023", CICPA_S, CICPA,
       "2023", kind="official"),
    r3("cn53.kpmg", 5102.9445, "CNY million", "KPMG Huazhen's taxable revenue including branches, 2023", CICPA_S, CICPA, "2023",
       kind="official"),
    r3("cn53.pwc_csrc", 325, "CNY million", "the CSRC's penalty on PwC Zhong Tian over its 2019 and 2020 audits of Evergrande's "
       "property company (27.74 million yuan of fees confiscated and a fine; 'the CSRC and the Ministry of Finance together "
       "441 million yuan')", "China Securities Regulatory Commission, announcement of 13 September 2024", CSRC, "2024-09-13",
       kind="official"),
    r3("cn53.pwc_mof", 116, "CNY million", "the Ministry of Finance's penalty on PwC Zhong Tian over its 2018 audit of Evergrande's "
       "property company, with a warning, a six-month suspension of business and the closing of its Guangzhou branch",
       "Ministry of Finance of the PRC, announcement of 13 September 2024", MOF, "2024-09-13", kind="official"),
    r3("cn53.pwc_months", 6, "months", "suspension of PwC Zhong Tian's business ordered by the Ministry of Finance",
       "Ministry of Finance of the PRC, announcement of 13 September 2024", MOF, "2024-09-13", kind="official"),
    r3("acn53.india", 1, "rank", "India is the country where Accenture has the largest number of its people, the Philippines the "
       "second ('we have based large portions of our delivery capability in India and the Philippines')",
       "Accenture plc, Form 10-K for fiscal 2026, Item 1A", ACN, "2026-08-31"),
)
