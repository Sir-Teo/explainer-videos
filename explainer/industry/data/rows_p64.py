"""Register rows for Part 64, *The Report* (death care).  Checked 2026-12-02.

Service Corporation International's Form 10-K for 2025; Carriage Services' Form 10-K for 2025; Matthews International's
Form 10-K for fiscal 2026; the FTC's Funeral Rule (16 CFR Part 453, eCFR); the Federal Register's records of the FTC's
advance notice of proposed rulemaking of 2 November 2022 and its workshop notice of 23 May 2023; and the assumptions of
the Works' report (a model funeral home and this series' calls).  Deaths are the Filing Room's ``census_deaths``; the
industry's revenue ``fred_deathcare``; firms and establishments ``census_deathcare``; prices and occupations
``bls_funeral``; the listed companies' accounts ``sec_deathcare``.
"""

from explainer.industry.register import Row, add

C = "2026-12-02"
P = (64,)
EDGAR = "https://www.sec.gov/Archives/edgar/data/"
SCI = EDGAR + "89089/000162828026007695/sci-20251231.htm"
SCI_S = "Service Corporation International, Form 10-K for 2025"
CSV = EDGAR + "1016281/000101628126000021/csv-20251231.htm"
CSV_S = "Carriage Services, Form 10-K for 2025"
MATW = EDGAR + "63296/000006329626000154/matw-20260930.htm"
MATW_S = "Matthews International, Form 10-K for fiscal 2026"
FTC = "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-453"
FTC_S = "FTC Funeral Rule, 16 CFR Part 453 (source: 59 FR 1611, 11 January 1994)"
ANPR = "https://www.federalregister.gov/documents/2022/11/02/2022-23832/funeral-industry-practices-rule"
ANPR_S = "Federal Register, 'Funeral Industry Practices Rule', advance notice of proposed rulemaking, 2 November 2022"
WS = "https://www.federalregister.gov/documents/2023/05/23/2023-10815/public-workshop-examining-potential-amendments-to-the-funeral-rule"
WS_S = "Federal Register, 'Public Workshop Examining Potential Amendments to the Funeral Rule', 23 May 2023"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # Service Corporation International
    r("sci64.homes", 1485, "funeral service locations", "operated at 31 December 2025, with 500 cemeteries (312 of them "
      "combined with a funeral home), across 44 states, eight Canadian provinces and Puerto Rico; 'North America's largest "
      "provider of deathcare products and services'", SCI_S, SCI, "2025-12-31"),
    r("sci64.founded", 1962, "year", "SCI was incorporated in Texas in July 1962; its plan 'was based on efficiencies of "
      "scale', sharing preparation services, back offices, vehicles and staff among funeral homes in a 'cluster'", SCI_S, SCI,
      "1962-07"),
    r("sci64.retreat", 1999, "year", "'During the mid to late 1990s, acquisitions of deathcare facilities became extremely "
      "competitive, resulting in increased prices for acquisitions and substantially reduced returns on invested capital. In "
      "1999, we significantly reduced our level of acquisition activity'", SCI_S, SCI, "1999"),
    r("sci64.buying", 2013, "year", "'In late 2006, we began a series of strategic acquisitions through 2013 by acquiring "
      "Alderwoods Group, Keystone North America, The Neptune Society, Inc. (Neptune), also now known as SCI Direct, and "
      "Stewart Enterprises, Inc.'", SCI_S, SCI, "2006-2013"),
    r("sci64.trusts", 2025, "year", "preneed money is held in merchandise, service and perpetual care trusts: 'The fair "
      "value of these investments and our earnings and investment gains and losses on these securities and funds are "
      "affected by financial market conditions that are beyond our control'", SCI_S, SCI, "2025-12-31"),
    r("sci64.strategy", 2025, "year", "SCI's stated strategy includes 'effectively responding to increasing cremation "
      "trends by selling complementary services and merchandise' and 'exercising pricing leverage related to our atneed "
      "revenue'", SCI_S, SCI, "2025"),
    r("sci64.cemeteries", 500, "cemeteries", "cemeteries operated at 31 December 2025", SCI_S, SCI, "2025-12-31"),
    r("sci64.services", 347696, "funerals", "comparable funeral services performed in 2025 (350,607 in 2024)", SCI_S, SCI,
      "2025"),
    r("sci64.arps", 5823, "dollars", "comparable average revenue per funeral service in 2025 ($5,658 in 2024); 'our "
      "average revenue for cremations is lower than that for traditional burials'", SCI_S, SCI, "2025"),
    r("sci64.cremation", 64.4, "percent", "comparable cremation rate in 2025, up 50 basis points", SCI_S, SCI, "2025"),
    r("sci64.backlog", 17.0, "billion dollars", "preneed backlog of unfulfilled funeral and cemetery contracts at 31 "
      "December 2025 ($16.0 billion a year earlier)", SCI_S, SCI, "2025-12-31"),
    r("sci64.backlog24", 16.0, "billion dollars", "preneed backlog at 31 December 2024", SCI_S, SCI, "2024-12-31"),
    r("sci64.funeral_rev", 2405.5, "million dollars", "consolidated revenue from funeral operations in 2025, up 3.5%", SCI_S,
      SCI, "2025"),
    r("sci64.funeral_gp", 495.8, "million dollars", "consolidated funeral gross profit in 2025", SCI_S, SCI, "2025"),
    r("sci64.staff", 17869, "people", "full-time employees at 31 December 2025, with 7,318 part-time", SCI_S, SCI,
      "2025-12-31"),
    # Carriage Services and Matthews
    r("csv64.homes", 155, "funeral homes", "operated at 31 December 2025 in 24 states, with 28 cemeteries in 9 states",
      CSV_S, CSV, "2025-12-31"),
    r("csv64.founded", 1993, "year", "Carriage Services was incorporated in Delaware in December 1993", CSV_S, CSV, "1993-12"),
    r("csv64.arpc", 5924, "dollars", "average revenue per contract in 2025, including preneed funeral trust earnings", CSV_S,
      CSV, "2025"),
    r("csv64.cremation", 60.8, "percent", "cremation rate in 2025 (59.9% in 2024)", CSV_S, CSV, "2025"),
    r("matw64.caskets", 2026, "year", "Matthews' Memorialization segment 'offers bronze and granite memorials and other "
      "memorialization products, caskets, cremation-related products, and cremation and incineration equipment'",
      MATW_S, MATW, "2026-09-30"),
    # the state
    r("ftc64.rule", 1994, "year", "the Funeral Rule: it is 'an unfair or deceptive act or practice for a funeral provider "
      "to fail to furnish accurate price information', item by item; prices must be given by telephone, and on printed "
      "price lists in person (16 CFR 453.2 and 453.4)", FTC_S, FTC, "1994-01-11", kind="official"),
    r("ftc64.anpr", 2022, "year", "the FTC began considering amendments to the Funeral Rule on 2 November 2022", ANPR_S,
      ANPR, "2022-11-02", kind="official"),
    r("ftc64.workshop", 2023, "year", "the FTC announced a public workshop (held 7 September 2023) on the General Price "
      "List, 'including whether and how funeral providers should be required to provide price lists electronically or "
      "online'; no amended rule had been published in the Federal Register by 2 December 2026", WS_S, WS, "2023-05-23",
      kind="official"),

    # the model funeral home (this series' assumptions)
    wk("wk64.burial", 9.0, "thousand dollars", "revenue from a traditional burial service, merchandise included", 6.5, 11.0),
    wk("wk64.cremation_price", 3.8, "thousand dollars", "revenue from a cremation service", 2.5, 5.0),
    wk("wk64.merch", 22, "percent", "caskets, urns and vaults bought, as a share of revenue", 15, 30),
    wk("wk64.staff", 6, "people", "full-time staff of a funeral home of 234 calls a year", 4, 8),
    wk("wk64.wage", 62, "thousand dollars", "a year per member of staff, with benefits (the median mortician earns about $55k)",
       50, 75),
    wk("wk64.fixed", 330, "thousand dollars", "a year for the building, vehicles, upkeep and insurance", 250, 450),
    # this series' three calls
    wk("wk64.call_deaths", 60, "percent", "probability that the Census Bureau's Vintage 2027 estimate of deaths in the year "
       "to 30 June 2027 exceeds 3.1 million", 45, 70),
    wk("wk64.call_crem", 75, "percent", "probability that SCI's comparable cremation rate for 2026 exceeds 64.6% (64.4% in "
       "2025, up 0.5 points; Carriage's rose 0.9 points)", 60, 85),
    wk("wk64.call_ftc", 85, "percent", "probability that no amended Funeral Rule is published as a final rule in the Federal "
       "Register during 2027", 75, 95),
)
