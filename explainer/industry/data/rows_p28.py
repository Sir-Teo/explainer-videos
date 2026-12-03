"""Register rows for Part 28, *Airlines*.  Checked 2026-11-27.

Delta's Form 10-K for 2025 and its 2026 results releases (Forms 8-K, Exhibit 99.1); the Forms 10-K for 2025 of Southwest,
American and Spirit Aviation Holdings; the Airline Deregulation Act of 1978 (Public Law 95-504); Berkshire Hathaway's
letter to shareholders for 2007.  Series are the Filing Room's SEC, FRED and DOT extracts.

From the chapters added in December 2026 (checked 2026-12-03): the Justice Department's complaint against the US
Airways-American merger (2013); the FAA's slot rules (14 CFR part 93, subparts K and S, on eCFR); Delta's Forms 10-K for
2023 and 2025 and American's for 2025 on unions; the BLS's Occupational Employment and Wage Statistics for May 2025;
Sabre's Form 10-K for 2025 and Amadeus's Global Report 2025; JetBlue's Form 10-K for 2024; and, for the world's airline
groups, the annual reports of Lufthansa, IAG, Air France-KLM, Air China, China Southern, China Eastern, Japan Airlines
and Emirates, Korean Air's business report for 2025 (DART), India's DGCA traffic report, and FRED's H.10 exchange rates.
"""

from explainer.industry.register import Row, add

C = "2026-11-27"
P = (28,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
DAL = SEC + "27904/000002790426000013/dal-20251231.htm"
DAL_JAN = SEC + "27904/000002790426000008/deltaairlinesannouncesdece.htm"
DAL_APR = SEC + "27904/000002790426000020/deltaairlinesannouncesmarc.htm"
DAL_JUL = SEC + "27904/000002790426000029/deltaairlinesannouncesjune.htm"
DAL_OCT = SEC + "27904/000002790426000035/deltaairlinesannouncessept.htm"
LUV = SEC + "92380/000009238026000004/luv-20251231.htm"
AAL = SEC + "6201/000000620126000014/aal-20251231.htm"
SAVE = SEC + "1498710/000162828026018265/flyy-20251231.htm"
ADA = "https://www.govinfo.gov/content/pkg/STATUTE-92/pdf/STATUTE-92-Pg1705.pdf"
BRK = "https://www.berkshirehathaway.com/letters/2007ltr.pdf"
CARES = "https://www.govinfo.gov/content/pkg/PLAW-116publ136/html/PLAW-116publ136.htm"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def dal(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Delta Air Lines, Form 10-K for 2025", DAL, fact)


def dal8(key, value, unit, definition, when, url):
    return r(key, value, unit, definition, f"Delta Air Lines, results release of {when} (Form 8-K, Exhibit 99.1)", url, "2026")


def luv(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Southwest Airlines, Form 10-K for 2025", LUV, fact)


def save(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Spirit Aviation Holdings, Form 10-K for 2025", SAVE, fact)


DAL_COSTS = {"salaries": 17520, "fuel": 9819, "ancillary": 5987, "contracted": 4617, "landing": 3564, "regional": 2553,
             "selling": 2485, "depreciation": 2443, "maintenance": 2432, "service": 1855, "profitsharing": 1337, "rent": 542,
             "other": 2388, "total": 57542}

add(
    # Delta: a seat-mile's arithmetic and a dollar's costs
    dal("dl28.rpm", 249578, "million", "revenue passenger miles, 2025 (246,145 in 2024)"),
    dal("dl28.asm", 298045, "million", "available seat miles, 2025 (288,394 in 2024)"),
    dal("dl28.yield", 20.74, "US cents", "passenger mile yield, 2025"),
    dal("dl28.prasm", 17.37, "US cents", "passenger revenue per available seat mile, 2025"),
    dal("dl28.trasm", 21.26, "US cents", "total revenue per available seat mile, 2025 (21.37 in 2024)"),
    dal("dl28.casm", 19.31, "US cents", "cost per available seat mile, 2025 (19.30 in 2024)"),
    dal("dl28.casmex", 13.86, "US cents", "CASM-Ex: cost per available seat mile excluding fuel and some other items, 2025"),
    dal("dl28.lf", 84, "percent", "passenger load factor, 2025 (85 in 2024)"),
    dal("dl28.gal", 4269, "million gallons", "fuel gallons consumed, 2025"),
    dal("dl28.fuel", 2.30, "US$ a gallon", "average price per fuel gallon, 2025 ($2.57 in 2024)"),
    dal("dl28.emp", 103000, "people", "approximate full-time equivalent employees, end of 2025"),
    *[dal(f"dl28.cost.{k}", v, "US$ million", f"operating expense, 2025: {k}") for k, v in DAL_COSTS.items()],
    dal("dl28.amex", 8.2, "US$ billion", "remuneration from American Express related to the SkyMiles program, 2025, up about 11%; "
        "'which we expect to grow to $10 billion over the next few years'"),
    dal("dl28.skymiles", 9.3, "US$ billion", "aggregate deferred revenue balance associated with the SkyMiles program, "
        "31 December 2025", "2025-12-31"),
    dal8("dl28.g.jan.lo", 6.50, "US$ a share", "full-year 2026 earnings per share guidance, low end ($6.50-7.50)", "13 January 2026", DAL_JAN),
    dal8("dl28.g.jan.hi", 7.50, "US$ a share", "full-year 2026 earnings per share guidance, high end", "13 January 2026", DAL_JAN),
    dal8("dl28.g.oct.lo", 5.10, "US$ a share", "full-year 2026 earnings per share outlook, low end ($5.10-5.60)", "9 October 2026", DAL_OCT),
    dal8("dl28.g.oct.hi", 5.60, "US$ a share", "full-year 2026 earnings per share outlook, high end", "9 October 2026", DAL_OCT),
    dal8("dl28.fuelhit", 6, "US$ billion", "'we expect to generate a pre-tax profit of roughly $4.5 billion, absorbing a $6 billion "
         "increase in fuel costs'", "9 October 2026", DAL_OCT),
    dal8("dl28.pretax26", 4.5, "US$ billion", "expected pre-tax profit for 2026", "9 October 2026", DAL_OCT),
    dal8("dl28.fuel.q2", 4.30, "US$ a gallon", "projected all-in fuel price for the second quarter of 2026", "8 April 2026", DAL_APR),
    dal8("dl28.fuel.q3", 3.15, "US$ a gallon", "projected all-in fuel price for the third quarter of 2026", "10 July 2026", DAL_JUL),
    dal8("dl28.fuel.q4", 4.25, "US$ a gallon", "projected all-in fuel price for the fourth quarter of 2026", "9 October 2026", DAL_OCT),
    dal8("dl28.refinery.q4", 0.40, "US$ a gallon", "refinery benefit included in the fourth-quarter 2026 fuel price outlook",
         "9 October 2026", DAL_OCT),
    dal8("dl28.loyalty.q3", 18, "percent", "growth of total loyalty revenue, third quarter of 2026", "9 October 2026", DAL_OCT),

    # Southwest
    luv("sw28.rasm", 15.59, "US cents", "operating revenues per available seat mile, 2025 (15.51 in 2024)"),
    luv("sw28.casm", 15.35, "US cents", "operating expenses per available seat mile, 2025 (15.32 in 2024)"),
    luv("sw28.lf", 77.4, "percent", "load factor, 2025 (80.4 in 2024)"),
    luv("sw28.fare", 190.41, "US$", "average passenger fare, 2025 ($178.40 in 2024)"),
    luv("sw28.stage", 780, "miles", "average aircraft stage length, 2025"),
    luv("sw28.planes", 803, "aircraft", "aircraft at the end of 2025"),
    luv("sw28.pax", 134110, "thousand", "revenue passengers carried, 2025"),
    luv("sw28.mpg", 83.0, "seat miles a gallon", "available seat miles per fuel gallon, 2025 (77.3 in 2022)"),
    luv("sw28.lf.2024", 80.4, "percent", "load factor, 2024", "2024"),
    luv("sw28.fare.2024", 178.40, "US$", "average passenger fare, 2024", "2024"),
    luv("sw28.pax.2024", 140023, "thousand", "revenue passengers carried, 2024", "2024"),
    luv("sw28.trips", 1415822, "trips", "trips flown, 2025 (1,443,866 in 2024)"),
    luv("sw28.seatspertrip", 161.2, "seats", "seats per trip, 2025 (159.4 in 2024)"),
    luv("sw28.bags", 1, "flag", "'For flights booked and ticketed or changed on or after May 28, 2025, Southwest introduced bag fees for "
        "most fare products'; 'Beginning January 27, 2026, the Company introduced an assigned seating model'", "2025-05-28"),
    luv("sw28.q4", 90, "percent", "on a GAAP basis, the share of 2025's operating income earned in the fourth quarter: 'in excess of "
        "90 percent'"),
    luv("sw28.mpg.2022", 77.3, "seat miles a gallon", "available seat miles per fuel gallon, 2022", "2022"),

    # Spirit
    save("spirit.trasm", 9.51, "US cents", "total revenue per available seat mile, 2025 (9.27 in 2024)"),
    save("spirit.casm", 11.43, "US cents", "cost per available seat mile, 2025 (11.35 in 2024)"),
    save("spirit.lf", 78.4, "percent", "load factor, 2025 (82.4 in 2024)"),
    save("spirit.planes", 131, "aircraft", "aircraft at the end of 2025 (213 a year before)", "2025-12-31"),
    save("spirit.planes.2024", 213, "aircraft", "aircraft at the end of 2024", "2024-12-31"),
    save("spirit.ch11", 1, "flag", "Spirit Airlines commenced a chapter 11 case in November 2024, emerged on 12 March 2025, and filed "
         "again on 29 August 2025", "2024-11 to 2025-08"),

    # American
    r("aal.cobrand25", 6.2, "US$ billion", "cash payments from co-branded credit card and other partners, 2025 ($6.1bn in 2024)",
      "American Airlines Group, Form 10-K for 2025", AAL, "2025"),

    # Alaska
    r("alk.hawaiian", 1, "flag", "Alaska Air Group's results include Hawaiian 'for the post-acquisition period from September 18, "
      "2024'", "Alaska Air Group, Form 10-K for 2025", SEC + "766421/000076642126000010/alk-20251231.htm", "2024-09-18"),

    # The rule
    r("littlewood", 1, "flag", "Littlewood's rule: protect a seat for the higher fare while the probability that higher-fare demand "
      "exceeds the seats already protected is above the ratio of the lower fare to the higher", "K. Littlewood, 'Forecasting "
      "and control of passenger bookings', AGIFORS Symposium Proceedings 12 (1972); reprinted in the Journal of Revenue and "
      "Pricing Management 4(2), 2005", "https://doi.org/10.1057/palgrave.rpm.5170134", "1972", kind="study"),

    # The rescue of 2020
    r("cares.psp", 25, "US$ billion", "CARES Act section 4112(a)(1): financial assistance 'exclusively ... for the continuation of "
      "payment of employee wages, salaries, and benefits' to passenger air carriers, 'in an aggregate amount up to "
      "$25,000,000,000' (cargo carriers up to $4bn, contractors up to $3bn)", "Public Law 116-136, the CARES Act, 27 March 2020, "
      "section 4112 (15 USC 9072)", CARES, "2020-03-27", kind="official"),

    # The law and the investor
    r("ada.law", 1, "flag", "the Airline Deregulation Act, Public Law 95-504, 24 October 1978: 'to encourage, develop, and attain an "
      "air transportation system which relies on competitive market forces to determine the quality, variety, and price of "
      "air services'", "Public Law 95-504, 92 Stat. 1705", ADA, "1978-10-24", kind="official"),
    r("brk.kittyhawk", 1, "flag", "'if a farsighted capitalist had been present at Kitty Hawk, he would have done his successors a "
      "huge favor by shooting Orville down'", "Berkshire Hathaway, letter to shareholders for 2007 (Warren Buffett)", BRK,
      "2008-02"),
)


# ---------------------------------------------------------------------------------------------------------------
# Chapters added in December 2026: hubs, crews, selling, slots, consolidation and the world's groups

D = "2026-12-03"
DOJ = "https://www.justice.gov/atr/case-document/file/514531/download"
DOJ_SRC = ("United States et al. v. US Airways Group and AMR Corporation, complaint, case 1:13-cv-01236 (D.D.C.), filed "
           "13 August 2013")
ECFR = "https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-93"
DAL23 = SEC + "27904/000002790424000003/dal-20231231.htm"
OES = "https://www.bls.gov/oes/special-requests/oesm25nat.zip"
SABR = SEC + "1597033/000162828026008800/sabr-20251231.htm"
AMAD_DIS = "https://amadeus.com/documents/en/global-report-2025/chapters/air-dis.pdf"
AMAD_PRO = "https://amadeus.com/documents/en/global-report-2025/chapters/amadeus-profile-and-corporate-performance.pdf"
JBLU = SEC + "1158463/000115846325000005/jblu-20241231.htm"
LH = "https://report.lufthansagroup.com/2025/annual-report/en/company/key-figures-lufthansa-group/"
IAG = "http://www.rns-pdf.londonstockexchange.com/rns/6078U_1-2026-2-26.pdf"
AFKL = "https://ml-eu.globenewswire.com/Resource/Download/e17bb9bc-e339-4547-8466-d616af4326df"
CA = "https://www.hkexnews.hk/listedco/listconews/sehk/2026/0424/2026042402937.pdf"
CSA = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0330/2026033003754.pdf"
CES = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0330/2026033003918.pdf"
JAL = "https://www2.infomart.co.jp/web/jp/images/upload/3706/140120260521543846_22958965.pdf"
KAL = "https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260318001125"
EK = "https://www.lobbyregister.bundestag.de/media/14/cc/856987/2025-2026-Annual-Figures-komp1.pdf"
DGCA = "https://files.tijorifinance.com/india/company/210/633/DGCA-OCT25.pdf"
FRED = "https://fred.stlouisfed.org/series/"


def r2(key, value, unit, definition, source, url, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, source, url, fact, D, kind, note=note, parts=P)


def doj(key, value, unit, definition):
    return r2(key, value, unit, definition, DOJ_SRC, DOJ, "2013-08-13", kind="official")


def faa(key, value, unit, definition, section):
    return r2(key, value, unit, definition, f"14 CFR {section} (Federal Aviation Administration; eCFR, current text)", ECFR,
              "2026-11", kind="official")


def dal25(key, value, unit, definition):
    return r2(key, value, unit, definition, "Delta Air Lines, Form 10-K for 2025", DAL, "2025-12-31")


def aal(key, value, unit, definition):
    return r2(key, value, unit, definition, "American Airlines Group, Form 10-K for 2025", AAL, "2025-12-31")


def oes(key, value, unit, definition):
    return r2(key, value, unit, definition, "BLS, Occupational Employment and Wage Statistics, national estimates, May 2025",
              OES, "2025-05", kind="official")


def world(key, value, unit, definition, source, url, fact, note=""):
    return r2(key, value, unit, definition, source, url, fact, note=note)


def fx(key, value, unit, series, period):
    return r2(key, value, unit, f"average of FRED's daily noon buying rates (H.10), {period}", f"FRED {series} (Federal Reserve "
              "Board, H.10)", FRED + series, period, kind="official", note="computed from the daily series downloaded 2026-12-02")


add(
    # hubs and the Justice Department's view of the industry
    doj("doj13.nine", 9, "airlines", "'In 2005, there were nine major airlines. If this merger were approved, there would be only "
        "four.' (paragraph 36)"),
    doj("doj13.four", 4, "airlines", "major airlines left if US Airways and American merged (paragraph 36)"),
    doj("doj13.share", 80, "percent", "'The three remaining legacy airlines and Southwest would account for over 80% of the "
        "domestic scheduled passenger service market' (paragraph 36)"),
    doj("doj13.mergers", 1, "flag", "paragraph 34: US Airways and America West merged in 2005, Delta and Northwest in 2008, "
        "United and Continental in 2010, Southwest and AirTran in 2011; 'the number of major airlines has dropped from nine to "
        "five'"),
    doj("doj13.respect", 1, "flag", "legacy airlines 'generally respect the pricing of the non-stop carrier [on a given route],' "
        "even though it means offering connecting service at the same price as nonstop service (American executives, quoted "
        "at paragraph 6)"),
    doj("doj13.clt.nonstop", 685, "US$", "Charlotte to Syracuse, round trip booked 12 August 2013 for 13-14 August: US Airways, "
        "the only nonstop airline, charged $685 (paragraph 52)"),
    doj("doj13.clt.dl", 375, "US$", "the same trip: Delta's connecting fare (paragraph 52)"),
    doj("doj13.clt.ua", 395, "US$", "the same trip: United's connecting fare (paragraph 52)"),
    doj("doj13.slotvalue", 2, "US$ million", "Reagan National's slots 'are expensive (often valued at over $2 million per slot), "
        "difficult to obtain, and only rarely change hands between airlines' (paragraph 30)"),
    doj("doj13.slotairports", 4, "airports", "'Reagan National is one of only four airports in the country requiring slots for "
        "takeoffs and landings' (paragraph 30)"),
    doj("doj13.dca.us", 55, "percent", "share of the slots at Reagan National held by US Airways (paragraph 10)"),
    doj("doj13.dca.both", 69, "percent", "share of Reagan National's slots the combined airline would hold, and it 'would have a "
        "monopoly on 63% of the nonstop routes served out of the airport' (paragraph 10)"),
    doj("doj13.dca.routes", 63, "percent", "share of Reagan National's nonstop routes on which the combined airline would have a "
        "monopoly (paragraph 10)"),
    doj("doj13.capacity", 1, "flag", "'Legacy airlines have taken advantage of increasing consolidation to exercise \u201ccapacity "
        "discipline\u201d ... restraining growth or reducing established service' (paragraph 59)"),
    dal25("dl28.hubs", 1, "flag", "'Our network is centered around core hubs in Atlanta, Detroit, Minneapolis-St. Paul and Salt Lake "
          "City. Core hubs have strong local passenger share, a high penetration of customers loyal to Delta, a competitive cost "
          "position and strong margins.' Coastal hubs: Boston, Los Angeles, New York-LaGuardia, New York-JFK and Seattle"),
    dal25("dl28.jv", 1, "flag", "joint ventures or cooperation agreements, each granted antitrust immunity by the DOT: Air France, "
          "KLM and Virgin Atlantic (transatlantic; Delta owns 49% of Virgin Atlantic and 3% of Air France-KLM), Aeromexico "
          "(about 19%; the DOT terminated that immunity on 15 September 2025), LATAM (about 11%) and Korean Air (just under 15% "
          "of Hanjin-KAL, Korean Air's largest shareholder)"),

    # crews
    dal25("dl28.union", 20, "percent", "share of full-time equivalent employees represented by unions, 31 December 2025"),
    dal25("dl28.alpa", 17260, "pilots", "Delta pilots represented by ALPA; the agreement 'becomes amendable' on 31 December 2026"),
    dal25("dl28.rla", 1, "flag", "Railway Labor Act: an agreement 'does not expire but instead becomes amendable'; federal mediation "
          "by the National Mediation Board, an offer of arbitration, a 30-day cooling-off period, a Presidential Emergency Board "
          "keeping the status quo for 60 days more, then self-help (a strike, or the airline imposing its terms) unless "
          "Congress and the President impose a settlement"),
    r2("dl28.pwa23", 18, "percent", "Delta's pilots ratified a four-year Pilot Working Agreement in March 2023, effective 1 January "
       "2023: an initial pay rate increase of 18%, a one-time payment of $735 million and other benefit adjustments",
       "Delta Air Lines, Form 10-K for 2023", DAL23, "2023-03"),
    r2("dl28.pwa23.lump", 735, "US$ million", "the one-time payment to pilots on ratification, March 2023", "Delta Air Lines, Form "
       "10-K for 2023", DAL23, "2023-03"),
    aal("aal28.union", 86, "percent", "share of about 139,100 full-time equivalent employees represented by unions, 31 December 2025"),
    aal("aal28.rla", 1, "flag", "'the RLA requires that a carrier maintain the existing terms and conditions of employment "
        "following the amendable date through a multi-stage and usually lengthy series of bargaining processes overseen by the "
        "NMB'"),
    aal("aal28.fte", 139100, "people", "active full-time equivalent employees, 31 December 2025"),
    aal("aal28.labour", 38, "percent", "mainline and regional salaries, wages and benefits as a share of total operating expenses, "
        "2025: 'our largest expense'"),
    aal("aal28.apa", 14970, "pilots", "pilots represented by the Allied Pilots Association (amendable 2027)"),
    aal("aal28.apfa", 26400, "flight attendants", "flight attendants represented by the APFA (amendable 2029)"),
    aal("aal28.shortage", 1, "flag", "'A high level of pilot retirements, stringent duty time regulations, increased flight hour "
        "requirements for commercial airline pilots, reductions in the number of military pilots entering the commercial workforce, "
        "increased training requirements and other factors have caused a shortage of pilots'; 'Commencing in 2013, the time and "
        "cost commitment required to become licensed to fly commercial aircraft has increased'; the shortage 'has been most acute "
        "for regional airlines'"),
    aal("aal28.hubs", 1, "flag", "'our hubs in Charlotte, Chicago, Dallas/Fort Worth, Los Angeles, Miami, New York, Philadelphia, "
        "Phoenix and Washington, D.C.'"),
    r2("ual28.hubs", 1, "flag", "United's hubs at Chicago O'Hare, Denver, Houston (George Bush Intercontinental), Los Angeles, "
       "Newark, San Francisco and Washington Dulles", "United Airlines Holdings, Form 10-K for 2025",
       SEC + "100517/000010051726000023/ual-20251231.htm", "2025-12-31"),
    r2("sw28.airports", 1, "flag", "Southwest's low-cost strategy includes 'service to and from many secondary or downtown airports "
       "such as Dallas Love Field, Houston Hobby, Chicago Midway, Baltimore-Washington International'; 'core stations (such as "
       "Denver or Chicago-Midway)'", "Southwest Airlines, Form 10-K for 2025", LUV, "2025-12-31"),
    aal("aal28.usairways", 2013, "year", "goodwill 'in connection with the 2013 merger with US Airways Group, Inc.'"),
    oes("oes25.pilot.emp", 103560, "people", "employment: airline pilots, copilots and flight engineers (53-2011)"),
    oes("oes25.pilot.med", 232140, "US$ a year", "median annual wage: airline pilots, copilots and flight engineers"),
    oes("oes25.pilot.p10", 106710, "US$ a year", "10th percentile annual wage: airline pilots, copilots and flight engineers"),
    oes("oes25.pilot.p90", 463830, "US$ a year", "90th percentile annual wage: airline pilots, copilots and flight engineers"),
    oes("oes25.fa.med", 63580, "US$ a year", "median annual wage: flight attendants (53-2031)"),
    oes("oes25.mech.med", 79870, "US$ a year", "median annual wage: aircraft mechanics and service technicians (49-3011)"),
    oes("oes25.all.med", 50980, "US$ a year", "median annual wage: all occupations"),

    # selling the seat
    r2("sabre28.air", 308.49, "million", "Sabre's direct billable bookings, air, 2025 (307.51 million in 2024)",
       "Sabre Corporation, Form 10-K for 2025", SABR, "2025"),
    r2("sabre28.all", 365.26, "million", "Sabre's distribution direct billable bookings, air, hotel and car, 2025",
       "Sabre Corporation, Form 10-K for 2025", SABR, "2025"),
    r2("sabre28.rev", 2216.99, "US$ million", "Sabre's distribution revenue, 2025 ($2,770.98 million in all)",
       "Sabre Corporation, Form 10-K for 2025", SABR, "2025"),
    r2("sabre28.incentive", 1, "flag", "'transaction fees paid by travel suppliers for selling their inventory through our GDS'; "
       "'our contracts with larger travel agencies often increase the incentive consideration when the travel agency processes a "
       "certain volume or percentage of its bookings through our GDS'; 'certain travel suppliers have exerted influence on travel "
       "agencies with surcharges on bookings that are made through indirect channels, such as our GDS'",
       "Sabre Corporation, Form 10-K for 2025", SABR, "2025"),
    r2("amadeus28.air", 484.5, "million", "Amadeus's travel agency air bookings, 2025 (471.2 million in 2024)",
       "Amadeus IT Group, Global Report 2025, Air Distribution chapter", AMAD_DIS, "2025"),
    r2("amadeus28.rev", 3119, "EUR million", "Amadeus's Air Distribution revenue, 2025 (group revenue EUR 6,517 million)",
       "Amadeus IT Group, Global Report 2025, profile and corporate performance", AMAD_PRO, "2025"),
    r2("iata.ndc", 1, "flag", "'New Distribution Capability (NDC) is a data exchange format based on Offer and Order management "
       "processes for airlines to create and distribute relevant offers to the customer regardless of the distribution channel'; "
       "'The NDC Standard enhances the capability of communications between airlines and travel agents'",
       "International Air Transport Association, Distribution with Offers & Orders (NDC), programme page",
       "https://www.iata.org/en/programs/airline-distribution/retailing/ndc/", "2026-12", kind="official"),
    r2("sabre28.buyers", 1, "flag", "Sabre's travel buyers include 'online travel agencies (OTAs), offline travel agencies, travel "
       "management companies (TMCs), and corporate travel departments'; 'Our airline and agency customers are in various phases "
       "of adopting NDC strategies'", "Sabre Corporation, Form 10-K for 2025", SABR, "2025"),
    r2("amadeus28.hq", 1, "flag", "Amadeus's headquarters: Madrid", "Amadeus IT Group, Global Report 2025, profile",
       AMAD_PRO, "2025"),
    dal25("dl28.agents", 1, "flag", "'Many of our tickets are sold by travel agents, and fares are subject to commissions, overrides "
          "and discounts paid to travel agents, brokers and wholesalers'"),

    # slots
    faa("faa.slot", 1, "flag", "'Slot means the operational authority to conduct one IFR landing or takeoff operation each day "
        "during a specific hour or 30 minute period at one of the High Density Traffic Airports'", "93.213(a)(2)"),
    faa("faa.slot.1985", 1, "flag", "'Each air carrier and commuter operator holding a permanent slot on December 16, 1985 ... shall be "
        "allocated those slots subject to withdrawal under the provisions of this subpart'", "93.215(a)"),
    faa("faa.slot.sale", 1, "flag", "'effective April 1, 1986, slots may be bought, sold or leased for any consideration and any "
        "time period'", "93.221(a)"),
    faa("faa.slot.property", 1, "flag", "'Slots do not represent a property right but represent an operating privilege subject to "
        "absolute FAA control'", "93.223(a)"),
    faa("faa.slot.use", 80, "percent", "'any slot not utilized 80 percent of the time over a 2-month period shall be recalled by "
        "the FAA'", "93.227(a)"),
    faa("faa.dca.hour", 37, "operations an hour", "IFR operations an hour reserved for air carriers at Washington National (11 for "
        "commuters, 12 for others), subject to section 93.124", "93.123(a)"),

    # consolidation
    r2("jblu.spirit", 1, "flag", "the DOJ, six states and the District of Columbia sued in March 2023 to stop JetBlue buying "
       "Spirit; on 17 January 2024 the court 'granted the plaintiffs' request for a permanent injunction of the Merger'; the "
       "agreement was terminated in March 2024 and JetBlue wrote off $532 million of Spirit-related costs",
       "JetBlue Airways, Form 10-K for 2024", JBLU, "2024-01-17"),
    world("kal.asiana", 63.88, "percent", "Korean Air acquired 63.88% of Asiana Airlines on 12 December 2024 for KRW 1.5 trillion "
          "(note 45, business combinations)", "Korean Air, business report for 2025 (DART)", KAL, "2024-12-12"),
    world("cn28.pax", 770, "million", "passengers served by China's civil aviation in 2025", "China Eastern Airlines, annual report "
          "for 2025 (HKEX)", CES, "2025"),
    world("airchina28.pax", 160.60, "million", "passengers carried, 2025 (160,596.53 thousand)", "Air China, annual report for "
          "2025 (HKEX)", CA, "2025"),
    world("csa28.pax", 173.73, "million", "passengers carried, 2025", "China Southern Airlines, annual report for 2025 (HKEX)", CSA,
          "2025"),
    world("ces28.pax", 149.94, "million", "passengers carried, 2025 (149,944.44 thousand)", "China Eastern Airlines, annual report "
          "for 2025 (HKEX)", CES, "2025"),
    world("cn28.state", 1, "flag", "each is controlled by a state-owned holding company: Air China by CNAHC, China Southern by "
          "China Southern Air Holding ('a state-owned enterprise'), China Eastern by CEA Holding ('a state-owned enterprise')",
          "annual reports for 2025 of Air China, China Southern and China Eastern (HKEX)", CSA, "2025"),
    *[world(f"airchina28.ni.{y}", v, "CNY million", f"Air China loss attributable to shareholders, {y}", "Air China, annual report "
            "for 2025 (HKEX), five-year summary", CA, str(y)) for y, v in ((2021, -16635), (2022, -38617), (2023, -1038),
                                                                            (2024, -233))],
    world("airchina28.ni.hist", 1, "flag", "loss attributable to shareholders: RMB 16,635m in 2021, 38,617m in 2022, 1,038m in "
          "2023, 233m in 2024 and 1,788m in 2025", "Air China, annual report for 2025 (HKEX), five-year summary", CA, "2021-2025"),
    world("ek28.owner", 1, "flag", "Emirates is owned by the Investment Corporation of Dubai; the dirham is fixed at 3.67 to the US "
          "dollar", "Emirates Group, Annual Report 2025-26", EK, "2026-03-31",
          note="read from the copy filed with the German Bundestag's lobby register; emirates.com did not answer"),
    world("ek28.pax", 53.2, "million", "passengers carried by Emirates, year to 31 March 2026", "Emirates Group, Annual Report "
          "2025-26", EK, "2026-03-31", note="read from the copy filed with the German Bundestag's lobby register"),
    world("dgca28.indigo", 64.5, "percent", "IndiGo's share of passengers carried by India's scheduled domestic airlines, January to "
          "October 2025 (886.49 lakh of 1,373.97 lakh); Air India Group 26.7%", "Directorate General of Civil Aviation, "
          "performance of domestic airlines for 2025 (October 2025 report)", DGCA, "2025-10",
          note="read from a copy of the DGCA's report hosted by Tijori Finance; dgca.gov.in did not answer"),
    world("dgca28.airindia", 26.7, "percent", "Air India Group's share (Air India and Air India Express), January to October 2025",
          "Directorate General of Civil Aviation, October 2025 report", DGCA, "2025-10",
          note="read from a copy hosted by Tijori Finance"),

    # the world's groups: revenue and profit in reporting currency (millions)
    world("lh28.rev", 39597, "EUR million", "Lufthansa Group revenue, 2025", "Deutsche Lufthansa, Annual Report 2025, key figures",
          LH, "2025"),
    world("lh28.ni", 1339, "EUR million", "Lufthansa Group net profit attributable to shareholders, 2025", "Deutsche Lufthansa, "
          "Annual Report 2025, key figures", LH, "2025"),
    world("iag28.rev", 33213, "EUR million", "IAG total revenue, 2025 (32,100 in 2024)", "International Airlines Group, results for "
          "2025 (LSE RNS, 26 February 2026)", IAG, "2025"),
    world("iag28.ni", 3342, "EUR million", "IAG profit after tax, 2025 (2,732 in 2024)", "International Airlines Group, results "
          "for 2025 (LSE RNS)", IAG, "2025"),
    world("afkl28.rev", 33007, "EUR million", "Air France-KLM revenues, 2025", "Air France-KLM, full-year 2025 results "
          "(GlobeNewswire release)", AFKL, "2025"),
    world("afkl28.ni", 1754, "EUR million", "Air France-KLM net income, 2025 (group share 1,593)", "Air France-KLM, full-year 2025 "
          "results", AFKL, "2025"),
    world("airchina28.rev", 171485, "CNY million", "Air China revenue, 2025", "Air China, annual report for 2025 (HKEX)", CA, "2025"),
    world("airchina28.ni", -1788, "CNY million", "Air China loss attributable to shareholders, 2025", "Air China, annual report for "
          "2025 (HKEX)", CA, "2025"),
    world("csa28.rev", 182256, "CNY million", "China Southern revenue, 2025", "China Southern Airlines, annual report for 2025 "
          "(HKEX)", CSA, "2025"),
    world("csa28.ni", 855, "CNY million", "China Southern profit attributable to shareholders, 2025 (a loss of 1,769 in 2024)",
          "China Southern Airlines, annual report for 2025 (HKEX)", CSA, "2025"),
    world("ces28.rev", 139941, "CNY million", "China Eastern revenue, 2025", "China Eastern Airlines, annual report for 2025 (HKEX)",
          CES, "2025"),
    world("ces28.ni", -1633, "CNY million", "China Eastern loss attributable to shareholders, 2025 (a loss of 4,226 in 2024)",
          "China Eastern Airlines, annual report for 2025 (HKEX)", CES, "2025"),
    world("jal28.rev", 2012500, "JPY million", "Japan Airlines revenue, year to 31 March 2026", "Japan Airlines, notice of the 77th "
          "annual general meeting (business report)", JAL, "2026-03-31", note="read from a copy hosted by Infomart"),
    world("jal28.ni", 137600, "JPY million", "Japan Airlines profit attributable to owners of parent, year to 31 March 2026",
          "Japan Airlines, notice of the annual general meeting (business report)", JAL, "2026-03-31",
          note="read from a copy hosted by Infomart"),
    world("kal28.rev", 25225542, "KRW million", "Korean Air consolidated revenue, 2025 (including Asiana)", "Korean Air, business "
          "report for 2025, summary consolidated financial information (DART)", KAL, "2025"),
    world("kal28.ni", 647273, "KRW million", "Korean Air consolidated net income, 2025", "Korean Air, business report for 2025 (DART)",
          KAL, "2025"),
    world("ek28.rev", 130851, "AED million", "Emirates (the airline) revenue and other operating income, year to 31 March 2026",
          "Emirates Group, Annual Report 2025-26", EK, "2026-03-31", note="read from the copy filed with the Bundestag's lobby register"),
    world("ek28.ni", 19666, "AED million", "Emirates (the airline) profit after tax, year to 31 March 2026", "Emirates Group, Annual "
          "Report 2025-26", EK, "2026-03-31", note="read from the copy filed with the Bundestag's lobby register"),
    fx("air.fx.eur.2025", 1.1306, "US$ per euro", "DEXUSEU", "2025"),
    fx("air.fx.eur.fy25", 1.0741, "US$ per euro", "DEXUSEU", "April 2024 to March 2025"),
    fx("air.fx.cny.2025", 7.1875, "yuan per US$", "DEXCHUS", "2025"),
    fx("air.fx.jpy.fy26", 150.67, "yen per US$", "DEXJPUS", "April 2025 to March 2026"),
    fx("air.fx.krw.2025", 1421.40, "won per US$", "DEXKOUS", "2025"),
)
