"""Register rows for Part 55, *Sports and Live Entertainment*.  Checked 2026-12-01.

The Sports Broadcasting Act (15 U.S.C. 1291) and the Supreme Court's decision in Murphy v. NCAA; the Green Bay Packers'
reports of their finances for the years to March 2025 and 2026; Manchester United's Form 20-F for the year to June 2026;
the Forms 10-K of Madison Square Garden Sports (year to June 2026), Atlanta Braves Holdings, TKO, Liberty Media (Formula
One) and Live Nation for 2025; Minnesota's Department of Revenue on the 2012 stadium law and the House's table of the
taxes that followed; Bradbury, Coates and Humphreys's survey of stadium studies; and the assumptions of the Works' league
and stadium.  Series are the Filing Room's SEC and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (55,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
MANU = SEC + "1549107/000110465926110384/manu-20260630x20f.htm"
MANU_S = "Manchester United plc, Form 20-F for the year to 30 June 2026"
MSG = SEC + "1636519/000162828026056812/msgs-20260630.htm"
MSG_S = "Madison Square Garden Sports Corp., Form 10-K for the year to 30 June 2026"
BR = SEC + "1958140/000110465926020650/batra-20251231x10k.htm"
BR_S = "Atlanta Braves Holdings, Form 10-K for 2025"
TKO = SEC + "1973266/000119312526071651/tko-20251231.htm"
TKO_S = "TKO Group Holdings, Form 10-K for 2025"
LM = SEC + "1560385/000110465926020653/lmca-20251231x10k.htm"
LM_S = "Liberty Media Corporation, Form 10-K for 2025 (Formula One)"
LYV = SEC + "1335258/000133525826000009/lyv-20251231.htm"
LYV_S = "Live Nation Entertainment, Form 10-K for 2025"
GB26 = "https://www.packers.com/news/packers-finances-remain-strong-amidst-changing-nfl-landscape-2026"
GB25 = "https://www.packers.com/news/packers-finances-staying-in-good-shape-2025"
GB_S26 = "Green Bay Packers, 'Packers' finances remain strong amidst changing NFL landscape', packers.com, 24 July 2026"
GB_S25 = "Green Bay Packers, 'Packers' finances staying in good shape', packers.com, 23 July 2025"
GB_NOTE = "the club's own report of its annual financial statement, released at its shareholders' meeting; the statement itself is not published"
LAW = "https://www.law.cornell.edu/uscode/text/15/1291"
LAW_S = "15 U.S.C. 1291, the Sports Broadcasting Act (Pub. L. 87-331, 30 September 1961), via Cornell's Legal Information Institute"
MUR = "https://www.law.cornell.edu/supremecourt/text/16-476"
MUR_S = "Murphy v. National Collegiate Athletic Assn., 584 U.S. 453 (No. 16-476), decided 14 May 2018"
DOR = ("https://www.revenue.state.mn.us/sites/default/files/2012-05/"
       "hf2958%2520Conference%2520Committee%2520Report%2520%28Stadium%29_2.pdf")
DOR_S = "Minnesota Department of Revenue, Analysis of H.F. 2958 Conference Committee Report (the Vikings' stadium), 10 May 2012"
HSE = "https://www.house.mn.gov/comm/docs/ek1qXAnibUuMECiMOjPzzA.pdf"
HSE_S = ("Minnesota House Fiscal Analysis, 'Lawful Gambling Tax Receipt Detail', 28 October 2021, from the Department of "
         "Revenue's Tax Research Division")
BCH = "https://ideas.repec.org/a/bla/jecsur/v37y2023i4p1389-1431.html"
BCH_S = ("Bradbury, Coates and Humphreys, 'The impact of professional sports franchises and venues on local economies: a "
         "comprehensive survey', Journal of Economic Surveys 37(4), 2023, 1389-1431")


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def gb(key, value, unit, definition, year=2026):
    return r(key, value, unit, definition, GB_S26 if year == 2026 else GB_S25, GB26 if year == 2026 else GB25,
             f"FY to 31 March {year}", kind="press", note=GB_NOTE)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def mn(key, value, year):
    return r(key, value, "US$ million", f"Minnesota's lawful gambling tax receipts, fiscal {year} (all forms of charitable gambling)",
             HSE_S, HSE, f"FY{year}", kind="official")


add(
    # the law
    r("law55.sba", 1961, "year", "year the Sports Broadcasting Act exempted leagues' pooled sales of television rights in "
      "football, baseball, basketball and hockey from the antitrust laws", LAW_S, LAW, "1961-09-30", kind="official"),
    r("law55.murphy", 2018, "year", "year the Supreme Court struck down the federal ban on states authorizing sports betting "
      "(PASPA)", MUR_S, MUR, "2018-05-14", kind="official"),

    # the Packers
    gb("gb55.national", 453.2, "US$ million", "the Packers' national revenue (their share of the league's media and other "
       "national money), a record"),
    gb("gb55.national_up", 20.6, "US$ million", "the rise in the Packers' national revenue over the year before (4.8%)"),
    gb("gb55.local_up", 13.4, "US$ million", "the rise in local revenue (tickets, sponsors, retail, events), with one home game fewer"),
    gb("gb55.oploss", -1.1, "US$ million", "the Packers' operating result: a loss, after players' costs rose"),
    gb("gb55.players_up", 131.7, "US$ million", "the rise in player costs, from new contracts and accelerated costs of departed players"),
    gb("gb55.nonop", 133.6, "US$ million", "non-operating income: investment gains and the clubs' equally shared stake in ESPN "
       "from the sale of NFL Network"),
    gb("gb55.net", 132.5, "US$ million", "the Packers' net income"),
    gb("gb55.reserve", 701, "US$ million", "the Packers' corporate reserve fund ($77 million more than a year earlier)"),
    gb("gb55.op25", 83.7, "US$ million", "the Packers' operating profit a year earlier (nine home games)", 2025),
    gb("gb55.net25", 85.6, "US$ million", "net income a year earlier", 2025),
    gb("gb55.reserve25", 579, "US$ million", "the reserve fund a year earlier, roughly", 2025),
    gb("gb55.national_up25", 30.3, "US$ million", "the rise in national revenue in the year to March 2025 (7.5%)", 2025),
    gb("gb55.lambeau", 675, "US$ million", "the Packers' investment in Lambeau Field and football spaces since the 2003 "
       "redevelopment, roughly", 2025),

    # Manchester United (pounds)
    r("mu55.revenue", 677.6, "GBP million", "Manchester United's revenue, year to 30 June 2026 (666.5 in 2025, 661.8 in 2024)", MANU_S, MANU, "FY2026"),
    r("mu55.commercial", 317.3, "GBP million", "commercial revenue: sponsorship 160.5 and retail, merchandising, apparel and "
      "licensing 156.8", MANU_S, MANU, "FY2026"),
    r("mu55.sponsorship", 160.5, "GBP million", "sponsorship revenue", MANU_S, MANU, "FY2026"),
    r("mu55.retail", 156.8, "GBP million", "retail, merchandising, apparel and product licensing revenue", MANU_S, MANU, "FY2026"),
    r("mu55.broadcast", 206.8, "GBP million", "broadcasting revenue: domestic competitions 195.0, European 6.1, other 5.7 (no "
      "European football in 2025/26)", MANU_S, MANU, "FY2026"),
    r("mu55.matchday", 153.6, "GBP million", "matchday revenue", MANU_S, MANU, "FY2026"),
    r("mu55.staff", 302.0, "GBP million", "employee benefit expenses (313.3 in 2025, 364.7 in 2024); wages and salaries 263.7",
      MANU_S, MANU, "FY2026"),
    r("mu55.staff25", 313.3, "GBP million", "employee benefit expenses, year to June 2025", MANU_S, MANU, "FY2025"),
    r("mu55.staff24", 364.7, "GBP million", "employee benefit expenses, year to June 2024", MANU_S, MANU, "FY2024"),
    r("mu55.amort", 211.8, "GBP million", "amortization of players' registrations and other intangibles (transfer fees spread "
      "over contracts)", MANU_S, MANU, "FY2026"),
    r("mu55.loss", -43.0, "GBP million", "loss for the year (33.0 in 2025, 113.2 in 2024)", MANU_S, MANU, "FY2026"),
    r("mu55.pl_rights", 6.7, "GBP billion", "the Premier League's domestic media rights for the four seasons from 2025/26, "
      "'the largest sports media deal ever completed in the UK'", MANU_S, MANU, "2025/26-2028/29"),
    r("mu55.uefa_scr", 70, "percent", "UEFA's squad cost rule: player and coach wages, transfers and agents' fees at most this "
      "share of a club's revenue", MANU_S, MANU, "current"),
    r("mu55.pl_green", 85, "percent", "the Premier League's squad cost rule from 2026/27: compliant below this share of revenue",
      MANU_S, MANU, "2026/27"),
    r("mu55.pl_red", 115, "percent", "the Premier League's red threshold from 2026/27; between 85% and this a club pays a levy",
      MANU_S, MANU, "2026/27"),

    # Madison Square Garden Sports (the Knicks and the Rangers)
    r("msg55.revenue", 1153.8, "US$ million", "MSG Sports' revenues, year to June 2026 (1,039.2 a year earlier)", MSG_S, MSG, "FY2026"),
    r("msg55.opinc", 28.9, "US$ million", "MSG Sports' operating income, year to June 2026 (14.8 a year earlier)", MSG_S, MSG, "FY2026"),
    r("msg55.sharing", 109.6, "US$ million", "estimated league revenue sharing expense of the Knicks and the Rangers, net of escrow",
      MSG_S, MSG, "FY2026"),
    r("msg55.lux", 44.4, "US$ million", "NBA luxury tax expense (the Knicks paid tax in 2025-26)", MSG_S, MSG, "FY2026"),
    r("msg55.bracket", 5.685, "US$ million", "the NBA's luxury tax bracket for 2025-26 (5.168 in 2024-25)", MSG_S, MSG, "2025-26"),
    r("msg55.rate_lo", 1.00, "US$ per US$", "tax per dollar of payroll in the first bracket over the threshold, from 2025-26 "
      "(1.50 before)", MSG_S, MSG, "2025-26"),
    r("msg55.rate_hi", 4.75, "US$ per US$", "tax per dollar in the fourth bracket (300-400% of the bracket over), from 2025-26",
      MSG_S, MSG, "2025-26"),

    # Atlanta Braves Holdings
    r("br55.event", 357.8, "US$ million", "the Braves' baseball event revenue, 2025", BR_S, BR, "FY2025"),
    r("br55.broadcast", 188.6, "US$ million", "the Braves' broadcasting revenue, 2025 (local and the shared national money)", BR_S, BR, "FY2025"),
    r("br55.retail", 46.5, "US$ million", "retail and licensing revenue, 2025", BR_S, BR, "FY2025"),
    r("br55.other", 42.1, "US$ million", "other baseball revenue, 2025", BR_S, BR, "FY2025"),
    r("br55.baseball", 635.1, "US$ million", "total baseball revenue, 2025 (595.4 in 2024)", BR_S, BR, "FY2025"),
    r("br55.mixed", 97.4, "US$ million", "revenue of the mixed-use development beside the ballpark, 2025 (67.3 in 2024)", BR_S, BR, "FY2025"),
    r("br55.opcost", 497.0, "US$ million", "baseball operating costs (players, stadium operations), 2025", BR_S, BR, "FY2025"),
    r("br55.salaries_down", 20.3, "US$ million", "the fall in major league player salaries in 2025 against 2024", BR_S, BR, "FY2025"),
    r("br55.oploss", -13.5, "US$ million", "Braves Holdings' operating loss, 2025 (39.7 in 2024)", BR_S, BR, "FY2025"),
    r("br55.park", 722, "US$ million", "total cost of Truist Park, opened in 2017, approximately", BR_S, BR, "2017"),
    r("br55.public", 392, "US$ million", "the part paid by Cobb County, the Cumberland Improvement District and the Authority", BR_S, BR, "2017"),
    r("br55.private", 330, "US$ million", "the part paid by Braves Holdings", BR_S, BR, "2017"),
    r("br55.lease", 30, "years", "the Stadium Operating Agreement with Cobb County and the Authority", BR_S, BR, "2017"),
    r("br55.cbt", 244, "US$ million", "MLB's competitive balance tax threshold on a club's payroll, 2026", BR_S, BR, "2026"),
    r("br55.cbt1", 20, "percent", "the tax on payroll over the threshold in a first year over it", BR_S, BR, "2022-2026"),
    r("br55.cbt2", 30, "percent", "the tax in a second consecutive year", BR_S, BR, "2022-2026"),
    r("br55.cbt3", 50, "percent", "the tax in a third consecutive year or more", BR_S, BR, "2022-2026"),

    # TKO (UFC and WWE)
    r("tko55.ufc", 1502.2, "US$ million", "UFC revenue, 2025 (1,406.2 in 2024)", TKO_S, TKO, "FY2025"),
    r("tko55.ufc_media", 907.7, "US$ million", "UFC media rights, production and content revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.ufc_live", 232.9, "US$ million", "UFC live events and hospitality revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.ufc_partner", 314.3, "US$ million", "UFC partnerships and marketing revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.ufc_consumer", 47.3, "US$ million", "UFC consumer products licensing and other revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.ufc_ebitda", 851.0, "US$ million", "UFC adjusted EBITDA, 2025 (801.0 in 2024)", TKO_S, TKO, "FY2025"),
    r("tko55.wwe", 1709.4, "US$ million", "WWE revenue, 2025 (1,398.1 in 2024)", TKO_S, TKO, "FY2025"),
    r("tko55.wwe_media", 1000.6, "US$ million", "WWE media rights, production and content revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.wwe_live", 412.8, "US$ million", "WWE live events and hospitality revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.wwe_partner", 159.6, "US$ million", "WWE partnerships and marketing revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.wwe_consumer", 136.4, "US$ million", "WWE consumer products licensing and other revenue, 2025", TKO_S, TKO, "FY2025"),
    r("tko55.wwe_ebitda", 896.5, "US$ million", "WWE adjusted EBITDA, 2025 (681.1 in 2024)", TKO_S, TKO, "FY2025"),

    # Formula One
    r("f155.revenue", 3873, "US$ million", "Formula 1's total revenue, 2025 (3,411 in 2024, 3,222 in 2023)", LM_S, LM, "FY2025"),
    r("f155.revenue24", 3411, "US$ million", "Formula 1's total revenue, 2024", LM_S, LM, "FY2024"),
    r("f155.teams", 1400, "US$ million", "team payments from the prize fund, excluding Concorde incentive payments, 2025 "
      "(1,266 in 2024)", LM_S, LM, "FY2025"),
    r("f155.teams24", 1266, "US$ million", "team payments, 2024", LM_S, LM, "FY2024"),
    r("f155.othercost", 1181, "US$ million", "other costs of motorsport revenue, 2025", LM_S, LM, "FY2025"),
    r("f155.promo", 26.7, "percent", "race promotion fees as a share of Formula 1's revenue, 2025 (29.3% in 2024)", LM_S, LM, "FY2025"),
    r("f155.media", 31.3, "percent", "media rights as a share of Formula 1's revenue, 2025 (32.8% in 2024)", LM_S, LM, "FY2025"),
    r("f155.spons", 21.7, "percent", "sponsorship as a share of Formula 1's revenue, 2025 (18.6% in 2024)", LM_S, LM, "FY2025"),

    # Live Nation
    r("lyv55.concerts", 20860.7, "US$ million", "Live Nation's concerts revenue, 2025", LYV_S, LYV, "FY2025"),
    r("lyv55.c_direct", 17437.9, "US$ million", "concerts direct operating expenses (mostly artists' fees and show costs), 2025", LYV_S, LYV, "FY2025"),
    r("lyv55.c_opinc", 85.5, "US$ million", "concerts operating income, 2025 (a loss of 381.9 in 2024)", LYV_S, LYV, "FY2025"),
    r("lyv55.ticketing", 3081.2, "US$ million", "ticketing revenue (Ticketmaster), 2025", LYV_S, LYV, "FY2025"),
    r("lyv55.t_opinc", 899.0, "US$ million", "ticketing operating income, 2025", LYV_S, LYV, "FY2025"),
    r("lyv55.sponsor", 1329.2, "US$ million", "sponsorship and advertising revenue, 2025", LYV_S, LYV, "FY2025"),
    r("lyv55.s_opinc", 773.5, "US$ million", "sponsorship and advertising operating income, 2025", LYV_S, LYV, "FY2025"),
    r("lyv55.tickets", 346, "million tickets", "fee-bearing tickets sold by Ticketmaster, 2025 (340 in 2024)", LYV_S, LYV, "FY2025"),
    r("lyv55.gtv", 37.1, "US$ billion", "gross transaction value of those tickets, 2025", LYV_S, LYV, "FY2025"),
    r("lyv55.fans", 159, "million", "fans at Live Nation's events, 2025, at 55,000 events for over 11,000 artists", LYV_S, LYV, "FY2025"),
    r("lyv55.venues", 460, "venues", "venues Live Nation owns, operates, books exclusively or holds an equity interest in", LYV_S, LYV, "2025-12-31"),

    # Minnesota's stadium money
    r("mn55.f13", 35.2, "US$ million", "the forecast rise in lawful gambling taxes in fiscal 2013 from the stadium law's new "
      "electronic pull-tabs and bingo", DOR_S, DOR, "FY2013", kind="official"),
    r("mn55.f14", 57.9, "US$ million", "the forecast rise in fiscal 2014 and in each year after", DOR_S, DOR, "FY2014"),
    r("mn55.base", 36.9, "US$ million", "lawful gambling tax revenue forecast under the old law (net of refunds)", DOR_S, DOR, "2012-05", kind="official"),
    r("mn55.target", 94.8, "US$ million", "the fiscal 2016 target, the old base plus the forecast rise, at which tax rates were to fall",
      DOR_S, DOR, "FY2016", kind="official"),
    mn("mn55.a13", 36.989, 2013), mn("mn55.a14", 43.692, 2014), mn("mn55.a15", 49.497, 2015), mn("mn55.a16", 56.852, 2016),
    mn("mn55.a17", 64.528, 2017), mn("mn55.a18", 76.331, 2018), mn("mn55.a19", 90.632, 2019), mn("mn55.a20", 80.188, 2020),
    r("mn55.s13", 0.089, "US$ million", "the part of fiscal 2013's receipts above the 2012 base, counted for the stadium", HSE_S, HSE,
      "FY2013", kind="official"),

    # the evidence on stadiums
    r("bch55.studies", 130, "studies", "studies of the local economic effects of teams and venues over more than 30 years, which "
      "'continue to confirm the decades-old consensus of very limited economic impacts'", BCH_S, BCH, "2023", kind="study"),

    # the Works
    wk("wk55.clubs", 30, "clubs", "clubs in the Works' league", 8, 40),
    wk("wk55.median", 160, "US$ million a season", "a median club's local revenue at a .500 record", 80, 400),
    wk("wk55.spread", 0.45, "log points", "spread of market sizes (lognormal)", 0.2, 0.8),
    wk("wk55.tv", 100, "US$ million a club", "national media money a season, per club", 20, 400),
    wk("wk55.pull", 0.8, "elasticity", "how strongly local revenue follows winning percentage", 0.4, 1.0),
    wk("wk55.ops", 0.5, "share", "running costs as a share of what a club takes in at .500", 0.3, 0.7),
    wk("wk55.games", 82, "games", "games a club plays in a season", 16, 162),
    wk("wk55.share", 40, "percent", "share of local revenue pooled in the revenue-sharing case", 10, 60),
    wk("wk55.cap", 100, "US$ million", "the cap on a club's payroll in the capped case", 60, 150),
    wk("wk55.floor", 70, "US$ million", "the floor on a club's payroll in the capped case", 30, 100),
    wk("wk55.relegation", 150, "US$ million", "what a relegated club loses in the open league", 50, 300),
    wk("wk55.drop", 3, "clubs", "places relegated", 1, 4),
    wk("wk55.patron", 30, "US$ million a season", "an owner's subsidy to a club that spends to win", 0, 100),
    wk("wk55.rookies", 25, "percent", "share of the league's talent arriving each season as new players", 10, 40),
    wk("wk55.local", 60, "percent", "share of a venue's spending that local people would have spent nearby anyway", 30, 90),
    wk("wk55.leak", 50, "percent", "share of the rest that leaves the area at once (players' pay, the league)", 20, 70),
    wk("wk55.mult", 1.6, "times", "the multiplier an economic-impact study applies", 1.2, 2.5),
    wk("wk55.rate", 5, "percent", "the interest rate on a public stadium's bonds", 2, 7),
)

# Beyond America and Europe (checked 2026-12-03): cricket's media rights in India, a Korean music company's concerts and
# China's largest ticket seller. Converted to dollars in compute.py at the average of the Federal Reserve's H.10 monthly rates
# over the year named (the Filing Room's fred_banks extract).
C3 = "2026-12-03"
BCCI = ("https://www.bcci.tv/news/article/bcci-announces-the-successful-bidders-for-acquiring-the-media-rights-for-the-indian-"
        "premier-league-seasons-2023-2027")
BCCI_S = ("Board of Control for Cricket in India, media advisory, 'BCCI announces the successful bidders for acquiring the Media "
          "Rights for the Indian Premier League Seasons 2023-2027' (15 June 2022)")
HYBE = "https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260320000802"
HYBE_S = ("HYBE Co., Ltd., business report (사업보고서) for 2025, filed with the Financial Supervisory Service's DART on 20 March "
          "2026, II.4 'Sales' (consolidated, KRW million)")
DAMAI = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0527/2026052701486.pdf"
DAMAI_S = ("Damai Entertainment Holdings Limited (formerly Alibaba Pictures Group), annual results announcement for the year "
           "ended 31 March 2026 (HKEX, 27 May 2026), 'Segment Information'")


def r3(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C3, kind, note=note, parts=P)


add(
    r3("ipl55.rights", 48390.32, "INR crore", "the Indian Premier League's media rights for the five seasons 2023-2027, sold by "
       "e-auction on 12-14 June 2022 ('a cumulative figure of INR 48,390.32 crores'; a crore is ten million)", BCCI_S, BCCI,
       "seasons 2023-2027", kind="press", note="the seller's own announcement of the auction's result"),
    r3("ipl55.seasons", 5, "seasons", "IPL seasons covered by the 2022 media-rights sale (2023 to 2027)", BCCI_S, BCCI,
       "seasons 2023-2027", kind="press", note="the seller's own announcement of the auction's result"),
    r3("hybe55.concerts", 763949, "KRW million", "HYBE's concert revenue (concerts, fan meetings and the like), 2025; 28.83% of "
       "revenue", HYBE_S, HYBE, "FY2025"),
    r3("hybe55.concerts23", 359111, "KRW million", "HYBE's concert revenue, 2023", HYBE_S, HYBE, "FY2023"),
    r3("hybe55.music", 772960, "KRW million", "HYBE's revenue from albums and digital music, 2025; 29.17% of revenue", HYBE_S, HYBE,
       "FY2025"),
    r3("hybe55.revenue", 2649870, "KRW million", "HYBE's consolidated revenue, 2025", HYBE_S, HYBE, "FY2025"),
    r3("damai55.live", 2275.514, "CNY million", "Damai's live entertainment content and technology segment (ticketing, on-site "
       "services, its own shows): revenue, year to 31 March 2026 (2,057.205 the year before)", DAMAI_S, DAMAI,
       "FY2026 (to 2026-03-31)"),
    r3("damai55.live_result", 1185.848, "CNY million", "that segment's result (revenue less cost of sales and services and "
       "allocated selling and marketing expenses), year to 31 March 2026", DAMAI_S, DAMAI, "FY2026 (to 2026-03-31)"),
    r3("damai55.shows", 400000, "shows", "shows for which Damai provided ticketing services, year to 31 March 2026 ('over "
       "400,000 shows')", DAMAI_S, DAMAI, "FY2026 (to 2026-03-31)"),
    r3("damai55.alibaba", 53.56, "percent", "Alibaba Group's ownership of Damai Entertainment Holdings at 31 March 2026",
       DAMAI_S, DAMAI, "2026-03-31"),
)
