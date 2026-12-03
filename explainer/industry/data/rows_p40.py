"""Register rows for Part 40, *Video Games*.  Checked 2026-11-29.

Take-Two's Forms 10-K for fiscal 2024, 2025 and 2026, its 10-Q for the quarter to September 2026 and its Forms 8-K of 9 and
20 November 2026; Electronic Arts' 10-K for fiscal 2026 and its Form 8-K of 4 August 2026; Activision Blizzard's Form 8-K
of 13 October 2023; Microsoft's 10-K for fiscal 2026; Sony's Form 20-F for the year to March 2026; Roblox's 10-Q for the
third quarter of 2026; and the orders in *Epic Games v. Apple* (N.D. Cal., 10 September 2021 and 30 April 2025).  Series
are the Filing Room's SEC and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (40,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
TT24 = SEC + "946581/000162828024024623/ttwo-20240331.htm"
TT25 = SEC + "946581/000162828025026694/ttwo-20250331.htm"
TT26 = SEC + "946581/000162828026037434/ttwo-20260331.htm"
TTQ = SEC + "946581/000162828026072254/ttwo-20260930.htm"
TTER = SEC + "946581/000162828026072175/ttwo2q27earningsrelease.htm"
GTA = SEC + "946581/000162828026075217/exhibit9918k.htm"
EA26 = SEC + "712515/000162828026033617/ea-20260331.htm"
EA8K = SEC + "712515/000114036126031157/ef20079099_8k.htm"
ATVI8K = SEC + "718877/000110465923108985/tm2328253d1_8k.htm"
MSFT = SEC + "789019/000119312526323660/msft-20260630.htm"
SONY = SEC + "313838/000119312526274893/d28719d20f.htm"
RBLXQ = SEC + "1315098/000162828026068253/rblx-20260930.htm"
CL = "https://storage.courtlistener.com/recap/gov.uscourts.cand.364265/"
EPIC21 = CL + "gov.uscourts.cand.364265.812.0.pdf"
EPIC25 = CL + "gov.uscourts.cand.364265.1508.0.pdf"
E21 = "Epic Games, Inc. v. Apple Inc., No. 4:20-cv-05640-YGR (N.D. Cal.), Rule 52 Order after trial, 10 September 2021"
E25 = "Epic Games, Inc. v. Apple Inc. (N.D. Cal.), Order granting Epic's motion to enforce injunction, 30 April 2025"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def sony(key, value, definition, fact="FY2025"):
    return r(key, value, "yen billion", definition, "Sony Group, Form 20-F for the year to 31 March 2026", SONY, fact)


add(
    # Take-Two and Grand Theft Auto VI
    r("tt40.fall25", 1, "flag", "'Rockstar Games continues to invest in the franchise and plans to release Grand Theft Auto VI in the Fall of calendar 2025'", "Take-Two Interactive, Form "
      "10-K for fiscal 2024 (filed 22 May 2024)", TT24, "2024-05-22"),
    r("tt40.may26", 1, "flag", "'Grand Theft Auto VI, which was expected to launch in Fall of Calendar 2025, is now planned for release on "
      "May 26, 2026'", "Take-Two Interactive, Form 10-K for fiscal 2025 (filed 20 May 2025)", TT25, "2025-05-20"),
    r("tt40.nov26", 1, "flag", "'Grand Theft Auto VI is planned for release on November 19, 2026, during our fiscal year 2027'",
      "Take-Two Interactive, Form 10-K for fiscal 2026 (filed 22 May 2026)", TT26, "2026-05-22"),
    r("tt40.dayone", 3.79, "US$ billion", "'Grand Theft Auto VI day one retail sales reached $3.79 billion', 'based on company estimates "
      "through end of day November 19th worldwide'; '32.5 million units pre-release'", "Rockstar Games and Take-Two, press release, "
      "20 November 2026 (Form 8-K, exhibit 99.1)", GTA, "2026-11-19", kind="press", note="the company's own estimate"),
    r("tt40.prerelease", 32.5, "million units", "Grand Theft Auto VI units sold before release", "Rockstar Games and Take-Two, press release, "
      "20 November 2026 (Form 8-K, exhibit 99.1)", GTA, "2026-11-19", kind="press", note="the company's own count"),
    r("tt40.gta5", 225, "million units", "Grand Theft Auto V, released in 2013, 'has sold-in over 225 million units worldwide'; the series "
      "'over 465 million'; it 'includes access to Grand Theft Auto Online'", "Take-Two Interactive, Form 10-K for fiscal 2026", TT26,
      "2026-03-31"),
    r("tt40.series", 465, "million units", "'its Grand Theft Auto series ... has sold-in over 465 million units worldwide'; 'Grand Theft Auto "
      "V, which was released in 2013, has sold-in over 225 million units'", "Take-Two Interactive, Form 10-K for fiscal 2026", TT26,
      "2026-05"),
    r("tt40.nb26", 6.721, "US$ billion", "Net Bookings, fiscal 2026 ($5,648.0m in fiscal 2025), up 19%", "Take-Two Interactive, Form 10-K "
      "for fiscal 2026", TT26, "FY2026"),
    r("tt40.nb25", 5.648, "US$ billion", "Net Bookings, fiscal 2025", "Take-Two Interactive, Form 10-K for fiscal 2026", TT26, "FY2025"),
    r("tt40.rcs", 78.1, "percent", "recurrent consumer spending ('virtual currency, add-on content, in-game purchases, and in-game "
      "advertising') as a share of net revenue, fiscal 2026 ($5,196.6m)", "Take-Two Interactive, Form 10-K for fiscal 2026", TT26, "FY2026"),
    r("tt40.mobile", 50.1, "percent", "mobile's share of net revenue, fiscal 2026", "Take-Two Interactive, Form 10-K for fiscal 2026", TT26, "FY2026"),
    r("tt40.guide_lo", 8.0, "US$ billion", "Net Bookings outlook for fiscal 2027, low end ('reiterates expectation for Net Bookings of $8.0 "
      "to $8.2 billion')", "Take-Two Interactive, earnings release, 9 November 2026 (Form 8-K, exhibit 99.1)", TTER, "2026-11-09"),
    r("tt40.guide_hi", 8.2, "US$ billion", "Net Bookings outlook for fiscal 2027, high end", "Take-Two Interactive, earnings release, 9 "
      "November 2026 (Form 8-K, exhibit 99.1)", TTER, "2026-11-09"),
    r("tt40.q2", 1.6013, "US$ billion", "Net Bookings in the quarter to September 2026 ($1,960.5m a year before); first half $2,987.2m "
      "($3,383.6m)", "Take-Two Interactive, Form 10-Q for the quarter to 30 September 2026", TTQ, "2026-09-30"),
    r("tt40.q2prev", 1.9605, "US$ billion", "Net Bookings in the quarter to September 2025", "Take-Two Interactive, Form 10-Q for the "
      "quarter to 30 September 2026", TTQ, "2025-09-30"),
    r("tt40.h1", 2.9872, "US$ billion", "Net Bookings in the first half of fiscal 2027", "Take-Two Interactive, Form 10-Q for the quarter "
      "to 30 September 2026", TTQ, "2026-09-30"),

    # Electronic Arts, Activision, Microsoft, Sony
    r("ea40.price", 210, "US$ per share", "cash paid per share when Electronic Arts was acquired on 4 August 2026 by a consortium of 'The "
      "Public Investment Fund (\"PIF\"), private investment funds affiliated with Silver Lake ... and ... Affinity Partners', under a merger "
      "agreement of 28 September 2025", "Electronic Arts, Form 8-K, 4 August 2026", EA8K, "2026-08-04"),
    r("ea40.nb26", 8.026, "US$ billion", "net bookings, fiscal 2026 ($7,355m in fiscal 2025), 'primarily driven by sales related to our "
      "global football, Battlefield, and American football franchises'", "Electronic Arts, Form 10-K for fiscal 2026", EA26, "FY2026"),
    r("ea40.rev26", 7.531, "US$ billion", "total net revenue, fiscal 2026 ($7,463m in fiscal 2025); net bookings are 'calculated by adding "
      "total net revenue to the change in deferred net revenue'", "Electronic Arts, Form 10-K for fiscal 2026", EA26, "FY2026"),
    r("ea40.live", 71, "percent", "'live services and other net revenue represented 71 percent of our total net revenue during fiscal year "
      "2026'", "Electronic Arts, Form 10-K for fiscal 2026", EA26, "FY2026"),
    r("ea40.ut", 1, "flag", "'Ultimate Team allows players to collect current and former players in order to build and compete as a "
      "personalized team. Live services net revenue generated from extra content purchased within Ultimate Team ... is material to our "
      "business'", "Electronic Arts, Form 10-K for fiscal 2026", EA26, "FY2026"),
    r("at40.price", 95, "US$ per share", "cash paid per Activision Blizzard share when Microsoft completed its purchase on 13 October 2023, "
      "under a merger agreement of 18 January 2022", "Activision Blizzard, Form 8-K, 13 October 2023", ATVI8K, "2023-10-13"),
    r("ms40.total", 75.4, "US$ billion", "'we completed our acquisition of Activision Blizzard, Inc. ... for a total purchase price of $75.4 "
      "billion, consisting primarily of cash'", "Microsoft, Form 10-K for fiscal 2026", MSFT, "2023-10-13"),
    r("ms40.xbox26", 21.790, "US$ billion", "XBOX revenue, fiscal 2026 ($23,455m in fiscal 2025, $21,503m in fiscal 2024); 'XBOX revenue "
      "decreased $1.7 billion or 7% driven by declines in XBOX content and services and XBOX hardware'", "Microsoft, Form 10-K for fiscal "
      "2026", MSFT, "FY2026"),
    r("ms40.xbox25", 23.455, "US$ billion", "XBOX revenue, fiscal 2025", "Microsoft, Form 10-K for fiscal 2026", MSFT, "FY2025"),
    r("ms40.xbox24", 21.503, "US$ billion", "XBOX revenue, fiscal 2024", "Microsoft, Form 10-K for fiscal 2026", MSFT, "FY2024"),
    sony("so40.sales", 4685.651, "Game & Network Services segment sales, year to March 2026 (¥4,670.0bn a year before)"),
    sony("so40.op", 463.258, "Game & Network Services operating income, year to March 2026 (¥414.8bn; ¥290.2bn two years before)"),
    sony("so40.op24", 414.819, "Game & Network Services operating income, year to March 2025", "FY2024"),
    sony("so40.op23", 290.184, "Game & Network Services operating income, year to March 2024", "FY2023"),
    sony("so40.sw", 2415.305, "digital software and add-on content sales, year to March 2026"),
    sony("so40.net", 763.126, "network services sales, year to March 2026"),
    sony("so40.hw", 1391.622, "hardware and others sales, year to March 2026"),
    sony("so40.sw23", 1934.586, "digital software and add-on content sales, year to March 2024", "FY2023"),
    sony("so40.net23", 545.537, "network services sales, year to March 2024", "FY2023"),
    sony("so40.hw23", 1692.871, "hardware and others sales, year to March 2024", "FY2023"),

    # Roblox
    r("rb40.dau", 138, "million", "average daily active users, third quarter of 2026; 'only approximately 1.8 million represented our average "
      "daily unique paying users'", "Roblox, Form 10-Q for the third quarter of 2026", RBLXQ, "2026-09-30"),
    r("rb40.payers", 1.8, "million", "average daily unique paying users, third quarter of 2026", "Roblox, Form 10-Q for the third quarter of "
      "2026", RBLXQ, "2026-09-30"),
    r("rb40.perdau", 0.13, "US$ a day", "average daily bookings per DAU, third quarter of 2026", "Roblox, Form 10-Q for the third quarter of "
      "2026", RBLXQ, "2026-09-30"),
    r("rb40.perpayer", 9.98, "US$ a day", "average daily bookings per daily unique paying user, third quarter of 2026", "Roblox, Form 10-Q "
      "for the third quarter of 2026", RBLXQ, "2026-09-30"),
    r("rb40.top50", 51, "percent", "share of in-game hours 'spent in the top 50 games in the month ended December 31, 2025'", "Roblox, Form "
      "10-Q for the third quarter of 2026", RBLXQ, "2025-12"),
    r("rb40.q3", 1.697, "US$ billion", "bookings, third quarter of 2026 ($1,922m a year before); first nine months $4,985m ($4,567m)",
      "Roblox, Form 10-Q for the third quarter of 2026", RBLXQ, "2026-09-30"),
    r("rb40.q3prev", 1.922, "US$ billion", "bookings, third quarter of 2025", "Roblox, Form 10-Q for the third quarter of 2026", RBLXQ, "2025-09-30"),
    r("rb40.devex", 0.403, "US$ billion", "developer exchange fees paid to creators, third quarter of 2026 ($1,189m in the first nine "
      "months)", "Roblox, Form 10-Q for the third quarter of 2026", RBLXQ, "2026-09-30"),

    # The court
    r("ep40.cut", 30, "percent", "under its in-app purchase system 'Apple collects payments made to developers, remits 70% to the developers, "
      "and keeps a 30% commission. This rate has largely remained unchanged since the inception'", E21, EPIC21, "2021-09-10", kind="official"),
    r("ep40.games", 70, "percent", "'gaming apps account for approximately 70% of all App Store revenues. This 70% of revenue is generated by "
      "less than 10% of all App Store consumers'", E21, EPIC21, "2021", kind="official"),
    r("ep40.margin", 75, "percent", "Epic's expert 'calculated operating margins to be over 75% for both fiscal years 2018 and 2019' for "
      "the App Store", E21, EPIC21, "2019", kind="official", note="an expert's estimate as described by the court"),
    r("ep40.egs", 12, "percent", "the Epic Games Store 'charges a 12% commission' ('an 88/12 split of all revenues to developers')", E21,
      EPIC21, "2021", kind="official"),
    r("ep40.ruling", 1, "flag", "'although Epic Games has not proven a present antitrust violation, the anti-steering provisions \"threaten[] "
      "an incipient violation of an antitrust law\" by preventing informed choice among users of the iOS platform'", E21, EPIC21,
      "2021-09-10", kind="official"),
    r("ep40.link", 27, "percent", "after the injunction, Apple's 'New policy charging developers 27% on link-out purchases instead of IAP's "
      "30%'", E25, EPIC25, "2025-04-30", kind="official"),
    r("ep40.contempt", 1, "flag", "'This is an injunction, not a negotiation. There are no do-overs once a party willfully disregards a court "
      "order'; Apple enjoined from 'Imposing any commission or any fee on purchases that consumers make outside an app'; the matter "
      "referred to the United States Attorney 'to investigate whether criminal contempt proceedings are appropriate'",
      E25, EPIC25, "2025-04-30", kind="official"),

    # The Works
    wk("wk40.sigma_seq", 0.6, "log sd", "spread of a sequel's revenue multiple, against 1.1 for an original title", 0.3, 0.9),
    wk("wk40.mu_seq", -0.1, "log mean", "log of a sequel's median revenue multiple, against -0.6 for an original", -0.4, 0.2),
    wk("wk40.households", 100e6, "households", "households that might buy a console in a generation", 50e6, 200e6),
    wk("wk40.cost", 500, "US$", "cost to make a console at launch, falling 8% a year", 350, 650),
    wk("wk40.spend", 60, "US$ a year", "what an owner spends on games a year with the launch library, before the fee", 30, 150),
    wk("wk40.rival", 499, "US$", "the rival console's price", 399, 599),
    wk("wk40.fee", 0.30, "share", "the platform's fee on each game sold", 0.12, 0.5),
    wk("wk40.devcost", 30e6, "US$", "cost to make a game", 5e6, 300e6),
    wk("wk40.card", 0.03, "share", "what a developer pays a card processor on a purchase made on its own website", 0.02, 0.04),
    wk("wk40.elasticity", 3.0, "power", "how strongly developers choose the platform that pays them more", 1.0, 5.0),
)

# The wider landscape (checked 2026-12-03): Tencent's annual results on HKEXnews, Nintendo's consolidated highlights, Krafton's
# IR factsheet, NetEase's Form 20-F, CD Projekt's key financial data with the ECB's zloty rate, and the Government of India's
# backgrounder on the Promotion and Regulation of Online Gaming Act, 2025.
C2 = "2026-12-03"
TCEH = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0318/2026031800388.pdf"
TCE = "Tencent Holdings, announcement of the annual results for the year ended 31 December 2025 (HKEXnews, 18 March 2026), p.3"
NIN = "https://www.nintendo.co.jp/ir/pdf/2026/260508e.pdf"
NINS = "Nintendo Co., Ltd., Consolidated Financial Highlights, 8 May 2026, p.1"
KRF = "https://www.krafton.com/wp-content/uploads/2026/05/KOR-Factsheet_1Q26.xlsx"
KRFS = "KRAFTON, Inc., IR factsheet for the first quarter of 2026, consolidated income statement (K-IFRS)"
NTES = SEC + "1110646/000110465926043468/ntes-20251231x20f.htm"
CDP = "https://www.cdprojekt.com/en/investors/financial-summary-report/"
CDPS = "CD PROJEKT S.A., key financial data (investor relations, financial summary report)"
ECB = "https://data-api.ecb.europa.eu/service/data/EXR/A.PLN.EUR.SP00.A"
PIB = "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/apr/doc2026430859401.pdf"
PIBS = "Press Information Bureau, Government of India, 'A New Era of Online Gaming Governance', backgrounder, 30 April 2026"


def r2(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, note=note, parts=P)


KR_REV = {2021: 1885352, 2022: 1854016, 2023: 1910576, 2024: 2709774, 2025: 3326554}
KR_OP = {2021: 650608, 2022: 751607, 2023: 768046, 2024: 1182488, 2025: 1054381}
CD_REV = {2021: 888172, 2022: 952576, 2023: 1230199, 2024: 798372, 2025: 866989}
CD_EBIT = {2021: 232903, 2022: 377347, 2023: 469040, 2024: 366548, 2025: 470648}

add(
    r2("tc40.domestic", 164.2, "RMB billion", "'Domestic Games revenues were RMB164.2 billion, up 18% year-on-year', year to 31 December 2025",
       TCE, TCEH, "FY2025"),
    r2("tc40.intl", 77.4, "RMB billion", "'International Games revenues were RMB77.4 billion, up 33% year-on-year ... reflecting higher revenues "
       "from Supercell's games and PUBG MOBILE'", TCE, TCEH, "FY2025"),
    r2("ni40.sales", 2313.051, "yen billion", "net sales, year to 31 March 2026 (¥1,164,922m a year before)", NINS, NIN, "FY2026 (to 2026-03-31)"),
    r2("ni40.op", 360.117, "yen billion", "operating profit, year to 31 March 2026 (¥282,553m a year before)", NINS, NIN, "FY2026 (to 2026-03-31)"),
    r2("ni40.gp", 908.956, "yen billion", "gross profit, year to 31 March 2026 (cost of sales ¥1,404,094m)", NINS, NIN, "FY2026 (to 2026-03-31)"),
    r2("ni40.gp25", 710.168, "yen billion", "gross profit, year to 31 March 2025 (cost of sales ¥454,754m)", NINS, NIN, "FY2025 (to 2025-03-31)"),
    r2("ni40.sw2", 19.86, "million units", "'Nintendo Switch 2 got off to a good start following its launch in June' 2025; hardware 'sales volume "
       "reach[ed] 19.86 million units for the full term' to March 2026", NINS, NIN, "FY2026 (to 2026-03-31)"),
    r2("ni40.sales25", 1164.922, "yen billion", "net sales, year to 31 March 2025", NINS, NIN, "FY2025 (to 2025-03-31)"),
    r2("ni40.op25", 282.553, "yen billion", "operating profit, year to 31 March 2025", NINS, NIN, "FY2025 (to 2025-03-31)"),
    r2("ne40.games", 92.1, "RMB billion", "'Net revenues from games and related value-added services increased by 10.2% to RMB92.1 billion "
       "(US$13.2 billion) in 2025'; 81.9% of total net revenues", "NetEase, Inc., Form 20-F for 2025 (filed 15 April 2026)", NTES, "FY2025"),
    *[r2(f"kr40.rev{y % 100}", v / 1e3, "KRW billion", f"revenue (매출액), {y}", KRFS, KRF, f"FY{y}") for y, v in KR_REV.items()],
    *[r2(f"kr40.op{y % 100}", v / 1e3, "KRW billion", f"operating profit (영업이익), {y}", KRFS, KRF, f"FY{y}") for y, v in KR_OP.items()],
    *[r2(f"cd40.rev{y % 100}", v / 1e3, "PLN million", f"sales revenues, {y}", CDPS, CDP, f"FY{y}") for y, v in CD_REV.items()],
    *[r2(f"cd40.ebit{y % 100}", v / 1e3, "PLN million", f"EBIT, {y}", CDPS, CDP, f"FY{y}") for y, v in CD_EBIT.items()],
    r2("ecb40.pln", 4.2396576, "zloty per euro", "euro foreign exchange reference rate, Polish zloty, annual average of 2025", "European "
       "Central Bank, euro foreign exchange reference rates (series EXR.A.PLN.EUR.SP00.A)", ECB, "2025", kind="official"),
    r2("in40.market", 232, "INR billion", "'The Indian market generated INR 232 billion in 2024. 77 per cent of this revenue came from "
       "transaction-based games'", PIBS, PIB, "2024", kind="official", note="the government's figure; the backgrounder does not name its source"),
    r2("in40.money", 77, "percent", "share of India's online gaming revenue in 2024 that 'came from transaction-based games'", PIBS, PIB,
       "2024", kind="official", note="the government's figure; the backgrounder does not name its source"),
    r2("in40.ban", 1, "flag", "'The Act imposes a complete ban on all forms of online money games. This applies to games of chance, games of "
       "skill, and any mix of the two'; the Act was 'enacted by Parliament in August 2025' and its Rules come into force on 1 May 2026",
       PIBS, PIB, "2026-05-01", kind="official"),
)
