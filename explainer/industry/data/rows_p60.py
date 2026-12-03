"""Register rows for Part 60, *Decline*.  Checked 2026-12-02.

Altria's Forms 10-K for 2015, 2020 and 2025; Eastman Kodak's for 2001, 2005 and 2008; McClatchy's for 2006 and 2008 and
its 8-K of February 2020; The New York Times's 10-K for 2025; Blockbuster's 10-Ks for 2004 and 2009 and its 8-K of
September 2010; Sears Holdings' 10-Ks for 2007 and 2017 and its 8-K of October 2018; Peabody's 10-K for 2015 and its 8-K
of April 2016; the UK government's press releases of June 2021 and November 2024; the NCHS's wireless substitution report
of June 2025; the RIAA's year-end report for 2025; Fujifilm's history page; the abstracts of Ghemawat and Nalebuff
(1985), Whinston (1988) and Lieberman (1990); and the assumptions of the Works' decline.  Newspapers are the Filing
Room's Pew extract (``pew_newspapers``), coal the EIA's (``eia_coal``), output, jobs and store sales FRED's
(``fred_decline``) and the companies' accounts the SEC extract (``sec_decline``).
"""

from explainer.industry.register import Row, add

C = "2026-12-02"
P = (60,)
EDGAR = "https://www.sec.gov/Archives/edgar/data/"
MO25 = EDGAR + "764180/000076418026000017/mo-20251231.htm"
MO25_S = "Altria Group, Form 10-K for 2025"
MO20 = EDGAR + "764180/000076418021000037/mo-20201231.htm"
MO20_S = "Altria Group, Form 10-K for 2020"
MO15 = EDGAR + "764180/000076418016000128/a2015form10-k.htm"
MO15_S = "Altria Group, Form 10-K for 2015"
EK01 = EDGAR + "31235/000003123502000002/ek10-k2001.txt"
EK01_S = "Eastman Kodak, Form 10-K for 2001 (summary of operating data)"
EK05 = EDGAR + "31235/000120677406000357/ek111562.htm"
EK05_S = "Eastman Kodak, Form 10-K for 2005 (summary of operating data)"
MNI06 = EDGAR + "1056087/000119312507044347/d10k.htm"
MNI06_S = "The McClatchy Company, Form 10-K for 2006"
MNI08 = EDGAR + "1056087/000119312509042891/d10k.htm"
MNI08_S = "The McClatchy Company, Form 10-K for 2008 (selected financial data)"
MNI8K = EDGAR + "1056087/000105608720000005/mni-20200212x8k.htm"
MNI8K_S = "The McClatchy Company, Form 8-K of 13 February 2020, Item 1.03"
GCI19 = EDGAR + "1579684/000157968420000006/gci-20191231x10k.htm"
GCI19_S = "Gannett Co., Inc. (formerly New Media Investment Group), Form 10-K for 2019"
NYT = EDGAR + "71691/000007169126000011/nyt-20251231.htm"
NYT_S = "The New York Times Company, Form 10-K for 2025"
BB04 = EDGAR + "1085734/000119312505063510/d10k.htm"
BB04_S = "Blockbuster Inc., Form 10-K for 2004"
BB09 = EDGAR + "1085734/000119312510058339/d10k.htm"
BB09_S = "Blockbuster Inc., Form 10-K for 2009 (filed 16 March 2010)"
BB8K = EDGAR + "1085734/000119312510215765/d8k.htm"
BB8K_S = "Blockbuster Inc., Form 8-K of 23 September 2010, Item 1.03"
SH07 = EDGAR + "1310067/000119312508065062/d10k.htm"
SH07_S = "Sears Holdings, Form 10-K for the year to 2 February 2008"
SH17 = EDGAR + "1310067/000131006718000006/shld201710k.htm"
SH17_S = "Sears Holdings, Form 10-K for the year to 3 February 2018"
SH8K = EDGAR + "1310067/000119312518298778/d647911d8k.htm"
SH8K_S = "Sears Holdings, Form 8-K of 15 October 2018, Item 1.03"
JCP8K = EDGAR + "1166126/000119312520144411/d813078d8k.htm"
JCP8K_S = "J. C. Penney Company, Form 8-K of 18 May 2020, Item 1.03"
BTU15 = EDGAR + "1064728/000106472816000157/btu-20151231x10k.htm"
BTU15_S = "Peabody Energy, Form 10-K for 2015"
BTU8K = EDGAR + "1064728/000119312516539191/d119913d8k.htm"
BTU8K_S = "Peabody Energy, Form 8-K of 13 April 2016, Item 1.03"
FR = "https://www.federalregister.gov/documents/2025/04/14/2025-06380/reinvigorating-americas-beautiful-clean-coal-industry-and-amending-executive-order-14241"
FR_S = "Federal Register (documents 2025-06380, 2026-03156 and 2026-08010)"
UK21 = "https://www.gov.uk/government/news/end-to-coal-power-brought-forward-to-october-2024"
UK21_S = "UK government press release, 'End to coal power brought forward to October 2024', 30 June 2021"
UK24 = "https://www.gov.uk/government/news/new-coal-mining-licences-will-be-banned"
UK24_S = "UK government press release, 'New coal mining licences will be banned', 14 November 2024"
CDC = "https://www.cdc.gov/nchs/data/nhis/earlyrelease/wireless202506.pdf"
CDC_S = ("NCHS, 'Wireless Substitution: Early Release of Estimates from the National Health Interview Survey, "
         "July-December 2024' (June 2025), Table 1")
RIAA = "https://www.riaa.com/wp-content/uploads/2026/03/RIAA-Year-End-Revenue-2025.pdf"
RIAA_S = "RIAA, Year-End 2025 Recorded Music Revenue Report (US wholesale dollar value)"
FUJI = "https://holdings.fujifilm.com/en/about/history"
FUJI_S = "FUJIFILM Holdings, 'History of Fujifilm Group' (the company's own account)"
GN = "https://ideas.repec.org/a/rje/randje/v16y1985isummerp184-194.html"
GN_S = "Ghemawat and Nalebuff, 'Exit', RAND Journal of Economics (1985), abstract"
WH = "https://ideas.repec.org/a/rje/randje/v19y1988iwinterp568-588.html"
WH_S = "Whinston, 'Exit with Multiplant Firms', RAND Journal of Economics (1988), abstract"
LB = "https://ideas.repec.org/a/rje/randje/v21y1990iwinterp538-554.html"
LB_S = "Lieberman, 'Exit from Declining Industries: \"Shakeout\" or \"Stakeout\"?', RAND Journal of Economics (1990), abstract"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # cigarettes
    r("mo60.ship25", 61.8, "bn cigarettes", "'Total smokeable products segment's cigarettes shipment volume in the United "
      "States was 61.8 billion units in 2025, a decrease of 10.0% from 2024'", MO25_S, MO25, "2025"),
    r("mo60.ship20", 101.4, "bn cigarettes", "cigarettes shipment volume in the United States, 2020 ('a decrease of 0.4% "
      "from 2019')", MO20_S, MO20, "2020"),
    r("mo60.ship15", 126.0, "bn cigarettes", "PM USA's 'total cigarette shipment volume in the United States of "
      "approximately 126.0 billion units in 2015'", MO15_S, MO15, "2015"),
    r("mo60.fall25", 10.0, "percent", "the fall in Altria's US cigarette shipment volume, 2025 against 2024", MO25_S, MO25, "2025"),
    r("mo60.ind_q4", 6.5, "percent", "'total estimated domestic cigarette industry volume declined by 6.5% in the fourth "
      "quarter of 2025' (adjusted for trade inventory movements and other factors); third quarter: 8%", MO25_S, MO25,
      "Q4 2025"),
    r("mo60.marlboro", 59.4, "percent", "Marlboro's retail share of the premium segment, 2025", MO25_S, MO25, "2025"),

    # film
    r("ek60.sales00", 13.994, "USD bn", "Eastman Kodak net sales, 2000 (1999: $14.089bn; 2001: $13.234bn)", EK01_S, EK01, "2000"),
    r("ek60.ops00", 2.214, "USD bn", "Eastman Kodak earnings from operations, 2000 (2001: $0.345bn)", EK01_S, EK01, "2000"),
    r("ek60.sales05", 14.268, "USD bn", "Eastman Kodak net sales from continuing operations, 2005 (loss before interest "
      "and other items: $0.599bn)", EK05_S, EK05, "2005"),
    r("fuji60.moves", 2006, "year", "Fujifilm's history: holding company structure (2006); Toyama Chemical (2008); "
      "biologics contract manufacturing, Diosynth RTP and MSD Biologics (2011); SonoSite ultrasound (2012); Cellular "
      "Dynamics (2015); Wako Pure Chemical (2017); Irvine Scientific (2018)", FUJI_S, FUJI, "2006-2018", kind="press",
      note="the company's own history page; dates only, no figures"),

    # newspapers
    r("mni60.kr", 4.6, "USD bn", "McClatchy's purchase of Knight Ridder, 27 June 2006: 'The total purchase price was "
      "approximately $4.6 billion. In addition, the Company assumed $1.9 billion in Knight Ridder long-term debt'; Knight "
      "Ridder published 32 daily newspapers in 29 markets", MNI06_S, MNI06, "2006-06-27"),
    r("mni60.debt", 1.9, "USD bn", "Knight Ridder's long-term debt assumed by McClatchy", MNI06_S, MNI06, "2006-06-27"),
    r("mni60.rev05", 0.807, "USD bn", "McClatchy's revenues, 2005, before Knight Ridder", MNI08_S, MNI08, "2005"),
    r("mni60.rev07", 2.260, "USD bn", "McClatchy's revenues, 2007, its first full year with Knight Ridder (advertising "
      "$1.912bn)", MNI08_S, MNI08, "2007"),
    r("mni60.impair07", 2.992, "USD bn", "McClatchy's goodwill and masthead impairment, 2007 (operating loss: $2.566bn)",
      MNI08_S, MNI08, "2007"),
    r("mni60.ch11", 2020, "year", "McClatchy filed for chapter 11 on 13 February 2020 (Southern District of New York)",
      MNI8K_S, MNI8K, "2020-02-13"),
    r("gci60.merge", 2019, "year", "'On November 19, 2019, New Media completed its acquisition of Gannett Co., Inc.' and "
      "took its name; the combined company published 261 daily newspapers", GCI19_S, GCI19, "2019-11-19"),
    r("gci60.dailies", 261, "newspapers", "Gannett's daily newspapers after the combination, including USA TODAY", GCI19_S,
      GCI19, "2019-12-31"),
    r("nyt60.subs", 12.78, "million", "The New York Times's total subscribers at 31 December 2025 (paid digital-only: "
      "12.21 million), 'more than at any point in our history'", NYT_S, NYT, "2025-12-31"),
    r("nyt60.digital", 12.21, "million", "The New York Times's paid digital-only subscribers, 31 December 2025", NYT_S, NYT,
      "2025-12-31"),
    r("nyt60.aim", 15, "million", "'Our current aim is to reach 15 million total subscribers by year-end 2027'", NYT_S, NYT,
      "aim for 2027"),

    # stores, rental, landlines
    r("bb60.stores04", 9100, "stores", "Blockbuster: 'approximately 9,100 stores in the United States, its territories and "
      "24 other countries as of December 31, 2004'", BB04_S, BB04, "2004-12-31"),
    r("bb60.rev04", 6.053, "USD bn", "Blockbuster's revenues, 2004 (2003: $5.912bn)", BB04_S, BB04, "2004"),
    r("bb60.stores09", 6520, "stores", "Blockbuster's stores at 3 January 2010 (4,018 in the United States; 7,830 at the "
      "end of 2007)", BB09_S, BB09, "2010-01-03"),
    r("bb60.rev09", 4.062, "USD bn", "Blockbuster's revenues, 2009 (operating loss $355m)", BB09_S, BB09, "2009"),
    r("bb60.doubt", 2010, "year", "Blockbuster's 10-K of 16 March 2010: 'These factors raise substantial doubt about our "
      "ability to continue as a going concern'", BB09_S, BB09, "2010-03-16"),
    r("bb60.ch11", 2010, "year", "Blockbuster filed for chapter 11 on 23 September 2010 (Southern District of New York, "
      "case 10-14997)", BB8K_S, BB8K, "2010-09-23"),
    r("shld60.stores07", 3467, "stores", "Sears Holdings: 2,317 full-line and 1,150 specialty retail stores in the United "
      "States (Kmart and Sears), plus 380 in Canada", SH07_S, SH07, "2008-02-02"),
    r("shld60.stores17", 1002, "stores", "Sears Holdings: '1,002 full-line and specialty retail stores in the United States'",
      SH17_S, SH17, "2018-02-03"),
    r("shld60.ch11", 2018, "year", "Sears Holdings filed for chapter 11 on 15 October 2018", SH8K_S, SH8K, "2018-10-15"),
    r("jcp60.ch11", 2020, "year", "J. C. Penney Company filed for chapter 11 on 15 May 2020", JCP8K_S, JCP8K, "2020-05-15"),
    r("cdc60.wless24", 78.7, "percent", "adults living in wireless-only households, July-December 2024 (children: 86.9%)",
      CDC_S, CDC, "H2 2024", kind="official"),
    r("cdc60.wless22", 72.6, "percent", "adults living in wireless-only households, July-December 2022", CDC_S, CDC, "H2 2022",
      kind="official"),
    r("cdc60.land24", 20.7, "percent", "adults in households with a landline, July-December 2024 (with wireless 19.8%, "
      "landline-only 0.9%)", CDC_S, CDC, "H2 2024", kind="official"),
    r("cdc60.land22", 26.7, "percent", "adults in households with a landline, July-December 2022 (with wireless 25.4%, "
      "landline-only 1.3%)", CDC_S, CDC, "H2 2022", kind="official"),
    r("riaa60.vinyl", 1.043, "USD bn", "US vinyl revenue at wholesale, 2025 ($1,042.9m, up 9.3%; 46.8 million units; CDs "
      "$312.4m); '19 years of vinyl growth'", RIAA_S, RIAA, "2025", kind="press",
      note="the record industry's trade body reporting its own members' sales"),

    # coal
    r("btu60.largest", 2015, "year", "'We are the world's largest private-sector coal company (by volume)'; acquisitions "
      "include Excel Coal in Australia (2006) and PEA-PCI, formerly Macarthur Coal (2011)", BTU15_S, BTU15, "2015"),
    r("btu60.ch11", 2016, "year", "Peabody Energy filed for chapter 11 on 13 April 2016", BTU8K_S, BTU8K, "2016-04-13"),
    r("btu60.retiree", 0.776, "USD bn", "Peabody's 'total accumulated postretirement benefit obligation' for retirees' "
      "health and life insurance, 31 December 2015 ($776.1m)", BTU15_S, BTU15, "2015-12-31"),
    r("btu60.aro", 0.712, "USD bn", "Peabody's asset retirement obligations for mine reclamation, 31 December 2015 "
      "(active locations $656.8m, closed or inactive $55.3m)", BTU15_S, BTU15, "2015-12-31"),
    r("btu60.patriot", 2007, "year", "'In 2007, we spun off Patriot Coal Corporation (Patriot), which included mines in "
      "West Virginia and Kentucky'; Patriot filed for bankruptcy in 2012 and again in May 2015; 'By statute, we remain "
      "secondarily liable for the black lung liabilities related to Patriot's workers employed by our former "
      "subsidiaries'", BTU15_S, BTU15, "2007-2015"),
    r("eo60.coal", 2025, "year", "Executive Order 14261, 'Reinvigorating America's Beautiful Clean Coal Industry and "
      "Amending Executive Order 14241', signed 8 April 2025; Executive Order 14386, 'Strengthening United States National "
      "Defense With America's Beautiful Clean Coal Power Generation Fleet', signed 11 February 2026; and a presidential "
      "determination under section 303 of the Defense Production Act 'on Coal Supply Chains and Baseload Power Generation "
      "Capacity', 20 April 2026", FR_S, FR, "2025-2026", kind="official",
      note="titles and signing dates from the Federal Register's API; the full texts were not read"),
    r("uk60.share12", 40, "percent", "coal's share of UK electricity, 2012 ('around 40%'), against 0% after the closure of "
      "Ratcliffe-on-Soar, the last coal-fired power station, in October 2024 after 50 years", UK24_S, UK24, "2012-2024",
      kind="official"),
    r("uk60.date", 2024, "year", "'From 1 October 2024 Great Britain will no longer use coal to generate electricity, a "
      "year earlier than planned' (announced 30 June 2021)", UK21_S, UK21, "2021-06-30", kind="official"),

    # the endgame, as studied
    r("gn60.exit", 1, "flag", "in a declining industry with asymmetric shares and identical unit costs there is a unique "
      "perfect equilibrium 'in which survivability is inversely related to size'; strong enough scale economies can reverse "
      "it", GN_S, GN, "1985", kind="study"),
    r("wh60.multi", 1, "flag", "with multiplant firms 'no natural generalization' of the prediction that the larger of two "
      "single-plant duopolists exits first holds", WH_S, WH, "1988", kind="study"),
    r("lb60.chem", 30, "products", "data on 30 chemical products: 'Small plants had higher rates of closure, and most "
      "exiting firms were small. Holding the influence of plant size constant, large multiplant firms were more likely to "
      "close individual plants'", LB_S, LB, "1990", kind="study"),

    # the Works' decline (Run it)
    wk("wk60.revenue", 1.0, "USD bn", "this year's revenue of Run it's business", 0.5, 2.0),
    wk("wk60.margin", 45, "percent", "contribution margin: revenue less variable costs", 30, 60),
    wk("wk60.fixed", 0.25, "USD bn", "fixed costs a year: plants, offices, the sales force", 0.15, 0.35),
    wk("wk60.decline", 8, "percent", "yearly fall in revenue", 3, 15),
    wk("wk60.cut", 6, "percent", "share of fixed costs a harvester cuts each year", 2, 10),
    wk("wk60.floor", 35, "percent", "the share of today's fixed costs that cannot be cut", 20, 60),
    wk("wk60.liability", 0.5, "USD bn", "pensions and clean-up due at closure", 0.0, 1.5),
    wk("wk60.salvage", 0.1, "USD bn", "what the assets fetch at closure", 0.0, 0.3),
    wk("wk60.rate", 8, "percent", "discount rate", 6, 12),
    wk("wk60.spend", 0.10, "USD bn", "yearly spending on a successor, for four years", 0.05, 0.2),
    wk("wk60.p", 35, "percent", "chance the successor works", 10, 60),
    wk("wk60.buyer_cut", 25, "percent", "how much lower a consolidator's fixed costs are for the same business", 10, 40),
    wk("wk60.share", 50, "percent", "the share of the consolidator's gain the seller gets in the price", 20, 80),
    wk("wk60.call", 65, "percent", "this series' probability that US coal production in 2027 is below 2025's", 50, 80),
)
