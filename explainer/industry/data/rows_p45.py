"""Register rows for Part 45, *Insurance*.  Checked 2026-11-29.

Berkshire Hathaway's Form 10-K for 2025; Progressive's annual reports (Exhibit 13 to its Forms 10-K) for 2005, 2010, 2015,
2020 and 2025, its 10-Q to September 2026 and its October 2026 results (Form 8-K); Allstate's, RenaissanceRe's, MetLife's
and Marsh McLennan's Forms 10-K for 2025; Lloyd's own history.  Series are the Filing Room's SEC and FRED extracts and the
tables in ``tables.py``.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (45,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
BRK = SEC + "1067983/000119312526083899/brka-20251231.htm"
PGR = SEC + "80661/000008066126000086/pgr-20251231_d2.htm"
PGRQ = SEC + "80661/000008066126000379/pgr-20260930.htm"
PGR10 = SEC + "80661/000008066126000384/pgr202610ex99earningsrelea.htm"
ALL = SEC + "899051/000089905126000031/all-20251231.htm"
RNR = SEC + "913144/000091314426000012/rnr-20251231.htm"
MET = SEC + "1099219/000109921926000013/met-20251231.htm"
MMC = SEC + "62709/000006270926000022/mrsh-20251231.htm"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def brk(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "Berkshire Hathaway, Form 10-K for 2025", BRK, fact)


def pgr(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "The Progressive Corporation, 2025 Annual Report (Exhibit 13 to Form 10-K)", PGR, fact)


def al(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "The Allstate Corporation, Form 10-K for 2025", ALL, fact)


def rn(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "RenaissanceRe Holdings, Form 10-K for 2025", RNR, fact)


def mt(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "MetLife, Form 10-K for 2025", MET, fact)


add(
    # Lloyd's
    r("ll45.coffee", 1, "flag", "'From humble beginnings in a coffee shop by the Thames in the 1680's'; 'Edward Lloyd's coffee shop by the "
      "river Thames became the centre of marine intelligence and founded the modern insurance industry'", "Lloyd's, Our history",
      "https://www.lloyds.com/about-lloyds/history", "1680s", kind="press", note="the market's own account of its origins"),

    # Berkshire Hathaway
    brk("bk45.float25", 176, "US$ billion", "insurance float at 31 December 2025 ($171bn in 2024, $169bn in 2023)"),
    brk("bk45.float20", 138, "US$ billion", "insurance float at the end of 2020", fact="2020-12-31"),
    brk("bk45.uw25", 9.460, "US$ billion", "pre-tax underwriting earnings of the insurance businesses, 2025 ($11,405m in 2024, $6,913m in 2023)"),
    brk("bk45.uw24", 11.405, "US$ billion", "pre-tax underwriting earnings, 2024", fact="FY2024"),
    brk("bk45.uw23", 6.913, "US$ billion", "pre-tax underwriting earnings, 2023", fact="FY2023"),
    brk("bk45.negcost", 1, "flag", "'Our combined insurance operations generated pre-tax underwriting gains in each of the three years ending "
        "December 31, 2025 and the average cost of float was negative in each year'"),
    brk("bk45.inv25", 12.513, "US$ billion", "insurance investment income after tax, 2025 ($13,670m in 2024; underwriting after tax $7,258m)"),
    brk("bk45.cash", 212.651, "US$ billion", "cash, cash equivalents and US Treasury bills held in the insurance businesses, 31 December 2025"),
    brk("bk45.geico_prem", 44.481, "US$ billion", "GEICO premiums earned, 2025 ($42,252m in 2024)"),
    brk("bk45.geico_lr", 72.3, "percent", "GEICO losses and loss adjustment expenses over premiums earned, 2025 (71.8% in 2024, 81.0% in 2023)"),
    brk("bk45.geico_er", 12.4, "percent", "GEICO underwriting expenses over premiums earned, 2025 (9.7% in 2024 and 2023)"),
    brk("bk45.geico_cr", 84.7, "percent", "GEICO total losses and expenses over premiums earned, 2025 (81.5% in 2024, 90.7% in 2023)"),
    brk("bk45.geico_cr23", 90.7, "percent", "GEICO total losses and expenses over premiums earned, 2023", fact="FY2023"),

    # Progressive
    pgr("pg45.goal", 96, "combined ratio", "'our long-standing goal of growing as fast as we can, at or below a companywide 96 combined ratio on a "
        "calendar-year basis, as long as we can provide high-quality customer service'"),
    pgr("pg45.npw25", 83.174, "US$ billion", "net premiums written, 2025 ($46,405m in 2021)"),
    pgr("pg45.npe25", 81.661, "US$ billion", "net premiums earned, 2025"),
    pgr("pg45.pif25", 37.428, "million", "Personal Lines policies in force at 31 December 2025 (25.512 million in 2021)"),
    pgr("pg45.ni25", 11.308, "US$ billion", "net income attributable to Progressive, 2025"),
    pgr("pg45.margin25", 12.6, "percent", "underwriting margin of total underwriting operations, 2025 (combined ratio 87.4)"),
    pgr("pg45.reserve", 13.016, "US$ billion", "liabilities for claims and claim adjustment expenses, net of reinsurance: Personal Lines, Vehicles, "
        "Direct, Liability, 31 December 2025"),
    r("pg45.cut", 1, "flag", "'a decrease in average written premiums per policy, due to aggregate rate decreases taken over the last 12 "
      "months in response to increased competition in the marketplace'", "The Progressive Corporation, Form 10-Q for the quarter to "
      "September 2026", PGRQ, "2026-09-30"),
    r("pg45.cr9m26", 87.5, "percent", "companywide combined ratio, first nine months of 2026 (87.3 a year before)", "The Progressive "
      "Corporation, Form 10-Q for the quarter to September 2026", PGRQ, "9M 2026"),
    r("pg45.cr_oct", 91.2, "percent", "combined ratio for October 2026 (89.7 in October 2025); 87.9 for the ten months", "The Progressive "
      "Corporation, October 2026 results (Form 8-K, 18 November 2026)", PGR10, "2026-10"),
    r("pg45.cr10m26", 87.9, "percent", "combined ratio for the ten months to October 2026", "The Progressive Corporation, October 2026 results "
      "(Form 8-K, 18 November 2026)", PGR10, "10M 2026"),
    r("pg45.npw_oct", 1, "percent", "growth in net premiums written, October 2026 against October 2025 ($7,079m against $7,002m)",
      "The Progressive Corporation, October 2026 results (Form 8-K, 18 November 2026)", PGR10, "2026-10"),
    r("pg45.pif_oct", 40.532, "million", "policies in force at 31 October 2026 (38.379 million a year before)", "The Progressive Corporation, "
      "October 2026 results (Form 8-K, 18 November 2026)", PGR10, "2026-10-31"),

    # Allstate
    al("al45.cr25", 85.2, "percent", "Property-Liability combined ratio, 2025 (94.3 in 2024, 104.5 in 2023)"),
    al("al45.cr24", 94.3, "percent", "Property-Liability combined ratio, 2024", fact="FY2024"),
    al("al45.cr23", 104.5, "percent", "Property-Liability combined ratio, 2023", fact="FY2023"),
    al("al45.cat25", 4.959, "US$ billion", "catastrophe losses, 2025 ($4,964m in 2024, $5,636m in 2023); 8.6 points of the combined ratio"),
    al("al45.uw25", 8.540, "US$ billion", "Property-Liability underwriting income, 2025 ($3,080m in 2024, a loss of $2,184m in 2023)"),
    al("al45.uw23", -2.184, "US$ billion", "Property-Liability underwriting loss, 2023", fact="FY2023"),
    al("al45.auto23", 103.4, "percent", "auto combined ratio, 2023 (95.0 in 2024, 85.0 in 2025)", fact="FY2023"),
    al("al45.ca", 2022, "year", "'We stopped writing new homeowners and condominium business in California in 2022'", fact="2022"),

    # RenaissanceRe
    rn("rn45.fires", 1.095, "US$ billion", "net negative impact of the January 2025 California wildfires on the Property segment's underwriting "
       "result"),
    rn("rn45.roe25", 25.9, "percent", "return on average common equity, 2025 (19.3% in 2024)"),
    rn("rn45.gpw25", 11.738, "US$ billion", "gross premiums written, 2025 ($7,834m in 2021)"),

    # MetLife
    mt("mt45.assets", 745.166, "US$ billion", "total assets, 31 December 2025"),
    mt("mt45.invest", 472.178, "US$ billion", "total investments, 31 December 2025"),
    mt("mt45.equity", 28.398, "US$ billion", "total MetLife, Inc. stockholders' equity, 31 December 2025"),
    mt("mt45.nii", 22.559, "US$ billion", "net investment income, 2025"),
    mt("mt45.prem", 49.779, "US$ billion", "premiums, 2025"),

    # Marsh McLennan
    r("mm45.rev", 26.981, "US$ billion", "revenue, 2025 ($24,458m in 2024)", "Marsh McLennan, Form 10-K for 2025", MMC, "FY2025"),
    r("mm45.opinc", 6.223, "US$ billion", "operating income, 2025", "Marsh McLennan, Form 10-K for 2025", MMC, "FY2025"),
    r("mm45.staff", 95000, "people", "'more than 95,000 colleagues'", "Marsh McLennan, Form 10-K for 2025", MMC, "FY2025"),

    # the Works
    wk("wk45.loss0", 0.72, "share", "claims per unit of premium in year one, when the market's price is adequate", 0.65, 0.78),
    wk("wk45.inflation", 0.05, "a year", "growth in the cost of claims", 0.02, 0.10),
    wk("wk45.expense", 0.25, "share", "expenses and commissions as a share of premium", 0.18, 0.30),
    wk("wk45.cat", 0.20, "share", "extra claims in the catastrophe year, as a share of premium", 0.10, 0.40),
    wk("wk45.elasticity", 1.5, "per point", "share of the book lost for each 1% the insurer is dearer than the market", 0.5, 3.0),
    wk("wk45.selection", 0.3, "per point", "rise in claims per policy for each 1% the insurer is dearer (the better risks leave)", 0.0, 0.8),
    wk("wk45.discipline", 0.75, "share", "how much of the gap between the market's price and an adequate price the insurer keeps", 0.0, 1.0),
    wk("wk45.p", 0.05, "a year", "chance that a policy has a claim in a year, in the pooling example", 0.01, 0.2),
    wk("wk45.sev", 10000, "US$", "average claim, in the pooling example (coefficient of variation 1)", 2000, 50000),
)

# The world outside America (checked 2026-12-03): each firm's own report, or its regulator's.
C2 = "2026-12-03"
MUN = ("https://www.munichre.com/content/dam/munichre/mrwebsiteslaunches/2025-annual-report/"
       "MunichRe-Group-Annual-Report-2025-en.pdf/_jcr_content/renditions/original./MunichRe-Group-Annual-Report-2025-en.pdf")
MUNS = "Munich Re, Group Annual Report 2025 (key figures, p. 2)"
PA = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0326/2026032600952.pdf"
PAS = "Ping An Insurance (Group) Company of China, Announcement of Audited Results for the Year Ended December 31, 2025 (HKEX, 26 March 2026)"
IRD = ("https://irdai.gov.in/documents/37343/366637/%E0%A4%86%E0%A4%88%E0%A4%86%E0%A4%B0%E0%A4%A1%E0%A5%80%E0%A4%8F%E0%A4%86%E0%A4%88+"
       "%E0%A4%B5%E0%A4%BE%E0%A4%B0%E0%A5%8D%E0%A4%B7%E0%A4%BF%E0%A4%95+%E0%A4%B0%E0%A4%BF%E0%A4%AA%E0%A5%8B%E0%A4%B0%E0%A5%8D%E0%A4%9F+"
       "_+IRDAI+Annual+Report+2024-25.pdf/06f02832-66a3-6308-a16f-f46a6640fc93?version=2.0&t=1767598639163&download=true")
IRDS = "Insurance Regulatory and Development Authority of India, Annual Report 2024-25 (Table I.9, p. 41 of the PDF)"
JPB = "https://www.japanpost.jp/en/ir/library/disclosure/2026/pdf/04.pdf"
JPF = "https://www.japanpost.jp/en/ir/library/disclosure/2026/pdf/02.pdf"
JPS = "Japan Post Group, Integrated Report 2026"


def r2(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P)


add(
    r2("mr45.rev", 60.412, "EUR billion", "insurance revenue from insurance contracts issued, 2025 (EUR60,830m in 2024)", MUNS, MUN, "FY2025"),
    r2("mr45.net", 6.121, "EUR billion", "net result, 2025", MUNS, MUN, "FY2025"),
    r2("mr45.roe", 18.3, "percent", "return on equity, 2025", MUNS, MUN, "FY2025"),
    r2("mr45.cr", 73.5, "percent", "combined ratio, property-casualty reinsurance, 2025 (77.3% in 2024)", MUNS, MUN, "FY2025"),
    r2("pa45.rev", 559.502, "RMB billion", "insurance revenue, consolidated income statement, 2025 (RMB551,186m in 2024; p. 204 of the PDF)",
       PAS, PA, "FY2025"),
    r2("pa45.pc_rev", 338.912, "RMB billion", "Ping An Property & Casualty's insurance revenue, 2025 (p. 10)", PAS, PA, "FY2025"),
    r2("pa45.pc_cr", 96.8, "percent", "Ping An Property & Casualty's combined ratio, 2025: 'Overall COR improved by 1.5 pps YoY to 96.8%' (p. 10)",
       PAS, PA, "FY2025"),
    r2("lic45.prem", 4888.4892, "INR billion", "total premium of the public sector life insurer (LIC), 2024-25: Rs 4,88,848.92 crore", IRDS, IRD,
       "FY2024-25", kind="official"),
    r2("ind45.life_prem", 8857.7173, "INR billion", "total premium of all Indian life insurers, 2024-25: Rs 8,85,771.73 crore", IRDS, IRD,
       "FY2024-25", kind="official"),
    r2("lic45.policies", 65.81, "percent", "the public sector insurer's share of new individual life policies, 2024-25 (177.83 lakh of 270.22 lakh)",
       IRDS, IRD, "FY2024-25", kind="official"),
    r2("jp45.income", 5625.589, "JPY billion", "ordinary income of the Japan Post Group's life insurance business (Japan Post Insurance), year to "
       "March 2026 (JPY6,164,966m a year before), p. 11", JPS + " (Business Overview)", JPB, "FY2025"),
    r2("jp45.customers", 15.77, "million people", "Japan Post Insurance's 'massive customer base of approximately 15.77 million people' (p. 11)",
       JPS + " (Business Overview)", JPB, "FY2025"),
    r2("jp45.stake", 49.8, "percent", "Japan Post Holdings' share of Japan Post Insurance's voting shares, 31 March 2026", JPS + " (Structure of "
       "the Japan Post Group)", JPF, "2026-03-31"),
    r2("jp45.gov", 38.1, "percent", "the Government of Japan's share of Japan Post Holdings' voting shares, 31 March 2026 (35.5% of issued "
       "shares at the end of May 2026 after a buyback)", JPS + " (Structure of the Japan Post Group)", JPF, "2026-03-31"),
)
