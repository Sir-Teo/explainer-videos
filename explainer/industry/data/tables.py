"""Transcribed tables: series read from published documents (yearbooks, annual filings, statistics portals) that have
no machine-readable download we can use, each with its source, URL and the date it was read.

    from explainer.industry.data.tables import table
    table("worldsteel.china")          # {1992: 80.935, ...}  (million tonnes)

A Register row holds one figure; a table holds a series of the same figure.  ``tests/industry/test_tables.py`` checks
that every table names a source, a URL and a checked date, and that its values are numbers.  Like the Register,
nothing here is fetched at render time.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Table:
    key: str
    unit: str
    definition: str
    source: str
    url: str
    checked: str
    data: dict
    note: str = ""
    parts: tuple = field(default=())


TABLES: dict[str, Table] = {}
USED: set[str] = set()


def add(*ts: Table) -> None:
    for t in ts:
        if t.key in TABLES:
            raise ValueError(f"tables: {t.key} entered twice")
        TABLES[t.key] = t


def table(key: str) -> dict:
    USED.add(key)
    return dict(TABLES[key].data)


def info(key: str) -> Table:
    return TABLES[key]


# ---------------------------------------------------------------------------------------------------------- Part 11
C = "2026-11-27"
P11 = (11,)
WSIF26 = "https://worldsteel.org/wp-content/uploads/World-Steel-in-Figures-2026.pdf"
SSY02 = "https://worldsteel.org/wp-content/uploads/Steel-Statistical-Yearbook-2002.pdf"
SSY11 = "https://worldsteel.org/wp-content/uploads/Steel-Statistical-Yearbook-2011.pdf"
SSY20 = "https://worldsteel.org/wp-content/uploads/Steel-Statistical-Yearbook-2020-concise-version.pdf"
WSIF22 = "https://worldsteel.org/wp-content/uploads/World-Steel-in-Figures-2022.pdf"
WSIF24 = "https://worldsteel.org/wp-content/uploads/World-Steel-in-Figures-2024.pdf"
NUCOR_10K = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000073309&type=10-K"
IAI_E = "https://international-aluminium.org/statistics/primary-aluminium-smelting-energy-intensity/"
IAI_P = "https://international-aluminium.org/statistics/primary-aluminium-production/"
SRO = "https://worldsteel.org/media/press-releases/"
C61 = "2026-12-02"
P61 = (61,)
P62 = (62,)
HD10K = "https://www.sec.gov/Archives/edgar/data/354950/"

add(
    Table("worldsteel.world", "million tonnes", "World crude steel production, by year (all qualities)",
          "World Steel Association, World Steel in Figures 2026 (data finalised 8 June 2026), 'World crude steel "
          "production, 1950 to 2025'", WSIF26, C,
          {1950: 189, 1955: 270, 1960: 347, 1965: 456, 1970: 595, 1975: 644, 1980: 717, 1985: 719, 1990: 770,
           1995: 753, 2000: 850, 2005: 1148, 2010: 1435, 2011: 1540, 2012: 1563, 2013: 1654, 2014: 1676, 2015: 1626,
           2016: 1634, 2017: 1738, 2018: 1831, 2019: 1879, 2020: 1883, 2021: 1963, 2022: 1889, 2023: 1904,
           2024: 1887, 2025: 1849}, parts=P11),
    Table("worldsteel.china", "million tonnes", "China's crude steel production, by year; each year from the latest "
          "worldsteel publication that gives it",
          "World Steel Association: Steel Statistical Yearbooks 2002 (1992-2000), 2011 (2001-2009) and 2020 (2010-2019), "
          "World Steel in Figures 2022 (2020-2021), 2024 (2022-2023) and 2026 (2024-2025)", WSIF26, C,
          {1992: 80.935, 1993: 89.539, 1994: 92.613, 1995: 95.360, 1996: 101.237, 1997: 108.911, 1998: 114.588,
           1999: 123.954, 2000: 127.236, 2001: 151.634, 2002: 182.366, 2003: 222.336, 2004: 282.911, 2005: 353.240,
           2006: 419.149, 2007: 489.288, 2008: 500.312, 2009: 573.567, 2010: 638.743, 2011: 701.968, 2012: 731.040,
           2013: 822.000, 2014: 822.306, 2015: 803.825, 2016: 807.609, 2017: 870.855, 2018: 928.260, 2019: 996.342,
           2020: 1064.7, 2021: 1032.8, 2022: 1019.1, 2023: 1019.1, 2024: 1005.1, 2025: 960.8},
          note=f"Yearbooks: {SSY02}; {SSY11}; {SSY20}; {WSIF22}; {WSIF24}; {WSIF26}.  Vintages differ by a few "
               "per cent where a later yearbook revised a year (2010: 626.7 in 2011's, 638.7 in 2020's).", parts=P11),
    Table("worldsteel.world_annual", "million tonnes", "World crude steel production, every year from 1992; each year from "
          "the latest worldsteel publication that gives it",
          "World Steel Association: Steel Statistical Yearbooks 2002 (1992-2000), 2011 (2001-2009) and 2020 (2010-2019), "
          "and World Steel in Figures 2026 (2020-2025)", WSIF26, C61,
          {1992: 719.68, 1993: 727.548, 1994: 725.107, 1995: 752.26, 1996: 749.992, 1997: 798.892, 1998: 777.232, 1999: 788.484, 2000: 847.396, 2001: 851.073, 2002: 904.17, 2003: 969.915, 2004: 1071.358, 2005: 1144.029, 2006: 1247.116, 2007: 1346.577, 2008: 1329.228, 2009: 1232.368, 2010: 1435.254, 2011: 1539.861, 2012: 1562.332, 2013: 1652.329, 2014: 1674.003, 2015: 1625.141, 2016: 1632.78, 2017: 1735.875, 2018: 1825.486, 2019: 1875.155, 2020: 1883, 2021: 1963, 2022: 1889, 2023: 1904, 2024: 1887, 2025: 1849}, parts=P61),
    Table("worldsteel.us_long", "million tonnes", "The United States' crude steel production, by year; each year from the latest "
          "worldsteel publication that gives it",
          "World Steel Association: Steel Statistical Yearbooks 2002 (1992-2000), 2011 (2001-2009) and 2020 (2010-2019), "
          "World Steel in Figures 2022 (2020-2021), 2024 (2022-2023) and 2026 (2024-2025)", WSIF26, C61,
          {1992: 84.322, 1993: 88.793, 1994: 91.244, 1995: 95.191, 1996: 95.535, 1997: 98.485, 1998: 98.658, 1999: 97.427, 2000: 101.803, 2001: 90.104, 2002: 91.587, 2003: 93.677, 2004: 99.681, 2005: 94.897, 2006: 98.557, 2007: 98.102, 2008: 91.35, 2009: 58.196, 2010: 80.495, 2011: 86.398, 2012: 88.695, 2013: 86.878, 2014: 88.174, 2015: 78.845, 2016: 78.475, 2017: 81.612, 2018: 86.607, 2019: 87.761, 2020: 72.7, 2021: 85.8, 2022: 80.5, 2023: 81.4, 2024: 79.5, 2025: 81.9}, parts=P61),
    Table("worldsteel.japan", "million tonnes", "Japan's crude steel production, by year; each year from the latest "
          "worldsteel publication that gives it",
          "World Steel Association: Steel Statistical Yearbooks 2002 (1992-2000), 2011 (2001-2009) and 2020 (2010-2019), "
          "World Steel in Figures 2022 (2020-2021), 2024 (2022-2023) and 2026 (2024-2025)", WSIF26, C61,
          {1992: 98.132, 1993: 99.623, 1994: 98.295, 1995: 101.64, 1996: 98.801, 1997: 104.545, 1998: 93.548, 1999: 94.192, 2000: 106.444, 2001: 102.866, 2002: 107.745, 2003: 110.511, 2004: 112.718, 2005: 112.471, 2006: 116.226, 2007: 120.203, 2008: 118.739, 2009: 87.534, 2010: 109.599, 2011: 107.601, 2012: 107.232, 2013: 110.595, 2014: 110.666, 2015: 105.134, 2016: 104.775, 2017: 104.661, 2018: 104.319, 2019: 99.284, 2020: 83.2, 2021: 96.3, 2022: 89.2, 2023: 87.0, 2024: 84.0, 2025: 80.7}, parts=P61),
    Table("worldsteel.korea", "million tonnes", "South Korea's crude steel production, by year; each year from the latest "
          "worldsteel publication that gives it",
          "World Steel Association: Steel Statistical Yearbooks 2002 (1992-2000), 2011 (2001-2009) and 2020 (2010-2019), "
          "World Steel in Figures 2022 (2020-2021), 2024 (2022-2023) and 2026 (2024-2025)", WSIF26, C61,
          {1992: 28.055, 1993: 33.026, 1994: 33.745, 1995: 36.772, 1996: 38.903, 1997: 42.554, 1998: 39.896, 1999: 41.042, 2000: 43.107, 2001: 43.852, 2002: 45.39, 2003: 46.31, 2004: 47.521, 2005: 47.82, 2006: 48.455, 2007: 51.517, 2008: 53.625, 2009: 48.572, 2010: 58.914, 2011: 68.519, 2012: 69.073, 2013: 66.061, 2014: 71.543, 2015: 69.67, 2016: 68.576, 2017: 71.03, 2018: 72.464, 2019: 71.412, 2020: 67.1, 2021: 70.4, 2022: 65.8, 2023: 66.7, 2024: 63.6, 2025: 62.2}, parts=P61),
    Table("worldsteel.india", "million tonnes", "India's crude steel production, by year; each year from the latest "
          "worldsteel publication that gives it",
          "World Steel Association: Steel Statistical Yearbooks 2002 (1992-2000), 2011 (2001-2009) and 2020 (2010-2019), "
          "World Steel in Figures 2022 (2020-2021), 2024 (2022-2023) and 2026 (2024-2025)", WSIF26, C61,
          {1992: 18.117, 1993: 18.155, 1994: 19.282, 1995: 22.003, 1996: 23.753, 1997: 24.415, 1998: 23.48, 1999: 24.296, 2000: 26.924, 2001: 27.291, 2002: 28.814, 2003: 31.779, 2004: 32.626, 2005: 45.78, 2006: 49.45, 2007: 53.468, 2008: 57.791, 2009: 63.527, 2010: 68.976, 2011: 73.471, 2012: 77.264, 2013: 81.299, 2014: 87.292, 2015: 89.026, 2016: 95.477, 2017: 101.455, 2018: 109.272, 2019: 111.351, 2020: 100.3, 2021: 118.2, 2022: 125.4, 2023: 140.8, 2024: 149.4, 2025: 164.9}, parts=P61),
    Table("worldsteel.germany", "million tonnes", "Germany's crude steel production, by year; each year from the latest "
          "worldsteel publication that gives it",
          "World Steel Association: Steel Statistical Yearbooks 2002 (1992-2000), 2011 (2001-2009) and 2020 (2010-2019), "
          "World Steel in Figures 2022 (2020-2021), 2024 (2022-2023) and 2026 (2024-2025)", WSIF26, C61,
          {1992: 39.711, 1993: 37.625, 1994: 40.837, 1995: 42.051, 1996: 39.793, 1997: 45.007, 1998: 44.046, 1999: 42.062, 2000: 46.376, 2001: 44.803, 2002: 45.015, 2003: 44.809, 2004: 46.374, 2005: 44.524, 2006: 47.224, 2007: 48.55, 2008: 45.833, 2009: 32.67, 2010: 43.83, 2011: 44.284, 2012: 42.661, 2013: 42.645, 2014: 42.943, 2015: 42.676, 2016: 42.08, 2017: 43.297, 2018: 42.435, 2019: 39.627, 2020: 35.7, 2021: 40.1, 2022: 36.9, 2023: 35.4, 2024: 37.3, 2025: 34.1}, parts=P61),
    Table("worldsteel.us_eaf", "million tonnes", "US crude steel made in electric furnaces, by year",
          "World Steel Association, Steel Statistical Yearbook 2002, Table 11", SSY02, C,
          {1992: 32.031, 1993: 34.948, 1994: 35.880, 1995: 38.471, 1996: 40.711, 1997: 43.099, 1998: 44.513,
           1999: 45.063, 2000: 47.850, 2001: 42.745}, parts=P11),
    Table("worldsteel.us_total", "million tonnes", "US crude steel production, by year",
          "World Steel Association, Steel Statistical Yearbook 2002, Table 4", SSY02, C,
          {1992: 84.322, 1993: 88.793, 1994: 91.244, 1995: 95.191, 1996: 95.535, 1997: 98.485, 1998: 98.658,
           1999: 97.427, 2000: 101.803, 2001: 90.104}, parts=P11),
    Table("worldsteel.eaf_share", "% of crude steel", "Share of crude steel made in electric furnaces, the US",
          "World Steel Association: Steel Statistical Yearbook 2002 (1992, 2000: Tables 4 and 11), Steel Statistical "
          "Yearbook 2020 (2019) and World Steel in Figures 2026 (2025)", WSIF26, C,
          {1992: 38.0, 2000: 47.0, 2019: 68.0, 2025: 71.3}, parts=P11),
    Table("worldsteel.china_asu", "million tonnes", "China's apparent steel use (finished steel products), by year",
          "World Steel Association, World Steel in Figures 2026, 'Apparent steel use, 2021 to 2025'", WSIF26, C,
          {2021: 954.4, 2022: 926.7, 2023: 905.1, 2024: 856.6, 2025: 796.0}, parts=P11),
    Table("worldsteel.sro_china", "% change", "worldsteel's October forecasts of the change in China's steel demand "
          "(apparent use of finished steel) for the year of the forecast (same) and the year after (next)",
          "World Steel Association, Short Range Outlook press releases of 19 October 2022, 17 October 2023, 14 October "
          "2024, 13 October 2025 and 12 October 2026; and of 14 April 2026 (the published 2025 figure)", SRO, C,
          {2022: {"same": -4.0, "next": 0.0}, 2023: {"same": 2.0, "next": 0.0}, 2024: {"same": -3.0, "next": -1.0},
           2025: {"same": -2.0, "next": -1.0}, 2026: {"same": -2.0, "next": -1.0}},
          note="2022: 'likely to fall by 4.0%', 2023 'expected to remain flat'; 2023: '2.0% growth', 2024 'may sustain "
               "the level of 2023'; 2024: 'a 3.0% decline in 2024 and a further 1.0% in 2025'; 2025: 'falling by "
               "approximately 2.0%', 2026 '1.0%'; 2026: 'contract by 2.0% in 2026', 2027 'narrow to 1.0%'.  April 2026: "
               "'The now published official figure for China is a 7.1% contraction' (for 2025).", parts=P11),
    Table("nucor.utilization", "% of capacity", "Average utilization rate of all operating facilities in Nucor's steel "
          "mills segment, by year",
          "Nucor Corporation, Forms 10-K for 2003-2025 (Item 2, Properties)", NUCOR_10K, C,
          {2003: 94, 2004: 97, 2005: 82, 2006: 89, 2007: 87, 2008: 80, 2009: 54, 2010: 70, 2011: 74, 2012: 74,
           2013: 74, 2014: 78, 2015: 68, 2016: 80, 2017: 85, 2018: 91, 2019: 84, 2020: 82, 2021: 94, 2022: 77,
           2023: 78, 2024: 76, 2025: 83}, parts=P11),
    Table("nucor.scrap", "$ a gross ton", "Average cost of scrap and scrap substitutes used in Nucor's steel mills",
          "Nucor Corporation, Forms 10-K for 2005, 2008, 2009 and 2019-2025 (Item 7)", NUCOR_10K, C,
          {2003: 137, 2004: 238, 2005: 244, 2006: 246, 2007: 278, 2008: 438, 2009: 303, 2018: 361, 2019: 314,
           2020: 290, 2021: 469, 2022: 492, 2023: 421, 2024: 394, 2025: 392},
          note="The 10-Ks for 2010-2017 do not state it in their text.  'On average, it takes approximately 1.1 tons "
               "of scrap and scrap substitutes to produce one ton of steel' (10-K 2025).", parts=P11),
    Table("nucor.mill_price", "$ a ton", "Average sales price per ton in Nucor's steel mills segment",
          "Nucor Corporation, Forms 10-K for 2019-2025 (Item 7; each year as stated in the next year's 10-K where "
          "restated)", NUCOR_10K, C,
          {2018: 817, 2019: 748, 2020: 671, 2021: 1195, 2022: 1324, 2023: 1084, 2024: 1013, 2025: 1008}, parts=P11),
    Table("iai.energy_world", "kWh a tonne", "Primary aluminium smelting energy intensity, total energy (AC), world "
          "average", "International Aluminium Institute, statistics, 'Primary Aluminium Smelting Energy Intensity'",
          IAI_E, C,
          {1980: 16951, 1985: 16580, 1990: 16083, 1995: 15878, 2000: 15381, 2005: 15080, 2010: 14777, 2015: 14239,
           2020: 14243, 2021: 14209, 2022: 14119, 2023: 14096, 2024: 14004, 2025: 13880}, parts=P11),
    Table("iai.energy_2025", "kWh a tonne", "Primary aluminium smelting energy intensity (AC), 2025, by region",
          "International Aluminium Institute, statistics, 'Primary Aluminium Smelting Energy Intensity'", IAI_E, C,
          {"World": 13880, "China": 13203, "Gulf Cooperation Council": 14891, "North America": 14721,
           "Europe": 15482}, parts=P11),
    Table("iai.production", "thousand tonnes", "Primary aluminium production, by year: the world, China (estimated) "
          "and the Gulf Cooperation Council",
          "International Aluminium Institute, statistics, 'Primary Aluminium Production' (monthly, summed by year)",
          IAI_P, C,
          {"World": {1973: 12017, 1980: 15390, 1990: 19514, 2000: 24657, 2005: 31905, 2010: 42353, 2015: 58456,
                     2020: 65325, 2021: 67092, 2022: 69038, 2023: 70716, 2024: 73009, 2025: 74032},
           "China": {2000: 2794, 2005: 7806, 2010: 17331, 2015: 31518, 2020: 37337, 2021: 38837, 2022: 40430,
                     2023: 41666, 2024: 43396, 2025: 44219},
           "GCC": {2010: 2724, 2015: 5104, 2020: 5833, 2021: 5889, 2022: 6074, 2023: 6217, 2024: 6346, 2025: 6159}},
          parts=P11),
    Table("iai.gcc_monthly", "thousand tonnes", "Primary aluminium production in the Gulf Cooperation Council, month by "
          "month, 2025-2026", "International Aluminium Institute, statistics, 'Primary Aluminium Production'", IAI_P, C,
          {"2025-01": 527, "2025-02": 473, "2025-03": 523, "2025-04": 505, "2025-05": 522, "2025-06": 507,
           "2025-07": 523, "2025-08": 521, "2025-09": 506, "2025-10": 523, "2025-11": 508, "2025-12": 521,
           "2026-01": 499, "2026-02": 469, "2026-03": 465, "2026-04": 274, "2026-05": 281, "2026-06": 276,
           "2026-07": 305, "2026-08": 318, "2026-09": 325, "2026-10": 352}, parts=P11),
)


# ---------------------------------------------------------------------------------------------------------- Part 15
P15 = (15,)
TSM20F = "https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm"
TSM_FABS = "TSMC, Form 20-F 2025 (Item 4, 'Semiconductor Manufacturing Capacity and Technology': fabs in operation as of 28 February 2026)"

add(
    Table("tsm.fabs.nm", "nanometres", "Most advanced technology in volume production at each of TSMC's fabs and its "
          "subsidiaries' fabs in operation, by location (as of the end of 2025), keyed by fab number",
          TSM_FABS, TSM20F, C,
          {"Hsinchu": {2: 450, 3: 150, 5: 150, 8: 110, 12: 40, 20: 2}, "Southern Taiwan": {6: 110, 14: 16, 18: 3, 22: 2},
           "Central Taiwan": {15: 7}, "Washington, US": {11: 150}, "Shanghai, China": {10: 150},
           "Nanjing, China": {16: 16}, "Arizona, US": {21: 5}, "Kumamoto, Japan": {23: 28}},
          note="ESMC's Fab 24 in Dresden is under construction ('where Fab 24 and related facilities will be located').",
          parts=P15),
    Table("tsm.fabs.year", "year", "Year each TSMC fab began commercial production", TSM_FABS, TSM20F, C,
          {2: 1990, 3: 1995, 5: 1997, 6: 2000, 8: 1998, 10: 2004, 11: 1998, 12: 2001, 14: 2004, 15: 2012, 16: 2018,
           18: 2020, 20: 2025, 21: 2024, 22: 2025, 23: 2024}, parts=P15),
    Table("tsm.fabs.wafer", "inches", "Wafer size of each TSMC fab", TSM_FABS, TSM20F, C,
          {2: 6, 3: 8, 5: 8, 6: 8, 8: 8, 10: 8, 11: 8, 12: 12, 14: 12, 15: 12, 16: 12, 18: 12, 20: 12, 21: 12, 22: 12,
           23: 12}, parts=P15),
)


# ---------------------------------------------------------------------------------------------------------- Part 17
P17 = (17,)
DOE_FOTW = "https://www.energy.gov/cmei/vehicles/articles/fotw-1354-august-5-2024-electric-vehicle-battery-pack-costs-light-duty"
DOE_SRC = ("US Department of Energy, Vehicle Technologies Office, Fact of the Week #1354 (5 August 2024) and its dataset "
           "(2018-2023 from Argonne's BatPaC model; 2016-2017 DOE merit reviews; 2008-2015 National Academies 2017)")

add(
    Table("doe.pack.2023usd", "2023 dollars per kWh", "Estimated cost of an electric vehicle lithium-ion battery pack "
          "for a light-duty vehicle, per kWh of usable energy, for production at scale of at least 100,000 units a year, "
          "in 2023 dollars", DOE_SRC, DOE_FOTW, C,
          {2008: 1415.2, 2009: 1324.4, 2010: 1052.6, 2011: 785.4, 2012: 588.7, 2013: 423.8, 2014: 372.0, 2015: 339.8,
           2016: 311.0, 2017: 272.2, 2018: 239.0, 2019: 220.5, 2020: 199.0, 2021: 176.5, 2022: 159.3, 2023: 139.0},
          note="Modelled estimates, not prices paid; cost refers to usable, not rated, energy.", parts=P17),
    Table("doe.pack.current", "dollars per kWh", "The same estimates in current dollars", DOE_SRC, DOE_FOTW, C,
          {2008: 1000, 2009: 932.5, 2010: 753.25, 2011: 579.8, 2012: 443.6, 2013: 324, 2014: 289, 2015: 264.3,
           2016: 245, 2017: 219, 2018: 197, 2019: 185, 2020: 169, 2021: 157, 2022: 153, 2023: 139}, parts=P17),
)


# ---------------------------------------------------------------------------------------------------------- Part 32
P32 = (32,)
AMZN_SRC = ("Amazon.com, Forms 10-K for 2017, 2020, 2021, 2023 and 2025: net sales by groups of similar products and services, "
            "and segment operating income (loss)")
AMZN_URL = "https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm"
_Y = range(2015, 2026)


def _amzn(key, definition, vals, note=""):
    return Table(key, "US$ million", definition, AMZN_SRC, AMZN_URL, "2026-11-28",
                 {y: v for y, v in zip(_Y, vals) if v is not None}, note=note, parts=P32)


add(
    _amzn("amzn.online", "Online stores: product sales and digital media content recorded gross",
          [76863, 91431, 108354, 122987, 141247, 197346, 222075, 220004, 231872, 247029, 269287]),
    _amzn("amzn.physical", "Physical stores (from the purchase of Whole Foods Market in August 2017)",
          [None, None, 5798, 17224, 17192, 16227, 17075, 18963, 20030, 21215, 22561]),
    _amzn("amzn.3p", "Third-party seller services: commissions, related fulfillment and shipping fees, other seller services",
          [16086, 22993, 31881, 42745, 53762, 80461, 103366, 117716, 140053, 156146, 172162]),
    _amzn("amzn.subs", "Subscription services: Prime fees and digital subscriptions",
          [4467, 6394, 9721, 14168, 19210, 25207, 31768, 35218, 40209, 44374, 49619]),
    _amzn("amzn.ads", "Advertising services (reported separately from 2019; earlier included in Other)",
          [None, None, None, None, 12625, 19773, 31160, 37739, 46906, 56214, 68635]),
    _amzn("amzn.aws", "Amazon Web Services",
          [7880, 12219, 17459, 25655, 35026, 45370, 62202, 80096, 90757, 107556, 128725]),
    _amzn("amzn.other", "Other (to 2018 including advertising services)",
          [1710, 2950, 4653, 10108, 1460, 1680, 2176, 4247, 4958, 5425, 5935]),
    _amzn("amzn.op.na", "North America segment operating income (loss)",
          [1425, 2361, 2837, 7267, 7033, 8651, 7271, -2847, 14877, 24967, 29619]),
    _amzn("amzn.op.intl", "International segment operating income (loss)",
          [-699, -1283, -3062, -2142, -1693, 717, -924, -7746, -2656, 3792, 4750]),
    _amzn("amzn.op.aws", "AWS segment operating income",
          [1507, 3108, 4331, 7296, 9201, 13531, 18532, 22841, 24631, 39834, 45606],
          note="2018 and 2021 are segment net sales less segment operating expenses as reported."),
)

add(
    Table("amzn.ship", "US$ billion", "Shipping costs, including sortation and delivery centers and transportation, in cost of sales",
          "Amazon.com, Forms 10-K for 2017, 2019, 2021, 2023 and 2025", AMZN_URL, "2026-11-28",
          {2015: 11.5, 2016: 16.2, 2017: 21.7, 2018: 27.7, 2019: 37.9, 2020: 61.1, 2021: 76.7, 2022: 83.5, 2023: 89.5,
           2024: 95.8, 2025: 102.7}, parts=P32),
)

# ---------------------------------------------------------------------------------------------------------- Part 44
RITTER_SRC = "Jay R. Ritter, Initial Public Offerings: Updated Statistics (Table 1, 13 July 2026) and Underwriting Statistics (Table 11, 30 December 2025), University of Florida"
RITTER_URL = "https://site.warrington.ufl.edu/ritter/ipo-data/"
P44 = (44,)
_RY = list(range(1980, 2026))
add(
    Table("ri44.first_day", "percent", "Mean first-day return of American operating-company IPOs, equally weighted, by year",
          RITTER_SRC, RITTER_URL, "2026-11-29",
          dict(zip(_RY, [14.3, 5.9, 11.0, 9.9, 3.7, 6.4, 6.1, 5.6, 5.5, 8.0, 10.8, 11.9, 10.3, 12.7, 9.6, 21.4, 17.2, 14.0, 21.9,
                         71.2, 56.3, 14.0, 9.1, 11.7, 12.3, 10.3, 12.1, 14.0, 5.7, 9.8, 9.4, 13.9, 17.7, 20.9, 15.5, 19.2, 14.5,
                         13.0, 18.5, 23.5, 41.6, 32.1, 48.9, 11.9, 15.3, 29.3])), parts=P44),
    Table("ri44.left", "US$ billion", "Money left on the table by American IPOs (first-day closing price less the offer price, "
          "times the shares offered), by year", RITTER_SRC, RITTER_URL, "2026-11-29",
          dict(zip(_RY, [0.18, 0.13, 0.13, 0.84, 0.05, 0.23, 0.68, 0.66, 0.13, 0.27, 0.34, 1.50, 1.82, 3.52, 1.43, 4.90, 6.76,
                         4.56, 5.25, 37.11, 29.68, 2.97, 1.13, 1.00, 3.86, 2.64, 3.95, 4.95, 5.63, 1.46, 1.84, 3.51, 2.75, 7.89,
                         5.40, 4.16, 1.77, 3.70, 6.36, 6.95, 29.66, 28.65, 0.99, 1.92, 3.79, 13.11])), parts=P44),
    Table("ri44.proceeds", "US$ billion", "Aggregate proceeds of American operating-company IPOs, excluding overallotment, by year",
          RITTER_SRC, RITTER_URL, "2026-11-29",
          dict(zip(_RY, [0.91, 2.31, 1.00, 8.89, 2.02, 4.09, 13.40, 11.68, 3.88, 5.81, 4.24, 15.39, 22.69, 31.44, 17.18, 27.93,
                         42.05, 31.76, 33.66, 64.67, 64.80, 35.29, 22.03, 9.54, 31.19, 28.23, 30.48, 35.66, 22.76, 13.17, 29.82,
                         26.97, 31.11, 41.56, 42.20, 22.00, 12.52, 23.03, 33.47, 39.28, 61.86, 119.36, 6.99, 11.92, 20.90,
                         38.97])), parts=P44),
    Table("ri44.seven", "percent", "Share of American IPOs with a gross spread of exactly 7%, by year", RITTER_SRC, RITTER_URL,
          "2026-11-29",
          dict(zip(_RY, [3, 4, 9, 14, 15, 13, 15, 23, 30, 41, 44, 50, 52, 57, 55, 64, 68, 68, 68, 82, 82, 61, 71, 78, 78, 65, 69,
                         73, 62, 49, 69, 54, 72, 64, 72, 72, 68, 64, 68, 66, 67, 50, 46, 41, 51, 52])), parts=P44),
    Table("ri44.spread", "percent", "Mean gross spread of American IPOs, equally weighted, by year", RITTER_SRC, RITTER_URL,
          "2026-11-29",
          dict(zip(_RY, [8.0, 7.9, 8.1, 7.7, 7.9, 7.7, 7.5, 7.5, 7.3, 7.3, 7.3, 7.1, 7.2, 7.2, 7.3, 7.2, 7.2, 7.2, 7.1, 6.9, 6.9,
                         6.6, 6.7, 7.0, 6.8, 6.7, 6.8, 6.7, 6.4, 6.4, 6.7, 6.4, 6.7, 6.6, 6.6, 6.7, 6.7, 6.6, 6.5, 6.5, 6.6, 6.4,
                         6.8, 6.8, 6.6, 6.3])), parts=P44),
    Table("ri44.spread_pw", "percent", "Mean gross spread of American IPOs, weighted by proceeds, by year", RITTER_SRC, RITTER_URL,
          "2026-11-29",
          dict(zip(_RY, [7.2, 7.3, 7.3, 6.9, 7.3, 6.6, 6.2, 6.0, 6.3, 6.3, 6.5, 6.3, 6.3, 6.2, 6.5, 6.3, 6.2, 6.4, 5.5, 5.7, 5.6,
                         4.6, 5.2, 6.7, 5.7, 6.1, 6.1, 5.7, 3.4, 5.6, 3.5, 5.1, 3.6, 5.4, 5.4, 5.9, 6.1, 5.5, 5.4, 4.5, 5.2, 5.0,
                         5.4, 5.0, 5.7, 5.0])), parts=P44),
    Table("gs44.ibfees", "US$ billion", "Goldman Sachs: investment banking fees (financial advisory plus equity and debt underwriting), "
          "by calendar year", "The Goldman Sachs Group, Forms 10-K for 2019, 2022 and 2025",
          "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=886982&type=10-K", "2026-11-29",
          {2017: 7.076, 2018: 7.430, 2019: 6.798, 2020: 9.100, 2021: 14.136, 2022: 7.360, 2023: 6.215, 2024: 7.732, 2025: 9.339},
          note="2017-2019 are the Investment Banking segment's financial advisory and underwriting (excluding corporate lending)",
          parts=P44),
    Table("gs44.advisory", "US$ billion", "Goldman Sachs: financial advisory fees, by calendar year",
          "The Goldman Sachs Group, Forms 10-K for 2019, 2022 and 2025",
          "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=886982&type=10-K", "2026-11-29",
          {2017: 3.161, 2018: 3.444, 2019: 3.197, 2020: 3.064, 2021: 5.654, 2022: 4.704, 2023: 3.299, 2024: 3.534, 2025: 4.726},
          parts=P44),
)

# ---------------------------------------------------------------------------------------------------------- Part 45
P45 = (45,)
PGR_SRC = "The Progressive Corporation, Annual Reports (Exhibit 13 to Forms 10-K) for 2005, 2010, 2015, 2020 and 2025"
PGR_URL = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=80661&type=10-K"
PGR_TRI = "The Progressive Corporation, 2025 Annual Report (Exhibit 13 to Form 10-K): claims development, Personal Lines - Vehicles - Direct - Liability"
PGR_TRI_URL = "https://www.sec.gov/Archives/edgar/data/80661/000008066126000086/pgr-20251231_d2.htm"
add(
    Table("pg45.margin", "percent", "Progressive: underwriting margin of total underwriting operations (100 less the companywide GAAP "
          "combined ratio), by year", PGR_SRC, PGR_URL, "2026-11-29",
          {1996: 8.5, 1997: 6.6, 1998: 8.4, 1999: 1.7, 2000: -4.4, 2001: 4.8, 2002: 7.6, 2003: 12.7, 2004: 14.9, 2005: 11.9,
           2006: 13.3, 2007: 7.4, 2008: 5.4, 2009: 8.4, 2010: 7.6, 2011: 7.0, 2012: 4.4, 2013: 6.5, 2014: 7.7, 2015: 7.5,
           2016: 4.9, 2017: 6.6, 2018: 9.4, 2019: 9.1, 2020: 12.3, 2021: 4.7, 2022: 4.2, 2023: 5.1, 2024: 11.2, 2025: 12.6},
          parts=P45),
    Table("pg45.inc2021", "US$ million", "Progressive, direct personal auto liability: incurred claims and allocated adjustment expenses for "
          "accident year 2021, as estimated at each year-end", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2021: 6965, 2022: 7180, 2023: 7244, 2024: 7235, 2025: 7132}, parts=P45),
    Table("pg45.inc2022", "US$ million", "the same for accident year 2022", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2022: 7563, 2023: 7870, 2024: 7799, 2025: 7788}, parts=P45),
    Table("pg45.inc2023", "US$ million", "the same for accident year 2023", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2023: 9628, 2024: 9424, 2025: 9337}, parts=P45),
    Table("pg45.inc2024", "US$ million", "the same for accident year 2024", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2024: 11584, 2025: 11260}, parts=P45),
    Table("pg45.inc2025", "US$ million", "the same for accident year 2025", PGR_TRI, PGR_TRI_URL, "2026-11-29", {2025: 14669}, parts=P45),
    Table("pg45.paid2021", "US$ million", "Progressive, direct personal auto liability: cumulative paid claims and allocated adjustment "
          "expenses for accident year 2021, by year-end", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2021: 2915, 2022: 5461, 2023: 6488, 2024: 6899, 2025: 7047}, parts=P45),
    Table("pg45.paid2022", "US$ million", "the same for accident year 2022", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2022: 3132, 2023: 5983, 2024: 7023, 2025: 7432}, parts=P45),
    Table("pg45.paid2023", "US$ million", "the same for accident year 2023", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2023: 3926, 2024: 7160, 2025: 8420}, parts=P45),
    Table("pg45.paid2024", "US$ million", "the same for accident year 2024", PGR_TRI, PGR_TRI_URL, "2026-11-29",
          {2024: 4496, 2025: 8491}, parts=P45),
    Table("pg45.paid2025", "US$ million", "the same for accident year 2025", PGR_TRI, PGR_TRI_URL, "2026-11-29", {2025: 5862}, parts=P45),
    Table("rn45.cr", "percent", "RenaissanceRe: combined ratio, by year", "RenaissanceRe Holdings, Form 10-K for 2025 (selected financial data)",
          "https://www.sec.gov/Archives/edgar/data/913144/000091314426000012/rnr-20251231.htm", "2026-11-29",
          {2021: 102.1, 2022: 97.7, 2023: 77.9, 2024: 83.9, 2025: 87.2}, parts=P45),
)


P46 = (46,)
ICI46 = "Investment Company Institute, 2025 Investment Company Fact Book"
ICI46_URL = "https://www.ici.org/system/files/2025-05/2025-factbook.pdf"
BLK46 = "BlackRock, Form 10-K for 2025 (management's discussion: AUM and base fees by product and by client type)"
BLK46_URL = "https://www.sec.gov/Archives/edgar/data/2012383/000119312526071966/blk-20251231.htm"
TROW46 = "T. Rowe Price Group, Form 10-K for 2025 (investment performance, from Morningstar)"
TROW46_URL = "https://www.sec.gov/Archives/edgar/data/1113169/000162828026008002/trow-20251231.htm"
BRK46 = "Berkshire Hathaway, Chairman's letter for 2017: the final scorecard of the ten-year bet"
BRK46_URL = "https://www.berkshirehathaway.com/letters/2017ltr.pdf"

add(
    Table("ici46.index_share", "percent", "index mutual funds' and index ETFs' share of long-term mutual fund and ETF total net assets, year-end "
          "(Figure 2.5; data exclude money market funds and commodity ETFs)", ICI46, ICI46_URL, "2026-11-29",
          {2010: 19, 2015: 28, 2020: 40, 2024: 51}, parts=P46),
    Table("ici46.lt_assets", "US$ trillion", "long-term mutual fund and ETF total net assets, year-end (Figure 2.5)", ICI46, ICI46_URL,
          "2026-11-29", {2010: 9.9, 2015: 14.9, 2020: 24.8, 2024: 31.8}, parts=P46),
    Table("ici46.mkt", "percent", "shares of US stock market capitalization held by index and by actively managed domestic equity mutual "
          "funds and ETFs, year-end (Figure 2.6; from ICI and the World Federation of Exchanges)", ICI46, ICI46_URL, "2026-11-29",
          {"index": {2014: 10, 2015: 11, 2016: 12, 2017: 13, 2018: 13, 2019: 16, 2020: 15, 2021: 17, 2022: 18, 2023: 18, 2024: 18},
           "active": {2014: 18, 2015: 18, 2016: 17, 2017: 16, 2018: 15, 2019: 16, 2020: 15, 2021: 15, 2022: 14, 2023: 13, 2024: 12}},
          parts=P46),
    Table("ici46.top", "percent", "shares of mutual fund and ETF total net assets managed by the largest 5, 10 and 25 fund complexes, "
          "year-end (Figure 2.10)", ICI46, ICI46_URL, "2026-11-29",
          {5: {2005: 35, 2010: 42, 2015: 45, 2020: 53, 2021: 54, 2022: 55, 2023: 56, 2024: 57},
           10: {2005: 46, 2010: 55, 2015: 56, 2020: 64, 2021: 66, 2022: 68, 2023: 69, 2024: 71},
           25: {2005: 67, 2010: 74, 2015: 75, 2020: 81, 2021: 83, 2022: 84, 2023: 85, 2024: 85}}, parts=P46),
    Table("ici46.er", "percent", "asset-weighted average expense ratios of actively managed and index equity mutual funds (Figure 6.4; "
          "index funds' 2010 and 2020 values are not read here because the chart's labels for equity and bond funds overlap)", ICI46,
          ICI46_URL, "2026-11-29", {"active": {2000: 1.06, 2010: 0.96, 2020: 0.71, 2024: 0.64}, "index": {2000: 0.27, 2024: 0.05}},
          parts=P46),
    Table("bk46.shares", "percent", "BlackRock's client types: share of long-term AUM at 31 December 2025 and of 2025's long-term base fees and "
          "securities lending revenue", BLK46, BLK46_URL, "2026-11-29",
          {"ETFs": {"aum": 42, "fees": 45}, "institutional index": {"aum": 29, "fees": 6}, "institutional active": {"aum": 19, "fees": 24},
           "retail": {"aum": 10, "fees": 25}}, parts=P46),
    Table("bk46.assets", "percent", "BlackRock's asset classes: share of long-term AUM at 31 December 2025 and of 2025's long-term base fees",
          BLK46, BLK46_URL, "2026-11-29",
          {"equity": {"aum": 61, "fees": 50}, "fixed income": {"aum": 25, "fees": 22}, "multi-asset": {"aum": 9, "fees": 8},
           "alternatives": {"aum": 3, "fees": 17}}, parts=P46),
    Table("tr46.score", "percent", "T. Rowe Price: share of its U.S. funds (or composites) beating a yardstick over 1, 3, 5 and 10 years to "
          "December 2025: equity funds against the passive peer median, all funds against it, equity funds against the Morningstar "
          "median, equity composites against their benchmarks", TROW46, TROW46_URL, "2026-11-29",
          {"passive_eq": {1: 39, 3: 44, 5: 42, 10: 46}, "passive_all": {1: 39, 3: 47, 5: 43, 10: 48},
           "median_eq": {1: 48, 3: 50, 5: 51, 10: 56}, "bench_eq": {1: 17, 3: 28, 5: 26, 10: 45}}, parts=P46),
    Table("bf46.bet", "percent", "Buffett's bet: each year's return of Protégé Partners' five funds of funds (A to E) and of the S&P 500 index "
          "fund, 2008-2017 (fund D was liquidated in 2017)", BRK46, BRK46_URL, "2026-11-29",
          {"A": {2008: -16.5, 2009: 11.3, 2010: 5.9, 2011: -6.3, 2012: 3.4, 2013: 10.5, 2014: 4.7, 2015: 1.6, 2016: -3.2, 2017: 12.2},
           "B": {2008: -22.3, 2009: 14.5, 2010: 6.8, 2011: -1.3, 2012: 9.6, 2013: 15.2, 2014: 4.0, 2015: 2.5, 2016: 1.9, 2017: 10.6},
           "C": {2008: -21.3, 2009: 21.4, 2010: 13.3, 2011: 5.9, 2012: 5.7, 2013: 8.8, 2014: 18.9, 2015: 5.4, 2016: -1.7, 2017: 15.6},
           "D": {2008: -29.3, 2009: 16.5, 2010: 4.9, 2011: -6.3, 2012: 6.2, 2013: 14.2, 2014: 0.7, 2015: 1.4, 2016: 2.5},
           "E": {2008: -30.1, 2009: 16.8, 2010: 11.9, 2011: -2.8, 2012: 9.1, 2013: 14.4, 2014: -2.1, 2015: -5.0, 2016: 4.4, 2017: 18.0},
           "S&P": {2008: -37.0, 2009: 26.6, 2010: 15.1, 2011: 2.1, 2012: 16.0, 2013: 32.3, 2014: 13.6, 2015: 1.4, 2016: 11.9, 2017: 21.8}},
          parts=P46),
    Table("bf46.final", "percent", "Buffett's bet: final gains, 2008-2017, and average annual gains (fund D over its nine years)", BRK46,
          BRK46_URL, "2026-11-29",
          {"final": {"A": 21.7, "B": 42.3, "C": 87.7, "D": 2.8, "E": 27.0, "S&P": 125.8},
           "annual": {"A": 2.0, "B": 3.6, "C": 6.5, "D": 0.3, "E": 2.4, "S&P": 8.5}}, parts=P46),
)


P47 = (47,)
BX47 = "Blackstone, Form 10-K for 2025 (fund performance: carry/drawdown funds, corporate private equity)"
BX47_URL = "https://www.sec.gov/Archives/edgar/data/1393818/000119312526082531/d48618d10k.htm"
KKR47 = "KKR & Co., Form 10-K for 2025 (private equity fund performance, inception to 31 December 2025)"
KKR47_URL = "https://www.sec.gov/Archives/edgar/data/1404912/000140491226000007/kkr-20251231.htm"
KKR47_15 = "KKR & Co., Form 10-K for 2015 (private equity fund performance, inception to 31 December 2015)"
KKR47_15_URL = "https://www.sec.gov/Archives/edgar/data/1404912/000140491216000009/kkr-2015123110xk.htm"
PF47 = "SEC Division of Investment Management, Private Funds Statistics, third quarter 2025 (Tables 1.1 and 2.3)"
PF47_URL = "https://www.sec.gov/files/investment/private-funds-statistics-2025-q3.pdf"

add(
    Table("bx47.bcp", "US$ million / x / percent", "Blackstone Capital Partners funds I to VIII: committed capital (US$ million), total "
          "multiple of invested capital before fees (MOIC) and net IRR after fees and carry, inception to 31 December 2025",
          BX47, BX47_URL, "2026-11-29",
          {"BCP I (1987)": {"committed": 859, "moic": 2.6, "net": 19}, "BCP II (1993)": {"committed": 1361, "moic": 2.5, "net": 32},
           "BCP III (1997)": {"committed": 3967, "moic": 2.3, "net": 14}, "BCP IV (2002)": {"committed": 6773, "moic": 2.9, "net": 36},
           "BCP V (2005)": {"committed": 21009, "moic": 1.9, "net": 8}, "BCP VI (2011)": {"committed": 15195, "moic": 2.2, "net": 12},
           "BCP VII (2016)": {"committed": 18878, "moic": 2.1, "net": 12}, "BCP VIII (2020)": {"committed": 25891, "moic": 1.6, "net": 11}},
          parts=P47),
    Table("kkr47.funds", "US$ million / percent / x", "KKR private equity funds: commitment, total value (realized and unrealized), gross "
          "and net IRR and gross multiple of invested capital, inception to 31 December 2025", KKR47, KKR47_URL, "2026-11-29",
          {"1976 Fund": {"year": 1976, "commit": 31, "value": 537, "gross": 39.5, "net": 35.5, "moic": 17.1},
           "1980 Fund": {"year": 1980, "commit": 357, "value": 1828, "gross": 29.0, "net": 25.8, "moic": 5.1},
           "1982 Fund": {"year": 1982, "commit": 328, "value": 1291, "gross": 48.1, "net": 39.2, "moic": 3.9},
           "1984 Fund": {"year": 1984, "commit": 1000, "value": 5964, "gross": 34.5, "net": 28.9, "moic": 6.0},
           "1986 Fund": {"year": 1986, "commit": 672, "value": 9081, "gross": 34.4, "net": 28.9, "moic": 13.5},
           "1987 Fund": {"year": 1987, "commit": 6130, "value": 14949, "gross": 12.1, "net": 8.9, "moic": 2.4},
           "1993 Fund": {"year": 1993, "commit": 1946, "value": 4143, "gross": 23.6, "net": 16.8, "moic": 2.1},
           "1996 Fund": {"year": 1996, "commit": 6012, "value": 12477, "gross": 18.0, "net": 13.3, "moic": 2.1},
           "Millennium Fund": {"year": 2002, "commit": 6000, "value": 14129, "gross": 22.0, "net": 16.1, "moic": 2.4},
           "European Fund II": {"year": 2005, "commit": 5751, "value": 8533, "gross": 6.1, "net": 4.5, "moic": 1.5},
           "2006 Fund": {"year": 2006, "commit": 17642, "value": 37423, "gross": 11.9, "net": 9.3, "moic": 2.2},
           "Asian Fund": {"year": 2007, "commit": 3983, "value": 8728, "gross": 18.9, "net": 13.7, "moic": 2.2},
           "European Fund III": {"year": 2008, "commit": 5506, "value": 10647, "gross": 16.4, "net": 11.2, "moic": 2.0},
           "North America Fund XI": {"year": 2012, "commit": 8718, "value": 26737, "gross": 23.4, "net": 18.8, "moic": 2.6},
           "Asian Fund II": {"year": 2013, "commit": 5825, "value": 7495, "gross": -0.1, "net": -1.5, "moic": 1.0},
           "Americas Fund XII": {"year": 2017, "commit": 13500, "value": 34712, "gross": 23.9, "net": 19.9, "moic": 2.7},
           "North America Fund XIII": {"year": 2021, "commit": 18400, "value": 24241, "gross": 17.3, "net": 13.1, "moic": 1.4}},
          parts=P47),
    Table("kkr47.marks", "US$ million / percent / x", "KKR funds marked at 31 December 2015 and at 31 December 2025: total value, net IRR "
          "and gross multiple (the 2015 values from the Form 10-K for 2015)", KKR47_15, KKR47_15_URL, "2026-11-29",
          {"Millennium Fund (2002)": {"value15": 14038.5, "net15": 16.3, "moic15": 2.3, "value25": 14129, "net25": 16.1, "moic25": 2.4},
           "European Fund II (2005)": {"value15": 8614.3, "net15": 4.7, "moic15": 1.5, "value25": 8533, "net25": 4.5, "moic25": 1.5},
           "2006 Fund": {"value15": 31440.0, "net15": 8.9, "moic15": 1.8, "value25": 37423, "net25": 9.3, "moic25": 2.2},
           "Asian Fund (2007)": {"value15": 7931.4, "net15": 13.5, "moic15": 2.1, "value25": 8728, "net25": 13.7, "moic25": 2.2},
           "European Fund III (2008)": {"value15": 8687.4, "net15": 9.6, "moic15": 1.6, "value25": 10647, "net25": 11.2, "moic25": 2.0}},
          parts=P47),
    Table("pf47.funds", "funds / US$ billion", "Private funds reported on Form PF: number of private equity and venture capital funds, and "
          "their net asset value, by quarter", PF47, PF47_URL, "2026-11-29",
          {"pe_n": {2023.5: 21004, 2023.75: 23205, 2024.0: 23259, 2024.25: 23231, 2024.5: 23316, 2024.75: 25124, 2025.0: 25107,
                    2025.25: 25133, 2025.5: 25155},
           "vc_n": {2023.5: 2998, 2023.75: 3252, 2024.0: 3254, 2024.25: 3254, 2024.5: 3258, 2024.75: 3584, 2025.0: 3621,
                    2025.25: 3614, 2025.5: 3616},
           "pe_nav": {2023.5: 5997, 2023.75: 6744, 2024.0: 6763, 2024.25: 6755, 2024.5: 6748, 2024.75: 7289, 2025.0: 7279,
                      2025.25: 7286, 2025.5: 7293},
           "vc_nav": {2023.5: 341, 2023.75: 375, 2024.0: 375, 2024.25: 374, 2024.5: 375, 2024.75: 427, 2025.0: 435, 2025.25: 435,
                      2025.5: 436}},
          parts=P47),
)


P48 = (48,)
V48 = ("Visa, Form 10-K for the fiscal year to 30 September 2026 (competition: network comparison for calendar 2025; American Express, "
       "Diners Club / Discover, JCB and Mastercard data from The Nilson Report, issue 1310, June 2026)")
V48_URL = "https://www.sec.gov/Archives/edgar/data/1403161/000140316126000134/v-20260930.htm"
FED48 = "Federal Reserve Board, Average Debit Card Interchange Fee by Payment Card Network, 2024 (Regulation II data)"
FED48_URL = "https://www.federalreserve.gov/paymentsystems/regii-average-interchange-fee.htm"

add(
    Table("vi48.networks", "US$ billion / billion / million", "The card networks in calendar 2025: payments volume ($bn), total volume "
          "including cash ($bn), transactions (billions) and cards (millions)", V48, V48_URL, "2026-11-29",
          {"Visa": {"payments": 14567, "total": 17100, "transactions": 336, "cards": 5142},
           "Mastercard": {"payments": 8812, "total": 10646, "transactions": 223, "cards": 3377},
           "American Express": {"payments": 1888, "total": 1897, "transactions": 13, "cards": 153},
           "JCB": {"payments": 342, "total": 350, "transactions": 7, "cards": 178},
           "Diners Club / Discover": {"payments": 257, "total": 271, "transactions": 4, "cards": 72}}, parts=P48),
    Table("fd48.debit", "US$ / percent", "Debit card interchange by network, 2024: average fee per transaction and as a share of the "
          "average transaction, for issuers exempt from the cap and issuers covered by it", FED48, FED48_URL, "2026-11-29",
          {"Visa": {"exempt_fee": 0.60, "exempt_pct": 1.46, "covered_fee": 0.22, "covered_pct": 0.44},
           "Mastercard": {"exempt_fee": 0.63, "exempt_pct": 1.30, "covered_fee": 0.24, "covered_pct": 0.49},
           "Discover": {"exempt_fee": 0.83, "exempt_pct": 1.22, "covered_fee": 0.23, "covered_pct": 0.72},
           "single-message (PIN) networks": {"exempt_fee": 0.26, "exempt_pct": 0.67, "covered_fee": 0.24, "covered_pct": 0.51},
           "all networks": {"exempt_fee": 0.51, "exempt_pct": 1.21, "covered_fee": 0.23, "covered_pct": 0.47}}, parts=P48),
)


P49 = (49,)
CME49 = "CME Group, Form 10-K for 2025 (average daily volume by product line, in thousands of contracts)"
CME49_URL = "https://www.sec.gov/Archives/edgar/data/1156375/000115637526000009/cme-20251231.htm"
OCR49 = ("SEC Office of Credit Ratings, Staff Report on Nationally Recognized Statistical Rating Organizations (2025, published "
         "April 2026), Chart 5: ratings outstanding by NRSRO at 31 December 2024, from Form NRSRO Item 7A")
OCR49_URL = "https://www.sec.gov/files/2025-ocr-staff-report-compliant-4-24-26.pdf"

add(
    Table("cme49.adv", "thousand contracts a day", "CME Group's average daily volume of futures and options by product line, 2024 "
          "and 2025", CME49, CME49_URL, "2026-12-01",
          {"interest rates": {2024: 13716, 2025: 14203}, "equity indexes": {2024: 6847, 2025: 7410},
           "energy": {2024: 2488, 2025: 2695}, "agricultural commodities": {2024: 1711, 2025: 1853},
           "metals": {2024: 736, 2025: 988}, "foreign exchange": {2024: 1030, 2025: 980},
           "total": {2024: 26528, 2025: 28129}}, parts=P49),
    Table("ocr49.shares", "percent", "Each NRSRO's share of all credit ratings outstanding at 31 December 2024 (rounded to "
          "hundredths)", OCR49, OCR49_URL, "2026-12-01",
          {"S&P": 49.60, "Moody's": 31.39, "Fitch": 12.40, "DBRS Morningstar": 3.13, "KBRA": 2.08, "Egan-Jones": 0.66,
           "AM Best": 0.39, "JCR": 0.24, "HR Ratings": 0.10, "Demotech": 0.02}, parts=P49),
    Table("hd.transactions", "million", "The Home Depot's customer transactions by fiscal year (stores and online, excluding "
          "HD Supply and SRS; fiscal 2024 excludes its 53rd week)",
          "The Home Depot, Forms 10-K for fiscal 2018 (2016-2018), 2019, 2020, 2021, 2022, 2023, 2024 and 2025, 'Selected "
          "Sales Data'", HD10K + "000162828026019436/hd-20260201.htm", C61,
          {2016: 1544.0, 2017: 1578.6, 2018: 1620.8, 2019: 1616.0, 2020: 1756.3, 2021: 1759.7, 2022: 1666.4, 2023: 1621.8,
           2024: 1637.2, 2025: 1601.5}, parts=P62),
    Table("hd.ticket", "dollars", "The Home Depot's average ticket (the average price paid per transaction) by fiscal year, "
          "on the same basis",
          "The Home Depot, Forms 10-K for fiscal 2018 (2016-2018), 2019, 2020, 2021, 2022, 2023, 2024 and 2025, 'Selected "
          "Sales Data'", HD10K + "000162828026019436/hd-20260201.htm", C61,
          {2016: 60.35, 2017: 63.06, 2018: 65.74, 2019: 67.30, 2020: 74.32, 2021: 83.04, 2022: 90.36, 2023: 90.07,
           2024: 89.31, 2025: 90.56}, parts=P62),
)
