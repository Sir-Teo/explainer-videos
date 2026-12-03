"""Register rows for Part 47, *Private Equity and Venture Capital*.  Checked 2026-11-29.

KKR's Forms 10-K for 2015 and 2025; Blackstone's Form 10-K for 2025 and 10-Q to September 2026; the Forms 10-K for 2025 of
Apollo, Ares, Carlyle and TPG; RJR Nabisco Holdings' Form 10-K for 1993; the SEC's Private Funds Statistics from Form PF for
the third quarter of 2025.  Series are the Filing Room's SEC and FRED extracts and the tables in ``tables.py``.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (47,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
KKR = SEC + "1404912/000140491226000007/kkr-20251231.htm"
BX = SEC + "1393818/000119312526082531/d48618d10k.htm"
BXQ = SEC + "1393818/000119312526451802/d179995d10q.htm"
APO = SEC + "1858681/000185868126000013/apo-20251231.htm"
ARES = SEC + "1176948/000162828026011413/ares-20251231.htm"
CG = SEC + "1527166/000152716626000009/cg-20251231.htm"
TPG = SEC + "1880661/000188066126000011/tpg-20251231.htm"
RJR = SEC + "83612/0000950112-94-000477.txt"
PF = "https://www.sec.gov/files/investment/private-funds-statistics-2025-q3.pdf"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def kk(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "KKR & Co., Form 10-K for 2025", KKR, fact)


def bx(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "Blackstone, Form 10-K for 2025", BX, fact)


def rj(key, value, unit, definition, fact="FY1993"):
    return r(key, value, unit, definition, "RJR Nabisco Holdings, Form 10-K for 1993", RJR, fact)


def pf(key, value, unit, definition, fact="2025Q3"):
    return r(key, value, unit, definition, "SEC Division of Investment Management, Private Funds Statistics, third quarter 2025 (Form PF)",
             PF, fact, kind="official")


add(
    # KKR
    kk("kk47.founded", 1976, "year", "'Founded in 1976, KKR pioneered the leveraged buyout strategy and has been a leader of the private "
       "equity industry for five decades'"),
    kk("kk47.aum", 744, "US$ billion", "assets under management, 31 December 2025, of which $219bn comes from Global Atlantic, its insurer"),
    kk("kk47.ga", 219, "US$ billion", "assets under management that come from Global Atlantic, KKR's insurance company"),
    kk("kk47.staff", 4200, "people", "approximately 4,200 employees across asset management and insurance (and about 800 more at "
       "related businesses)"),
    kk("kk47.pe2010", 70, "percent", "'As of December 31, 2010, our traditional Private Equity strategy represented over 70% of our total AUM'",
       fact="2010-12-31"),
    kk("kk47.pe2025", 25, "percent", "'As of December 31, 2025, traditional Private Equity was less than 25% of our total AUM'"),
    kk("kk47.credit", 322.0, "US$ billion", "AUM of the Credit and Liquid Strategies business line, 31 December 2025 ($276.2bn a year earlier)"),

    # Blackstone
    bx("bx47.aum", 1274.9, "US$ billion", "Total Assets Under Management, 31 December 2025 ($1,127.2bn a year earlier)"),
    bx("bx47.aum24", 1127.2, "US$ billion", "Total Assets Under Management, 31 December 2024", fact="2024-12-31"),
    r("bx47.aum26", 1368.3, "US$ billion", "Total Assets Under Management, 30 September 2026", "Blackstone, Form 10-Q for the quarter to 30 "
      "September 2026", BXQ, "2026-09-30"),
    bx("bx47.perp", 523.6, "US$ billion", "Perpetual Capital Total Assets Under Management, 31 December 2025 ($444.8bn a year earlier)"),
    bx("bx47.feaum", 921.7, "US$ billion", "Fee-Earning Assets Under Management, 31 December 2025"),
    bx("bx47.staff", 5285, "people", "approximately 5,285 employees, including 268 senior managing directors, 31 December 2025"),
    bx("bx47.mgmt", 8.0756, "US$ billion", "management and advisory fees, net, 2025 (GAAP)"),
    bx("bx47.incentive", 0.9782, "US$ billion", "incentive fees, 2025"),
    bx("bx47.perf_real", 3.6622, "US$ billion", "realized performance allocations (carried interest), 2025"),
    bx("bx47.perf_unreal", 0.6431, "US$ billion", "unrealized performance allocations, 2025"),
    bx("bx47.rev", 14.4503, "US$ billion", "total revenues, 2025 (GAAP)"),
    bx("bx47.comp", 3.6712, "US$ billion", "compensation, 2025 (excluding incentive fee and performance allocation compensation)"),
    bx("bx47.perf_comp", 1.2975, "US$ billion", "realized performance allocations compensation, 2025: the share of carry paid to staff"),
    bx("bx47.fre", 5.7375, "US$ billion", "Fee Related Earnings, 2025 (the company's non-GAAP measure)"),
    bx("bx47.de", 7.1109, "US$ billion", "Distributable Earnings, 2025 (the company's non-GAAP measure)"),
    bx("bx47.credit", 443.0, "US$ billion", "Total AUM of the Credit & Insurance segment, 31 December 2025 ($375.5bn a year earlier)"),
    bx("bx47.pe", 416.4, "US$ billion", "Total AUM of the Private Equity segment, 31 December 2025 ($352.2bn a year earlier)"),
    bx("bx47.re", 319.3, "US$ billion", "Total AUM of the Real Estate segment, 31 December 2025"),
    bx("bx47.pe_in", 68.1, "US$ billion", "Private Equity segment inflows, 2025"),
    bx("bx47.pe_mkt", 40.9, "US$ billion", "Private Equity segment market appreciation, 2025"),
    bx("bx47.pe_real", 33.9, "US$ billion", "Private Equity segment realizations, 2025"),
    bx("bx47.dry", 56.690, "US$ billion", "available capital (committed, not yet invested) in Blackstone's corporate private equity funds, 31 "
       "December 2025"),
    bx("bx47.bcp9", 21.680, "US$ billion", "BCP IX's committed capital (investment period April 2024 to April 2030), of which $20.4bn available"),

    # other managers
    r("ap47.aum", 938.4, "US$ billion", "total AUM, 31 December 2025", "Apollo Global Management, Form 10-K for 2025", APO, "2025-12-31"),
    r("ap47.athene", 392.2, "US$ billion", "AUM Apollo managed or advised for its Retirement Services segment (Athene), 31 December 2025",
      "Apollo Global Management, Form 10-K for 2025", APO, "2025-12-31"),
    r("ap47.staff", 4130, "people", "approximately 4,130 employees in the Asset Management segment", "Apollo Global Management, Form 10-K for "
      "2025", APO, "2025-12-31"),
    r("ar47.aum", 622.5, "US$ billion", "AUM, 31 December 2025, 'from $94.0 billion a decade earlier'", "Ares Management, Form 10-K for 2025",
      ARES, "2025-12-31"),
    r("ar47.credit", 406.9, "US$ billion", "AUM of the Credit Group, 31 December 2025 (over 305 funds)", "Ares Management, Form 10-K for "
      "2025", ARES, "2025-12-31"),
    bx("bx47.perp_def", 1, "flag", "'Perpetual Capital refers to the component of assets under management with an indefinite term ... for "
       "which there is no requirement to return capital to investors through redemption requests in the ordinary course of business'"),
    r("ar47.float", 86, "percent", "share of the Credit Group's debt assets that were floating rate, by market value, 31 December 2025",
      "Ares Management, Form 10-K for 2025", ARES, "2025-12-31"),
    r("ar47.aum15", 94.0, "US$ billion", "AUM a decade before 31 December 2025", "Ares Management, Form 10-K for 2025", ARES, "2015-12-31"),
    r("cg47.aum", 477, "US$ billion", "total assets under management, 31 December 2025", "The Carlyle Group, Form 10-K for 2025", CG, "2025-12-31"),
    r("tp47.aum", 303.0, "US$ billion", "assets under management, 31 December 2025, 'grown 166.4% from $113.6 billion' in 2021", "TPG, Form "
      "10-K for 2025", TPG, "2025-12-31"),
    r("tp47.aum21", 113.6, "US$ billion", "assets under management, 2021", "TPG, Form 10-K for 2025", TPG, "2021-12-31"),

    # RJR Nabisco
    rj("rj47.closed", 1989, "year", "'RJR Nabisco Holdings Corp. was organized as a Delaware corporation in 1988 at the direction of Kohlberg "
       "Kravis Roberts & Co., L.P. to effect the acquisition of RJR Nabisco, Inc., which was completed on April 28, 1989'", fact="1989-04-28"),
    rj("rj47.int92", 1.43, "US$ billion", "consolidated interest expense, 1992: 'decreased 32% from 1991'", fact="FY1992"),
    rj("rj47.int93", 1.19, "US$ billion", "consolidated interest expense, 1993"),
    rj("rj47.debt93", 12.4, "US$ billion", "total debt, 31 December 1993; debt to equity 1.4 to 1 (1.7 to 1 a year earlier)"),
    rj("rj47.fcf93", 1.0, "US$ billion", "free cash flow (after capital expenditures and divestiture proceeds), 1993 ($1.6bn in 1992)"),
    rj("rj47.brands", 1, "flag", "R. J. Reynolds, 'the second largest manufacturer of cigarettes' (WINSTON, SALEM, CAMEL); Nabisco, 'the "
       "largest manufacturer and marketer of cookies and crackers' (OREO, CHIPS AHOY!, RITZ)"),

    # Form PF
    pf("pf47.pe_n", 25155, "funds", "private equity funds reported on Form PF (21,004 in 2023 Q3)"),
    pf("pf47.vc_n", 3616, "funds", "venture capital funds reported on Form PF (2,998 in 2023 Q3)"),
    pf("pf47.pe_nav", 7293, "US$ billion", "private equity funds' net asset value (gross $7,958bn)"),
    pf("pf47.vc_nav", 436, "US$ billion", "venture capital funds' net asset value (gross $474bn)"),
    pf("pf47.pe_adv", 1941, "advisers", "advisers to private equity funds reporting on Form PF (340 to venture capital funds)"),

    # the Works
    wk("wk47.ebitda", 100, "US$ million", "the company's EBITDA when bought", 10, 1000),
    wk("wk47.entry", 10.0, "x EBITDA", "the price paid and, after five calm years, the price at sale", 6.0, 16.0),
    wk("wk47.conversion", 0.60, "share", "cash before interest per unit of EBITDA, after investment, working capital and tax", 0.3, 0.8),
    wk("wk47.rate", 6.0, "percent", "interest on the first three turns of debt; one point more for each turn above three", 3.0, 12.0),
    wk("wk47.covenant", 1.5, "x interest", "the lenders' minimum EBITDA over interest", 1.0, 3.0),
    wk("wk47.recession", -25, "percent", "the fall in EBITDA in a recession in year three (then +20% and +10%; sale at 9x)", -50, -5),
    wk("wk47.growth", 7, "percent a year", "EBITDA growth in calm years", 0, 15),
    wk("wk47.fund_gross", 2.0, "x", "the fund's deals' gross multiple of money over five years", 1.0, 3.5),
    wk("wk47.hurdle", 8, "percent", "the investors' preferred return before carried interest", 0, 10),
    wk("wk47.vc_fail", 55, "percent", "share of venture investments that return nothing", 20, 80),
    wk("wk47.vc_alpha", 1.15, "index", "the power law's index for venture winners (lower: fatter tail)", 0.8, 2.5),
)


# Outside America (checked 2026-12-03): the European managers' own reports, SoftBank Group's report for the year to March
# 2026, and the Chinese and Indian regulators' counts of private equity and venture funds.  Dollar conversions use the
# 2025 average rates in rows_p46 (fx46.*).
C2 = "2026-12-03"
EQT = "https://mb.cision.com/Main/87/4296063/3891019.pdf"
CVC = "https://www.cvc.com/media/35hbbwdp/cvc-annual-report-and-accounts-2025_financial-review.pdf"
SBG = "https://group.softbank/media/Project/sbg/sbg/pdf/ir/financials/financial_reports/financial-report_q4fy2025_01_en.pdf"
AMAC = "https://www.amac.org.cn/sjtj/tjbg/smjj/202611/P020261125628020755586.pdf"
SEBI = "https://www.sebi.gov.in/statistics/1392982252002.html"


def w(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P)


def eqt(key, value, unit, definition):
    return w(key, value, unit, definition, "EQT AB (publ), Year-end Report 2025 (22 January 2026)", EQT, "FY2025")


def cvc(key, value, unit, definition):
    return w(key, value, unit, definition, "CVC Capital Partners plc, Annual Report & Accounts 2025, Financial Review", CVC, "FY2025")


def sbg(key, value, unit, definition):
    return w(key, value, unit, definition, "SoftBank Group Corp., Consolidated Financial Report for the fiscal year ended 31 March "
             "2026, (b) SoftBank Vision Funds Segment", SBG, "2026-03-31")


def amac(key, value, unit, definition):
    return w(key, value, unit, definition, "Asset Management Association of China, private fund managers' registration and "
             "fund filing monthly report, 2026 no. 10", AMAC, "2026-10-31", kind="official")


def sebi(key, value, unit, definition):
    return w(key, value, unit, definition, "SEBI, Data relating to activities of Alternative Investment Funds (cumulative net "
             "figures at the end of the quarter to 30 September 2026)", SEBI, "2026-09-30", kind="official")


add(
    eqt("eqt47.rev", 2732, "EUR million", "EQT adjusted total revenue, 2025 (IFRS total revenue EUR 2,632m); total AUM EUR 270bn and "
        "fee-generating AUM EUR 141bn at the end of 2025; 1,863 full-time employees"),
    eqt("eqt47.ebitda", 1642, "EUR million", "EQT adjusted EBITDA, 2025: a 60% margin (IFRS EBITDA EUR 1,382m, 52%)"),
    eqt("eqt47.aum", 270, "EUR billion", "EQT total assets under management, 31 December 2025 (EUR 269bn a year earlier)"),
    cvc("cvc47.rev", 1707, "EUR million", "CVC adjusted total revenue, 2025 (statutory total revenue EUR 1,853m, which includes "
        "investment income attributable to non-controlling interests); management fees EUR 1,451m"),
    cvc("cvc47.ebitda", 1091, "EUR million", "CVC adjusted EBITDA, 2025 (statutory EBITDA EUR 1,439m includes a change in the "
        "valuation of a forward liability)"),
    cvc("cvc47.aum", 205, "EUR billion", "CVC assets under management, 31 December 2025 (fee-paying AUM EUR 148bn)"),
    sbg("sb47.svf1_cost", 87.2, "US$ billion", "SoftBank Vision Fund 1: investment cost since inception, 31 March 2026"),
    sbg("sb47.svf1_ret", 111.4, "US$ billion", "SoftBank Vision Fund 1: cumulative returns since inception (exit prices, fair values, "
        "interest and dividends; before third-party interests, taxes and expenses), 31 March 2026: a gross gain of $24.2bn"),
    sbg("sb47.svf2_cost", 96.9, "US$ billion", "SoftBank Vision Fund 2: investment cost since inception, 31 March 2026; of its $139.2bn "
        "of committed capital, $136.6bn is SoftBank Group's own"),
    sbg("sb47.svf2_ret", 118.7, "US$ billion", "SoftBank Vision Fund 2: cumulative returns since inception, 31 March 2026: a gross gain "
        "of $21.8bn, 'shifting into positive territory'"),
    sbg("sb47.openai", 42.1, "US$ billion", "SoftBank Vision Fund 2: investment gains related to OpenAI in the year to 31 March 2026, "
        "out of the fund's $44.7bn investment gain for the year"),
    sbg("sb47.svf2_fy", 44.7, "US$ billion", "SoftBank Vision Fund 2: investment gain for the year to 31 March 2026 (JPY 6,853.7bn)"),
    amac("amac47.pe", 12.12, "CNY trillion", "private equity investment funds in existence, end of October 2026 (29,565 funds; size is "
         "net assets in the latest quarterly report, or the amount raised for funds too new to have reported)"),
    amac("amac47.vc", 4.60, "CNY trillion", "venture capital funds in existence, end of October 2026 (31,585 funds; same measure)"),
    amac("amac47.mgr", 11040, "managers", "registered managers of private equity and venture capital funds, end of October 2026"),
    sebi("sebi47.cat2", 447613, "INR crore", "Category II alternative investment funds (the category that includes private equity and debt "
         "funds): investments made, cumulative net; commitments raised INR 13,90,736 crore"),
    sebi("sebi47.vc", 35882, "INR crore", "Category I venture capital funds (venture capital, angel and migrated venture capital "
         "funds): investments made, cumulative net (29,336 + 6,248 + 298)"),
)
