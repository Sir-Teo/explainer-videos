"""Register rows for Part 44, *Investment Banks and Markets*.  Checked 2026-11-29.

The Goldman Sachs Group's prospectus of 3 May 1999 (Form 424B4), its Forms 10-K for 2007 and 2025 and 10-Q to September
2026; Morgan Stanley's Form 10-K for 2025; Virtu Financial's Form S-1 of March 2014 and 10-K for 2025; the Special
Committee report on Archegos filed by Credit Suisse (Form 6-K, 29 July 2021); the SEC's release on the global research
settlement (28 April 2003); America Online and Time Warner's joint proxy statement (Form S-4/A, May 2000) and AOL Time
Warner's 10-K for 2002; Jay Ritter's IPO statistics.  Series are the Filing Room's SEC and FRED extracts and the tables
in ``tables.py``.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (44,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
GS99 = SEC + "886982/0000950123-99-004070.txt"
GS07 = SEC + "886982/000095012308000857/y46519e10vk.htm"
GS25 = SEC + "886982/000088698226000091/gs-20251231.htm"
GSQ3 = SEC + "886982/000088698226000532/gs-20260930.htm"
MS25 = SEC + "895421/000089542126000086/ms-20251231.htm"
VT14 = SEC + "1592386/000104746914002070/a2218589zs-1.htm"
VT25 = SEC + "1592386/000159238626000009/virt-20251231.htm"
CSR = SEC + "1053092/000137036821000064/a210729-ex992.htm"
CSRS = "Credit Suisse Group Special Committee of the Board of Directors, Report on Archegos Capital Management, 29 July 2021 (Form 6-K)"
SECR = "https://www.sec.gov/news/press/2003-54.htm"
AOLS4 = SEC + "1105705/0000940180-00-000646.txt"
AOL02 = SEC + "1105705/000095014403004064/g81332e10vk.htm"
RIT = "https://site.warrington.ufl.edu/ritter/ipo-data/"
RITS = "Jay R. Ritter, Initial Public Offerings: Underwriting Statistics Through 2025 (Tables 10 and 11), University of Florida"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def gs99(key, value, unit, definition, fact="FY1998"):
    return r(key, value, unit, definition, "The Goldman Sachs Group, prospectus of 3 May 1999 (Form 424B4)", GS99, fact)


def gs07(key, value, unit, definition, fact="FY2007"):
    return r(key, value, unit, definition, "The Goldman Sachs Group, Form 10-K for the year to November 2007", GS07, fact)


def gs(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "The Goldman Sachs Group, Form 10-K for 2025", GS25, fact)


def gsq(key, value, unit, definition, fact="9M 2026"):
    return r(key, value, unit, definition, "The Goldman Sachs Group, Form 10-Q for the quarter to September 2026", GSQ3, fact)


def ms(key, value, unit, definition, fact="FY2025"):
    return r(key, value, unit, definition, "Morgan Stanley, Form 10-K for 2025", MS25, fact)


def cs(key, value, unit, definition, fact):
    return r(key, value, unit, definition, CSRS, CSR, fact, kind="official")


def aol(key, value, unit, definition, fact, url=AOLS4, source="America Online and Time Warner, joint proxy statement-prospectus (Form S-4/A, 19 May 2000)"):
    return r(key, value, unit, definition, source, url, fact)


def aol02(key, value, unit, definition, fact="FY2002"):
    return aol(key, value, unit, definition, fact, AOL02, "AOL Time Warner, Form 10-K for 2002")


add(
    # Goldman Sachs, 1999 prospectus
    gs99("gs44.founded", 1869, "year", "'Goldman Sachs is the successor to a commercial paper business founded in 1869 by Marcus Goldman'"),
    gs99("gs44.ipo_price", 53.00, "US$ a share", "initial public offering price, with total proceeds of $3,657,000,000", fact="1999-05-03"),
    gs99("gs44.ipo_fee", 2.25, "US$ a share", "underwriting discount per share ($155,250,000 in total on the primary shares)", fact="1999-05-03"),
    gs99("gs44.nr98", 8.520, "US$ billion", "total net revenues, fiscal year to November 1998 ($6,129m in 1996, $7,447m in 1997)"),
    gs99("gs44.ib98", 3.368, "US$ billion", "Investment Banking net revenues, fiscal 1998"),
    gs99("gs44.tpi98", 2.379, "US$ billion", "Trading and Principal Investments net revenues, fiscal 1998"),
    gs99("gs44.amss98", 2.773, "US$ billion", "Asset Management and Securities Services net revenues, fiscal 1998"),
    gs99("gs44.pretax98", 2.921, "US$ billion", "pre-tax earnings, fiscal 1998, before any payment to profit participating limited partners"),
    gs99("gs44.assets98", 217.380, "US$ billion", "total assets at the end of fiscal 1998 ($230.6bn at 26 February 1999)"),
    gs99("gs44.capital98", 6.310, "US$ billion", "partners' capital at the end of fiscal 1998"),
    gs99("gs44.roc98", 47, "percent", "pre-tax return on average partners' capital, fiscal 1998 (51% in 1996, 53% in 1997)"),
    gs99("gs44.comp98", 48.8, "percent", "pro forma compensation and benefits, excluding IPO awards ($4,141m), over pro forma net revenues ($8,492m), "
         "fiscal 1998, as if the managing directors who were partners had been paid as employees; this series' ratio"),
    gs99("gs44.ipo_share", 15.2, "percent", "Goldman's share of worldwide initial public offerings, January 1994 to December 1998 (rank 1, $44bn "
         "of volume, 300 offerings), as reported in its prospectus", fact="1994-1998"),
    gs99("gs44.ma_share", 25.3, "percent", "Goldman's share of worldwide mergers and acquisitions, January 1994 to December 1998 (rank 1, "
         "$1,715bn of volume, 1,334 transactions), as reported in its prospectus", fact="1994-1998"),
    gs99("gs44.staff99", 13000, "people", "employees as of 26 February 1999, 36% outside the United States", fact="1999-02-26"),

    # Goldman Sachs, 2007
    gs07("gs44.nr07", 45.987, "US$ billion", "total net revenues, fiscal 2007"),
    gs07("gs44.ib07", 7.555, "US$ billion", "Investment Banking segment net revenues, fiscal 2007"),
    gs07("gs44.comp07", 20.190, "US$ billion", "compensation and benefits, fiscal 2007 (ratio to net revenues 43.9%)"),
    gs07("gs44.staff07", 30522, "people", "employees at year end, 2007"),
    gs07("gs44.lev07", 26.2, "times", "leverage ratio (total assets of $1,119,796m over total shareholders' equity of $42,800m), November 2007"),
    gs07("gs44.roe07", 32.7, "percent", "return on average common shareholders' equity, 2007"),

    r("gs44.bhc", 1, "flag", "'On September 21, 2008, The Goldman Sachs Group, Inc. (Group Inc.) became a bank holding company regulated by "
      "the Board of Governors of the Federal Reserve System'", "The Goldman Sachs Group, Form 10-K for the year to November 2008",
      SEC + "886982/000095012309001278/y74032e10vk.htm", "2008-09-21"),

    # Goldman Sachs, 2025 and 2026
    gs("gs44.adv", 4.726, "US$ billion", "Global Banking & Markets: advisory, 2025 ($3,534m in 2024)"),
    gs("gs44.ecm", 1.784, "US$ billion", "equity underwriting, 2025"),
    gs("gs44.dcm", 2.829, "US$ billion", "debt underwriting, 2025"),
    gs("gs44.ficc_i", 10.271, "US$ billion", "FICC intermediation, 2025"),
    gs("gs44.ficc_f", 4.251, "US$ billion", "FICC financing, 2025"),
    gs("gs44.eq_i", 9.340, "US$ billion", "Equities intermediation, 2025"),
    gs("gs44.eq_f", 7.195, "US$ billion", "Equities financing, 2025 ($5,495m in 2024, $5,060m in 2023)"),
    gs("gs44.gbm_other", 1.057, "US$ billion", "Global Banking & Markets: other, 2025"),
    gs("gs44.awm", 16.679, "US$ billion", "Asset & Wealth Management net revenues, 2025"),
    gs("gs44.ps", 0.151, "US$ billion", "Platform Solutions net revenues, 2025 ($2,129m in 2024)"),
    gs("gs44.nr25", 58.283, "US$ billion", "total net revenues, 2025 ($53,512m in 2024)"),
    gs("gs44.comp25", 18.906, "US$ billion", "compensation and benefits, 2025"),
    gs("gs44.staff25", 47400, "people", "headcount at the end of 2025"),
    gs("gs44.roe25", 15.0, "percent", "return on average common shareholders' equity, 2025 (12.7% in 2024)"),
    gs("gs44.gbm_roe", 16.4, "percent", "Global Banking & Markets: return on average common equity, 2025"),
    gs("gs44.lev25", 14.5, "times", "leverage ratio (total assets of $1,809,320m over total shareholders' equity of $124,972m), December 2025"),
    gs("gs44.var", 90, "US$ million", "average daily VaR (95% confidence, one day), 2025 ($92m in 2024)"),
    gs("gs44.var_exc", 0, "days", "'Net losses incurred on a single day for such positions did not exceed our 95% one-day VaR ... during 2025'; "
       "positional losses exceeded the 99% regulatory VaR on three occasions"),
    gsq("gs44.ib9m26", 9.459, "US$ billion", "investment banking fees, first nine months of 2026 ($6,762m a year before)"),
    gsq("gs44.ib9m25", 6.762, "US$ billion", "investment banking fees, first nine months of 2025"),
    gsq("gs44.ibq3", 3.224, "US$ billion", "investment banking fees, third quarter of 2026 ($2,657m a year before)", fact="Q3 2026"),
    gsq("gs44.backlog", 1, "flag", "'As of September 2026, our Investment banking fees backlog decreased compared with June 2026, primarily "
        "reflecting lower estimated net revenues from potential advisory transactions'", fact="2026-09-30"),
    gsq("gs44.eqf9m26", 9.232, "US$ billion", "Equities financing, first nine months of 2026 ($5,067m a year before)"),
    gsq("gs44.eqf9m25", 5.067, "US$ billion", "Equities financing, first nine months of 2025"),
    gsq("gs44.roe9m26", 20.7, "percent", "return on average common equity, first nine months of 2026 (14.6% a year before)"),

    # Morgan Stanley
    ms("ms44.adv", 2.888, "US$ billion", "Institutional Securities: advisory, 2025"),
    ms("ms44.ecm", 1.965, "US$ billion", "Institutional Securities: equity underwriting, 2025"),
    ms("ms44.dcm", 2.766, "US$ billion", "Institutional Securities: fixed income underwriting, 2025"),
    ms("ms44.eq", 15.631, "US$ billion", "Institutional Securities: equity (sales and trading), 2025"),
    ms("ms44.fi", 8.716, "US$ billion", "Institutional Securities: fixed income (sales and trading), 2025"),
    ms("ms44.isg", 33.080, "US$ billion", "Institutional Securities net revenues, 2025"),
    ms("ms44.wm", 31.754, "US$ billion", "Wealth Management net revenues, 2025"),
    ms("ms44.nr", 70.645, "US$ billion", "net revenues, 2025"),
    ms("ms44.comp", 29.216, "US$ billion", "compensation expense, 2025"),
    ms("ms44.roe", 16.6, "percent", "return on average common equity, 2025"),
    ms("ms44.staff", 83, "thousand people", "worldwide employees at the end of 2025"),

    # Virtu
    r("vt44.days", 1238, "trading days", "'we had only one losing trading day during the period depicted, a total of 1,238 trading days' "
      "(1 January 2009 to 31 December 2013)", "Virtu Financial, registration statement (Form S-1, 10 March 2014)", VT14, "2009-2013"),
    r("vt44.losing", 1, "days", "losing trading days from 2009 to 2013", "Virtu Financial, registration statement (Form S-1, 10 March 2014)",
      VT14, "2009-2013"),
    r("vt44.rev25", 3.632, "US$ billion", "total revenues, 2025 ($2,877m in 2024)", "Virtu Financial, Form 10-K for 2025", VT25, "FY2025"),
    r("vt44.ni25", 0.912, "US$ billion", "net income, 2025", "Virtu Financial, Form 10-K for 2025", VT25, "FY2025"),
    r("vt44.staff", 1027, "people", "'approximately 1,027 employees, located in thirteen countries' as of 13 February 2026",
      "Virtu Financial, Form 10-K for 2025", VT25, "2026-02-13"),

    # Ritter
    r("ri44.mid_seven", 93.3, "percent", "share of the 1,141 IPOs of 2001-2025 raising $30-160 million (2025 dollars) with a gross spread "
      "of exactly 7%", RITS, RIT, "2001-2025", kind="study"),
    r("ri44.big_seven", 45.1, "percent", "share of the 1,460 IPOs of 2001-2025 raising over $160 million with a gross spread of exactly 7% "
      "(54.4% below 7%)", RITS, RIT, "2001-2025", kind="study"),
    r("ri44.visa", 2.8, "percent", "gross spread on Visa's $17.9 billion IPO, 2008", RITS, RIT, "2008", kind="study"),
    r("ri44.gm", 0.75, "percent", "gross spread on General Motors' $15.8 billion IPO, 2010", RITS, RIT, "2010", kind="study"),
    r("ri44.fb", 1.1, "percent", "gross spread on Facebook's $16 billion IPO, 2012", RITS, RIT, "2012", kind="study"),
    r("ri44.uber", 1.3, "percent", "gross spread on Uber Technologies' $8.1 billion IPO, 2019", RITS, RIT, "2019", kind="study"),
    r("ri44.total_left", 250.1, "US$ billion", "money left on the table by American IPOs, 1980-2025, on aggregate proceeds of $1,200bn",
      "Jay R. Ritter, Initial Public Offerings: Updated Statistics (Table 1, 13 July 2026)", RIT, "1980-2025", kind="study"),

    # Archegos
    cs("cs44.loss", 5.5, "US$ billion", "'Credit Suisse (“CS”) incurred approximately $5.5 billion in losses following the March 2021 default "
       "of Archegos Capital Management'", "2021-03"),
    cs("cs44.gross", 120, "US$ billion", "'Archegos informed its brokers that it had $120 billion in gross exposure and just $9-$10 billion in "
       "remaining equity'", "2021-03-25"),
    cs("cs44.equity", 10, "US$ billion", "Archegos's remaining equity as it told its prime brokers on 25 March 2021 ('$9-$10 billion')",
       "2021-03-25"),
    cs("cs44.limit", 20, "US$ million", "Archegos's potential exposure limit at Credit Suisse ('more than ten times its $20 million limit' by "
       "April 2020)", "2020"),
    cs("cs44.pe", 530, "US$ million", "Archegos's potential exposure at Credit Suisse by August 2020 ('just under $530 million (against a $20 "
       "million limit)')", "2020-08"),
    cs("cs44.rev20", 16, "US$ million", "'Archegos contributed approximately $16 million in revenues to CS in 2020'", "2020"),
    cs("cs44.brokers", 6, "firms", "Archegos's other prime brokers named in the report: Morgan Stanley, Jefferies, Nomura, Wells Fargo, Deutsche "
       "Bank and UBS", "2021"),

    # the 2003 research settlement
    r("se44.firms", 10, "firms", "'enforcement actions against ten of the nation's top investment firms', 28 April 2003", "U.S. Securities and "
      "Exchange Commission, press release 2003-54", SECR, "2003-04-28", kind="official"),
    r("se44.rules", 1, "flag", "the firms must 'sever the links between research and investment banking, including prohibiting analysts from "
      "receiving compensation for investment banking activities', and make independent research available to investors",
      "U.S. Securities and Exchange Commission, press release 2003-54", SECR, "2003-04-28", kind="official"),
    r("se44.total", 1.4, "US$ billion", "'The total of all payments is roughly $1.4 billion'", "U.S. Securities and Exchange Commission, press "
      "release 2003-54", SECR, "2003-04-28", kind="official"),
    r("se44.penalties", 875, "US$ million", "penalties and disgorgement ($387.5 million of disgorgement and $487.5 million of penalties)",
      "U.S. Securities and Exchange Commission, press release 2003-54", SECR, "2003-04-28", kind="official"),
    r("se44.research", 432.5, "US$ million", "payments 'to fund independent research'", "U.S. Securities and Exchange Commission, press release "
      "2003-54", SECR, "2003-04-28", kind="official"),
    r("se44.education", 80, "US$ million", "payments from seven of the firms to 'fund and promote investor education'", "U.S. Securities and "
      "Exchange Commission, press release 2003-54", SECR, "2003-04-28", kind="official"),

    # AOL and Time Warner
    aol("aol44.synergy", 1.0, "US$ billion", "'management estimated ... that total EBITDA synergies would be approximately $1 billion in the "
        "first full year of operations'", "2000-05"),
    aol("aol44.rev_proj", 40, "US$ billion", "'the combined company will have a revenue base in excess of $40 billion ... in the first full "
        "year'", "2000-05"),
    aol("aol44.ebitda_proj", 11, "US$ billion", "'and EBITDA of approximately $11 billion, including synergies, in the first full year'",
        "2000-05"),
    aol("aol44.ssb_fee", 60, "US$ million", "America Online's fee to Salomon Smith Barney: $5 million on signing, $7.5 million on shareholder "
        "approval and $47.5 million on completion of the merger", "2000-01-09"),
    aol("aol44.ssb_done", 47.5, "US$ million", "the part of Salomon Smith Barney's fee payable only on completion", "2000-01-09"),
    aol("aol44.ms_fee", 60, "US$ million", "Time Warner's fee to Morgan Stanley: $12.5 million on signing and $47.5 million on completion, plus "
        "a contingent amount not to exceed $15 million", "2000"),
    aol02("aol44.closed", 1, "flag", "the merger of America Online and Time Warner 'was consummated on January 11, 2001'", fact="2001-01-11"),
    aol02("aol44.rev01", 37.166, "US$ billion", "total revenues, 2001 (as restated in the 2002 report)", fact="FY2001"),
    aol02("aol44.ebitda01", 9.054, "US$ billion", "total EBITDA, 2001", fact="FY2001"),
    aol02("aol44.rev02", 40.961, "US$ billion", "total revenues, 2002"),
    aol02("aol44.ebitda02", 8.722, "US$ billion", "total EBITDA, 2002"),
    aol02("aol44.loss02", 98.696, "US$ billion", "'AOL Time Warner had a net loss of $98.696 billion in 2002'"),
    aol02("aol44.cum", 54.235, "US$ billion", "charge for the cumulative effect of an accounting change (goodwill), 2002"),
    aol02("aol44.impair", 45.538, "US$ billion", "impairment of goodwill and other intangible assets, 2002"),

    # the Works
    wk("wk44.value", 500, "US$ million", "size of the block the client wants to sell", 100, 2000),
    wk("wk44.days_volume", 3.0, "days", "the block's size in days of the stock's average trading volume", 1.0, 10.0),
    wk("wk44.sigma", 0.02, "a day", "daily volatility of the stock", 0.01, 0.04),
    wk("wk44.rival", 0.03, "share", "the best rival's discount, on average (standard deviation one point)", 0.015, 0.05),
    wk("wk44.informed", 0.30, "share", "chance the seller knows bad news not yet in the price", 0.1, 0.5),
    wk("wk44.news", 0.04, "share", "how far the price falls over five days when the seller knew", 0.02, 0.08),
    wk("wk44.impact", 0.02, "per unit of participation", "price pushed down by selling, per share of each day's volume sold", 0.01, 0.04),
    wk("wk44.participation", 0.20, "share", "share of each day's volume the dealer sells while unwinding", 0.05, 1.0),
)

# The wider landscape (checked 2026-12-03): CITIC Securities' 2025 annual results, filed with the Hong Kong exchange.
C2 = "2026-12-03"
CITIC = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0326/2026032601930.pdf"
CITICS = "CITIC Securities Company Limited, Annual Results Announcement for the year ended 31 December 2025 (HKEX, 26 March 2026)"


def r2(key, value, unit, definition, fact, note=""):
    return Row(key, value, unit, definition, CITICS, CITIC, fact, C2, "filing", note=note, parts=P)


add(
    r2("ct44.total25", 104.681538, "RMB billion", "total revenue and other income, 2025 (consolidated statement of profit or loss, p. 142)",
       "FY2025"),
    r2("ct44.total24", 85.890252, "RMB billion", "total revenue and other income, 2024 as restated (p. 142)", "FY2024"),
    r2("ct44.interest25", 18.605086, "RMB billion", "interest expenses, 2025 (p. 142)", "FY2025"),
    r2("ct44.interest24", 18.8577, "RMB billion", "interest expenses, 2024 (p. 142)", "FY2024"),
    r2("ct44.staff25", 21.776954, "RMB billion", "staff costs, 2025 (p. 142)", "FY2025"),
    r2("ct44.pbt25", 39.822903, "RMB billion", "profit before income tax, 2025 (p. 142)", "FY2025"),
    r2("ct44.pbt24", 28.418475, "RMB billion", "profit before income tax, 2024 (p. 142)", "FY2024"),
    r2("ct44.fees25", 46.493527, "RMB billion", "fee and commission income, 2025 (p. 142)", "FY2025"),
    r2("ct44.rank", 1, "flag", "the company 'has ranked first in the industry in terms of operating income and net profit for many "
       "consecutive years' (p. 33)", "FY2025", note="the company's own description of its rank among China's securities firms"),
    r2("ct44.volume", 69.77, "percent", "rise in the average daily trading volume of equity funds in China's securities market, 2025 on "
       "2024 (RMB2.05 trillion a day; p. 25)", "FY2025", note="as the company's results describe the market"),
)
