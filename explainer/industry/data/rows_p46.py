"""Register rows for Part 46, *Asset Management*.  Checked 2026-11-29.

Vanguard's release on the fiftieth anniversary of its first index fund (31 August 2026) and its own account of fifty years
of indexing; BlackRock's Form 10-K for 2025 and its 10-Q to September 2026; T. Rowe Price's Forms 10-K for 2022 and 2025 and
its 10-Q to September 2026; Charles Schwab's and Morgan Stanley's Forms 10-K for 2025; the Investment Company Institute's
2025 Fact Book; the SEC's Private Funds Statistics from Form PF for the third quarter of 2025; Warren Buffett's letter to
Berkshire Hathaway's shareholders for 2017.  Series are the Filing Room's SEC and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (46,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
BLK = SEC + "2012383/000119312526071966/blk-20251231.htm"
BLKQ = SEC + "2012383/000119312526447043/blk-20260930.htm"
TROW = SEC + "1113169/000162828026008002/trow-20251231.htm"
TROWQ = SEC + "1113169/000111316926000005/trow-20260930.htm"
TROW22 = SEC + "1113169/000111316923000007/trow-20221231.htm"
SCHW = SEC + "316709/000031670926000009/schw-20251231.htm"
MS = SEC + "895421/000089542126000086/ms-20251231.htm"
ICI = "https://www.ici.org/system/files/2025-05/2025-factbook.pdf"
PF = "https://www.sec.gov/files/investment/private-funds-statistics-2025-q3.pdf"
BRK17 = "https://www.berkshirehathaway.com/letters/2017ltr.pdf"
VG = ("https://corporate.vanguard.com/content/corporatesite/us/en/corp/who-we-are/pressroom/"
      "press-release-50th-anniversary-vanguard-500-index-fund-083126.html")
VG50 = "https://corporate.vanguard.com/content/corporatesite/us/en/corp/articles/50-years-50-facts-indexing-since-1976.html"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def blk(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "BlackRock, Form 10-K for 2025", BLK, fact)


def blkq(key, value, unit, definition, fact="2026-09-30"):
    return r(key, value, unit, definition, "BlackRock, Form 10-Q for the quarter to 30 September 2026", BLKQ, fact)


def tr(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "T. Rowe Price Group, Form 10-K for 2025", TROW, fact)


def ici(key, value, unit, definition, fact="year-end 2024"):
    return r(key, value, unit, definition, "Investment Company Institute, 2025 Investment Company Fact Book", ICI, fact, kind="study",
             note="the fund industry's association; compiled from its members' and regulators' data")


def vg(key, value, unit, definition, fact="2026-08-31", url=VG, source="Vanguard, news release of 31 August 2026"):
    return r(key, value, unit, definition, source, url, fact, kind="press", note="the company's own account")


def bf(key, value, unit, definition, fact="2008-2017"):
    return r(key, value, unit, definition, "Berkshire Hathaway, Chairman's letter for 2017", BRK17, fact, kind="official",
             note="the bet's counterparty is named; the five funds of funds never were")


def pf(key, value, unit, definition, fact="2025Q3"):
    return r(key, value, unit, definition, "SEC Division of Investment Management, Private Funds Statistics, third quarter 2025 (Form PF)",
             PF, fact, kind="official")


add(
    # Vanguard and the first index fund
    vg("vg46.launch", 1976, "year", "First Index Investment Trust, the fund that became Vanguard 500 Index Fund, launched on 31 August 1976 "
       "to track the S&P 500"),
    vg("vg46.raised", 11.3, "US$ million", "'The fund raised just $11.3 million at its launch, far short of its $150 million target'"),
    vg("vg46.target", 150, "US$ million", "the fund's target at launch"),
    vg("vg46.grew", 2477941, "US$", "hypothetical value on 31 July 2026 of $10,000 put in the fund's Investor Shares on 31 December 1976"),
    vg("vg46.owned", 1, "flag", "'Vanguard operates under a unique, investor-owned structure where Vanguard fund shareholders own the funds, "
       "which in turn own Vanguard'; founded in 1975"),
    vg("vg46.saved", 570, "US$ billion", "Vanguard's estimate of fees index investing has saved investors since 2000 (active funds' asset-weighted "
       "expense ratio times assets, less index funds')"),
    vg("vg46.er0", 0.43, "percent", "the fund's first annual operating expenses as a share of its average net assets",
       fact="1976-77", url=VG50, source="Vanguard, 50 years, 50 facts: indexing since 1976"),
    vg("vg46.er_etf", 0.03, "percent", "expense ratio of Vanguard 500 Index Fund's ETF Shares (0.04% for its Admiral Shares)",
       fact="2026", url=VG50, source="Vanguard, 50 years, 50 facts: indexing since 1976"),
    vg("vg46.tdf", 96, "percent", "share of defined-contribution retirement plans offering target-date funds, year-end 2024 (Vanguard, How "
       "America Saves 2025)", fact="year-end 2024", url=VG50, source="Vanguard, 50 years, 50 facts: indexing since 1976"),

    # BlackRock, 2025
    blk("bk46.aum25", 14041.518, "US$ billion", "assets under management, 31 December 2025"),
    blk("bk46.aum24", 11551.0, "US$ billion", "assets under management, 31 December 2024"),
    blk("bk46.flows25", 698.261, "US$ billion", "net inflows, 2025"),
    blk("bk46.market25", 1483.629, "US$ billion", "market change in AUM, 2025"),
    blk("bk46.fx25", 220.541, "US$ billion", "foreign-exchange impact on AUM, 2025"),
    blk("bk46.acq25", 120.961, "US$ billion", "AUM acquired, 2025: HPS Investment Partners, a credit manager, in July; ElmTree Funds in September (GIP, the "
        "infrastructure manager, was acquired in October 2024)"),
    blk("bk46.real25", -33.125, "US$ billion", "dispositions and realizations, 2025"),
    blk("bk46.active", 3432.743, "US$ billion", "active AUM, 31 December 2025"),
    blk("bk46.index", 4060.333, "US$ billion", "non-ETF index AUM, 31 December 2025"),
    blk("bk46.etf", 5467.710, "US$ billion", "ETF AUM, 31 December 2025"),
    blk("bk46.cash", 1080.732, "US$ billion", "cash management AUM, 31 December 2025"),
    blk("bk46.f_eq_active", 2.167, "US$ billion", "base fees and securities lending revenue, 2025: active equity"),
    blk("bk46.f_eq_etf", 6.043, "US$ billion", "base fees and securities lending revenue, 2025: equity ETFs"),
    blk("bk46.f_fi_active", 2.018, "US$ billion", "base fees and securities lending revenue, 2025: active fixed income"),
    blk("bk46.f_fi_etf", 1.532, "US$ billion", "base fees and securities lending revenue, 2025: fixed income ETFs"),
    blk("bk46.f_ma", 1.332, "US$ billion", "base fees and securities lending revenue, 2025: active multi-asset"),
    blk("bk46.f_pm", 2.350, "US$ billion", "base fees and securities lending revenue, 2025: private markets"),
    blk("bk46.f_la", 0.669, "US$ billion", "base fees and securities lending revenue, 2025: liquid alternatives"),
    blk("bk46.f_index", 1.321, "US$ billion", "base fees and securities lending revenue, 2025: non-ETF index (equity, fixed income, multi-asset)"),
    blk("bk46.f_other_etf", 0.502, "US$ billion", "base fees and securities lending revenue, 2025: digital asset, commodity and multi-asset ETFs"),
    blk("bk46.f_cash", 1.245, "US$ billion", "base fees and securities lending revenue, 2025: cash management"),
    blk("bk46.base", 19.179, "US$ billion", "total investment advisory, administration fees and securities lending revenue, 2025"),
    blk("bk46.seclend", 0.705, "US$ billion", "securities lending revenue, 2025 ($615m in 2024)"),
    blk("bk46.perf", 1.424, "US$ billion", "investment advisory performance fees, 2025"),
    blk("bk46.tech", 1.981, "US$ billion", "technology services and subscription revenue (Aladdin and others), 2025"),
    blk("bk46.distfees", 1.355, "US$ billion", "distribution fees, 2025"),
    blk("bk46.rev", 24.216, "US$ billion", "total revenue, 2025 ($20,407m in 2024; $17,859m in 2023)"),
    blk("bk46.comp", 8.446, "US$ billion", "employee compensation and benefits, 2025"),
    blk("bk46.distcost", 2.460, "US$ billion", "distribution and servicing costs, 2025"),
    blk("bk46.fundexp", 1.767, "US$ billion", "direct fund expense, 2025"),
    blk("bk46.ga", 2.731, "US$ billion", "general and administration expense, 2025"),
    blk("bk46.expense", 17.171, "US$ billion", "total expense, 2025, including $775m of amortization and impairment and $720m of contingent consideration"),
    blk("bk46.opinc", 7.045, "US$ billion", "operating income, 2025 ($7,574m in 2024)"),
    blk("bk46.margin", 29.1, "percent", "GAAP operating margin, 2025 (37.1% in 2024)"),
    blk("bk46.margin_adj", 44.1, "percent", "operating margin, as adjusted (the company's non-GAAP measure), 2025"),
    blk("bk46.ni", 5.553, "US$ billion", "net income attributable to BlackRock, 2025"),
    blk("bk46.staff", 24900, "people", "approximately 24,900 employees at the end of 2025"),
    blk("bk46.g13", 5, "percent", "'In 2025, the SEC clarified its guidance on when a 5% shareholder's engagement with an issuer could lead to "
        "the shareholder being considered to hold shares with the \"purpose or effect of changing or influencing control of the issuer\"', "
        "and so lose eligibility for the short-form Schedule 13G (risk factors)"),
    blk("bk46.votes", 1, "flag", "'As an asset manager that exercises voting rights on behalf of certain clients, such reform ...' (proxy "
        "voting reform, risk factors)"),
    # BlackRock, to September 2026
    blkq("bq46.aum", 15488.263, "US$ billion", "assets under management, 30 September 2026"),
    blkq("bq46.etf", 6358.457, "US$ billion", "ETF AUM, 30 September 2026"),
    blkq("bq46.index", 4356.747, "US$ billion", "non-ETF index AUM, 30 September 2026"),
    blkq("bq46.active", 3671.914, "US$ billion", "active AUM, 30 September 2026"),
    blkq("bq46.flows_lt", 509.849, "US$ billion", "long-term net inflows, nine months to September 2026", fact="9M2026"),
    blkq("bq46.flows_etf", 444.136, "US$ billion", "ETF net inflows, nine months to September 2026", fact="9M2026"),
    blkq("bq46.flows_index", -83.626, "US$ billion", "non-ETF index net outflows, nine months to September 2026", fact="9M2026"),
    blkq("bq46.flows_active", 149.339, "US$ billion", "active net inflows, nine months to September 2026", fact="9M2026"),
    blkq("bq46.staff", 26000, "people", "approximately 26,000 employees"),

    # T. Rowe Price
    tr("tr46.aum25", 1775.6, "US$ billion", "assets under management, 31 December 2025"),
    tr("tr46.aum24", 1606.6, "US$ billion", "assets under management, 31 December 2024"),
    tr("tr46.aum23", 1444.5, "US$ billion", "assets under management, 31 December 2023"),
    tr("tr46.flows25", -56.9, "US$ billion", "net cash flows, 2025 (equity -$74.9bn)"),
    tr("tr46.flows24", -43.2, "US$ billion", "net cash flows, 2024", fact="FY2024"),
    tr("tr46.flows23", -81.8, "US$ billion", "net cash flows, 2023", fact="FY2023"),
    tr("tr46.market25", 216.7, "US$ billion", "market appreciation and income, net of distributions not reinvested, 2025"),
    tr("tr46.fee25", 39.4, "basis points", "average annualized fee rate earned on AUM, excluding performance fees, 2025 (41.0 in 2024; 41.9 in 2023)"),
    tr("tr46.rev25", 7.3148, "US$ billion", "net revenues, 2025"),
    tr("tr46.opex25", 5.126, "US$ billion", "operating expenses, 2025"),
    tr("tr46.opinc25", 2.1888, "US$ billion", "net operating income, 2025"),
    tr("tr46.staff", 7773, "people", "associates at the end of 2025 (8,158 a year earlier)"),
    tr("tr46.tdf", 561.4, "US$ billion", "target date retirement products' AUM, end-2025: 31.6% of the firm's AUM, with $5.2bn of net inflows"),
    tr("tr46.founded", 1937, "year", "'The late Thomas Rowe Price, Jr., founded our firm in 1937'; first offered to the public in 1986"),
    r("tr46.aum22", 1274.7, "US$ billion", "assets under management, 31 December 2022, down $413.1bn in the year", "T. Rowe Price Group, Form "
      "10-K for 2022", TROW22, "FY2022"),
    r("tr46.market22", -351.4, "US$ billion", "market depreciation and losses, net of distributions not reinvested, 2022", "T. Rowe Price "
      "Group, Form 10-K for 2022", TROW22, "FY2022"),
    r("tr46.flows22", -61.7, "US$ billion", "net cash outflows, 2022", "T. Rowe Price Group, Form 10-K for 2022", TROW22, "FY2022"),
    r("tq46.aum", 1862.7, "US$ billion", "assets under management, 30 September 2026", "T. Rowe Price Group, Form 10-Q for the quarter to 30 "
      "September 2026", TROWQ, "2026-09-30"),
    r("tq46.flows", -48.5, "US$ billion", "net cash outflows, nine months to September 2026 (market appreciation $135.6bn)", "T. Rowe Price "
      "Group, Form 10-Q for the quarter to 30 September 2026", TROWQ, "9M2026"),

    r("bn46.legg", 2020, "year", "'On July 31, 2020, we completed our acquisition of Legg Mason'", "Franklin Resources, Form 10-K for the fiscal "
      "year to 30 September 2020", SEC + "38777/000003877720000203/form10-k93020.htm", "2020-07-31"),

    # Charles Schwab and Morgan Stanley
    r("sw46.assets", 11.90, "US$ trillion", "client assets, 31 December 2025 (up 18%)", "The Charles Schwab Corporation, Form 10-K for 2025",
      SCHW, "2025-12-31"),
    r("sw46.accounts", 38.5, "million", "active brokerage accounts; also 5.7 million workplace plan participant accounts", "The Charles Schwab "
      "Corporation, Form 10-K for 2025", SCHW, "2025-12-31"),
    r("sw46.nna", 519.4, "US$ billion", "core net new assets, 2025 (an annualized organic growth rate of 5.1%)", "The Charles Schwab "
      "Corporation, Form 10-K for 2025", SCHW, "FY2025"),
    r("sw46.nii", 11.750, "US$ billion", "net interest revenue, 2025 (49% of net revenues)", "The Charles Schwab Corporation, Form 10-K for 2025",
      SCHW, "FY2025"),
    r("sw46.amfees", 6.506, "US$ billion", "asset management and administration fees, 2025 (27%): $3,665m from mutual funds, ETFs and "
      "collective trusts, $2,440m from managed investing", "The Charles Schwab Corporation, Form 10-K for 2025", SCHW, "FY2025"),
    r("sw46.trading", 3.921, "US$ billion", "trading revenue, 2025 (17%): $1,930m of order flow revenue, $1,797m of commissions",
      "The Charles Schwab Corporation, Form 10-K for 2025", SCHW, "FY2025"),
    r("ms46.clients", 7381, "US$ billion", "Wealth Management client assets, 31 December 2025 ($6,194bn a year earlier)", "Morgan Stanley, "
      "Form 10-K for 2025", MS, "2025-12-31"),
    r("ms46.feebased", 2753, "US$ billion", "Wealth Management fee-based client assets, 31 December 2025 ($2,347bn a year earlier)",
      "Morgan Stanley, Form 10-K for 2025", MS, "2025-12-31"),
    r("ms46.rev", 31.754, "US$ billion", "Wealth Management net revenues, 2025", "Morgan Stanley, Form 10-K for 2025", MS, "FY2025"),
    r("ms46.am", 18.627, "US$ billion", "Wealth Management asset management revenues, 2025", "Morgan Stanley, Form 10-K for 2025", MS, "FY2025"),
    r("ms46.trans", 4.588, "US$ billion", "Wealth Management transactional revenues, 2025", "Morgan Stanley, Form 10-K for 2025", MS, "FY2025"),
    r("ms46.nii", 7.911, "US$ billion", "Wealth Management net interest, 2025", "Morgan Stanley, Form 10-K for 2025", MS, "FY2025"),
    r("ms46.comp", 16.950, "US$ billion", "Wealth Management compensation and benefits, 2025", "Morgan Stanley, Form 10-K for 2025", MS, "FY2025"),
    r("ms46.pretax", 9.293, "US$ billion", "Wealth Management income before taxes, 2025", "Morgan Stanley, Form 10-K for 2025", MS, "FY2025"),

    # the Investment Company Institute
    ici("ici46.us_mf", 28.5, "US$ trillion", "US mutual funds' total net assets, year-end 2024 (ETFs $10.3tn; all US-registered investment "
        "companies $39.2tn)"),
    ici("ici46.world", 73.9, "US$ trillion", "net assets of regulated open-end funds worldwide, year-end 2024"),
    ici("ici46.er_eq00", 0.99, "percent", "asset-weighted average expense ratio of equity mutual funds, 2000", fact="2000"),
    ici("ici46.er_eq24", 0.40, "percent", "asset-weighted average expense ratio of equity mutual funds, 2024: a 60% decline since 2000"),
    ici("ici46.idx_size", 13.6, "US$ billion", "average size of an index equity mutual fund, year-end 2024"),
    ici("ici46.act_size", 2.5, "US$ billion", "average size of an actively managed equity mutual fund, year-end 2024"),
    ici("ici46.etf_active", 8.3, "percent", "actively managed 1940 Act ETFs' share of ETF total net assets, year-end 2024"),

    # hedge funds: Form PF
    pf("pf46.hf_n", 9940, "funds", "hedge funds reported on Form PF"),
    pf("pf46.hf_gav", 13923, "US$ billion", "hedge funds' gross asset value"),
    pf("pf46.hf_nav", 5860, "US$ billion", "hedge funds' net asset value"),
    pf("pf46.pe_n", 25155, "funds", "private equity funds reported on Form PF (net asset value $7,293bn)"),

    # Buffett's bet
    bf("bf46.index", 125.8, "percent", "final gain of the S&P 500 index fund, 2008-2017 (8.5% a year)"),
    bf("bf46.fees", 2.5, "percent", "'fixed fees averaging a staggering 2 1/2% of assets or so were paid every year by the fund-of-funds' "
       "investors'"),
    bf("bf46.hedge_n", 200, "funds", "the five funds of funds 'owned interests in more than 200 hedge funds'"),
    bf("bf46.date", 2007, "year", "the ten-year bet was made on 19 December 2007", fact="2007-12-19"),
    bf("bf46.prize", 2222279, "US$", "what Girls Inc. of Omaha received in early 2018, rather than the $1 million originally envisaged",
       fact="2018"),

    # the Works
    wk("wk46.aum0", 100, "US$ billion", "the Works' active manager's assets at the start", 10, 1000),
    wk("wk46.fee", 0.60, "percent", "its fee, a share of assets a year", 0.30, 1.00),
    wk("wk46.rival", 0.10, "percent", "the index rival's fee before it halves it to 0.05%", 0.03, 0.20),
    wk("wk46.market", 6.0, "percent a year", "the market's return before fees", 0.0, 10.0),
    wk("wk46.pull", 3.0, "percent a year", "new money a year, as a share of assets, if the fees were equal", 0.0, 8.0),
    wk("wk46.sensitivity", 12.0, "per point", "assets lost a year, in per cent, for each percentage point the fee exceeds the rival's", 2.0, 40.0),
    wk("wk46.fixed", 0.20, "US$ billion", "costs a year that do not scale with assets: portfolio managers, analysts, systems", 0.05, 0.50),
    wk("wk46.variable", 0.15, "percent", "costs per dollar of assets: distribution, administration, custody", 0.05, 0.30),
)


# The managers outside America (checked 2026-12-03), from their own annual reports, converted to dollars at the Federal
# Reserve's H.10 annual average for 2025 (for a fiscal year to March 2026, the calendar year most of it falls in).
C2 = "2026-12-03"
AMUNDI = "https://about.amundi.com/files/nuxeo/dl/8c36b51c-1cc9-4c59-933e-e8931540c334"
UBS4Q = ("https://www.ubs.com/content/dam/assets/cc/investor-relations/quarterlies/2025/4q25/"
         "full-report-ubs-group-consolidated-4q25.pdf")
SDR = "https://mybrand.schroders.com/m/2362b70df2dc8667/original/Annual-Report-FY25-CFO-statement.pdf"
NMR = SEC + "1163653/000119312526277134/d116282d20f.htm"
GF = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0416/2026041600468.pdf"
HDFC = "https://files.hdfcfund.com/s3fs-public/2026-04/Press%20Release%20-%20Q4%20FY26.pdf"


def w(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P)


def fx(key, value, unit, series):
    """The dollar's annual average rate for 2025 (Federal Reserve H.10), shared by Parts 46-50's landscapes."""
    return Row(key, value, unit, f"annual average exchange rate, 2025 (FRED series {series})", "Federal Reserve, H.10 foreign "
               "exchange rates, annual average, via FRED", f"https://fred.stlouisfed.org/series/{series}", "2025", C2,
               "official", parts=(46, 47, 48, 49, 50))


add(
    fx("fx46.eur", 1.1306, "US$ per euro", "AEXUSEU"),
    fx("fx46.gbp", 1.3192, "US$ per pound", "AEXUSUK"),
    fx("fx46.chf", 0.8305, "Swiss francs per US$", "AEXSZUS"),
    fx("fx46.jpy", 149.5686, "yen per US$", "AEXJPUS"),
    fx("fx46.cny", 7.1875, "yuan per US$", "AEXCHUS"),
    fx("fx46.inr", 87.1468, "rupees per US$", "AEXINUS"),
    fx("fx46.krw", 1421.3963, "won per US$", "AEXKOUS"),
    w("am46.rev", 3341.676, "EUR million", "Amundi net revenues, 2025: net revenues from commissions and other client activities "
      "(EUR 3,282.5m), net financial income (92.9m) and other net income (-33.7m); EUR 2,380bn under management at the end of 2025",
      "Amundi, Universal Registration Document 2025, section 6.2.1 (consolidated income statement)", AMUNDI, "FY2025"),
    w("am46.goi", 1446.281, "EUR million", "Amundi gross operating income, 2025 (net revenues less general operating expenses of "
      "EUR 1,895.4m; before cost of risk, associates and a EUR 402m gain on other assets)",
      "Amundi, Universal Registration Document 2025, section 6.2.1 (consolidated income statement)", AMUNDI, "FY2025"),
    w("ubs46.gwm_rev", 25960, "US$ million", "UBS Global Wealth Management total revenues, 2025 (invested assets US$4,753bn at "
      "31 December 2025)", "UBS Group, fourth quarter 2025 report (Global Wealth Management)", UBS4Q, "FY2025"),
    w("ubs46.gwm_pbt", 5207, "US$ million", "UBS Global Wealth Management business division operating profit before tax, 2025, as "
      "reported", "UBS Group, fourth quarter 2025 report (Global Wealth Management)", UBS4Q, "FY2025"),
    w("ubs46.am_rev", 3156, "US$ million", "UBS Asset Management total revenues, 2025; invested assets US$2,098bn, of which "
      "US$1,040bn passive; gross margin on invested assets 16 basis points", "UBS Group, fourth quarter 2025 report (Asset "
      "Management)", UBS4Q, "FY2025"),
    w("ubs46.am_pbt", 719, "US$ million", "UBS Asset Management business division operating profit before tax, 2025, as reported",
      "UBS Group, fourth quarter 2025 report (Asset Management)", UBS4Q, "FY2025"),
    w("sdr46.rev", 2589.8, "GBP million", "Schroders adjusted net operating income, 2025 (net operating revenue GBP 2,504.3m plus "
      "its share of joint ventures' and associates' profits); AUM including joint ventures GBP 823.7bn",
      "Schroders, Annual Report and Accounts 2025, Chief Financial Officer's statement", SDR, "FY2025"),
    w("sdr46.op", 756.6, "GBP million", "Schroders adjusted operating profit, 2025 (adjusted cost-to-income ratio 71%; statutory "
      "profit before tax GBP 673.8m)", "Schroders, Annual Report and Accounts 2025, Chief Financial Officer's statement", SDR,
      "FY2025"),
    w("nmr46.rev", 258516, "JPY million", "Nomura Holdings, Investment Management division net revenue, year to 31 March 2026 "
      "(business revenue JPY 223,699m; investment gains, including on its stake in American Century, JPY 34,817m); "
      "assets under management JPY 136.9 trillion at 31 March 2026", "Nomura Holdings, Form 20-F for the year to 31 March 2026 "
      "(Operating Results of Investment Management)", NMR, "FY2026 (to 2026-03-31)"),
    w("nmr46.pbt", 88297, "JPY million", "Nomura Holdings, Investment Management division income before income taxes, year to 31 "
      "March 2026", "Nomura Holdings, Form 20-F for the year to 31 March 2026 (Operating Results of Investment Management)", NMR,
      "FY2026 (to 2026-03-31)"),
    w("efd46.rev", 13539.0, "CNY million", "E Fund Management total revenue, 2025 (summarised financial information of a material "
      "associate); public funds under management RMB 2,570.54bn at the end of 2025, RMB 1,817.9bn excluding money market funds, "
      "first in China", "GF Securities, 2025 Annual Report (note 24, investments in associates; E Fund is 22.65% owned)", GF,
      "FY2025"),
    w("efd46.profit", 3806.211, "CNY million", "E Fund Management profit for the year, 2025 (after tax; the associate's operating "
      "profit is not disclosed)", "GF Securities, 2025 Annual Report (note 24, investments in associates)", GF, "FY2025"),
    w("hdfc46.rev", 41185, "INR million", "HDFC Asset Management revenue from operations, year to 31 March 2026; quarterly average "
      "AUM INR 9,275bn in January-March 2026, an 11.4% share of India's mutual funds", "HDFC Asset Management Company, press "
      "release of 16 April 2026 (results for the year to 31 March 2026)", HDFC, "FY2026 (to 2026-03-31)", kind="filing"),
    w("hdfc46.op", 32114, "INR million", "HDFC Asset Management operating profit, year to 31 March 2026 (profit before tax, with "
      "other income, INR 37,101m)", "HDFC Asset Management Company, press release of 16 April 2026", HDFC,
      "FY2026 (to 2026-03-31)"),
)
