"""Register rows for Part 62, *The Analyst*.  Checked 2026-12-02.

The Home Depot's Forms 10-K for fiscal 2024 and 2025 and its earnings releases of 21 February 2023, 20 February 2024,
25 February 2025, 24 February 2026 and 17 November 2026 (exhibits 99.1 to its Forms 8-K); the SEC's press releases on the
2003 research settlement (2003-54), on Raj Rajaratnam (2011-233), on CR Intrinsic and Mathew Martoma (2012-237) and on
Nikola and Trevor Milton (2021-141, 2021-267), its litigation release on Merrill Lynch and Henry Blodget (LR-18115) and
its complaint against Milton; Regulation FD (17 CFR 243.100, release 33-7881); the Supreme Court's opinions in Dirks v.
SEC (1983) and Salman v. United States (2016); Nikola's Form 10-K for 2022 and Form 8-K of 19 February 2025; Hindenburg
Research's report of 10 September 2020; the abstracts of Michaely and Womack (1999) and Hong and Kubik (2003); and the
arXiv record of Kim, Muhn and Nikolaev's working paper.  Quarterly sales are the Filing Room's ``sec_analyst``, the
public series ``fred_analyst``, the occupations ``bls_analysts``; Home Depot's transactions and ticket by year are in
``tables.py`` (``hd.*``).
"""

from explainer.industry.register import Row, add

C = "2026-12-02"
P = (62,)
EDGAR = "https://www.sec.gov/Archives/edgar/data/"
K25 = EDGAR + "354950/000162828026019436/hd-20260201.htm"
K25_S = "The Home Depot, Form 10-K for fiscal 2025"
K24 = EDGAR + "354950/000035495025000085/hd-20250202.htm"
K24_S = "The Home Depot, Form 10-K for fiscal 2024"
G23 = EDGAR + "354950/000035495023000025/hd_ex991x1292023xactive.htm"
G23_S = "The Home Depot, earnings release of 21 February 2023 (exhibit 99.1 to Form 8-K)"
G24 = EDGAR + "354950/000035495024000031/hd_exhibit991x1282024.htm"
G24_S = "The Home Depot, earnings release of 20 February 2024 (exhibit 99.1 to Form 8-K)"
G25 = EDGAR + "354950/000035495025000030/hd_exhibit991x02022025.htm"
G25_S = "The Home Depot, earnings release of 25 February 2025 (exhibit 99.1 to Form 8-K)"
G26 = EDGAR + "354950/000035495026000026/hd_exhibit991x02012026.htm"
G26_S = "The Home Depot, earnings release of 24 February 2026 (exhibit 99.1 to Form 8-K)"
R326 = EDGAR + "354950/000035495026000184/hd_exhibit991x11012026.htm"
R326_S = "The Home Depot, earnings release of 17 November 2026 (exhibit 99.1 to Form 8-K)"
GS = "https://www.sec.gov/news/press/2003-54.htm"
GS_S = "SEC press release 2003-54, 28 April 2003"
LR = "https://www.sec.gov/litigation/litreleases/lr18115.htm"
LR_S = "SEC Litigation Release No. 18115, 28 April 2003 (SEC v. Merrill Lynch; SEC v. Blodget)"
RAJ = "https://www.sec.gov/news/press/2011/2011-233.htm"
RAJ_S = "SEC press release 2011-233, 8 November 2011"
MART = "https://www.sec.gov/news/press-release/2012-2012-237htm"
MART_S = "SEC press release 2012-237, 20 November 2012"
FD = "https://www.ecfr.gov/current/title-17/chapter-II/part-243/section-243.100"
FD_S = "Regulation FD, 17 CFR 243.100 (release 33-7881, issued 15 August 2000, effective 23 October 2000)"
DIRKS = "https://tile.loc.gov/storage-services/service/ll/usrep/usrep463/usrep463646/usrep463646.pdf"
DIRKS_S = "Dirks v. SEC, 463 U.S. 646 (1983), United States Reports"
SALMAN = "https://www.supremecourt.gov/opinions/16pdf/15-628_m6ho.pdf"
SALMAN_S = "Salman v. United States, 580 U.S. 39 (2016), slip opinion"
NIK = "https://www.sec.gov/news/press-release/2021-267"
NIK_S = "SEC press release 2021-267, 21 December 2021"
MIL = "https://www.sec.gov/news/press-release/2021-141"
MIL_S = "SEC press release 2021-141, 29 July 2021"
MILC = "https://www.sec.gov/litigation/complaints/2021/comp-pr2021-141.pdf"
MILC_S = "SEC v. Milton, complaint, 1:21-cv-6445 (S.D.N.Y., 29 July 2021), paragraphs 59-64"
NK22 = EDGAR + "1731289/000173128923000013/nkla-20221231.htm"
NK22_S = "Nikola Corporation, Form 10-K for 2022 (legal proceedings)"
NK25 = EDGAR + "1731289/000173128925000004/nkla-20250218.htm"
NK25_S = "Nikola Corporation, Form 8-K of 19 February 2025, item 1.03"
HIND = "https://hindenburgresearch.com/nikola/"
HIND_S = "Hindenburg Research, 'Nikola: How to Parlay An Ocean of Lies Into a Partnership With the Largest Auto OEM in America', 10 September 2020"
MW = "https://ideas.repec.org/a/oup/rfinst/v12y1999i4p653-86.html"
MW_S = "Michaely and Womack, 'Conflict of Interest and the Credibility of Underwriter Analyst Recommendations', Review of Financial Studies (1999), abstract"
HK = "https://ideas.repec.org/a/bla/jfinan/v58y2003i1p313-351.html"
HK_S = "Hong and Kubik, 'Analyzing the Analysts: Career Concerns and Biased Earnings Forecasts', Journal of Finance (2003), abstract"
KMN = "https://arxiv.org/abs/2407.17866"
KMN_S = "Kim, Muhn and Nikolaev, 'Financial Statement Analysis with Large Language Models', arXiv:2407.17866, record and submission history"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # The Home Depot's year
    r("hd62.sales25", 164.7, "billion dollars", "net sales in fiscal 2025 (52 weeks to 1 February 2026), up 3.2%",
      K25_S, K25, "2025"),
    r("hd62.sales24", 159.5, "billion dollars", "net sales in fiscal 2024 (53 weeks), up 4.5%", K24_S, K24, "2024"),
    r("hd62.week53", 2.5, "billion dollars", "'The 53rd week in fiscal 2024 added approximately $2.5 billion of net "
      "sales'", K24_S, K24, "2024"),
    r("hd62.srs24", 6.4, "billion dollars", "net sales contributed by SRS, acquired on 18 June 2024, in fiscal 2024",
      K24_S, K24, "2024"),
    r("hd62.acq25", 6.3, "billion dollars", "incremental net sales in fiscal 2025 from SRS and GMS (acquired 4 September "
      "2025), 'in aggregate'", K25_S, K25, "2025"),
    r("hd62.gms", 5.5, "billion dollars", "aggregate cash consideration for GMS, 'including the repayment of certain of "
      "GMS's outstanding debt'", K25_S, K25, "2025-09-04"),
    r("hd62.stores25", 2359, "stores", "retail stores at the end of fiscal 2025, besides over 1,250 SRS locations", G26_S,
      G26, "2026-02-01"),
    # its guidance, and what happened
    r("hd62.g23", 0.0, "percent", "fiscal 2023 guidance: 'Sales growth and comparable sales growth to be approximately "
      "flat compared to fiscal 2022'", G23_S, G23, "2023-02-21"),
    r("hd62.a23", -3.0, "percent", "fiscal 2023 sales: $152.7 billion, 'a decrease of 3.0%'", G24_S, G24, "2023"),
    r("hd62.g24", 1.0, "percent", "fiscal 2024 guidance: 'Total sales growth of approximately 1.0% including the 53rd "
      "week'", G24_S, G24, "2024-02-20"),
    r("hd62.a24", 4.5, "percent", "fiscal 2024 net sales growth, 'primarily driven by SRS' (not in the guidance)", K24_S,
      K24, "2024"),
    r("hd62.g25", 2.8, "percent", "fiscal 2025 guidance: 'Total sales growth of approximately 2.8%'", G25_S, G25,
      "2025-02-25"),
    r("hd62.a25", 3.2, "percent", "fiscal 2025 net sales growth", K25_S, K25, "2025"),
    r("hd62.g26_lo", 2.5, "percent", "fiscal 2026 guidance, low end: 'Total sales growth of approximately 2.5% to 4.5%'",
      G26_S, G26, "2026-02-24"),
    r("hd62.g26_hi", 4.5, "percent", "fiscal 2026 guidance, high end", G26_S, G26, "2026-02-24"),
    r("hd62.g26_nov", 4.5, "percent", "fiscal 2026 guidance as updated on 17 November 2026: 'Total sales growth of "
      "approximately 4.5%'", R326_S, R326, "2026-11-17"),
    r("hd62.comp23", -3.2, "percent", "comparable sales growth, fiscal 2023 (total sales -3.0%)", G24_S, G24, "2023"),
    r("hd62.comp24", -1.8, "percent", "comparable sales growth, fiscal 2024 (total sales +4.5%)", G25_S, G25, "2024"),
    r("hd62.comp25", 0.3, "percent", "comparable sales growth, fiscal 2025 (total sales +3.2%)", G26_S, G26, "2025"),
    r("hd62.comp_def", 52, "weeks", "comparable sales include locations 'open greater than 52 weeks'; 'Acquisitions are "
      "typically included in comparable sales after they have been owned for more than 52 weeks'; 'The method of "
      "calculating comparable sales varies across the retail industry'", K25_S, K25, "2026-02-01"),
    r("hd62.comp_q3", 2.2, "percent", "comparable sales growth in the third quarter of fiscal 2026 (net sales $43.4 "
      "billion, up 4.9%)", R326_S, R326, "2026-11-01"),

    # the 2003 research settlement and Merrill Lynch
    r("gs62.total", 1.4, "billion dollars", "'The total of all payments is roughly $1.4 billion' by ten firms",
      GS_S, GS, "2003-04-28", kind="official"),
    r("gs62.penalties", 875, "million dollars", "penalties and disgorgement ($487.5 million and $387.5 million)", GS_S,
      GS, "2003-04-28", kind="official"),
    r("gs62.research", 432.5, "million dollars", "payments 'to fund independent research'", GS_S, GS, "2003-04-28",
      kind="official"),
    r("gs62.education", 80, "million dollars", "payments from seven of the firms for investor education", GS_S, GS,
      "2003-04-28", kind="official"),
    r("gs62.firms", 10, "firms", "Bear Stearns, CSFB, Goldman Sachs, Lehman, J.P. Morgan, Merrill Lynch, Morgan Stanley, "
      "Salomon Smith Barney, UBS Warburg, Piper Jaffray; required to separate research from investment banking", GS_S,
      GS, "2003-04-28", kind="official"),
    r("gs62.reforms", 2003, "year", "the settlement's reforms: firms must 'physically separate their research and investment "
      "banking departments'; analysts' compensation 'may not be based, directly or indirectly, on investment banking "
      "revenues'; analysts may not take part in investment banking 'pitches' and 'roadshows'", GS_S, GS, "2003-04-28",
      kind="official"),
    r("lr62.blodget", 4, "million dollars", "Henry Blodget's settlement: $2 million penalty and $2 million disgorgement, "
      "and a bar from the industry; of GoTo.com he e-mailed 'nothin' was interesting 'except banking fees', and of "
      "Internet Capital Group, two weeks after a favourable rating, 'This has been a disaster'", LR_S, LR, "2003-04-28",
      kind="official"),
    r("lr62.window", 1999, "year", "the Commission's complaint covers July 1999 to June 2001, when Merrill Lynch's analysts "
      "'were subject to inappropriate influence by investment banking'", LR_S, LR, "1999-07", kind="official"),

    # the law
    r("dirks62.year", 1983, "year", "Dirks v. SEC, decided 1 July 1983: an analyst who exposed the Equity Funding fraud "
      "had not broken the law, because the insiders who told him sought no personal benefit; the Court quoted the SEC: "
      "the value of analysts' efforts 'to ferret out and analyze information' 'cannot be gainsaid'", DIRKS_S, DIRKS,
      "1983-07-01", kind="official"),
    r("fd62.year", 2000, "year", "Regulation FD: an issuer that discloses material nonpublic information to a broker, "
      "adviser or investor must make it public 'Simultaneously, in the case of an intentional disclosure; and ... "
      "Promptly' otherwise; effective 23 October 2000", FD_S, FD, "2000-10-23", kind="official"),
    r("raj62.years", 11, "years", "Raj Rajaratnam's prison sentence; convicted 11 May 2011 on all 14 counts", RAJ_S, RAJ,
      "2011", kind="official"),
    r("raj62.penalty", 92.8, "million dollars", "the SEC's civil penalty against Rajaratnam, 'the largest penalty ever "
      "assessed against an individual in an SEC insider trading case'", RAJ_S, RAJ, "2011-11-08", kind="official"),
    r("raj62.gains", 90, "million dollars", "insider trading alleged by the SEC in the wider Galleon probe: 'more than "
      "$90 million in illicit profits or losses avoided', in more than 15 companies, against 29 people and firms", RAJ_S,
      RAJ, "2011-11-08", kind="official"),
    r("mart62.gains", 276, "million dollars", "the CR Intrinsic scheme: a doctor who 'moonlighted as a medical consultant' "
      "for an expert network firm tipped Mathew Martoma about a drug trial; 'the largest insider trading case ever "
      "charged by the SEC'", MART_S, MART, "2012-11-20", kind="official"),
    r("mart62.sold", 960, "million dollars", "Elan and Wyeth securities the hedge funds sold 'in just over a week', about "
      "two weeks before the results were public in July 2008", MART_S, MART, "2008-07", kind="official"),
    r("salman62.year", 2016, "year", "Salman v. United States, decided 6 December 2016: a tip to a relative or friend "
      "can be a personal benefit, so the tippee who trades is liable", SALMAN_S, SALMAN, "2016-12-06", kind="official"),

    # incentives: studies
    r("mw62.year", 1999, "year", "'stocks that underwriter analysts recommend perform more poorly than 'buy' "
      "recommendations by unaffiliated brokers'; 'the market does not recognize the full extent of this bias'", MW_S, MW,
      "1999", kind="study"),
    r("hk62.year", 2003, "year", "'Controlling for accuracy, analysts who are optimistic relative to the consensus are "
      "more likely to experience favorable job separations'; 'Brokerage houses apparently reward optimistic analysts "
      "who promote stocks'", HK_S, HK, "2003", kind="study"),

    # scoring
    r("brier62.year", 1950, "year", "the Brier score: the mean squared difference between forecast probabilities and "
      "outcomes (1 or 0); G. W. Brier, 'Verification of forecasts expressed in terms of probability', Monthly Weather "
      "Review 78(1), 1-3", "Brier (1950), Monthly Weather Review", "https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2",
      "1950", kind="study"),

    # language models
    r("kmn62.v1", 2024, "year", "first version posted 25 July 2024: an LLM given anonymous financial statements "
      "'outperforms financial analysts in its ability to predict earnings changes directionally'", KMN_S, KMN,
      "2024-07-25", kind="study"),
    r("kmn62.v2", 2024, "year", "second version posted 10 November 2024", KMN_S, KMN, "2024-11-10", kind="study"),
    r("kmn62.withdrawn", 2025, "year", "withdrawn on 20 February 2025: 'A co-author identified inconsistencies in the data "
      "and analyses while attempting to replicate past analyses'", KMN_S, KMN, "2025-02-20", kind="study"),

    # Called it?: Nikola
    r("hind62.date", 2020, "year", "Hindenburg Research's report of 10 September 2020, written with a short position in "
      "Nikola: 'Nikola had the truck towed to the top of a hill on a remote stretch of road and simply filmed it rolling "
      "down the hill'", HIND_S, HIND, "2020-09-10", kind="press",
      note="the short seller's own report, which disclosed its short position; its claim about the video is confirmed "
           "by the SEC's complaint against Milton"),
    r("milc62.rolls", 3, "times", "the SEC's complaint: the Nikola One 'was towed to the top of an inclined stretch of "
      "road and then filmed rolling down the incline. This towing-and-rolling process was repeated three times'", MILC_S,
      MILC, "2018-01", kind="official"),
    r("mil62.raised", 1, "billion dollars", "Milton 'helped Nikola raise more than $1 billion in private offerings' before "
      "it went public through a SPAC", MIL_S, MIL, "2021-07-29", kind="official"),
    r("nik62.penalty", 125, "million dollars", "Nikola's settlement of fraud charges with the SEC", NIK_S, NIK,
      "2021-12-21", kind="official"),
    r("nik62.verdict", 2022, "year", "'On October 14, 2022, a Federal District Court jury for the Southern District of New "
      "York found Mr. Milton guilty on one count of securities fraud and two counts of wire fraud'", NK22_S, NK22,
      "2022-10-14"),
    r("nik62.ch11", 2025, "year", "Nikola and its subsidiaries filed for chapter 11 on 19 February 2025 and sought a "
      "sale of their assets", NK25_S, NK25, "2025-02-19"),

    # the company model's fiscal 2026 scenarios (this series' assumptions)
    wk("wk62.tx", -0.5, "percent", "growth in customer transactions, fiscal 2026, base case", -2.0, 1.0),
    wk("wk62.tx_lo", -2.0, "percent", "growth in customer transactions, bear case", -3.0, -1.0),
    wk("wk62.tx_hi", 1.0, "percent", "growth in customer transactions, bull case", 0.0, 2.0),
    wk("wk62.tk", 2.0, "percent", "growth in the average ticket, base case", 1.0, 3.0),
    wk("wk62.tk_lo", 1.0, "percent", "growth in the average ticket, bear case", 0.0, 2.0),
    wk("wk62.tk_hi", 3.0, "percent", "growth in the average ticket, bull case", 2.0, 4.0),
    wk("wk62.other", 25.0, "percent", "growth in sales outside the stores' transactions (HD Supply, SRS and a first full "
       "year of GMS), base case", 15.0, 30.0),
    wk("wk62.other_lo", 15.0, "percent", "the same, bear case", 10.0, 20.0),
    wk("wk62.other_hi", 30.0, "percent", "the same, bull case", 25.0, 35.0),
)
