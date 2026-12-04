"""Register rows for Part 38, *Advertising*.  Checked 2026-11-29.

The Forms 10-K for 2025 of Alphabet, Meta, Amazon, The Trade Desk, Omnicom and AppLovin; the 10-Qs for the third quarter
of 2026 of Alphabet, Meta and The Trade Desk; the memorandum opinions in *United States v. Google LLC* on liability (D.D.C.,
5 August 2024) and remedies (2 September 2025) and in the advertising-technology case (E.D. Va., 17 April 2025); Google's
announcements on third-party cookies of 14 January 2020, 22 April 2025 and 17 October 2025; and Blake, Nosko and Tadelis's
eBay experiment (NBER Working Paper 20171, 2014).  Series are the Filing Room's SEC and FRED extracts.

Added 2026-12-03 for the landscape beyond America: the Forms 20-F of Alibaba (fiscal year to March 2026), PDD, Baidu and
WPP (2025); Tencent's 2025 annual results (HKEX); LY Corporation's results for the fiscal year to March 2026; the Federal
Reserve's H.10 pound rate for 2025.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (38,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
GOOGL = SEC + "1652044/000165204426000018/goog-20251231.htm"
GOOGLQ = SEC + "1652044/000165204426000084/goog-20260930.htm"
META = SEC + "1326801/000162828026003942/meta-20251231.htm"
METAQ = SEC + "1326801/000162828026066773/meta-20260930.htm"
AMZN = SEC + "1018724/000101872426000004/amzn-20251231.htm"
TTD = SEC + "1671933/000167193326000014/ttd-20251231.htm"
TTDQ = SEC + "1671933/000167193326000116/ttd-20260930.htm"
OMC = SEC + "29989/000002998926000006/omc-20251231.htm"
APP = SEC + "1751008/000175100826000010/app-20251231.htm"
CL = "https://storage.courtlistener.com/recap/"
SEARCH = CL + "gov.uscourts.dcd.223205/gov.uscourts.dcd.223205.1033.0.pdf"
REMEDY = CL + "gov.uscourts.dcd.223205/gov.uscourts.dcd.223205.1436.0.pdf"
ADTECH = CL + "gov.uscourts.vaed.533508/gov.uscourts.vaed.533508.1410.0.pdf"
CHROME20 = "https://blog.chromium.org/2020/01/building-more-private-web-path-towards.html"
PS25 = "https://privacysandbox.com/news/privacy-sandbox-next-steps/"
PS25B = "https://privacysandbox.com/news/update-on-plans-for-privacy-sandbox-technologies/"
EBAY = "https://www.nber.org/papers/w20171"
C2 = "2026-12-03"  # rows added in the editing pass of December 2026: the landscape beyond America
BABA = SEC + "1577552/000119312526231755/baba-20260331.htm"
PDD = SEC + "1737806/000110465926050727/pdd-20251231x20f.htm"
BIDU = SEC + "1329099/000119312526109289/d38065d20f.htm"
WPP = SEC + "806968/000162828026019643/wpp-20251231.htm"
TCEHY = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0318/2026031800388.pdf"
LYC = "https://data.swcms.net/file/lycorp-ir/dam/jcr:977c1536-eca8-4f95-b8ed-5b6df7c8e884/140120260507518939.pdf"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def r2(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P, **kw)


def go(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Alphabet, Form 10-K for 2025", GOOGL, fact)


def gq(key, value, unit, definition, fact="2026-09-30"):
    return r(key, value, unit, definition, "Alphabet, Form 10-Q for the third quarter of 2026", GOOGLQ, fact)


def me(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Meta Platforms, Form 10-K for 2025", META, fact)


def ct(key, value, unit, definition, url, source, fact, kind="official"):
    return r(key, value, unit, definition, source, url, fact, kind=kind)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


S1 = "United States v. Google LLC, No. 20-cv-3010 (D.D.C.), Memorandum Opinion, 5 August 2024"
S2 = "United States v. Google LLC, No. 20-cv-3010 (D.D.C.), Memorandum Opinion on remedies, 2 September 2025"
S3 = "United States v. Google LLC, No. 1:23-cv-108 (E.D. Va.), Memorandum Opinion, 17 April 2025"

add(
    # Alphabet
    go("go38.search23", 175.033, "US$ billion", "Google Search & other revenues, 2023", "2023"),
    go("go38.search24", 198.084, "US$ billion", "Google Search & other revenues, 2024", "2024"),
    go("go38.search25", 224.532, "US$ billion", "Google Search & other revenues, 2025"),
    go("go38.yt23", 31.510, "US$ billion", "YouTube ads revenues, 2023", "2023"),
    go("go38.yt25", 40.367, "US$ billion", "YouTube ads revenues, 2025"),
    go("go38.net23", 31.312, "US$ billion", "Google Network revenues, 2023", "2023"),
    go("go38.net25", 29.792, "US$ billion", "Google Network revenues, 2025"),
    go("go38.ads25", 294.691, "US$ billion", "Google advertising revenues, 2025 ($264,590m in 2024), of total revenues of $402,836m"),
    go("go38.tac25", 59.926, "US$ billion", "traffic acquisition costs (TAC), 2025 ($54,900m in 2024)"),
    go("go38.tacrate", 20.3, "percent", "'TAC rate decreased from 20.7% to 20.3% from 2024 to 2025, primarily due to a revenue mix shift from "
       "Google Network properties to Google Search & other properties'"),
    go("go38.clicks", 6, "percent", "change in paid clicks on Google Search & other, 2024 to 2025 (cost-per-click +7%; Google Network "
       "impressions -7%, cost-per-impression +7%)"),
    go("go38.cpc", 7, "percent", "change in cost-per-click on Google Search & other, 2024 to 2025"),
    go("go38.impr", -7, "percent", "change in impressions on Google Network properties, 2024 to 2025"),
    gq("go38.q3search", 63.350, "US$ billion", "Google Search & other revenues, third quarter of 2026 ($56,567m a year before)"),
    gq("go38.q3search_prev", 56.567, "US$ billion", "Google Search & other revenues, third quarter of 2025", "2025-09-30"),
    gq("go38.ytd_search", 187.020, "US$ billion", "Google Search & other revenues, first nine months of 2026 ($161,459m a year before)"),
    gq("go38.ytd_search_prev", 161.459, "US$ billion", "Google Search & other revenues, first nine months of 2025", "2025-09-30"),

    # Meta
    me("me38.ads23", 131.948, "US$ billion", "advertising revenue, 2023", "2023"),
    me("me38.ads24", 160.633, "US$ billion", "advertising revenue, 2024", "2024"),
    me("me38.ads25", 196.175, "US$ billion", "advertising revenue, 2025, of total revenue of $200,966m"),
    me("me38.impr", 12, "percent", "growth of ad impressions delivered across the Family of Apps, 2025; 'our average price per ad "
       "increased 9% year-over-year'"),
    me("me38.price", 9, "percent", "growth of the average price per ad, 2025"),
    me("me38.dap", 3.58, "billion", "Family daily active people (DAP), average for December 2025, +7%", "2025-12"),
    me("me38.arpp", 57.03, "US$", "annual worldwide average revenue per person (sum of quarterly ARPP), 2025, +15%"),
    me("me38.foa", 102.469, "US$ billion", "Family of Apps income from operations, 2025 (operating margin 52%)"),
    me("me38.rl", -19.193, "US$ billion", "Reality Labs loss from operations, 2025"),
    me("me38.att", 1, "flag", "'in 2021, Apple made certain changes to its products and data use policies in connection with changes to its "
       "iOS operating system that reduce our and other iOS developers' ability to target and measure advertising, which has negatively "
       "impacted, and we expect will continue to negatively impact, the size of the budgets marketers are willing to commit to us'"),
    r("me38.q3ads", 63.061, "US$ billion", "advertising revenue, third quarter of 2026 ($50,082m a year before); ad impressions +10%, "
      "average price per ad +14%", "Meta Platforms, Form 10-Q for the third quarter of 2026", METAQ, "2026-09-30"),
    r("me38.q3ads_prev", 50.082, "US$ billion", "advertising revenue, third quarter of 2025", "Meta Platforms, Form 10-Q for the third "
      "quarter of 2026", METAQ, "2025-09-30"),

    # Amazon, The Trade Desk, Omnicom, AppLovin
    r("am38.ads23", 46.906, "US$ billion", "advertising services net sales, 2023", "Amazon.com, Form 10-K for 2025", AMZN, "2023"),
    r("am38.ads25", 68.635, "US$ billion", "advertising services net sales, 2025 ($56,214m in 2024): 'sponsored ads, display, and video "
      "advertising'", "Amazon.com, Form 10-K for 2025", AMZN, "2025"),
    r("tt38.gross25", 13.395, "US$ billion", "gross spend on The Trade Desk's platform, 2025 ($12,041m in 2024); customer retention 'has "
      "exceeded 95% for over a decade'", "The Trade Desk, Form 10-K for 2025", TTD, "2025"),
    r("tt38.q3", 0.736, "US$ billion", "revenue, third quarter of 2026, against $739.4m a year before (-0.5%); first nine months +4%",
      "The Trade Desk, Form 10-Q for the third quarter of 2026", TTDQ, "2026-09-30"),
    r("om38.media", 10.016, "US$ billion", "revenue from Media & Advertising, 2025, of total revenue of $17,272m", "Omnicom Group, Form "
      "10-K for 2025", OMC, "2025"),
    r("om38.people", 120000, "people", "employees 'worldwide' after the merger with IPG", "Omnicom Group, Form 10-K for 2025", OMC, "2025-12-31"),
    r("om38.ipg", 1, "flag", "'On November 26, 2025 (the \"Closing Date\"), Omnicom completed its Merger with IPG'; fees include 'commissions "
      "based on a percentage of purchased media from third parties'", "Omnicom Group, Form 10-K for 2025", OMC, "2025-11-26"),
    r("ap38.apps", 1, "flag", "'in June 2025, we sold our Apps business. As a result of this divestiture, we no longer generate Apps "
      "revenue'", "AppLovin, Form 10-K for 2025", APP, "2025-06"),

    # The courts
    ct("ct38.share", 89.2, "percent", "Google's share of general search services by query volume, 94.9% on mobile devices; Bing 5.5%", SEARCH, S1, "2020"),
    ct("ct38.apple", 20, "US$ billion", "'In 2022, Google's revenue share payment to Apple was an estimated $20 billion'", SEARCH, S1, "2022"),
    ct("ct38.tac21", 26.3, "US$ billion", "'In 2021, Google paid out a total of $26.3 billion in revenue share' to browser developers, "
       "phone makers and carriers for default placement", SEARCH, S1, "2021"),
    ct("ct38.tacx", 4, "times", "'In 2021, Google spent $26.3 billion in traffic acquisition costs—the revenue share paid to its partners—"
       "which is four times more than the company's other search-related costs combined, including research and development'",
       SEARCH, S1, "2021"),
    ct("ct38.digital", 200, "US$ billion", "US digital advertising revenue 'has grown from about $20 billion in 2008 to over $200 billion in "
       "2021'", SEARCH, S1, "2021"),
    ct("ct38.monopolist", 1, "flag", "'Google is a monopolist, and it has acted as one to maintain its monopoly. It has violated Section 2 "
       "of the Sherman Act'", SEARCH, S1, "2024-08-05"),
    ct("ct38.remedy", 1, "flag", "'Google will not be required to divest Chrome'; 'Google will be barred from entering or maintaining any "
       "exclusive contract relating to the distribution of Google Search, Chrome, Google Assistant, and the Gemini app'; 'Google will not "
       "be barred from making payments or offering other consideration to distribution partners'", REMEDY, S2, "2025-09-02"),
    ct("ct38.adx", 20, "percent", "AdX's take rate: 'AdX's charging a durable 20% take rate for well over a decade is direct evidence that "
       "Google has possessed monopoly power in the open-web display ad exchange market'", ADTECH, S3, "2025-04-17"),
    ct("ct38.dfp", 91, "percent", "Google's 'market share of the worldwide publisher ad server market for open-web display advertising as "
       "measured by the number of impressions served', 2022", ADTECH, S3, "2022"),
    ct("ct38.adtech", 1, "flag", "'Google has willfully engaged in a series of anticompetitive acts to acquire and maintain monopoly power "
       "in the publisher ad server and ad exchange markets for open-web display advertising'", ADTECH, S3, "2025-04-17"),

    # Cookies, and an experiment
    r("gg38.plan", 1, "flag", "'we plan to phase out support for third-party cookies in Chrome. Our intention is to do this within two "
      "years'", "Justin Schuh (Google), 'Building a more private web: A path towards making third party cookies obsolete', Chromium "
      "Blog, 14 January 2020", CHROME20, "2020-01-14", kind="press", note="the company's own announcement, quoted"),
    r("gg38.keep", 1, "flag", "'we've made the decision to maintain our current approach to offering users third-party cookie choice in "
      "Chrome, and will not be rolling out a new standalone prompt for third-party cookies'; 'As we've engaged with the ecosystem, "
      "including publishers, developers, regulators, and the ads industry, it remains clear that there are divergent perspectives on "
      "making changes'", "Anthony Chavez (Google), 'Next steps for "
      "Privacy Sandbox and tracking protections in Chrome', 22 April 2025", PS25, "2025-04-22", kind="press",
      note="the company's own announcement, quoted"),
    r("gg38.retire", 1, "flag", "'in light of their low levels of adoption, we've decided to retire the following Privacy Sandbox "
      "technologies: Attribution Reporting API ..., Protected Audience ...'", "Google, 'Update on plans for Privacy Sandbox "
      "technologies', 17 October 2025", PS25B, "2025-10-17", kind="press", note="the company's own announcement, quoted"),
    r("eb38.brand", 99.5, "percent", "share of the click traffic forgone by halting eBay's brand-keyword ads on Yahoo! and MSN that was "
      "'immediately captured by natural search traffic'", "Blake, Nosko and Tadelis, 'Consumer Heterogeneity and Paid Search "
      "Effectiveness: A Large Scale Field Experiment', NBER Working Paper 20171, 2014", EBAY, "2012", kind="study"),
    r("eb38.ols", 4100, "percent", "return on investment of non-brand search ads 'using typical OLS methods' without time and geographic "
      "controls (over 1,400% with them)", "Blake, Nosko and Tadelis, NBER Working Paper 20171", EBAY, "2012", kind="study"),
    r("eb38.ols2", 1400, "percent", "return on investment of non-brand search ads by OLS with time and geographic controls", "Blake, Nosko "
      "and Tadelis, NBER Working Paper 20171", EBAY, "2012", kind="study"),
    r("eb38.roi", -63, "percent", "experimental return on investment of non-brand search ads, '95% confidence interval of [-124%, -3%]'",
      "Blake, Nosko and Tadelis, NBER Working Paper 20171", EBAY, "2012", kind="study"),

    # The Works
    wk("wk38.adv", 10, "advertisers", "advertisers whose ads fit a typical page", 3, 30),
    wk("wk38.value", 1.0, "US$ per click", "median value of a click to an advertiser", 0.3, 5),
    wk("wk38.spread", 0.6, "log sd", "spread of advertisers' values", 0.3, 1.0),
    wk("wk38.match", 0.8, "log sd", "spread of how much a given viewer is worth to a given advertiser", 0.3, 1.2),
    wk("wk38.ctr", 0.04, "share", "chance the top slot's ad is clicked", 0.01, 0.1),
    wk("wk38.decay", 0.6, "ratio", "clicks in each slot relative to the one above", 0.4, 0.8),
    wk("wk38.users", 10e6, "users", "the publisher's users at the start", 1e6, 1e8),
    wk("wk38.pages", 400, "page views a year", "page views per user a year", 100, 2000),
    wk("wk38.growth", 0.15, "a year", "new users a year as a share of users", 0.05, 0.3),
    wk("wk38.churn", 0.08, "a year", "users lost a year with no ads", 0.03, 0.15),
    wk("wk38.annoy", 0.025, "a year per slot", "extra share of users lost a year for each ad slot on a page", 0.005, 0.05),
    wk("wk38.agency", 0.05, "share", "an agency's fee on media it buys", 0.02, 0.15),
    wk("wk38.data", 0.05, "share", "data, verification and measurement fees on the open web", 0.02, 0.1),

    # Beyond America: sellers of advertising outside the Filing Room's extract, from their own filings
    r2("ba38.cmr", 343.867, "CNY billion", "customer management revenue of Alibaba China E-commerce Group, fiscal year to 31 March "
       "2026 (RMB 326,769m a year before): fees from merchants 'charged primarily on cost-per-click (CPC) basis, cost-per-thousand "
       "impressions basis, time basis and cost-per-sale basis'", "Alibaba Group, Form 20-F for fiscal 2026, Item 5", BABA,
       "FY to 2026-03-31"),
    r2("ba38.rev", 1023.670, "CNY billion", "Alibaba Group's total revenue, fiscal 2026", "Alibaba Group, Form 20-F for fiscal 2026, "
       "Item 5", BABA, "FY to 2026-03-31"),
    r2("pd38.mkt", 217.783, "CNY billion", "PDD Holdings' revenues from online marketing services and others, 2025 (RMB 197,934.2m in "
       "2024): fees for 'matching product listings appearing in search or browsing results' and display marketing",
       "PDD Holdings, Form 20-F for 2025, Item 5", PDD, "2025"),
    r2("pd38.rev", 431.8457, "CNY billion", "PDD Holdings' total revenues, 2025", "PDD Holdings, Form 20-F for 2025, Item 5", PDD, "2025"),
    r2("tc38.mkt", 144.973, "CNY billion", "Tencent's revenues from Marketing Services, 2025 (RMB 121,374m in 2024; +19%, 'primarily "
       "driven by growth in pricing and ad impressions')", "Tencent Holdings, annual results announcement for 2025, HKEX, 18 March "
       "2026, p. 7", TCEHY, "2025"),
    r2("tc38.rev", 751.766, "CNY billion", "Tencent's total revenues, 2025", "Tencent Holdings, annual results announcement for 2025, "
       "HKEX, 18 March 2026, p. 7", TCEHY, "2025"),
    r2("bd38.mkt", 67.837, "CNY billion", "Baidu's revenue from online marketing services, 2025 (RMB 81,203m in 2023 and 78,563m in "
       "2024), which declined 'primarily due to our ongoing AI transformation, which impacted the monetization approach'",
       "Baidu, Form 20-F for 2025, Item 3 (risk factors) and notes to the consolidated financial statements", BIDU, "2025"),
    r2("bd38.mkt23", 81.203, "CNY billion", "Baidu's revenue from online marketing services, 2023", "Baidu, Form 20-F for 2025, notes "
       "to the consolidated financial statements", BIDU, "2023"),
    r2("bd38.rev", 129.079, "CNY billion", "Baidu's total revenues, 2025 (online marketing RMB 67,837m and others RMB 61,242m)",
       "Baidu, Form 20-F for 2025, notes to the consolidated financial statements", BIDU, "2025"),
    r2("ly38.media", 735.1, "JPY billion", "revenue of LY Corporation's Media Business (search, display and account advertising on "
       "Yahoo! JAPAN and LINE, and other media), fiscal year to 31 March 2026", "LY Corporation, results for the fiscal year ended "
       "March 31, 2026 (IFRS), p. 4", LYC, "FY to 2026-03-31"),
    r2("ly38.rev", 2036.366, "JPY billion", "LY Corporation's consolidated revenue, fiscal year to 31 March 2026",
       "LY Corporation, results for the fiscal year ended March 31, 2026 (IFRS), p. 1", LYC, "FY to 2026-03-31"),
    r2("ly38.jp_net", 4.0459, "JPY trillion", "internet advertising spending in Japan, 2025, of total advertising spending of JPY "
       "8.0623 trillion, 'according to Dentsu Inc.'", "LY Corporation, results for the fiscal year ended March 31, 2026 (IFRS), "
       "p. 9, citing Dentsu's Advertising Expenditures in Japan", LYC, "2025", kind="official"),
    r2("ly38.jp_all", 8.0623, "JPY trillion", "total advertising spending in Japan, 2025, 'according to Dentsu Inc.'",
       "LY Corporation, results for the fiscal year ended March 31, 2026 (IFRS), p. 9, citing Dentsu's Advertising Expenditures "
       "in Japan", LYC, "2025", kind="official"),
    r2("wp38.rev", 13.550, "GBP billion", "WPP's revenue, 2025", "WPP plc, Form 20-F for 2025", WPP, "2025"),
    r2("wp38.op", 0.382, "GBP billion", "WPP's operating profit, 2025", "WPP plc, Form 20-F for 2025", WPP, "2025"),
    r2("wp38.staff", 98655, "employees", "WPP's employees at 31 December 2025, excluding associates", "WPP plc, Form 20-F for 2025",
       WPP, "2025-12-31"),
    Row("fx38.gbp.2025", 1.3192, "US$ per GBP", "annual average, 2025", "Federal Reserve H.10 via FRED (AEXUSUK)",
        "https://fred.stlouisfed.org/series/AEXUSUK", "2025", C2, "official", parts=(38,)),
)
