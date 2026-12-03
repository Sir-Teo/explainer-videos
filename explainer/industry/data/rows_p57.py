"""Register rows for Part 57, *Chokepoints*.  Checked 2026-12-01.

Evonik's press release on the fire at its Marl CDT plant (April 2012); the FDA's 2019 testimony on where the active
ingredients of America's drugs are made; the USGS's Mineral Commodity Summaries 2026 for gallium, germanium and graphite;
Intel's announcement of its Ohio fabs (January 2022) and its Form 10-K for 2025; TSMC's announcement of its Arizona fab
(Form 6-K, May 2020); the Panama Canal Authority's drought advisory of October 2023; and the assumptions of the Works' supply web.  Earlier parts' rows (rare earths, cobalt, EUV
lithography, solar manufacturing, the Ever Given) are reused by key.  Series are the Filing Room's FRED and PortWatch
extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (57,)
EV = "https://publications.evonik.com/en/media/press-releases/corporate/fire-at-the-cdt-plant-on-the-grounds-of-the-marl-chemicals-park-106518.html"
EV_S = "Evonik Industries, 'Fire at the CDT plant on the grounds of the Marl Chemicals Park', press release, 4 April 2012"
EV_NOTE = "the company's own account of the fire, issued four days after it"
FDA = "https://www.fda.gov/news-events/congressional-testimony/safeguarding-pharmaceutical-supply-chains-global-economy-10302019"
FDA_S = "Janet Woodcock (FDA), 'Safeguarding Pharmaceutical Supply Chains in a Global Economy', testimony, 30 October 2019"
MCS = "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-"
INTC22 = "https://www.intc.com/news-events/press-releases/detail/1521/intel-announces-next-us-site-with-landmark-investment-in"
INTC22_S = "Intel, 'Intel Announces Next US Site with Landmark Investment in Ohio', press release, 21 January 2022"
INTC25 = "https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm"
INTC25_S = "Intel Corporation, Form 10-K for 2025"
TSM20 = "https://www.sec.gov/Archives/edgar/data/1046179/000156459020025607/tsm-6k_20200514.htm"
TSM20_S = "TSMC, Form 6-K of 15 May 2020 (announcement of the Arizona fab)"
PAN = ("https://pancanal.com/wp-content/uploads/2023/01/"
       "ADV48-2023-Reduction-in-Transits-Due-to-the-Ongoing-Deficit-in-Precipitation-in-the-Canal-Watershed.pdf")
PAN_S = ("Panama Canal Authority, Advisory to Shipping A-48-2023, 'Reduction in Transits Due to the Ongoing Deficit in "
         "Precipitation in the Canal Watershed', 30 October 2023")


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def mcs(key, value, unit, definition, mineral):
    return r(key, value, unit, definition, f"USGS, Mineral Commodity Summaries 2026: {mineral}", MCS + mineral.lower() + ".pdf", "2025",
             kind="official")


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # Marl, 2012
    r("ev57.date", 2012, "year", "a fire at Evonik's CDT plant in the Marl Chemicals Park, 1.40 p.m. on Saturday 31 March 2012",
      EV_S, EV, "2012-03-31", kind="press", note=EV_NOTE),
    r("ev57.deaths", 2, "people", "members of Evonik's workforce who lost their lives in the fire", EV_S, EV, "2012-03-31", kind="press",
      note=EV_NOTE),

    # where drug ingredients are made
    r("fda57.us", 28, "percent", "share of the facilities making active ingredients for the US market that were in the United "
      "States, August 2019", FDA_S, FDA, "2019-08", kind="official"),
    r("fda57.abroad", 72, "percent", "share overseas", FDA_S, FDA, "2019-08", kind="official"),
    r("fda57.china", 13, "percent", "share in China; the number of registered Chinese facilities 'more than doubled between 2010 "
      "and 2019'", FDA_S, FDA, "2019-08", kind="official"),
    r("fda57.wage_cn", 8, "index", "a Chinese ingredient maker's average wage index, a Western one's being 100 (India's: 10), as "
      "the testimony cites", FDA_S, FDA, "2019-10", kind="official"),

    # the Panama Canal's drought
    r("pan57.cap", 32, "vessels a day", "the canal's transit capacity 'since July 30, 2023', reduced because of 'the late arrival "
      "of this year's rainy season, and lack of precipitation in the Canal watershed'", PAN_S, PAN, "2023-07-30", kind="official"),
    r("pan57.slots", 24, "booking slots a day", "booking slots from 7 to 30 November 2023 (to be cut to 22 in December, 20 in "
      "January 2024 and 18 from February)", PAN_S, PAN, "2023-11", kind="official"),
    r("pan57.rain", 41, "percent", "how far October 2023's rainfall in the watershed fell below normal: 'the lowest on record "
      "since 1950'", PAN_S, PAN, "2023-10", kind="official"),

    # critical minerals
    mcs("usgs57.ga.china", 99, "percent", "China's share of world primary low-purity gallium production, 2025", "Gallium"),
    mcs("usgs57.ga.controls", 2023, "year", "China's export controls on gallium, August 2023; a ban on exports to the United "
        "States in December 2024, lifted for one year in November 2025", "Gallium"),
    mcs("usgs57.ge.controls", 2023, "year", "China's export licensing for germanium from August 2023, and a ban on exports to "
        "the United States in December 2024", "Germanium"),
    mcs("usgs57.gr.china", 82, "percent", "China's share of world natural graphite production, 2025 (estimate)", "Graphite"),

    # reshoring, promised and built
    r("intc57.ohio", 20, "US$ billion", "Intel's initial investment in two leading-edge fabs in Licking County, Ohio, announced 21 "
      "January 2022", INTC22_S, INTC22, "2022-01-21", kind="press", note="the company's own announcement, also furnished in its "
      "investor relations archive"),
    r("intc57.ohio.max", 100, "US$ billion", "investment the site 'could grow to' over a decade, with room for eight fabs", INTC22_S,
      INTC22, "2022-01-21", kind="press", note="the company's own announcement"),
    r("intc57.ohio.prod", 2025, "year", "'Construction is expected to begin in late 2022, with production coming online at the end "
      "of 2025'", INTC22_S, INTC22, "2022-01-21", kind="press", note="the company's own announcement"),
    r("intc57.ohio.slow", 2025, "year", "the year Intel 'slowed the pace of construction for our new Ohio fab'; it describes Ohio "
      "as an investment 'in the long term'", INTC25_S, INTC25, "FY2025"),
    r("tsm57.az.cost", 12, "US$ billion", "TSMC's planned spending on its first Arizona fab, 2021-2029, announced 15 May 2020",
      TSM20_S, TSM20, "2020-05-15"),
    r("tsm57.az.prod", 2024, "year", "'Construction is planned to start in 2021 with production targeted to begin in 2024' "
      "(5-nanometer, 20,000 wafers a month)", TSM20_S, TSM20, "2020-05-15"),

    # the Works: the web's chokepoints (shares of the industry's input they supply)
    wk("wk57.pa12", 40, "percent", "the PA12 plant's share of the resin fuel-line makers buy", 20, 60),
    wk("wk57.carchip", 30, "percent", "one large plant's share of car chips", 10, 50),
    wk("wk57.fabs", 90, "percent", "one region's share of leading-edge chips", 70, 95),
    wk("wk57.ree", 90, "percent", "one country's share of rare-earth separation for magnets", 70, 95),
    wk("wk57.poly", 80, "percent", "one country's share of polysilicon for solar wafers", 70, 95),
    wk("wk57.neon", 50, "percent", "one country's share of the neon chipmakers use", 20, 70),
    wk("wk57.euv", 100, "percent", "one toolmaker's share of EUV lithography tools", 100, 100),
    wk("wk57.lane", 30, "percent", "one sea lane's share of parts shipped to final assembly", 10, 40),
    wk("wk57.outage", 90, "days", "how long a chokepoint stops in Run it", 14, 240),
    wk("wk57.cars", 8.0, "US$ billion a day", "the world's car sales in the Works", 6, 10),
    wk("wk57.phones", 1.4, "US$ billion a day", "the world's phone sales in the Works", 1, 2),
    wk("wk57.solar", 0.15, "US$ billion a day", "the world's solar module sales in the Works", 0.1, 0.3),
    wk("wk57.p_out", 5, "percent a year", "chance of a long outage at a single plant", 1, 10),
    wk("wk57.own", 0.2, "US$ billion a day", "what an outage costs the buyer of the plant's product (its own lost margin)", 0.05, 0.5),
    wk("wk57.cost2", 1.0, "US$ billion a year", "what a second source costs the buyer a year", 0.3, 3.0),
    wk("wk57.cape_nm", 3500, "nautical miles", "the extra distance from Asia to northern Europe round the Cape rather than "
       "through Suez", 3000, 4000),
    wk("wk57.cape_days", 10, "days", "the extra sailing time round the Cape", 7, 14),
    wk("wk57.call", 60, "transits a day", "the threshold of this series' call on the Suez Canal in the second half of 2027", 50, 70),
)


# Europe's car output in the chip shortage (added 2026-12-03): Eurostat's production index for motor vehicles
C3 = "2026-12-03"
ES = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inpr_a?format=JSON&lang=EN&nace_r2=C291"
      "&unit=I21&s_adj=CA&geo=EU27_2020&geo=DE&sinceTimePeriod=2017")
ES_S = ("Eurostat, production in industry, annual data (sts_inpr_a): manufacture of motor vehicles (NACE C29.1), volume "
        "index, 2021 = 100, calendar adjusted (dataset updated 19 November 2026)")


def es(key, value, where, year):
    return Row(key, value, "index, 2021 = 100", f"{where}: production of motor vehicles, volume index, {year}", ES_S, ES,
               str(year), C3, "official", parts=P)


add(
    es("es57.eu.2017", 149.6, "the European Union (27)", 2017),
    es("es57.eu.2019", 136.7, "the European Union (27)", 2019),
    es("es57.eu.2020", 106.8, "the European Union (27)", 2020),
    es("es57.eu.2021", 100.0, "the European Union (27)", 2021),
    es("es57.de.2019", 138.2, "Germany", 2019),
    es("es57.de.2020", 108.1, "Germany", 2020),
    es("es57.de.2021", 98.9, "Germany", 2021),
    *[Row(f"es57.chem.de.{y}", v, "index, 2021 = 100", f"Germany: production of chemicals and chemical products (NACE C20), "
          f"volume index, {y}", ES_S.replace("manufacture of motor vehicles (NACE C29.1)", "chemicals and chemical products "
          "(NACE C20)"), ES.replace("nace_r2=C291", "nace_r2=C20"), str(y), C3, "official", parts=P)
      for y, v in ((2021, 99.6), (2022, 89.7), (2023, 78.6), (2025, 78.6))],
)
