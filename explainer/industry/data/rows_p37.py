"""Register rows for Part 37, *Cloud and Data Centres*.  Checked 2026-11-29.

The Forms 10-K for 2025 of Amazon, Alphabet, Equinix, Digital Realty, CoreWeave and Constellation Energy; the 10-Qs for
the third quarter of 2026 of Amazon and Alphabet; Amazon's 10-Ks for 2006 and 2015; the EPA's 2007 report to Congress on
server and data-centre energy efficiency; Lawrence Berkeley National Laboratory's data-centre energy reports of 2016 and
2026 (the '2025 Update').  Series are the Filing Room's SEC, Census and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (37,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
AMZN = SEC + "1018724/000101872426000004/amzn-20251231.htm"
AMZNQ = SEC + "1018724/000101872426000040/amzn-20260930.htm"
AMZN15 = SEC + "1018724/000101872416000172/amzn-20151231x10k.htm"
AMZN06 = SEC + "1018724/000119312507034081/d10k.htm"
GOOGL = SEC + "1652044/000165204426000018/goog-20251231.htm"
GOOGLQ = SEC + "1652044/000165204426000084/goog-20260930.htm"
EQIX = SEC + "1101239/000110123926000032/eqix-20251231.htm"
DLR = SEC + "1297996/000110465926015365/dlr-20251231x10k.htm"
CRWV = SEC + "1769628/000176962826000104/crwv-20251231.htm"
CEG = SEC + "1868275/000186827526000032/ceg-20251231.htm"
EPA = "https://www.energystar.gov/ia/partners/prod_development/downloads/EPA_Datacenter_Report_Congress_Final1.pdf"
LBNL16 = "https://www.osti.gov/servlets/purl/1372902"
LBNL25 = "https://www.osti.gov/servlets/purl/3374245"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def am(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Amazon.com, Form 10-K for 2025", AMZN, fact)


def go(key, value, unit, definition, fact="2025"):
    return r(key, value, unit, definition, "Alphabet, Form 10-K for 2025", GOOGL, fact)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # Amazon and AWS
    am("am37.aws23", 90.757, "US$ billion", "AWS net sales, 2023", "2023"),
    am("am37.aws24", 107.556, "US$ billion", "AWS net sales, 2024", "2024"),
    am("am37.aws25", 128.725, "US$ billion", "AWS net sales, 2025"),
    am("am37.awsop23", 24.631, "US$ billion", "AWS operating income, 2023", "2023"),
    am("am37.awsop24", 39.834, "US$ billion", "AWS operating income, 2024", "2024"),
    am("am37.awsop25", 45.606, "US$ billion", "AWS operating income, 2025"),
    am("am37.op25", 79.975, "US$ billion", "Amazon's consolidated operating income, 2025 (net sales $716,924m)"),
    am("am37.capex24", 77.7, "US$ billion", "cash capital expenditures, 2024, 'the majority of which is to support AWS business growth'", "2024"),
    am("am37.capex25", 128.3, "US$ billion", "cash capital expenditures, 2025, which Amazon expects to increase in 2026"),
    am("am37.fcf25", 11.194, "US$ billion", "free cash flow, 2025 ($38,219m in 2024)"),
    am("am37.life", 1, "flag", "'Effective January 1, 2024, we changed our estimate of the useful lives for our servers from five to six years, "
       "and effective January 1, 2025, we changed our estimate of the useful lives of a subset of our servers and networking equipment "
       "from six to five years'; 'The shorter useful lives are due to the increased pace of technology development, particularly in the "
       "area of artificial intelligence and machine learning'"),
    am("am37.lifecost", 1.4, "US$ billion", "increase in depreciation and amortization from the 2025 change, 'a reduction in net income of "
       "$1.0 billion', primarily in AWS"),
    r("am37.q3", 45.984, "US$ billion", "AWS net sales in the third quarter of 2026 ($33,006m a year before); operating income $17,773m "
      "($11,434m)", "Amazon.com, Form 10-Q for the third quarter of 2026", AMZNQ, "2026-09-30"),
    r("am37.q3op", 17.773, "US$ billion", "AWS operating income in the third quarter of 2026", "Amazon.com, Form 10-Q for the third quarter "
      "of 2026", AMZNQ, "2026-09-30"),
    r("am37.q3prev", 33.006, "US$ billion", "AWS net sales in the third quarter of 2025", "Amazon.com, Form 10-Q for the third quarter "
      "of 2026", AMZNQ, "2025-09-30"),
    r("am37.q3opprev", 11.434, "US$ billion", "AWS operating income in the third quarter of 2025", "Amazon.com, Form 10-Q for the third "
      "quarter of 2026", AMZNQ, "2025-09-30"),
    r("am37.aws13", 3.108, "US$ billion", "AWS net sales, 2013 (segment operating income $673m)", "Amazon.com, Form 10-K for 2015", AMZN15, "2013"),
    r("am37.aws15", 7.880, "US$ billion", "AWS net sales, 2015 (2014: $4,644m)", "Amazon.com, Form 10-K for 2015", AMZN15, "2015"),
    r("am37.awsop15", 1.863, "US$ billion", "AWS segment operating income, 2015, of $4,523m for all segments (2014: $660m of $1,808m)",
      "Amazon.com, Form 10-K for 2015", AMZN15, "2015"),
    r("am37.seg15", 4.523, "US$ billion", "segment operating income of all of Amazon's segments, 2015", "Amazon.com, Form 10-K for 2015", AMZN15, "2015"),
    r("am37.s3", 1, "flag", "its web services 'include: Amazon Simple Storage Service (Amazon S3), which provides a simple web services "
      "interface for storing and retrieving data from anywhere on the web; Amazon Elastic Compute Cloud (Amazon EC2), which provides a "
      "scalable up and down virtual computing environment'", "Amazon.com, Form 10-K for 2006", AMZN06, "2006"),

    # Alphabet
    go("go37.cloud23", 33.088, "US$ billion", "Google Cloud revenues, 2023", "2023"),
    go("go37.cloud24", 43.229, "US$ billion", "Google Cloud revenues, 2024", "2024"),
    go("go37.cloud25", 58.705, "US$ billion", "Google Cloud revenues, 2025"),
    go("go37.cop23", 1.716, "US$ billion", "Google Cloud operating income, 2023", "2023"),
    go("go37.cop24", 6.112, "US$ billion", "Google Cloud operating income, 2024", "2024"),
    go("go37.cop25", 13.910, "US$ billion", "Google Cloud operating income, 2025"),
    go("go37.life", 6, "years", "'We depreciate servers and network equipment generally over a period of six years'"),
    r("go37.q3", 30.709, "US$ billion", "Google Cloud revenues in the third quarter of 2026 ($15,157m a year before); operating income "
      "$11,121m ($3,594m)", "Alphabet, Form 10-Q for the third quarter of 2026", GOOGLQ, "2026-09-30"),
    r("go37.q3prev", 15.157, "US$ billion", "Google Cloud revenues in the third quarter of 2025", "Alphabet, Form 10-Q for the third "
      "quarter of 2026", GOOGLQ, "2025-09-30"),
    r("go37.q3op", 11.121, "US$ billion", "Google Cloud operating income in the third quarter of 2026", "Alphabet, Form 10-Q for the "
      "third quarter of 2026", GOOGLQ, "2026-09-30"),
    r("go37.q3opprev", 3.594, "US$ billion", "Google Cloud operating income in the third quarter of 2025", "Alphabet, Form 10-Q for the "
      "third quarter of 2026", GOOGLQ, "2025-09-30"),
    r("go37.backlog", 560.8, "US$ billion", "Google Cloud's share of Alphabet's $567.7bn revenue backlog at 30 September 2026",
      "Alphabet, Form 10-Q for the third quarter of 2026", GOOGLQ, "2026-09-30"),

    # Landlords, an AI cloud, power
    r("eq37.ibx", 255, "data centers", "IBX data centers controlled and operated in 75 markets at 31 December 2025; 'more than 500,000 "
      "interconnections'; recurring revenue 'more than 90% of our total revenues'; largest customer about 3% of recurring revenue",
      "Equinix, Form 10-K for 2025", EQIX, "2025-12-31"),
    r("eq37.ix", 500000, "interconnections", "interconnections in Equinix's ecosystem ('more than 500,000')", "Equinix, Form 10-K for 2025",
      EQIX, "2025-12-31"),
    r("dl37.dcs", 310, "data centers", "data centers in its portfolio at 31 December 2025 (89 held in unconsolidated entities)",
      "Digital Realty, Form 10-K for 2025", DLR, "2025-12-31"),
    r("dl37.small.sf", 5.266, "million sq ft", "space leased in deals of 0-1 MW, annualized rent $1,462m (34.9% of rent on 16.0% of space)",
      "Digital Realty, Form 10-K for 2025", DLR, "2025-12-31"),
    r("dl37.small.rent", 1.462, "US$ billion", "annualized rent from leases of 0-1 MW", "Digital Realty, Form 10-K for 2025", DLR, "2025-12-31"),
    r("dl37.big.sf", 15.783, "million sq ft", "space leased in deals above 1 MW, annualized rent $2,506m (59.7% of rent on 48.1% of space)",
      "Digital Realty, Form 10-K for 2025", DLR, "2025-12-31"),
    r("dl37.big.rent", 2.506, "US$ billion", "annualized rent from leases above 1 MW", "Digital Realty, Form 10-K for 2025", DLR, "2025-12-31"),
    r("dl37.pipe", 3500, "MW", "data-center capacity its land held for or under construction could accommodate ('over 3,500 megawatts')",
      "Digital Realty, Form 10-K for 2025", DLR, "2025-12-31"),
    r("cw37.mw23", 70, "MW", "active power at 31 December 2023 (10 data centers)", "CoreWeave, Form 10-K for 2025", CRWV, "2023-12-31"),
    r("cw37.mw24", 360, "MW", "active power at 31 December 2024 (32 data centers)", "CoreWeave, Form 10-K for 2025", CRWV, "2024-12-31"),
    r("cw37.mw25", 850, "MW", "active power at 31 December 2025 ('over 850 MW', 43 data centers); total contracted power about 3.1 GW",
      "CoreWeave, Form 10-K for 2025", CRWV, "2025-12-31"),
    r("cw37.contracted", 3.1, "GW", "total contracted power capacity at 31 December 2025, 'which we expect to deploy over future periods'",
      "CoreWeave, Form 10-K for 2025", CRWV, "2025-12-31"),
    r("cw37.msft", 67, "percent", "share of its 2025 revenue from its top customer, Microsoft; OpenAI 'has committed to pay us up to "
      "approximately $11.9 billion through October 2030'", "CoreWeave, Form 10-K for 2025", CRWV, "2025"),
    r("cw37.life", 1, "flag", "'Effective January 1, 2023, the Company changed its estimate of the useful life for its computing equipment "
      "utilized in data centers from five to six' years", "CoreWeave, Form 10-K for 2025", CRWV, "2023"),
    r("cg37.crane", 1, "flag", "'In September 2024, we executed a 20-year PPA with Microsoft that will support the restart of Three Mile "
      "Island Unit 1, renamed as the Crane Clean Energy Center, which was retired in 2019 for economic reasons'; a PPA with Meta for the "
      "output of Clinton; 'According to the DOE, data centers ... consuming 10 to 50 times more energy per square foot than a typical "
      "commercial office building'", "Constellation Energy, Form 10-K for 2025", CEG, "2024-09"),

    # Electricity: forecasts and estimates
    r("ep37.kwh06", 61, "billion kWh", "servers and data centers' electricity use in 2006, '1.5 percent of total U.S. electricity "
      "consumption', 'more than double the electricity that was consumed for this purpose in 2000'", "U.S. EPA, Report to Congress on "
      "Server and Data Center Energy Efficiency, August 2007", EPA, "2006", kind="official"),
    r("ep37.kwh11", 100, "billion kWh", "'Under current efficiency trends, national energy consumption by servers and data centers could "
      "nearly double again in another five years (i.e., by 2011) to more than 100 billion kWh'; peak load from 7 GW to 12 GW",
      "U.S. EPA, Report to Congress on Server and Data Center Energy Efficiency, August 2007", EPA, "2007-08", kind="official"),
    r("lb37.kwh14", 70, "billion kWh", "'In 2014, data centers in the U.S. consumed an estimated 70 billion kWh, representing about 1.8% of "
      "total U.S. electricity consumption'; consumption 'increased by about 4% from 2010-2014', against 24% in 2005-2010",
      "Lawrence Berkeley National Laboratory, United States Data Center Energy Usage Report (LBNL-1005775), June 2016", LBNL16, "2014",
      kind="study"),
    r("lb37.kwh20", 73, "billion kWh", "'Based on current trend estimates, U.S. data centers are projected to consume approximately 73 "
      "billion kWh in 2020'", "Lawrence Berkeley National Laboratory, United States Data Center Energy Usage Report, June 2016", LBNL16,
      "2016-06", kind="study"),
    r("ep37.share06", 1.5, "percent", "servers and data centers' share of US electricity consumption in 2006", "U.S. EPA, Report to "
      "Congress on Server and Data Center Energy Efficiency, August 2007", EPA, "2006", kind="official"),
    r("lb37.share14", 1.8, "percent", "data centers' share of US electricity consumption in 2014", "Lawrence Berkeley National "
      "Laboratory, United States Data Center Energy Usage Report, June 2016", LBNL16, "2014", kind="study"),
    r("lb37.share30", 11.8, "percent", "Reference Case forecast of data centers' share of US electricity use in 2030 (range 9.5-15.3%)",
      "Lawrence Berkeley National Laboratory, 2025 Update", LBNL25, "2026-06", kind="study"),
    r("lb37.lo30", 521, "TWh", "low end of the forecast range of data-center electricity use in 2030", "Lawrence Berkeley National "
      "Laboratory, 2025 Update", LBNL25, "2026-06", kind="study"),
    r("lb37.hi30", 843, "TWh", "high end of the forecast range of data-center electricity use in 2030", "Lawrence Berkeley National "
      "Laboratory, 2025 Update", LBNL25, "2026-06", kind="study"),
    r("lb37.twh24", 192, "TWh", "'The updated estimate of data center electricity use in 2024 is 192 terawatt-hours (TWh), accounting for 4.7% "
      "of total U.S. electricity consumption'", "Lawrence Berkeley National Laboratory, United States Data Center Energy Usage Report: "
      "2025 Update (published 18 June 2026)", LBNL25, "2024", kind="study"),
    r("lb37.share24", 4.7, "percent", "data centers' share of US electricity consumption in 2024", "Lawrence Berkeley National Laboratory, "
      "2025 Update", LBNL25, "2024", kind="study"),
    r("lb37.twh28", 464, "TWh", "Reference Case forecast of data-center electricity use in 2028", "Lawrence Berkeley National Laboratory, "
      "2025 Update", LBNL25, "2026-06", kind="study"),
    r("lb37.twh30", 649, "TWh", "Reference Case forecast for 2030, '11.8% of forecasted 2030 U.S. electricity use'; range 521-843 TWh, "
      "9.5-15.3%", "Lawrence Berkeley National Laboratory, 2025 Update", LBNL25, "2026-06", kind="study"),
    r("lb37.twh17", 70, "TWh", "'U.S. data center electricity use grew from roughly 60-80 TWh around 2017 to approximately 150-200 TWh by "
      "2023' (midpoint of the first range)", "Lawrence Berkeley National Laboratory, 2025 Update", LBNL25, "2017", kind="study"),

    # The Works
    wk("wk37.growth", 0.25, "a year", "expected growth of the region's demand", 0.1, 0.4),
    wk("wk37.sigma", 0.12, "a year", "spread of each year's demand growth", 0.05, 0.25),
    wk("wk37.rev", 18, "US$ million a year", "revenue per MW of IT load in use", 10, 30),
    wk("wk37.hall", 11, "US$ million", "land, building, power and cooling per MW of IT load", 8, 15),
    wk("wk37.servers", 30, "US$ million", "servers and network per MW of IT load (far more for AI accelerators)", 15, 60),
    wk("wk37.opex", 3, "US$ million a year", "staff, engineering, sales and network per MW built", 1.5, 5),
    wk("wk37.power", 80, "US$ per MWh", "electricity price", 40, 150),
    wk("wk37.pue", 1.25, "ratio", "total power over IT power", 1.1, 1.6),
    wk("wk37.leave", 0.5, "share", "share of turned-away demand that never returns", 0.2, 0.8),
    wk("wk37.maxutil", 0.85, "share", "the most of its capacity a region can sell", 0.75, 0.95),
    wk("wk37.rent", 180, "US$ per kW a month", "a landlord's rent per kW of IT load leased", 120, 300),
    wk("wk37.occ", 0.85, "share", "share of a landlord's hall leased", 0.7, 0.95),
    wk("wk37.opexshare", 0.35, "share", "a landlord's operating costs, including power it does not pass on, as a share of rent", 0.2, 0.5),
    wk("wk37.ai_servers", 90, "US$ million", "accelerated servers and network per MW of IT load in an AI hall", 50, 150),
    wk("wk37.ai_rev", 45, "US$ million a year", "revenue per MW of IT load in use in an AI hall", 25, 70),
    wk("wk37.ai_opex", 4, "US$ million a year", "staff, engineering, sales and network per MW built in an AI hall", 2, 6),
)
