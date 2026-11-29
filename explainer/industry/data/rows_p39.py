"""Register rows for Part 39, *Media and Streaming*.  Checked 2026-11-29.

Netflix's Forms 10-K for 2012, 2015, 2018, 2021, 2024 and 2025, its 10-Q for the third quarter of 2026 and its letters to
shareholders of January, April and July 2022 (Forms 8-K, exhibit 99.1); Disney's Forms 10-K for fiscal 2013 and fiscal 2026;
the 10-Ks for 2025 of Charter, Comcast, AMC Entertainment and Paramount Skydance; the Forms 8-K of Warner Bros. Discovery
(6 October 2026) and Roku (6 November 2026) on their acquisitions.  Series are the Filing Room's SEC and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (39,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
NFLX = SEC + "1065280/000106528026000034/nflx-20251231.htm"
NFLXQ = SEC + "1065280/000106528026000291/nflx-20260930.htm"
N24 = SEC + "1065280/000106528025000044/nflx-20241231.htm"
N21 = SEC + "1065280/000106528022000036/nflx-20211231.htm"
N18 = SEC + "1065280/000106528019000043/form10k_q418.htm"
N15 = SEC + "1065280/000106528016000047/nflx201510k.htm"
N12 = SEC + "1065280/000106528013000008/nflx1231201210kdoc.htm"
L421 = SEC + "1065280/000106528022000035/ex991_q421.htm"
L122 = SEC + "1065280/000106528022000144/ex991_q122.htm"
L222 = SEC + "1065280/000106528022000256/ex991_q222.htm"
DIS = SEC + "1744489/000174448926000066/dis-20261003.htm"
DIS13 = SEC + "1001039/000100103913000164/fy2013_q4x10k.htm"
CHTR = SEC + "1091667/000109166726000017/chtr-20251231.htm"
CMCSA = SEC + "1166691/000162828026004994/cmcsa-20251231.htm"
AMC = SEC + "1411579/000141157926000016/amc-20251231x10k.htm"
PSKY = SEC + "2041610/000204161026000011/psky-20251231.htm"
WBD8K = SEC + "1437107/000119312526415055/d200872d8k.htm"
ROKU8K = SEC + "1428439/000119312526451874/d181620d8k.htm"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def nf(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Netflix, Form 10-K for 2025", NFLX, fact)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def mem(key, value, year, url, src):
    return r(key, value, "million", f"Netflix streaming paid memberships at the end of {year} (domestic and international together "
             "before 2016)", src, url, str(year))


add(
    # Netflix
    nf("nf39.rev", 45.183, "US$ billion", "revenues, 2025 ($39,001m in 2024), up 16%; operating margin 29.5% (26.7% in 2024, 20.6% in 2023)"),
    nf("nf39.margin", 29.5, "percent", "operating margin, 2025"),
    nf("nf39.amort", 16.422, "US$ billion", "amortization of content assets, 2025 ($15,302m in 2024)"),
    nf("nf39.adds", 17.097, "US$ billion", "additions to content assets, 2025 ($16,224m in 2024)"),
    nf("nf39.staff", 16000, "people", "'approximately 16,000 full-time employees'", "2025-12-31"),
    nf("nf39.wbd", 1, "flag", "'On December 4, 2025, the Company entered into a definitive agreement and plan of merger with Warner Bros. "
       "Discovery, Inc. (\"WBD\"), to acquire WBD's streaming and studios businesses, including its film and television studios, HBO "
       "Max and HBO'", "2025-12-04"),
    r("nf39.fee", 2.8, "US$ billion", "termination fee paid to Netflix on behalf of WBD by Paramount Skydance when WBD ended their merger "
      "agreement on 27 February 2026 to sign with Paramount Skydance", "Netflix, Form 10-Q for the third quarter of 2026", NFLXQ, "2026-02-27"),
    r("nf39.q3", 12.874, "US$ billion", "revenues, third quarter of 2026 ($11,510m a year before); operating margin 34.6% (28.2%)",
      "Netflix, Form 10-Q for the third quarter of 2026", NFLXQ, "2026-09-30"),
    r("nf39.q3prev", 11.510, "US$ billion", "revenues, third quarter of 2025", "Netflix, Form 10-Q for the third quarter of 2026", NFLXQ,
      "2025-09-30"),
    r("nf39.ytd", 37.684, "US$ billion", "revenues, first nine months of 2026 ($33,132m a year before); operating income $12,608m",
      "Netflix, Form 10-Q for the third quarter of 2026", NFLXQ, "2026-09-30"),
    r("nf39.ytdprev", 33.132, "US$ billion", "revenues, first nine months of 2025", "Netflix, Form 10-Q for the third quarter of 2026",
      NFLXQ, "2025-09-30"),
    r("nf39.q3margin", 34.6, "percent", "operating margin, third quarter of 2026", "Netflix, Form 10-Q for the third quarter of 2026",
      NFLXQ, "2026-09-30"),
    r("nf39.orig", 1, "flag", "members in 'over 40 countries enjoying more than one billion hours of TV shows and movies per month, "
      "including original series'; 'investments in original programming'", "Netflix, Form 10-K for 2012 (filed 1 February 2013)", N12,
      "2013-02-01"),
    mem("nf39.m11", 21.6, 2011, N12, "Netflix, Form 10-K for 2012"),
    mem("nf39.m12", 30.363, 2012, N12, "Netflix, Form 10-K for 2012"),
    mem("nf39.m13", 41.434, 2013, N15, "Netflix, Form 10-K for 2015"),
    mem("nf39.m14", 54.476, 2014, N15, "Netflix, Form 10-K for 2015"),
    mem("nf39.m15", 70.839, 2015, N15, "Netflix, Form 10-K for 2015"),
    mem("nf39.m16", 89.090, 2016, N18, "Netflix, Form 10-K for 2018"),
    mem("nf39.m17", 110.644, 2017, N18, "Netflix, Form 10-K for 2018"),
    mem("nf39.m18", 139.259, 2018, N18, "Netflix, Form 10-K for 2018"),
    mem("nf39.m19", 167.090, 2019, N21, "Netflix, Form 10-K for 2021"),
    mem("nf39.m20", 203.663, 2020, N21, "Netflix, Form 10-K for 2021"),
    mem("nf39.m21", 221.844, 2021, N21, "Netflix, Form 10-K for 2021"),
    mem("nf39.m22", 230.747, 2022, N24, "Netflix, Form 10-K for 2024"),
    mem("nf39.m23", 260.276, 2023, N24, "Netflix, Form 10-K for 2024"),
    mem("nf39.m24", 301.626, 2024, N24, "Netflix, Form 10-K for 2024"),
    r("nf39.enforce", 1, "flag", "'we have increased enforcement of and will continue to enforce our terms of use to limit multi-household "
      "usage and shared viewing outside of a household'; 'the lower-priced ad-supported subscription plan'", "Netflix, Form 10-K for 2024",
      N24, "2024"),
    r("nf39.fc1", 2.5, "million", "'For Q1'22, we forecast paid net adds of 2.5m vs. 4.0m in the year ago quarter'", "Netflix, letter to "
      "shareholders, 20 January 2022 (Form 8-K, exhibit 99.1)", L421, "2022-01-20"),
    r("nf39.ac1", -0.2, "million", "'Paid net additions were -0.2m compared against our guidance forecast of 2.5m'", "Netflix, letter to "
      "shareholders, 19 April 2022 (Form 8-K, exhibit 99.1)", L122, "2022-03-31"),
    r("nf39.fc2", -2.0, "million", "'For Q2'22, we forecast paid net additions of -2.0m vs. +1.5m in the year ago quarter'", "Netflix, "
      "letter to shareholders, 19 April 2022", L122, "2022-04-19"),
    r("nf39.ac2", -1.0, "million", "'We slightly under-forecasted global paid net adds in Q2 (-1.0m vs. -2.0m forecast ...)'", "Netflix, "
      "letter to shareholders, 19 July 2022 (Form 8-K, exhibit 99.1)", L222, "2022-06-30"),
    r("nf39.sharing", 100, "million households", "'in addition to our 222m paying households, we estimate that Netflix is being shared "
      "with over 100m additional households, including over 30m in the UCAN region'", "Netflix, letter to shareholders, 19 April 2022",
      L122, "2022-04-19"),

    # Disney, the cable bundle
    r("di39.rev", 102.344, "US$ billion", "revenues, fiscal 2026 (Entertainment $46,562m, Sports $18,632m, Experiences $39,566m); total "
      "segment operating income $19,728m", "The Walt Disney Company, Form 10-K for fiscal 2026", DIS, "FY2026"),
    r("di39.segop", 19.728, "US$ billion", "total segment operating income, fiscal 2026", "The Walt Disney Company, Form 10-K for fiscal 2026",
      DIS, "FY2026"),
    r("di39.segop25", 17.551, "US$ billion", "total segment operating income, fiscal 2025", "The Walt Disney Company, Form 10-K for fiscal 2026",
      DIS, "FY2025"),
    r("di39.ent", 46.562, "US$ billion", "Entertainment segment revenues, fiscal 2026", "The Walt Disney Company, Form 10-K for fiscal 2026",
      DIS, "FY2026"),
    r("di39.sports", 18.632, "US$ billion", "Sports segment revenues (ESPN), fiscal 2026", "The Walt Disney Company, Form 10-K for fiscal "
      "2026", DIS, "FY2026"),
    r("di39.exp", 39.566, "US$ billion", "Experiences segment revenues (parks, cruises, products), fiscal 2026", "The Walt Disney Company, "
      "Form 10-K for fiscal 2026", DIS, "FY2026"),
    r("di39.subs26", 54, "million", "'The number of subscribers for each of our significant domestic branded channels is approximately 54 "
      "million (based on Nielsen Media Research estimates as of September 2026)'", "The Walt Disney Company, Form 10-K for fiscal 2026",
      DIS, "2026-09"),
    r("di39.espn13", 99, "million", "estimated domestic subscribers of ESPN (and of the Disney Channel), according to Nielsen Media Research",
      "The Walt Disney Company, Form 10-K for fiscal 2013", DIS13, "2013"),
    r("di39.bundle", 1, "flag", "'In the U.S., subscribers to bundled offerings (e.g. Disney+ along with Hulu, ESPN Unlimited or ESPN Select)'",
      "The Walt Disney Company, Form 10-K for fiscal 2026", DIS, "FY2026"),
    r("ch39.video25", 13.703, "US$ billion", "residential video revenues, 2025 ($15,129m in 2024, $16,353m in 2023); programming costs about "
      "$8.8bn ($9.7bn in 2024), 27% of operating costs", "Charter Communications, Form 10-K for 2025", CHTR, "2025"),
    r("ch39.video23", 16.353, "US$ billion", "residential video revenues, 2023", "Charter Communications, Form 10-K for 2025", CHTR, "2023"),
    r("ch39.prog25", 8.8, "US$ billion", "programming costs, 2025 ($9.7bn in 2024)", "Charter Communications, Form 10-K for 2025", CHTR, "2025"),
    r("ch39.prog24", 9.7, "US$ billion", "programming costs, 2024", "Charter Communications, Form 10-K for 2025", CHTR, "2024"),
    r("cm39.video", 11.3, "million", "'Domestic video customers decreased by 1.3 million to 11.3 million'", "Comcast, Form 10-K for 2025",
      CMCSA, "2025-12-31"),
    r("cm39.media", 27.090, "US$ billion", "Media segment revenue, 2025 ($28,148m in 2024)", "Comcast, Form 10-K for 2025", CMCSA, "2025"),
    r("cm39.media24", 28.148, "US$ billion", "Media segment revenue, 2024", "Comcast, Form 10-K for 2025", CMCSA, "2024"),
    r("ps39.subs", 78.9, "million", "Paramount+ subscribers at 31 December 2025, up from 76.1 million", "Paramount Skydance, Form 10-K for "
      "2025", PSKY, "2025-12-31"),

    # Deals
    r("wb39.close", 31.01666668, "US$ per share", "cash paid for each WBD share when 'Skydance Corporation (f/k/a Paramount Skydance "
      "Corporation) ... completed the previously announced acquisition of Warner Bros. Discovery' on 6 October 2026, under a merger "
      "agreement of 27 February 2026", "Warner Bros. Discovery, Form 8-K, 6 October 2026", WBD8K, "2026-10-06"),
    r("rk39.close", 1, "flag", "'the completion on November 6, 2026 ... of the previously announced acquisition of Roku by Fox Corporation', "
      "under a merger agreement of 14 June 2026", "Roku, Form 8-K, 6 November 2026", ROKU8K, "2026-11-06"),

    # Cinema
    r("am39.box16", 11.372, "US$ billion", "US/Canada box office, 2016 (attendance 1,314m, average ticket $8.65), from Comscore",
      "AMC Entertainment, Form 10-K for 2025", AMC, "2016"),
    r("am39.box19", 11.400, "US$ billion", "US/Canada box office, 2019 (attendance 1,244m, average ticket $9.16)", "AMC Entertainment, Form "
      "10-K for 2025", AMC, "2019"),
    r("am39.box20", 2.205, "US$ billion", "US/Canada box office, 2020 (attendance 240m)", "AMC Entertainment, Form 10-K for 2025", AMC, "2020"),
    r("am39.box21", 4.544, "US$ billion", "US/Canada box office, 2021 (attendance 447m)", "AMC Entertainment, Form 10-K for 2025", AMC, "2021"),
    r("am39.box22", 7.454, "US$ billion", "US/Canada box office, 2022 (attendance 708m)", "AMC Entertainment, Form 10-K for 2025", AMC, "2022"),
    r("am39.box23", 9.034, "US$ billion", "US/Canada box office, 2023 (attendance 833m)", "AMC Entertainment, Form 10-K for 2025", AMC, "2023"),
    r("am39.box24", 8.746, "US$ billion", "US/Canada box office, 2024 (attendance 760m, average ticket $11.51)", "AMC Entertainment, Form "
      "10-K for 2025", AMC, "2024"),
    r("am39.att19", 1244, "million", "US/Canada cinema attendance, 2019", "AMC Entertainment, Form 10-K for 2025", AMC, "2019"),
    r("am39.att24", 760, "million", "US/Canada cinema attendance, 2024", "AMC Entertainment, Form 10-K for 2025", AMC, "2024"),
    r("am39.adm", 2.6528, "US$ billion", "AMC's admissions revenues, 2025", "AMC Entertainment, Form 10-K for 2025", AMC, "2025"),
    r("am39.film", 1.2752, "US$ billion", "AMC's film exhibition costs, 2025: 'based on a share of admissions revenues'", "AMC Entertainment, "
      "Form 10-K for 2025", AMC, "2025"),
    r("am39.fb", 1.6713, "US$ billion", "AMC's food and beverage revenues, 2025", "AMC Entertainment, Form 10-K for 2025", AMC, "2025"),
    r("am39.fbcost", 0.3270, "US$ billion", "AMC's food and beverage costs, 2025", "AMC Entertainment, Form 10-K for 2025", AMC, "2025"),
    r("am39.perpatron", 7.62, "US$", "food and beverage revenue per patron, 2025, up from $7.25", "AMC Entertainment, Form 10-K for 2025", AMC, "2025"),
    r("am39.ticket", 12.09, "US$", "AMC's average ticket price, 2025 (US $11.63, international $13.36)", "AMC Entertainment, Form 10-K for "
      "2025", AMC, "2025"),
    r("am39.largest", 1, "flag", "'We are the world's largest theatrical exhibition company'", "AMC Entertainment, Form 10-K for 2025", AMC, "2025"),
    r("am39.imax", 56, "percent", "'As of December 31, 2025, AMC was the largest IMAX® exhibitor in the U.S., with a 56% market share'",
      "AMC Entertainment, Form 10-K for 2025", AMC, "2025-12-31"),
    r("am39.top3", 54, "percent", "share of US/Canada box office revenue of the three largest exhibitors (AMC, Regal, Cinemark) in 2025, "
      "from Comscore", "AMC Entertainment, Form 10-K for 2025", AMC, "2025"),

    # The Works
    wk("wk39.adds", 2.0, "million a month", "a streamer's new subscribers a month", 0.5, 5),
    wk("wk39.churn", 0.025, "a month", "share of subscribers who cancel each month", 0.01, 0.07),
    wk("wk39.price", 15, "US$ a month", "a subscription's price", 7, 25),
    wk("wk39.pitches", 30, "pitches", "projects offered to the studio in a year", 10, 100),
    wk("wk39.slate", 10, "titles", "projects the budget can make", 5, 30),
    wk("wk39.budget", 60, "US$ million", "typical cost of a title, made and marketed", 20, 200),
    wk("wk39.sigma", 1.1, "log sd", "spread of a title's revenue multiple: how unpredictable hits are", 0.6, 1.6),
    wk("wk39.mu", -0.6, "log mean", "log of the median title's revenue multiple", -1.0, 0.0),
    wk("wk39.noise", 2.0, "log sd", "error in the studio's judgment of a pitch", 0.5, 3.0),
    wk("wk39.zero", 0.7, "share", "chance a given channel is worth nothing to a given viewer", 0.4, 0.9),
)
