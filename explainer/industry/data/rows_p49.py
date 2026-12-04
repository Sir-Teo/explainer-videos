"""Register rows for Part 49, *The Toll Collectors*.  Checked 2026-12-01.

The 2025 Forms 10-K of CME Group, Intercontinental Exchange, Nasdaq, Cboe, S&P Global, Moody's, MSCI, Equifax, TransUnion,
BNY and State Street, FICO's for the year to September 2026 and FactSet's for the year to August 2026, and CME's 10-Q to
September 2026; the Financial Crisis Inquiry Commission's report (January 2011); the SEC's staff report on NRSROs for 2025;
and Bernstein, Frydman and Hilt's study of the first bond ratings.  Series are the Filing Room's SEC and FRED extracts and
the tables in ``tables.py``.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (49,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
CME = SEC + "1156375/000115637526000009/cme-20251231.htm"
CMEQ = SEC + "1156375/000115637526000068/cme-20260930.htm"
ICE = SEC + "1571949/000157194926000004/ice-20251231.htm"
NDAQ = SEC + "1120193/000162828026007703/ndaq-20251231.htm"
CBOE = SEC + "1374310/000162828026010013/cboe-20251231.htm"
SPGI = SEC + "64040/000006404026000013/spgi-20251231.htm"
MCO = SEC + "1059556/000162828026009136/mco-20251231.htm"
MSCI = SEC + "1408198/000140819826000011/msci-20251231.htm"
FICO = SEC + "814547/000081454726000042/fico-20260930.htm"
EFX = SEC + "33185/000003318526000010/efx-20251231.htm"
TRU = SEC + "1552033/000155203326000012/tru-20251231.htm"
BK = SEC + "1390777/000139077726000033/bk-20251231.htm"
STT = SEC + "93751/000009375126000124/stt-20251231.htm"
FDS = SEC + "1013237/000162828026066391/fds-20260831.htm"
FCIC = "https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf"
OCR = "https://www.sec.gov/files/2025-ocr-staff-report-compliant-4-24-26.pdf"
BFH = ("https://leeds-faculty.colorado.edu/asafbernstein/Bernstein_Frydman_Hilt_TheValueOfRatingsEvidenceFromTheirIntroductionIn"
       "SecuritiesMarkets_2024.pdf")
BFH_S = "Bernstein, Frydman and Hilt, 'The Value of Ratings: Evidence from their Introduction in Securities Markets' (July 2024)"
FCIC_S = "Financial Crisis Inquiry Commission, The Financial Crisis Inquiry Report (January 2011)"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def f10k(key, value, unit, definition, who, url, fact="FY2025"):
    return r(key, value, unit, definition, f"{who}, Form 10-K for 2025", url, fact)


def cme(key, value, unit, definition, fact="FY2025"):
    return f10k(key, value, unit, definition, "CME Group", CME, fact)


def bfh(key, value, unit, definition, fact):
    return r(key, value, unit, definition, BFH_S, BFH, fact, kind="study")


def fcic(key, value, unit, definition, fact="2000-2010"):
    return r(key, value, unit, definition, FCIC_S, FCIC, fact, kind="official")


def ocr(key, value, unit, definition):
    return r(key, value, unit, definition, "SEC Office of Credit Ratings, Staff Report on NRSROs (2025, published April 2026)", OCR,
             "2024-12-31", kind="official")


add(
    # the first ratings
    bfh("bfh49.1909", 1909, "year", "'In 1909, John Moody published a book that partitioned the majority of listed railroad bonds into "
        "letter-graded ratings'; his Analyses Publishing Company 'produced its first annual volume, Moody's Analyses of Railroad "
        "Investments, in April of 1909'", "1909-04"),
    bfh("bfh49.price", 12, "US$", "'The list price for most of these volumes was around $12 in 1909', 'more than $350 in today's money'", "1909"),
    bfh("bfh49.poor", 1916, "year", "Poor's published its first ratings in 1916, Standard Statistics in 1922 and Fitch in 1923", "1916"),
    bfh("bfh49.std", 1922, "year", "Standard Statistics' first ratings", "1922"),
    bfh("bfh49.fitch", 1923, "year", "Fitch's first ratings", "1923"),
    bfh("bfh49.investors", 1, "flag", "each 'followed Moody in selling the ratings to investors rather than having issuers pay for the ratings, "
        "as is done today'", "1909-1923"),
    bfh("bfh49.issuer", 1970, "decade", "'the issuer-pays business model that was adopted by ratings agencies beginning in the 1970s'", "1970s"),
    bfh("bfh49.occ", 1931, "year", "in the fall of 1931 the Office of the Comptroller of the Currency let national banks hold highly rated bonds "
        "at book value, while lower-rated bonds had to be marked to market: the start of ratings in regulation", "1931"),

    # CME Group
    cme("cme49.rev", 6.5206, "US$ billion", "total revenues, 2025 ($6,130.1m in 2024; $5,578.9m in 2023)"),
    cme("cme49.clear", 5.2811, "US$ billion", "clearing and transaction fees, 2025"),
    cme("cme49.data", 0.8031, "US$ billion", "market data and information services revenue, 2025 ($710.2m in 2024)"),
    cme("cme49.data24", 0.7102, "US$ billion", "market data and information services revenue, 2024", "FY2024"),
    cme("cme49.adv24", 26.528, "million contracts a day", "average daily volume, 2024", "FY2024"),
    cme("cme49.other", 0.4364, "US$ billion", "other revenues, 2025"),
    cme("cme49.margin", 64.9, "percent", "operating margin, 2025 (64.1% in 2024)"),
    cme("cme49.adv", 28.129, "million contracts a day", "average daily volume, 2025 (26.528 million in 2024); 26.163 million on CME Globex"),
    cme("cme49.rpc", 0.696, "US$", "average rate per contract, futures and options, 2025 ($0.692 in 2024)"),
    cme("cme49.ffo", 4.913, "US$ billion", "clearing and transaction fees from futures and options, 2025"),
    cme("cme49.staff", 3875, "people", "approximately 3,875 employees at the end of 2025"),
    cme("cme49.pb_cash", 156.1877, "US$ billion", "cash performance bonds (margin) held for clearing firms, 31 December 2025 ($96.0bn a year "
        "earlier)", "2025-12-31"),
    cme("cme49.pb_non", 186.7489, "US$ billion", "non-cash deposits (securities) held as performance bonds, 31 December 2025", "2025-12-31"),
    cme("cme49.gf", 8.3061, "US$ billion", "guaranty fund contributions in the futures and options financial safeguards package, 31 December "
        "2025", "2025-12-31"),
    cme("cme49.corp", 0.100, "US$ billion", "CME's own designated corporate contribution to a futures and options default", "2025-12-31"),
    cme("cme49.assess", 22.8417, "US$ billion", "assessment powers against non-defaulting clearing firms, futures and options", "2025-12-31"),
    cme("cme49.earn", 5.2536, "US$ billion", "earnings from cash performance bonds and guaranty fund contributions, 2025 ($3,943.8m in 2024), "
        "against $4,842.5m of 'expense related to the distribution of interest earned on collateral reinvestments'"),
    cme("cme49.paid", 4.8425, "US$ billion", "expense related to the distribution of interest earned on collateral reinvestments, 2025"),
    cme("cme49.p99", 99, "percent", "'we establish performance bond requirements to cover at least 99% of expected price changes for a given "
        "product within a given historical period'"),
    r("cme49.q3", 29.445, "million contracts a day", "average daily volume, third quarter of 2026 (25.322 million a year earlier)",
      "CME Group, Form 10-Q for the quarter to 30 September 2026", CMEQ, "2026-Q3"),
    r("cme49.mix26", 1, "flag", "first nine months of 2026 against 2025: interest rates 16.085 million contracts a day (14.611), equity indexes "
      "8.325 (7.297), metals 1.181 (0.833), energy 3.096 (2.754), agricultural 2.048 (1.876), foreign exchange 1.055 (1.024)",
      "CME Group, Form 10-Q for the quarter to 30 September 2026", CMEQ, "2026-01 to 2026-09"),
    r("cme49.adv26", 31.790, "million contracts a day", "average daily volume, first nine months of 2026 (28.395 million a year earlier); "
      "29.445 million in the third quarter", "CME Group, Form 10-Q for the quarter to 30 September 2026", CMEQ, "2026-01 to 2026-09"),

    # ICE, Nasdaq, Cboe
    f10k("ice49.gross", 12.640, "US$ billion", "total revenues, 2025", "Intercontinental Exchange", ICE),
    f10k("ice49.net", 9.931, "US$ billion", "revenues less transaction-based expenses (Section 31 fees $412m; cash liquidity payments, routing "
         "and clearing $2,297m), 2025 ($9,279m in 2024)", "Intercontinental Exchange", ICE),
    f10k("ice49.opinc", 4.929, "US$ billion", "operating income, 2025: an operating margin of 50% (46% in 2024)", "Intercontinental Exchange", ICE),
    f10k("ice49.exch", 5.411, "US$ billion", "Exchanges segment, revenues less transaction-based expenses, 2025 (operating income $3,982m, a "
         "74% margin)", "Intercontinental Exchange", ICE),
    f10k("ice49.exch_op", 3.982, "US$ billion", "Exchanges segment operating income, 2025", "Intercontinental Exchange", ICE),
    f10k("ice49.fids", 2.419, "US$ billion", "Fixed Income and Data Services, revenues less transaction-based expenses, 2025 (operating income "
         "$933m)", "Intercontinental Exchange", ICE),
    f10k("ice49.mort", 2.101, "US$ billion", "Mortgage Technology, revenues less transaction-based expenses, 2025 (operating income $14m)",
         "Intercontinental Exchange", ICE),
    f10k("ice49.recur", 5.056, "US$ billion", "recurring revenues, 2025 (transaction revenues, net, $4,875m)", "Intercontinental Exchange", ICE),
    f10k("nq49.total", 8.262, "US$ billion", "total revenues, 2025", "Nasdaq", NDAQ),
    f10k("nq49.net", 5.249, "US$ billion", "revenues less transaction-based expenses, 2025 ($4,649m in 2024)", "Nasdaq", NDAQ),
    f10k("nq49.rebates", 2.572, "US$ billion", "transaction rebates paid to traders who supply liquidity, 2025 ($2,026m in 2024)", "Nasdaq", NDAQ),
    f10k("nq49.other", 0.061, "US$ billion", "other revenues, 2025", "Nasdaq", NDAQ),
    f10k("nq49.cap", 2.137, "US$ billion", "Capital Access Platforms revenues (data, listings, index), 2025", "Nasdaq", NDAQ),
    f10k("nq49.fintech", 1.850, "US$ billion", "Financial Technology revenues, 2025", "Nasdaq", NDAQ),
    f10k("nq49.ms", 4.214, "US$ billion", "Market Services revenues before rebates and fees, 2025", "Nasdaq", NDAQ),
    f10k("cb49.net", 2.4291, "US$ billion", "total revenues less cost of revenues, 2025 ($2,072.4m in 2024)", "Cboe Global Markets", CBOE),

    # S&P Global, Moody's, MSCI
    f10k("sp49.rev", 15.336, "US$ billion", "revenue, 2025 ($14,208m in 2024); operating profit $6,478m, a 42% margin", "S&P Global", SPGI),
    f10k("sp49.ratings", 4.724, "US$ billion", "Ratings revenue, 2025: transaction (new issues) $2,470m and non-transaction (surveillance and "
         "other) $2,254m", "S&P Global", SPGI),
    f10k("sp49.rtrans", 2.470, "US$ billion", "Ratings transaction revenue, 2025", "S&P Global", SPGI),
    f10k("sp49.rmargin", 64, "percent", "Ratings operating margin, 2025 (62% in 2024, 56% in 2023); operating profit $3,013m", "S&P Global", SPGI),
    f10k("sp49.mi", 4.916, "US$ billion", "Market Intelligence revenue, 2025 (subscription $4,107m)", "S&P Global", SPGI),
    f10k("sp49.rmargin24", 62, "percent", "Ratings operating margin, 2024", "S&P Global", SPGI, "FY2024"),
    f10k("sp49.rmargin23", 56, "percent", "Ratings operating margin, 2023", "S&P Global", SPGI, "FY2023"),
    f10k("sp49.ratings24", 4.370, "US$ billion", "Ratings revenue, 2024 ($3,332m in 2023)", "S&P Global", SPGI, "FY2024"),
    f10k("sp49.ratings23", 3.332, "US$ billion", "Ratings revenue, 2023", "S&P Global", SPGI, "FY2023"),
    f10k("sp49.idx", 1.850, "US$ billion", "Indices revenue, 2025: asset-linked fees $1,206m, subscriptions $320m, sales usage-based royalties "
         "$324m; operating profit $1,271m", "S&P Global", SPGI),
    f10k("sp49.idx_asset", 1.206, "US$ billion", "Indices asset-linked fees, 2025: 'primarily related to royalties payments based on the value of "
         "assets under management in our customers exchange-traded funds and mutual funds'", "S&P Global", SPGI),
    f10k("sp49.idx_op", 1.271, "US$ billion", "Indices operating profit, 2025", "S&P Global", SPGI),
    f10k("mo49.rev", 7.718, "US$ billion", "revenue, 2025 ($7,088m in 2024); operating margin 43.4%", "Moody's", MCO),
    f10k("mo49.mis", 4.119, "US$ billion", "Moody's Investors Service revenue from outside customers, 2025 ($4,317m including $198m of "
         "intersegment royalty)", "Moody's", MCO),
    f10k("mo49.mis_margin", 63.6, "percent", "MIS Adjusted Operating Margin, 2025 (60.1% in 2024); Adjusted Operating Income $2,746m",
         "Moody's", MCO),
    f10k("mo49.ma", 3.611, "US$ billion", "Moody's Analytics revenue, 2025 (Adjusted Operating Margin 33.1%)", "Moody's", MCO),
    f10k("mo49.issuer", 1, "flag", "'Rating fees paid by debt issuers account for most of the revenue of MIS.'", "Moody's", MCO),
    f10k("ms49.rev", 3.1345, "US$ billion", "operating revenues, 2025; operating income $1,713.6m (a 54.7% margin)", "MSCI", MSCI),
    f10k("ms49.index", 1.7868, "US$ billion", "Index operating revenues, 2025 ($1,596.1m in 2024)", "MSCI", MSCI),
    f10k("ms49.abf", 0.7707, "US$ billion", "Index asset-based fees, 2025 ($657.5m in 2024), from ETFs and other funds linked to MSCI indexes",
         "MSCI", MSCI),
    f10k("ms49.etf", 2340.7, "US$ billion", "assets in ETFs linked to MSCI equity indexes, 31 December 2025 ($1,724.7bn a year earlier; "
         "$2,011.3bn on average over 2025)", "MSCI", MSCI, "2025-12-31"),
    f10k("ms49.etf24", 1724.7, "US$ billion", "assets in ETFs linked to MSCI equity indexes, 31 December 2024", "MSCI", MSCI, "2024-12-31"),
    f10k("ms49.abf24", 0.6575, "US$ billion", "Index asset-based fees, 2024", "MSCI", MSCI, "FY2024"),
    f10k("ms49.bps", 1, "flag", "revenue from ETFs linked to MSCI equity indexes rose 21.5% in 2025, 'primarily driven by increases in average "
         "AUM, partially offset by a decrease in average basis points'", "MSCI", MSCI),
    f10k("ms49.etf_avg24", 1632.9, "US$ billion", "average assets in ETFs linked to MSCI equity indexes, 2024 (year-to-date average to December)",
         "MSCI", MSCI, "FY2024"),
    f10k("ms49.etf_avg", 2011.3, "US$ billion", "average assets in ETFs linked to MSCI equity indexes, 2025", "MSCI", MSCI),

    # bureaus and scores
    r("fc49.rev", 2.5349, "US$ billion", "revenues, fiscal year to 30 September 2026 ($1,990.9m a year earlier); operating income $1,265.7m",
      "Fair Isaac (FICO), Form 10-K for fiscal 2026", FICO, "FY2026 (to 2026-09-30)"),
    r("fc49.scores", 1.6522, "US$ billion", "Scores segment revenues, fiscal 2026 ($1,168.6m in fiscal 2025; $919.7m in fiscal 2024)",
      "Fair Isaac (FICO), Form 10-K for fiscal 2026", FICO, "FY2026 (to 2026-09-30)"),
    r("fc49.b2b", 1.4222, "US$ billion", "business-to-business scores revenue, fiscal 2026 ($948.6m in 2025; $711.8m in 2024), up mainly on "
      "'both a higher unit price and an increase in volume of mortgage origination scores'", "Fair Isaac (FICO), Form 10-K for fiscal "
      "2026", FICO, "FY2026 (to 2026-09-30)"),
    r("fc49.b2b25", 0.9486, "US$ billion", "business-to-business scores revenue, fiscal 2025", "Fair Isaac (FICO), Form 10-K for fiscal 2026",
      FICO, "FY2025 (to 2025-09-30)"),
    r("fc49.b2b24", 0.7118, "US$ billion", "business-to-business scores revenue, fiscal 2024", "Fair Isaac (FICO), Form 10-K for fiscal 2026",
      FICO, "FY2024 (to 2024-09-30)"),
    r("fc49.b2c", 0.2300, "US$ billion", "business-to-consumer scores revenue, fiscal 2026", "Fair Isaac (FICO), Form 10-K for fiscal 2026",
      FICO, "FY2026 (to 2026-09-30)"),
    r("fc49.seg_op", 1.4899, "US$ billion", "Scores segment operating income, fiscal 2026 (90% of the segment's revenue)", "Fair Isaac (FICO), "
      "Form 10-K for fiscal 2026", FICO, "FY2026 (to 2026-09-30)"),
    f10k("ef49.rev", 6.0745, "US$ billion", "operating revenue, 2025; operating income $1,095.2m (an 18.0% margin)", "Equifax", EFX),
    f10k("ef49.fcra", 1, "flag", "'The Fair Credit Reporting Act (FCRA) regulates consumer reporting agencies ... as well as data furnishers "
         "and users of consumer reports such as employers, banks and other companies'", "Equifax", EFX),
    r("fc49.b2c24", 0.2078, "US$ billion", "business-to-consumer scores revenue, fiscal 2024", "Fair Isaac (FICO), Form 10-K for fiscal 2026",
      FICO, "FY2024 (to 2024-09-30)"),
    r("fc49.b2c25", 0.2200, "US$ billion", "business-to-consumer scores revenue, fiscal 2025 ($207.8m in fiscal 2024): 'royalties derived from "
      "scores sold indirectly to consumers through credit reporting agencies'", "Fair Isaac (FICO), Form 10-K for fiscal 2026", FICO,
      "FY2025 (to 2025-09-30)"),
    f10k("tu49.rev", 4.5763, "US$ billion", "revenue, 2025; operating income $857.8m", "TransUnion", TRU),

    # custody and data
    f10k("bk49.auca", 59.3, "US$ trillion", "assets under custody and/or administration, 31 December 2025 ($2.2 trillion under management); "
         "'BNY has been in business since 1784'", "BNY", BK, "2025-12-31"),
    f10k("st49.auca", 53.80, "US$ trillion", "assets under custody and/or administration, 31 December 2025 (up 16% in the year)", "State Street",
         STT, "2025-12-31"),
    f10k("st49.fees", 5.324, "US$ billion", "servicing fees, 2025 ($5,016m in 2024); total revenue $13,944m", "State Street", STT),
    f10k("st49.fees24", 5.016, "US$ billion", "servicing fees, 2024 ($4,922m in 2023)", "State Street", STT, "FY2024"),
    f10k("st49.fees23", 4.922, "US$ billion", "servicing fees, 2023", "State Street", STT, "FY2023"),
    r("fs49.rev", 2.4763, "US$ billion", "revenues, fiscal year to 31 August 2026; organic annual subscription value $2,568.2m; operating margin "
      "28.3% (32.2% a year earlier)", "FactSet, Form 10-K for fiscal 2026", FDS, "FY2026 (to 2026-08-31)"),

    # the crisis record
    fcic("fcic49.aaa", 45000, "securities", "'From 2000 to 2007, Moody's rated nearly 45,000 mortgage-related securities as triple-A. This "
         "compares with six private-sector companies in the United States that carried this coveted rating in early 2010' (p. xxv)"),
    fcic("fcic49.six", 6, "companies", "private-sector companies in the United States rated triple-A in early 2010 (p. xxv)", "2010"),
    fcic("fcic49.perday", 30, "securities a working day", "'In 2006 alone, Moody's put its triple-A stamp of approval on 30 mortgage-related "
         "securities every working day' (p. xxv)", "2006"),
    fcic("fcic49.down06", 83, "percent", "'83% of the mortgage securities rated triple-A that year ultimately were downgraded' (p. xxv); "
         "'Moody's would downgrade 83% of all the 2006 Aaa mortgage-backed securities tranches and all of the Baa tranches' (p. 222)", "2006"),
    fcic("fcic49.junk06", 76, "percent", "of tranches initially rated investment grade (Baa3 or higher), the share of those issued in 2006 "
         "downgraded to junk (p. 223)", "2006"),
    fcic("fcic49.junk07", 89, "percent", "the same for tranches issued in 2007 (p. 223)", "2007"),
    fcic("fcic49.cdo_aaa", 80, "percent", "'more than 80% of Aaa CDO bonds ... were eventually downgraded to junk' (p. 224)"),
    fcic("fcic49.cdo_baa", 90, "percent", "'more than 90% of Baa CDO bonds were eventually downgraded to junk'; by the end of 2008 'more than "
         "90% of all tranches of CDOs had been downgraded' (p. 224)"),

    # the SEC on NRSROs
    ocr("ocr49.big3", 93.38, "percent", "the large NRSROs' (S&P, Moody's, Fitch) share of all ratings outstanding at the end of 2024 (94.15% "
        "a year earlier)"),
    ocr("ocr49.big3_07", 98.8, "percent", "the large NRSROs' share in 2007, 'the year when NRSROs began reporting outstanding ratings'"),
    ocr("ocr49.gov", 76.1, "percent", "government securities' share of all ratings outstanding; the large NRSROs held 98.6% of them"),
    ocr("ocr49.n", 10, "agencies", "NRSROs registered with the Commission at 31 December 2025"),

    # the Works
    wk("wk49.price0", 100, "US$ thousand a year", "the feed's first-year price per customer", 50, 200),
    wk("wk49.alt", 60, "US$ thousand a year", "the cheaper alternative's price", 30, 90),
    wk("wk49.horizon", 3, "years", "years of savings a customer weighs against its one-off cost of switching", 1, 5),
    wk("wk49.switch", 800, "US$ thousand", "median one-off cost of switching (rebuilding workflows, contracts and models)", 300, 1500),
    wk("wk49.sigma", 0.8, "log points", "spread of switching costs across customers", 0.4, 1.2),
    wk("wk49.spill", 0.5, "share", "how much easier switching gets as others leave (1: free once all have left)", 0.0, 0.9),
)


# The landscape abroad, added 2026-12-03: each exchange group's own results, converted at the 2025 average rates in
# rows_p46 (fx46.*) and, for the Hong Kong dollar, the H.10 rate below.
C2 = "2026-12-03"
LSEG = ("https://www.lseg.com/content/dam/lseg/en_us/documents/investor-relations/financial-results/preliminary-results/rns/"
        "lseg-2025-preliminary-results-rns-26feb2026.pdf")
DB1 = ("https://www.deutsche-boerse.com/resource/blob/4887536/a68752b1b7c85f9cf530531c0c221dc4/data/"
       "company-release-q4-2025-en.pdf")
HKEX = "https://www.hkex.com.hk/News/News-Release/2026/2602262news"
JPX = "https://www.jpx.co.jp/english/corporate/investor-relations/ir-library/financial-info/E_ER_JPX_Q4FY2025.pdf"
NSE = "https://archives.nseindia.com/web/pressrelease/2026-05/PR_cc_05052026_20260505191148.pdf"


def w(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P)


add(
    Row("fx49.hkd", 7.7956, "HK$ per US$", "annual average exchange rate, 2025 (FRED series AEXHKUS)", "Federal Reserve, H.10 "
        "foreign exchange rates, annual average, via FRED", "https://fred.stlouisfed.org/series/AEXHKUS", "2025", C2, "official",
        parts=P),
    w("lseg49.income", 8986, "GBP million", "LSEG total income excluding recoveries, 2025 (GBP 9,346m including recoveries)",
      "London Stock Exchange Group, preliminary results for 2025 (26 February 2026)", LSEG, "FY2025"),
    w("lseg49.pbt", 1969, "GBP million", "LSEG reported profit before tax, 2025, after GBP 1,221m of non-underlying amortisation and "
      "impairment, 'largely' of purchased intangible assets (mainly Refinitiv)", "London Stock Exchange Group, preliminary results "
      "for 2025", LSEG, "FY2025"),
    w("lseg49.adj_pbt", 3338, "GBP million", "LSEG adjusted profit before tax, 2025 (excluding non-underlying items)", "London Stock "
      "Exchange Group, preliminary results for 2025", LSEG, "FY2025"),
    w("db49.rev", 6026, "EUR million", "Deutsche Börse Group net revenue, 2025 (EUR 5,189m without the treasury result)", "Deutsche "
      "Börse Group, Q4 and full-year 2025 company release (12 February 2026)", DB1, "FY2025"),
    w("db49.ebt", 2857, "EUR million", "Deutsche Börse Group earnings before tax, 2025 (EBITDA EUR 3,512m)", "Deutsche Börse Group, "
      "Q4 and full-year 2025 company release", DB1, "FY2025"),
    w("hkex49.rev", 29161, "HKD million", "HKEX revenue and other income, 2025 (revenue HK$23,745m plus net investment income and "
      "other income)", "Hong Kong Exchanges and Clearing, consolidated financial statements for 2025 (26 February 2026)", HKEX,
      "FY2025"),
    w("hkex49.pbt", 21158, "HKD million", "HKEX profit before taxation, 2025", "Hong Kong Exchanges and Clearing, consolidated "
      "financial statements for 2025", HKEX, "FY2025"),
    w("jpx49.rev", 198735, "JPY million", "Japan Exchange Group operating revenue, year to 31 March 2026 (up 22.5%)", "Japan Exchange "
      "Group, consolidated financial results for the year ended 31 March 2026 (28 April 2026)", JPX, "FY2026 (to 2026-03-31)"),
    w("jpx49.pbt", 116918, "JPY million", "Japan Exchange Group income before income tax, year to 31 March 2026", "Japan Exchange "
      "Group, consolidated financial results for the year ended 31 March 2026", JPX, "FY2026 (to 2026-03-31)"),
    w("nse49.income", 18713, "INR crore", "National Stock Exchange of India consolidated total income, year to 31 March 2026 "
      "(INR 19,177 crore a year earlier)", "National Stock Exchange of India, press release and investor presentation, Q4 FY2026 "
      "(5 May 2026)", NSE, "FY2026 (to 2026-03-31)"),
    w("nse49.pbt", 13896, "INR crore", "NSE consolidated profit before tax from continuing operations, year to 31 March 2026",
      "National Stock Exchange of India, investor presentation, Q4 FY2026", NSE, "FY2026 (to 2026-03-31)"),
    w("nse49.rank", 1, "rank", "NSE: 'the world's largest derivatives exchange by trading volume (contracts) for calendar year "
      "2025 as per the statistics maintained by Futures Industry Association (FIA)'", "National Stock Exchange of India, press "
      "release, 5 May 2026", NSE, "CY2025"),
)
