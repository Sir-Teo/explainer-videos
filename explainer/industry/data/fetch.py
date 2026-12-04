"""Refresh the Filing Room's frozen extracts from their public sources (SOURCES.md).

    python -m explainer.industry.data.fetch bea_va       # BEA value added by industry, 2025, and its components
    python -m explainer.industry.data.fetch bea_hist     # BEA value added as a share of GDP, 1947-2025
    python -m explainer.industry.data.fetch bea_io       # BEA 2023 sector use table and direct requirements
    python -m explainer.industry.data.fetch fred_jobs    # FRED payroll employment by industry, annual
    python -m explainer.industry.data.fetch wb_shares    # World Bank: industry shares of GDP by country
    python -m explainer.industry.data.fetch wb_mfg_usd   # World Bank: manufacturing value added in dollars
    python -m explainer.industry.data.fetch census_susb  # Census: employer firms and jobs by firm size, 2022
    python -m explainer.industry.data.fetch fred_prices  # BLS: price indexes for services and goods, hourly pay
    python -m explainer.industry.data.fetch sec_annual   # SEC: annual 10-K figures of the companies in SEC_COMPANIES
    python -m explainer.industry.data.fetch bea_real     # BEA real value added and prices by industry
    python -m explainer.industry.data.fetch fred_pay     # BLS: average hourly earnings by industry
    python -m explainer.industry.data.fetch eia_power    # EIA: capacity, generation, fuel costs, heat rates
    python -m explainer.industry.data.fetch damodaran_roc  # Damodaran: return on capital by US industry, 2015-2025
    python -m explainer.industry.data.fetch census_conc  # Census: the four largest firms' share by industry, 2022
    python -m explainer.industry.data.fetch fred_cycle   # FRED: hogs since 1858, housing, oil, sales and orders
    python -m explainer.industry.data.fetch esef_maersk  # Maersk's annual results from its ESEF filings, 2019-2025
    python -m explainer.industry.data.fetch sec_quarterly  # SEC: quarterly revenue and operating income (Micron, Intel)
    python -m explainer.industry.data.fetch owid_tech    # Our World in Data: US households adopting 40 technologies
    python -m explainer.industry.data.fetch fred_market  # FRED: bottled water shipments and prices; US population
    python -m explainer.industry.data.fetch --all

Each extract is a small CSV in this folder, committed, with the source URL and the retrieval date in its first
comment lines; scenes and labs read the CSVs (``read(name)``), never the network.  BEA's, FRED's and the World
Bank's data are public; the extracts keep only the rows a film uses.
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "explainer-videos research bot (education)"}
BEA = "https://apps.bea.gov/industry/"
TODAY = dt.date.today().isoformat()


def _get(url: str, tries: int = 4) -> bytes:
    import time

    if "fred.stlouisfed.org" in url:  # FRED drops urllib's connections here; curl is served
        import subprocess

        return subprocess.run(["curl", "-sL", "--max-time", "120", "--retry", "3", url], check=True,
                              capture_output=True).stdout
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except Exception:  # a dropped connection: wait and try again, last with curl (some hosts refuse urllib)
            if k == tries - 1:
                import subprocess

                return subprocess.run(["curl", "-sL", "--max-time", "120", "-A", UA["User-Agent"], url], check=True,
                                      capture_output=True).stdout
            time.sleep(3 * (k + 1))


def _write(name: str, header: list, rows: list, sources: list[str]) -> Path:
    path = HERE / f"{name}.csv"
    with path.open("w", newline="") as f:
        for s in sources:
            f.write(f"# source: {s}\n")
        f.write(f"# retrieved: {TODAY}\n")
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return path


def read(name: str) -> list[dict]:
    """The rows of an extract as dicts (numbers converted where they parse)."""
    lines = [ln for ln in (HERE / f"{name}.csv").read_text().splitlines() if not ln.startswith("#")]
    out = []
    for r in csv.DictReader(lines):
        d = {}
        for k, v in r.items():
            if k in ("code", "name", "sector", "country"):  # identifiers stay text ("11" is an industry code)
                d[k] = v
                continue
            try:
                d[k] = float(v) if v not in ("", None) else None
            except ValueError:
                d[k] = v
        out.append(d)
    return out


# BEA's sectors as this series groups them (line numbers of BEA's GDP-by-industry tables)
SECTORS = [
    (3, "Farms, forestry, fishing"), (6, "Mining"), (10, "Utilities"), (11, "Construction"), (12, "Manufacturing"),
    (34, "Wholesale trade"), (35, "Retail trade"), (40, "Transportation and warehousing"), (49, "Information"),
    (55, "Finance and insurance"), (60, "Real estate"), (66, "Professional and technical services"),
    (70, "Management of companies"), (71, "Administrative and waste services"), (75, "Educational services"),
    (76, "Health care and social assistance"), (82, "Arts and recreation"), (85, "Hotels and restaurants"),
    (88, "Other services"), (89, "Government"),
]


def _bea_tables() -> dict:
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx")), read_only=True)

    def table(sheet):
        rows = list(wb[sheet].iter_rows(values_only=True))
        hdr = [r for r in rows if r and r[0] == "Line"][0]
        return {int(r[0]): (str(r[1]).strip(), dict(zip(hdr[2:], r[2:]))) for r in rows
                if r and r[0] and str(r[0]).strip().isdigit()}
    return {s: table(s) for s in ("TVA105-A", "TVA110-A", "TVA112-A")}


def bea_va():
    t = _bea_tables()
    va, pc, comp = t["TVA105-A"], t["TVA110-A"], t["TVA112-A"]
    # TVA112 lists, under each industry, its three components (its own line numbers differ): find them by name
    comp_rows = list(comp.values())
    KEYS = ("Compensation of employees", "Taxes on production and imports less subsidies", "Gross operating surplus")

    def components(line):
        target = va[line][0]
        for i, (name, d) in enumerate(comp_rows):
            if name == target:
                got = {}
                for n2, d2 in comp_rows[i + 1:]:
                    if n2 not in KEYS:
                        break
                    got[n2] = d2.get("2025")
                return tuple(got.get(k) for k in KEYS)
        return (None, None, None)
    rows = [[1, "All industries (GDP)", va[1][1]["2025"], 100, 100, *components(1)]]
    for line, name in SECTORS:
        rows.append([line, name, va[line][1]["2025"], pc[line][1]["2025"], pc[line][1]["1997"], *components(line)])
    return _write("bea_va_2025", ["line", "sector", "va_musd", "pct_gdp", "pct_gdp_1997", "comp_pct", "tax_pct",
                                  "gos_pct"], rows,
                  [BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx (TVA105, TVA110, TVA112; published 2026-09-30)"])


HIST = [(3, "Farms, forestry, fishing"), (12, "Manufacturing"), (54, "Finance, insurance and real estate"),
        (65, "Professional and business services"), (76, "Health care and social assistance"), (49, "Information"),
        (89, "Government")]


def bea_hist():
    import openpyxl

    z = zipfile.ZipFile(io.BytesIO(_get(BEA + "iTables%20Static%20Files/AllTablesHist.zip")))
    old = openpyxl.load_workbook(io.BytesIO(z.read("GDPbyInd_VA_1947-1997.xlsx")), read_only=True)["VAPercentGDP"]
    rows = list(old.iter_rows(values_only=True))
    hdr = [r for r in rows if r and r[0] == "Line"][0]
    byname = {str(r[1]).strip(): dict(zip(hdr[2:], r[2:])) for r in rows if r and r[1]}
    new = _bea_tables()["TVA110-A"]
    out = []
    names = {3: "Agriculture, forestry, fishing, and hunting", 12: "Manufacturing",
             54: "Finance, insurance, real estate, rental, and leasing", 65: "Professional and business services",
             76: "Health care and social assistance", 49: "Information", 89: "Government"}
    for y in range(1947, 2026):
        row = [y]
        for line, _ in HIST:
            v = new[line][1].get(str(y)) if y >= 1998 else byname[names[line]].get(str(y))
            row.append(v)
        out.append(row)
    return _write("bea_va_history", ["year"] + [n for _, n in HIST], out,
                  [BEA + "iTables%20Static%20Files/AllTablesHist.zip (GDPbyInd_VA_1947-1997, VAPercentGDP)",
                   BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx (TVA110, 1998-2025)"])


IO_CODES = ["11", "21", "22", "23", "31G", "42", "44RT", "48TW", "51", "FIRE", "PROF", "6", "7", "81", "G"]


def bea_io():
    import openpyxl

    z = zipfile.ZipFile(io.BytesIO(_get(BEA + "iTables%20Static%20Files/AllTablesIO.zip")))
    use = openpyxl.load_workbook(io.BytesIO(z.read("IOUse_After_Redefinitions_PRO_1997-2023_Sector.xlsx")),
                                 read_only=True)["2023"]
    rows = list(use.iter_rows(values_only=True))
    hdr = list(rows[5])
    idx = [hdr.index(c) for c in IO_CODES]
    num = lambda v: float(v) if isinstance(v, (int, float)) else 0.0  # noqa: E731  ("..." = suppressed: 0)
    finals = ("F010", "F030", "F040", "F050", "F020", "F100")  # PCE, inventories, exports, imports, investment, govt
    cols = {k: hdr.index(k) for k in finals}
    out = []
    for r in rows[7:]:
        if r[0] in IO_CODES + ["Used", "Other"]:
            out.append([r[0], r[1]] + [num(r[i]) for i in idx] + [num(r[cols[k]]) for k in finals[:4]] + [num(r[-1])]
                       + [num(r[cols[k]]) for k in finals[4:]])
    # value added rows: an industry's output is its column's sum
    for r in rows[7:]:
        if r[0] in ("V001", "V002", "V003"):
            out.append([r[0], r[1]] + [num(r[i]) for i in idx] + [0] * 7)
    return _write("bea_io_2023", ["code", "name"] + IO_CODES + ["pce", "inventories", "exports", "imports",
                                                                "commodity_output", "investment", "government"], out,
                  [BEA + "iTables%20Static%20Files/AllTablesIO.zip (IOUse_After_Redefinitions_PRO_1997-2023_Sector, "
                         "2023, producers' prices, $ millions)"])


FRED_JOBS = ["PAYEMS", "MANEMP", "USEHS", "OUTMS", "USCONS", "USTRADE", "USWTRADE", "CES4300000001", "USINFO",
             "USFIRE", "USPBS", "CES6562000001", "USLAH", "USGOVT", "CES1021000001", "CES4422000001",
             "CES6561000001", "USSERV"]


def fred_jobs():
    data = {}
    for s in FRED_JOBS:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&fq=Annual&fam=avg").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in ("", "."):
                data.setdefault(int(d[:4]), {})[s] = float(v)
    rows = [[y] + [data[y].get(s) for s in FRED_JOBS] for y in sorted(data) if y >= 1939]
    return _write("fred_jobs", ["year"] + FRED_JOBS, rows,
                  ["https://fred.stlouisfed.org (BLS Current Employment Statistics, thousands, annual averages; "
                   "OUTMS: manufacturing sector real output index, 2017=100)"])


WB = {"NV.IND.MANF.ZS": "manufacturing", "NV.AGR.TOTL.ZS": "agriculture", "NV.SRV.TOTL.ZS": "services"}
WB_COUNTRIES = "USA;CHN;DEU;JPN;KOR;IND;GBR;FRA;BRA;MEX;VNM;IDN;NGA;SAU"


def wb_shares():
    vals = {}
    for code, name in WB.items():
        url = (f"https://api.worldbank.org/v2/country/{WB_COUNTRIES}/indicator/{code}?format=json&date=2015:2025"
               "&per_page=500")
        for x in json.loads(_get(url))[1]:
            if x["value"] is not None:
                vals.setdefault((x["country"]["value"], int(x["date"])), {})[name] = x["value"]
    rows = [[c, y, v.get("manufacturing"), v.get("agriculture"), v.get("services")] for (c, y), v in sorted(vals.items())]
    return _write("wb_shares", ["country", "year", "manufacturing", "agriculture", "services"], rows,
                  ["https://api.worldbank.org (World Development Indicators: NV.IND.MANF.ZS, NV.AGR.TOTL.ZS, "
                   "NV.SRV.TOTL.ZS, % of GDP)"])


def wb_mfg_usd():
    """Manufacturing value added in current US dollars: each country's share of the world's."""
    url = ("https://api.worldbank.org/v2/country/WLD;CHN;USA;JPN;DEU;KOR;IND;MEX;GBR;FRA;ITA;VNM/indicator/"
           "NV.IND.MANF.CD?format=json&date=2020:2025&per_page=500")
    rows = [[x["country"]["value"], int(x["date"]), x["value"]] for x in json.loads(_get(url))[1]
            if x["value"] is not None]
    return _write("wb_mfg_usd", ["country", "year", "mfg_usd"], sorted(rows),
                  ["https://api.worldbank.org (World Development Indicators: NV.IND.MANF.CD, current US$)"])


def bea_real():
    """Real value added (chain-type quantity index, 2017 = 100) and its price index by industry, every BEA line,
    1997-2025 (TVA103-A, TVA104-A)."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx")), read_only=True)
    out, years = [], None
    for sheet, measure in (("TVA103-A", "quantity"), ("TVA104-A", "price")):
        for r in wb[sheet].iter_rows(values_only=True):
            if r and r[0] == "Line":
                years = [int(y) for y in r[3:] if y]
            elif r and r[0] and str(r[0]).isdigit() and r[1]:
                name = str(r[1])
                depth = (len(name) - len(name.lstrip())) // 2
                out.append([measure, int(r[0]), depth, name.strip()] + [x if isinstance(x, (int, float)) else None
                                                                       for x in r[3:3 + len(years)]])
    return _write("bea_real", ["measure", "line", "depth", "industry"] + [str(y) for y in years], out,
                  [BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx (TVA103-A quantity and TVA104-A price indexes, "
                         "2017=100; published 2026-09-30)"])


EIA_TABLES = {"epa_04_03": "capacity by energy source, 2025 (MW)", "epa_03_01_a": "net generation by energy source "
              "(thousand MWh)", "epa_07_04": "average cost of fossil fuels ($/MMBtu)", "epa_08_01": "average operating "
              "heat rate (Btu/kWh)", "epa_08_02": "average tested heat rates by prime mover (Btu/kWh)",
              "epa_08_04": "operating expenses of major investor-owned utilities (mills/kWh)",
              "epa_02_04": "average retail price of electricity (cents/kWh)",
              "epa_04_08_a": "capacity factors of fossil-fuelled generators by technology",
              "epa_04_08_b": "capacity factors of generators not primarily using fossil fuels"}


def eia_power():
    """EIA Electric Power Annual tables, flattened: one row per (table, row label, column label, value)."""
    import openpyxl

    out = []
    for t, what in EIA_TABLES.items():
        ws = openpyxl.load_workbook(io.BytesIO(_get(f"https://www.eia.gov/electricity/annual/xls/{t}.xlsx")),
                                    read_only=True).worksheets[0]
        header, block = None, ""
        for r in ws.iter_rows(values_only=True):
            cells = list(r)
            if not any(c is not None for c in cells):
                continue
            first = cells[0]
            nums = [c for c in cells[1:] if isinstance(c, (int, float))]
            if not nums and any(isinstance(c, str) and c.strip() for c in cells[1:]):
                header = [str(c).strip().replace("\n", " ") if c is not None else "" for c in cells]
                continue
            if not nums and isinstance(first, (str, int)) and str(first).strip():
                block = str(first).strip()
                continue
            if header and nums:
                for j, c in enumerate(cells[1:], start=1):
                    if isinstance(c, (int, float)) and j < len(header):
                        out.append([t, block, str(first).strip(), header[j], c])
    return _write("eia_power", ["table", "block", "row", "column", "value"], out,
                  ["https://www.eia.gov/electricity/annual/ (Electric Power Annual 2025): " +
                   "; ".join(f"{k} {v}" for k, v in EIA_TABLES.items())])


# Companies and XBRL tags for the annual SEC extract: (CIK, ticker, [tags]); the first tag present wins for each item
SEC_ITEMS = {"revenue": ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet",
                         "RegulatedAndUnregulatedOperatingRevenue"],
             "operating_income": ["OperatingIncomeLoss"], "net_income": ["NetIncomeLoss"],
             "operating_cash": ["NetCashProvidedByUsedInOperatingActivities"],
             "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets",
                       "PaymentsToAcquireOilAndGasPropertyAndEquipment", "PaymentsToExploreAndDevelopOilAndGasProperties",
                       "PaymentsToAcquireOilAndGasProperty"],
             "assets": ["Assets"], "equity": ["StockholdersEquity"],
             "depreciation": ["DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet",
                              "DepreciationAndAmortization", "Depreciation"],
             "inventory": ["InventoryNet"]}
SEC_COMPANIES = [(789019, "MSFT"), (909832, "COST"), (19617, "JPM"), (753308, "NEE"), (27904, "DAL"), (59478, "LLY"),
                 (1403161, "V"), (723125, "MU"), (34088, "XOM"), (882184, "DHI"), (50863, "INTC"),
                 (1141391, "MA"), (104169, "WMT"), (1652044, "GOOGL"), (1018724, "AMZN"), (1326801, "META"),
                 (1543151, "UBER"), (2042694, "PRMB"), (354950, "HD"), (60667, "LOW"),
                 (93410, "CVX"), (1163165, "COP"), (821189, "EOG"), (797468, "OXY"), (1090012, "DVN"),
                 (1035002, "VLO"), (1510295, "MPC"), (87347, "SLB"), (45012, "HAL"), (3570, "LNG"),
                 (831259, "FCX"), (1164727, "NEM"), (1001838, "SCCO"), (915913, "ALB"),
                 (7084, "ADM"), (1996862, "BG"), (1755672, "CTVA"), (315189, "DE"), (100493, "TSN"), (1324404, "CF"),
                 (1285785, "MOS"), (802481, "PPC"), (48465, "HRL"), (40704, "GIS"), (1637459, "KHC"), (77476, "PEP"),
                 (1103982, "MDLZ"), (47111, "HSY"), (56873, "KR"),
                 (73309, "NUE"), (1022671, "STLD"), (764065, "CLF"), (1163302, "X"), (22444, "CMC"),
                 (849395, "CRH"), (2035989, "AMRZ"), (1396009, "VMC"), (916076, "MLM"), (918646, "EXP"),
                 (1675149, "AA"), (949157, "CENX"), (51434, "IP"), (2005951, "SW"), (75677, "PKG"), (9389, "BALL"),
                 (1219601, "CCK"), (812074, "OI"),
                 (1751788, "DOW"), (1489393, "LYB"), (1262823, "WLK"), (1707925, "LIN"), (2969, "APD"), (89800, "SHW"),
                 (31462, "ECL"), (79879, "PPG"), (915389, "EMN"), (1306830, "CE"), (1666700, "DD"), (1307954, "HUN"),
                 (74303, "OLN"), (51253, "IFF"), (1627223, "CC"),
                 (1326160, "DUK"), (92122, "SO"), (4904, "AEP"), (715957, "D"), (1109357, "EXC"), (72903, "XEL"),
                 (1047862, "ED"), (1004980, "PCG"), (1032208, "SRE"), (65984, "ETR"), (1692819, "VST"), (1868275, "CEG"),
                 (1013871, "NRG"), (874761, "AES"), (1996810, "GEV"),
                 (823768, "WM"), (1060391, "RSG"), (1318220, "WCN"), (911177, "CWST"), (822818, "CLH"),
                 (1410636, "AWK"), (78128, "WTRG"), (1056903, "AWR"), (1035201, "CWT"), (766829, "HTO"),
                 (1045810, "NVDA"), (1730168, "AVGO"), (2488, "AMD"), (804328, "QCOM"), (97476, "TXN"), (6951, "AMAT"),
                 (707549, "LRCX"), (6281, "ADI"), (319201, "KLAC"), (1835632, "MRVL"), (813672, "CDNS"), (883241, "SNPS"),
                 (1413447, "NXPI"), (827054, "MCHP"), (1097864, "ON"), (1047127, "AMKR"),
                 (320193, "AAPL"), (1571996, "DELL"), (47217, "HPQ"), (866374, "FLEX"), (898293, "JBL"), (897723, "SANM"),
                 (785786, "PLXS"), (863436, "BHE"), (1030894, "CLS"), (1375365, "SMCI"), (820313, "APH"), (24741, "GLW"),
                 (1385157, "TEL"), (1032975, "LOGI")]


# where a company's first-choice tag means something else: Mastercard tagged its gross revenue, before rebates and
# incentives to customers, as revenue from contracts in 2018-2021; its net revenue is "Revenues"
_UTIL = {"revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "RegulatedAndUnregulatedOperatingRevenue"],
         "net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]}
SEC_OVERRIDES = {**{t: _UTIL for t in ("DUK", "SO", "AEP", "D", "EXC", "XEL", "ED", "PCG", "SRE", "ETR",
                                      "WTRG", "AWR", "HTO")},
                 # American Water tags its total operating revenue (with alternative revenue programmes) as
                 # RegulatedAndUnregulatedOperatingRevenue; California Water tags equity with its small
                 # non-controlling interests after 2020
                 "AWK": {"revenue": ["RegulatedAndUnregulatedOperatingRevenue",
                                     "RevenueFromContractWithCustomerExcludingAssessedTax"]},
                 "CWT": {"equity": ["StockholdersEquity",
                                    "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"]},
                 # utilities: total revenue (Revenues) includes alternative revenue programmes; several tag profit to
                 # common shareholders rather than NetIncomeLoss in recent years
                 "MA": {"revenue": ["Revenues", "SalesRevenueNet",
                                  "RevenueFromContractWithCustomerExcludingAssessedTax"]},
                 # Valero and Halliburton tag revenue including excise taxes they collect; Occidental reports profit
                 # including its non-controlling interests as ProfitLoss when it has no NetIncomeLoss for the year
                 "VLO": {"revenue": ["RevenueFromContractWithCustomerIncludingAssessedTax", "Revenues", "SalesRevenueNet"]},
                 "HAL": {"revenue": ["RevenueFromContractWithCustomerIncludingAssessedTax", "Revenues", "SalesRevenueNet",
                                     "RevenueFromContractWithCustomerExcludingAssessedTax"]},
                 "OXY": {"net_income": ["NetIncomeLoss", "ProfitLoss"]},
                 # Freeport and Southern Copper tag profit to common shareholders, not NetIncomeLoss, in most years
                 "FCX": {"net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 "SCCO": {"net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 # ADM and Bunge tag only part of their sales as revenue from contracts with customers (the rest is
                 # commodity trading revenue); their total is Revenues.  Hormel and Kraft Heinz tag revenue including
                 # the excise taxes they collect; CF tags profit to common shareholders, not NetIncomeLoss
                 "ADM": {"revenue": ["Revenues", "SalesRevenueNet"]},
                 "BG": {"revenue": ["Revenues", "SalesRevenueNet"]},
                 "HRL": {"revenue": ["RevenueFromContractWithCustomerIncludingAssessedTax", "Revenues", "SalesRevenueNet"]},
                 "KHC": {"revenue": ["RevenueFromContractWithCustomerIncludingAssessedTax", "Revenues", "SalesRevenueNet"]},
                 "CF": {"net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 # US Steel tags part of its sales (2017-2021) as revenue from contracts; its total is Revenues.
                 # Commercial Metals, Ball and O-I tag revenue including the taxes they collect; Steel Dynamics and
                 # Ball tag profit to common shareholders, not NetIncomeLoss, in most years; Commercial Metals tags
                 # ProfitLoss before 2019
                 "X": {"revenue": ["Revenues", "SalesRevenueNet"]},
                 "CMC": {"revenue": ["RevenueFromContractWithCustomerIncludingAssessedTax", "Revenues",
                                     "SalesRevenueGoodsNet"], "net_income": ["NetIncomeLoss", "ProfitLoss"]},
                 "BALL": {"revenue": ["RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueNet"],
                          "net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 "OI": {"revenue": ["RevenueFromContractWithCustomerIncludingAssessedTax", "Revenues",
                                    "SalesRevenueGoodsNet"]},
                 "STLD": {"net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 # Dow, Ecolab and IFF tag profit to common shareholders in the years they do not tag NetIncomeLoss;
                 # LyondellBasell tags only ProfitLoss (with its small non-controlling interests) after 2019
                 "DOW": {"net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 "ECL": {"net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 "IFF": {"net_income": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"]},
                 "LYB": {"net_income": ["NetIncomeLoss", "ProfitLoss"]},
                 # Broadcom tags its fiscal 2025 profit only as ProfitLoss
                 "AVGO": {"net_income": ["NetIncomeLoss", "ProfitLoss"]}}


def sec_annual():
    """Annual figures from each company's Forms 10-K (SEC company facts): the latest filing's value for every fiscal
    year, for the items in SEC_ITEMS.  Duration items need a year-long period; balance items are taken at year end."""
    import time

    out = []
    for cik, tic in SEC_COMPANIES:
        facts = json.loads(_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"))["facts"]["us-gaap"]
        time.sleep(0.5)
        years: dict = {}
        for item, tags in SEC_ITEMS.items():
            tags = SEC_OVERRIDES.get(tic, {}).get(item, tags)
            for tag in tags:
                best: dict = {}
                for v in facts.get(tag, {}).get("units", {}).get("USD", []):
                    if v.get("form") not in ("10-K", "10-K/A"):
                        continue
                    if "start" in v:
                        d = (dt.date.fromisoformat(v["end"]) - dt.date.fromisoformat(v["start"])).days
                        if not 350 <= d <= 380:
                            continue
                    if v["end"] not in best or v["filed"] > best[v["end"]]["filed"]:
                        best[v["end"]] = v
                for end, v in best.items():
                    years.setdefault(end, {}).setdefault(item, v["val"] / 1e9)
        for end in sorted(years):
            if end >= "2009":
                out.append([tic, end] + [years[end].get(k) for k in SEC_ITEMS])
    return _write("sec_annual", ["ticker", "year_end"] + list(SEC_ITEMS), out,
                  ["https://data.sec.gov/api/xbrl/companyfacts/ (Forms 10-K, US$ billions; tags: " +
                   "; ".join(f"{k}: {'/'.join(v)}" for k, v in SEC_ITEMS.items()) + ")"])


FRED_PAY = {"CES0500000003": "Total private", "CES1000000003": "Mining", "CES2000000003": "Construction",
            "CES3000000003": "Manufacturing", "CES4142000003": "Wholesale trade", "CES4200000003": "Retail trade",
            "CES4300000003": "Transportation", "CES4422000003": "Utilities", "CES5000000003": "Information",
            "CES5500000003": "Finance, insurance, real estate", "CES6000000003": "Professional and business services",
            "CES6500000003": "Education and health care", "CES7000000003": "Leisure and hospitality",
            "CES8000000003": "Other services"}


def fred_pay():
    """Average hourly earnings of all employees by industry, annual averages since 2006 (BLS CES via FRED)."""
    data = {}
    for sid in FRED_PAY:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&fq=Annual&fam=avg").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                data.setdefault(int(d[:4]), {})[sid] = float(v)
    years = sorted(y for y in data if y <= dt.date.today().year - 1)
    return _write("fred_pay", ["year"] + list(FRED_PAY), [[y] + [data[y].get(k) for k in FRED_PAY] for y in years],
                  ["https://fred.stlouisfed.org (BLS Current Employment Statistics, average hourly earnings of all "
                   "employees, dollars, annual averages: " + "; ".join(f"{k} {v}" for k, v in FRED_PAY.items()) + ")"])


FRED_PRICES = {"CPIAUCSL": "All items", "CUSR0000SAS": "Services", "CUSR0000SAD": "Durable goods",
               "CUSR0000SAM2": "Medical care services", "CUSR0000SEEB": "Tuition, school fees and childcare",
               "CUSR0000SEFV": "Food away from home", "CUSR0000SEHA": "Rent of primary residence",
               "CUSR0000SETA01": "New vehicles", "CPIAPPSL": "Apparel", "CUSR0000SERE01": "Toys",
               "CUUR0000SEEE01": "Computers, peripherals and smart home assistants",
               "AHETPI": "Average hourly earnings of production and nonsupervisory employees"}


def fred_prices():
    """Consumer price indexes for services and goods, and production workers' hourly pay, annual averages since 2000
    (BLS via FRED)."""
    data = {}
    for sid in FRED_PRICES:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&fq=Annual&fam=avg").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", "") and int(d[:4]) >= 2000:
                data.setdefault(int(d[:4]), {})[sid] = float(v)
    years = sorted(y for y in data if y <= dt.date.today().year - 1)
    return _write("fred_prices", ["year"] + list(FRED_PRICES), [[y] + [data[y].get(k) for k in FRED_PRICES]
                                                               for y in years],
                  ["https://fred.stlouisfed.org (BLS consumer price indexes, US city average, and average hourly "
                   "earnings; annual averages: " + "; ".join(f"{k} {v}" for k, v in FRED_PRICES.items()) + ")"])


SUSB = "https://www2.census.gov/programs-surveys/susb/tables/2022/"


def census_susb():
    """Employer firms, establishments, jobs and receipts by enterprise size, 2022: the US by detailed size class and
    every sector's total, under-500 and 20,000+ rows (Statistics of US Businesses)."""
    import openpyxl

    out = []
    wb = openpyxl.load_workbook(io.BytesIO(_get(SUSB + "us_state_naics_detailedsizes_2022.xlsx")), read_only=True)
    for r in wb.worksheets[0].iter_rows(values_only=True):
        if r and r[0] == "00" and r[2] == "--":
            out.append(["--", "Total", r[4], r[5], r[6], r[7], r[11]])
        elif r and r[0] not in ("00", "State", None) and len(out) > 5:
            break
    wb = openpyxl.load_workbook(io.BytesIO(_get(SUSB + "us_naicssector_large_emplsize_2022.xlsx")), read_only=True)
    for r in wb.worksheets[0].iter_rows(values_only=True):
        if r and r[0] not in ("NAICS", None) and (r[2] in ("01: Total", "02: <500 employees", "11: 20,000+ employees")
                                                  and (r[0] != "--" or r[2].startswith("11"))):
            out.append([r[0], r[1], r[2], r[3], r[4], r[5], r[9]])
    return _write("census_susb_2022", ["naics", "sector", "size", "firms", "establishments", "employment",
                                       "receipts_k"], out,
                  [SUSB + "us_state_naics_detailedsizes_2022.xlsx and us_naicssector_large_emplsize_2022.xlsx "
                          "(Statistics of US Businesses, 2022, released 2025-04-10; receipts in $1,000)"])


DAMODARAN = "https://pages.stern.nyu.edu/~adamodar/pc/"


def damodaran_roc():
    """Aswath Damodaran's 'EVA' tables for US industries: number of firms, return on capital, cost of capital and book
    capital.  Each table is published in January for the year before: the archive's EVA15.xls (updated 5 January 2016)
    holds 2015, and so on to EVA24.xls; the current file (updated 7 January 2026) holds 2025.  ``year`` is the year
    the figures describe.  Industries are his; their names are stable from 2015."""
    import xlrd

    files = {y: DAMODARAN + f"archives/EVA{y % 100:02d}.xls" for y in range(2015, 2025)}
    files[2025] = DAMODARAN + "datasets/EVA.xls"
    out = []
    for year, url in files.items():
        book = xlrd.open_workbook(file_contents=_get(url))
        sheet = book.sheet_by_index(book.nsheets - 1)
        cols = None
        for r in range(sheet.nrows):
            row = [str(sheet.cell_value(r, c)).strip() for c in range(sheet.ncols)]
            if cols is None:
                if row and row[0].lower().startswith("industry"):
                    cols = {k: row.index(k) for k in row if k}
                continue
            if not row[0] or row[0].lower().startswith(("total market", "total")):
                continue
            def val(name):
                key = next((k for k in cols if k.startswith(name)), None)
                v = sheet.cell_value(r, cols[key]) if key else ""
                return v if isinstance(v, float) else ""
            out.append([year, row[0], val("Number of Firms"), val("ROC"), val("Cost of Capital"), val("BV of Capital")])
    return _write("damodaran_roc", ["year", "name", "firms", "roc", "wacc", "capital_musd"], out,
                  [DAMODARAN + "archives/EVA15.xls ... EVA24.xls (years 2015-2024) and datasets/EVA.xls (2025, "
                   "published January 2026): Aswath Damodaran, NYU Stern, 'Excess Returns (EVA) by industry, US "
                   "companies'"])


ECN = "https://www2.census.gov/programs-surveys/economic-census/data/2022/API_Datasets/ECNSIZE2022.zip"


def census_conc():
    """2022 Economic Census, concentration of the largest firms: for every six-digit NAICS industry with a published
    figure, the share of sales of its 4, 8, 20 and 50 largest firms, the number of firms and total sales ($1,000)."""
    z = zipfile.ZipFile(io.BytesIO(_get(ECN)))
    name = next(n for n in z.namelist() if n.endswith(".dat"))
    rows = {}
    with z.open(name) as f:
        reader = csv.reader(io.TextIOWrapper(f, encoding="latin-1"), delimiter="|")
        hdr = next(reader)
        hdr[0] = hdr[0].lstrip("#")
        for x in reader:
            d = dict(zip(hdr, x))
            code = d["NAICS2022"]
            if d["GEOTYPE"] != "01" or len(code) != 6 or not code.isdigit() or d["TYPOP"] != "00":
                continue
            if any(d[k] != "001" for k in ("EMPSZFE", "EMPSZFF", "LFO", "RCPSZFE", "RCPSZFF", "SUMUFI")):
                continue  # only the all-firms, all-sizes row of each industry
            r = rows.setdefault(code, {"label": d["NAICS2022_LABEL"]})
            if d["CONCENFI"] == "001":
                r["firms"], r["sales_k"] = d["FIRM"], d["RCPTOT"]
            elif d["CONCENFI"] in ("604", "608", "620", "650") and d["VAL_PCT"] not in ("", "0"):
                r[d["CONCENFI"]] = d["VAL_PCT"]
    out = [[c, r["label"], r.get("firms", ""), r.get("sales_k", ""), r["604"], r.get("608", ""), r.get("620", ""),
            r.get("650", "")] for c, r in sorted(rows.items()) if "604" in r]
    return _write("census_conc_2022", ["code", "name", "firms", "sales_k", "cr4", "cr8", "cr20", "cr50"], out,
                  [ECN + " (2022 Economic Census, Selected Sectors: Concentration of Largest Firms for the U.S., "
                         "released 2025-04-24; shares in percent of sales, value of shipments or revenue)"])


FRED_MARKET = {"AIES312112RCTUS": "Bottled water manufacturing: shipments (thousands of dollars; Census AIES)",
               "AIES312112EMPUS": "Bottled water manufacturing: employees (Census AIES)",
               "PCU312112312112": "Producer price index: bottled water manufacturing (index)",
               "POPTHM": "US population (thousands, monthly average)",
               "ECOMPCTSA": "E-commerce retail sales as a percent of total retail sales (Census, quarterly, seasonally "
                            "adjusted)",
               "TTLHH": "US households (thousands; Census Bureau, Current Population Survey)"}


def fred_market():
    """Annual series for sizing a market (Part 7): the Census Bureau's shipments and employment of US bottled water
    manufacturers, the producer price index of bottled water, the US population, e-commerce's share of retail sales and
    the number of US households (FRED)."""
    out = []
    for sid in FRED_MARKET:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&fq=Annual&fam=avg").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, int(d[:4]), float(v)])
    return _write("fred_market", ["series", "year", "value"], out,
                  ["https://fred.stlouisfed.org (annual averages; " + "; ".join(f"{k} {v}" for k, v in FRED_MARKET.items())
                   + ")"])


def owid_tech():
    """The share of US households (or people) using each of some forty technologies, year by year, as compiled by
    Our World in Data from Comin and Hobijn (2004) and later sources (CC BY 4.0)."""
    txt = _get("https://ourworldindata.org/grapher/technology-adoption-by-households-in-the-united-states.csv"
               "?v=1&csvType=full&useColumnShortNames=true").decode()
    rows = []
    for k, line in enumerate(txt.splitlines()):
        if k == 0:
            continue
        name, year, val = line.rsplit(",", 2)
        if val not in ("", "."):
            rows.append([name.strip('"'), int(year), float(val)])
    return _write("owid_tech", ["name", "year", "share"], rows,
                  ["https://ourworldindata.org/grapher/technology-adoption-by-households-in-the-united-states "
                   "(Comin and Hobijn (2004) and others, via Our World in Data; CC BY 4.0; percent of households)"])


SEC_QUARTERLY = [(723125, "MU"), (50863, "INTC")]


def sec_quarterly():
    """Quarterly revenue and operating income from Forms 10-Q and 10-K (SEC company facts): three-month values as
    filed (the latest filing wins), and each fiscal year's fourth quarter as the year less its first three quarters."""
    import time

    out = []
    for cik, tic in SEC_QUARTERLY:
        facts = json.loads(_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"))["facts"]["us-gaap"]
        time.sleep(0.5)
        rows: dict = {}
        for item, tags in (("revenue", SEC_ITEMS["revenue"]), ("operating_income", ["OperatingIncomeLoss"])):
            q: dict = {}
            ann: dict = {}
            for tag in tags:
                for v in facts.get(tag, {}).get("units", {}).get("USD", []):
                    if "start" not in v or v.get("form") not in ("10-Q", "10-K", "10-Q/A", "10-K/A"):
                        continue
                    d = (dt.date.fromisoformat(v["end"]) - dt.date.fromisoformat(v["start"])).days
                    if 80 <= d <= 100 and (v["end"] not in q or v["filed"] > q[v["end"]][1]):
                        q[v["end"]] = (v["val"] / 1e9, v["filed"])
                    elif 350 <= d <= 380 and (v["end"] not in ann or v["filed"] > ann[v["end"]][2]):
                        ann[v["end"]] = (v["val"] / 1e9, v["start"], v["filed"])
            for end, (val, start, _) in ann.items():
                inside = [x[0] for e, x in q.items() if start < e < end]
                if end not in q and len(inside) == 3:
                    q[end] = (val - sum(inside), "derived")
            for end, (val, how) in q.items():
                rows.setdefault(end, {})[item] = (val, how == "derived")
        for end in sorted(rows):
            r = rows[end]
            rv, oi = r.get("revenue", (None,))[0], r.get("operating_income", (None,))[0]
            out.append([tic, end, None if rv is None else round(rv, 4), None if oi is None else round(oi, 4),
                        int(any(x[1] for x in r.values() if len(x) > 1))])
    return _write("sec_quarterly", ["ticker", "quarter_end", "revenue", "operating_income", "q4_derived"], out,
                  ["https://data.sec.gov/api/xbrl/companyfacts/ (Forms 10-Q and 10-K; US$ billions; three-month "
                   "values; a fiscal fourth quarter is the year less its first three, marked q4_derived)"])


FRED_CYCLE = {"M04008US16980M275NNBR": "Wholesale price of hogs, Chicago (dollars per 100 lb, NBER)",
              "M01038US16980M562NNBR": "Live hog receipts, Chicago (thousands, NBER)",
              "M01039USM566NNBR": "Hogs slaughtered, United States (thousands, NBER)",
              "HOUST": "Housing starts, total (thousands, annual rate, SA)",
              "UNDCONTSA": "New privately owned housing units under construction (thousands, SA)",
              "COMPUTSA": "Housing units completed (thousands, annual rate, SA)",
              "MSACSR": "Monthly supply of new houses (months, SA)",
              "DCOILWTICO": "Crude oil, West Texas Intermediate (dollars a barrel, monthly average)",
              "RSXFS": "Retail sales excluding food services (millions of dollars, SA)",
              "AMTMNO": "Manufacturers' new orders, total manufacturing (millions of dollars, SA)",
              "IPG3344S": "Industrial production: semiconductors and related components (index, SA)",
              "IPG3361T3S": "Industrial production: motor vehicles and parts (index, SA)",
              "CUSR0000SETA02": "Consumer price index: used cars and trucks (index, SA)"}


def fred_cycle():
    """Monthly series for the cycle (Part 6): the NBER's hog prices and numbers from 1858, housing starts and the
    houses under construction, completed and for sale, oil, retail sales and factory orders (FRED)."""
    out = []
    for sid in FRED_CYCLE:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&fq=Monthly&fam=avg").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_cycle", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (monthly; " + "; ".join(f"{k} {v}" for k, v in FRED_CYCLE.items()) +
                   ")"])


MAERSK_LEI = "549300D2K6PKKKXVNN73"
MAERSK_FILINGS = ["2020-12-31/ESEF/DK/0/549300D2K6PKKKXVNN73-2020-12-31_en", "2022-12-31/ESEF/DK/0/APMM-2022-12-31-en",
                  "2024-12-31/ESEF/DK/0/APMM-2024-12-31-en", "2025-12-31/ESEF/DK/0/APMM-2025-12-31-en"]
MAERSK_ITEMS = {"revenue": "ifrs-full:Revenue", "ebit": "ifrs-full:ProfitLossFromOperatingActivities",
                "depreciation": "ifrs-full:DepreciationAmortisationAndImpairmentLossReversalOfImpairmentLossRecognised"
                                "InProfitOrLoss"}


def esef_maersk():
    """A.P. Moller - Maersk's group revenue, operating profit (EBIT) and depreciation for each calendar year, 2019-2025,
    from its annual reports' ESEF (inline XBRL) filings as converted to xBRL-JSON by filings.xbrl.org."""
    vals: dict = {}
    for f in MAERSK_FILINGS:
        facts = json.loads(_get(f"https://filings.xbrl.org/{MAERSK_LEI}/{f}.json"))["facts"]
        for fact in facts.values():
            dim = fact.get("dimensions", {})
            item = next((k for k, c in MAERSK_ITEMS.items() if dim.get("concept") == c), None)
            per = dim.get("period", "")
            if item is None or len(dim) > 4 or "/" not in per:
                continue
            a, b = per.split("/")
            if a[5:10] == "01-01" and b[5:10] == "01-01" and int(b[:4]) - int(a[:4]) == 1:
                vals.setdefault(int(a[:4]), {})[item] = float(fact["value"]) / 1e9
    rows = [[y] + [vals[y].get(k) for k in MAERSK_ITEMS] for y in sorted(vals)]
    return _write("esef_maersk", ["year"] + list(MAERSK_ITEMS), rows,
                  ["https://filings.xbrl.org/ (A.P. Moller - Maersk A/S annual reports 2020, 2022, 2024, 2025, ESEF; "
                   "US$ billions; " + "; ".join(f"{k}: {v}" for k, v in MAERSK_ITEMS.items()) + ")"])



# --- Part 8, oil and gas: EIA's bulk files (no key needed), its gasoline price components, FRED's energy prices ----
EIA_PET = {"PET.MCRFPUS1.A": "US field production of crude oil (thousand barrels, annual)",
           "PET.MCRFPUS2.M": "US field production of crude oil (thousand barrels a day, monthly)",
           "PET.MCRFPTX2.M": "Texas field production of crude oil (thousand barrels a day)",
           "PET.MCRFPND2.M": "North Dakota field production of crude oil (thousand barrels a day)",
           "PET.MCRFP3FM2.M": "Federal offshore Gulf of Mexico (Gulf of America) production of crude oil (thousand b/d)",
           "PET.E_ERTRRO_XR0_NUS_C.M": "US crude oil rotary rigs in operation (Baker Hughes, monthly average)",
           "PET.MCRSTUS1.M": "US ending stocks of crude oil, SPR included (thousand barrels)",
           "PET.RWTC.M": "WTI spot price, Cushing (dollars a barrel)",
           "PET.RBRTE.M": "Brent spot price, Europe (dollars a barrel)",
           "PET.EER_EPMRU_PF4_Y35NY_DPG.M": "New York Harbor conventional gasoline, regular, spot (dollars a gallon)",
           "PET.EER_EPD2F_PF4_Y35NY_DPG.M": "New York Harbor No. 2 heating oil, spot (dollars a gallon)",
           "PET.EMM_EPMR_PTE_NUS_DPG.M": "US regular gasoline, retail, all formulations (dollars a gallon)",
           "PET.MCREXUS2.A": "US exports of crude oil (thousand barrels a day)",
           "PET.MTTNTUS2.A": "US net imports of crude oil and petroleum products (thousand barrels a day)"}
EIA_INTL_AREAS = ["WORL", "OPEC", "OPNO", "USA", "SAU", "RUS", "IRQ", "IRN", "ARE", "KWT", "CAN", "CHN", "BRA", "NOR",
                  "GBR", "VEN", "MEX", "NGA", "KAZ", "QAT", "LBY", "AGO", "DZA", "GUY"]


def _eia_bulk(name: str, keep):
    """Series from one of EIA's bulk files (https://api.eia.gov/bulk/NAME.zip): JSON lines, one series each."""
    import io
    import zipfile

    z = zipfile.ZipFile(io.BytesIO(_get(f"https://api.eia.gov/bulk/{name}.zip")))
    out = {}
    with z.open(z.namelist()[0]) as f:
        for line in f:
            d = json.loads(line)
            if keep(d.get("series_id", "")):
                out[d["series_id"]] = d
    return out


def eia_petroleum():
    """US crude production (annual since 1859, monthly since 1920; Texas, North Dakota, the Gulf), oil rigs, crude
    stocks, crude and product spot prices, retail gasoline and trade, from EIA's petroleum bulk file."""
    got = _eia_bulk("PET", lambda sid: sid in EIA_PET)
    rows = []
    for sid in EIA_PET:
        for per, v in sorted(got[sid]["data"]):
            if v is not None:
                rows.append([sid.split(".")[1], per[:4] + ("-" + per[4:6] if len(per) >= 6 else ""), v])
    return _write("eia_petroleum", ["series", "period", "value"], rows,
                  ["https://api.eia.gov/bulk/PET.zip (US Energy Information Administration; " +
                   "; ".join(f"{k.split('.')[1]} {v}" for k, v in EIA_PET.items()) + ")"])


def eia_intl():
    """Crude oil (with lease condensate) production by country and group, 1973-2025, and world consumption of
    petroleum and other liquids, thousand barrels a day, from EIA's international bulk file."""
    want = {f"INTL.57-1-{a}-TBPD.A" for a in EIA_INTL_AREAS} | {"INTL.5-2-WORL-TBPD.A"}
    got = _eia_bulk("INTL", lambda sid: sid in want)
    rows = []
    for sid in sorted(got):
        what = "consumption" if sid.startswith("INTL.5-2") else "crude_production"
        area = sid.split("-")[2]
        for per, v in sorted(got[sid]["data"]):
            if v not in (None, "NA", "--"):
                try:
                    rows.append([area, what, int(per), round(float(v), 1)])
                except ValueError:
                    continue
    return _write("eia_intl", ["area", "series", "year", "kbd"], rows,
                  ["https://api.eia.gov/bulk/INTL.zip (US Energy Information Administration, International Energy "
                   "Statistics; crude oil including lease condensate production, and petroleum and other liquids "
                   "consumption, thousand barrels a day)"])


def eia_pump():
    """What a gallon of US regular gasoline paid for, month by month: the retail price and the shares of crude oil,
    refining, distribution and marketing, and taxes (EIA, Gasoline Pump Components History)."""
    import html as _html
    import re

    t = _get("https://www.eia.gov/petroleum/gasdiesel/gaspump_hist.php").decode("utf-8", "ignore")
    cells = [_html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", t, re.S)]
    rows = []
    mon = {m: k + 1 for k, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov",
                                           "Dec"])}
    for k in range(len(cells) - 5):
        m = re.fullmatch(r"([A-Za-z]{3})[a-z]*-(\d\d)", cells[k])
        if m and m.group(1) in mon:
            try:
                vals = [float(c) for c in cells[k + 1:k + 6]]
            except ValueError:
                continue
            rows.append([f"20{m.group(2)}-{mon[m.group(1)]:02d}"] + vals)
    rows.sort()
    return _write("eia_pump", ["month", "retail", "refining_pct", "distribution_pct", "taxes_pct", "crude_pct"], rows,
                  ["https://www.eia.gov/petroleum/gasdiesel/gaspump_hist.php (EIA, Gasoline Pump Components History: "
                   "US regular gasoline, dollars a gallon, and each component's percentage)"])


EIA_GAS = {"N9133US2": "Liquefied US natural gas exports (million cubic feet, annual)",
           "N9070US2": "US dry natural gas production (million cubic feet, annual)"}


def eia_gas():
    """US LNG exports and dry gas production by year, from EIA's natural gas history workbooks (dnav)."""
    import xlrd

    rows = []
    for sid in EIA_GAS:
        b = xlrd.open_workbook(file_contents=_get(f"https://www.eia.gov/dnav/ng/hist_xls/{sid}a.xls"))
        sh = b.sheet_by_name("Data 1")
        for i in range(3, sh.nrows):
            d, v = sh.cell_value(i, 0), sh.cell_value(i, 1)
            if v not in ("", None):
                rows.append([sid, xlrd.xldate_as_tuple(d, b.datemode)[0], float(v)])
    return _write("eia_gas", ["series", "year", "mmcf"], rows,
                  ["https://www.eia.gov/dnav/ng/hist_xls/ (US Energy Information Administration; " +
                   "; ".join(f"{k} {v}" for k, v in EIA_GAS.items()) + ")"])


FRED_ENERGY = {"WTISPLC": "Spot crude oil price: West Texas Intermediate (dollars a barrel, monthly, since 1946)",
               "MHHNGSP": "Henry Hub natural gas spot price (dollars per million Btu)",
               "PNGASEUUSDM": "Global price of natural gas, EU (IMF; dollars per million Btu)",
               "PNGASJPUSDM": "Global price of LNG, Asia (IMF; dollars per million Btu)",
               "CPIAUCSL": "Consumer price index, all urban consumers (index 1982-84 = 100, SA)"}


def fred_energy():
    """Monthly energy prices for Part 8: WTI since 1946, Henry Hub, European gas and Asian LNG (IMF), and the CPI to
    put old prices in today's dollars (FRED)."""
    out = []
    for sid in FRED_ENERGY:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&fq=Monthly&fam=avg").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_energy", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (monthly; " + "; ".join(f"{k} {v}" for k, v in FRED_ENERGY.items()) + ")"])



# --- Part 9, mining and metals: USGS's historical statistics, the IMF's metal prices, miners' 20-F filings ----------
DS140 = {"chromium": "ds140-chromium-2022", "copper": "ds140-copper-2020", "nickel": "ds140-nickel-2019",
         "tin": "ds140-tin-2021", "tungsten": "ds140-tungsten-2019"}
DS140_BASE = "https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/media/files/"


def usgs_ds140():
    """US Geological Survey, Data Series 140 (historical statistics for mineral commodities in the United States): the
    unit value of each of the five metals of Simon and Ehrlich's 1980 wager, in dollars of the year and of 1998, and
    world production, every year since 1900."""
    import io

    import openpyxl

    rows = []
    for metal, f in DS140.items():
        wb = openpyxl.load_workbook(io.BytesIO(_get(DS140_BASE + f + ".xlsx")), data_only=True, read_only=True)
        ws = wb[wb.sheetnames[0]]
        data = list(ws.iter_rows(values_only=True))
        hi = next(i for i, r in enumerate(data) if any(isinstance(c, str) and "Unit value" in c for c in r if c))
        hdr = [str(c or "").replace("\n", " ") for c in data[hi]]
        cn = next(i for i, h in enumerate(hdr) if "Unit value" in h and "98" not in h)
        cr = next(i for i, h in enumerate(hdr) if "Unit value" in h and "98" in h)
        cw = next(i for i, h in enumerate(hdr) if "World production" in h)

        def num(v):
            return float(v) if isinstance(v, (int, float)) else None
        for r in data[hi + 1:]:
            if isinstance(r[0], (int, float)) and 1800 < r[0] < 2100:
                rows.append([metal, int(r[0]), num(r[cn]), num(r[cr]), num(r[cw])])
    return _write("usgs_ds140", ["metal", "year", "unit_value", "unit_value_98", "world_production"], rows,
                  ["https://www.usgs.gov/centers/national-minerals-information-center/historical-statistics-mineral-and-"
                   "material-commodities (USGS Data Series 140; " + ", ".join(f + ".xlsx" for f in DS140.values()) +
                   "; unit value in dollars a metric ton of apparent consumption, and in 1998 dollars by the CPI; world "
                   "production in metric tons)"])


FRED_METALS = {"PCOPPUSDM": "Copper, grade A cathode, LME (IMF; dollars a metric ton)",
               "PIORECRUSDM": "Iron ore, China import, 62% Fe (IMF; dollars a dry metric ton)",
               "PNICKUSDM": "Nickel, LME (IMF; dollars a metric ton)",
               "PALUMUSDM": "Aluminum, LME (IMF; dollars a metric ton)",
               "PZINCUSDM": "Zinc, LME (IMF; dollars a metric ton)",
               "PTINUSDM": "Tin, LME (IMF; dollars a metric ton)"}


def fred_metals():
    """The IMF's monthly metal prices since 1992 (via FRED): copper, iron ore, nickel, aluminium, zinc and tin."""
    out = []
    for sid in FRED_METALS:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&fq=Monthly&fam=avg").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_metals", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (IMF Primary Commodity Prices, monthly; " +
                   "; ".join(f"{k} {v}" for k, v in FRED_METALS.items()) + ")"])


IFRS_COMPANIES = [(811809, "BHP"), (863064, "RIO"), (917851, "VALE"), (1243429, "MT"), (1076378, "CX"), (941221, "ICL")]
# ArcelorMittal tags revenue as revenue from contracts with customers since 2018, and its capital spending with
# intangibles and other non-current assets
IFRS_OVERRIDES = {"MT": {"revenue": ["Revenue", "RevenueFromContractsWithCustomers"],
                         "capex": ["PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities",
                                   "PurchaseOfPropertyPlantAndEquipmentIntangibleAssetsOtherThanGoodwillInvestment"
                                   "PropertyAndOtherNoncurrentAssets"]}}
IFRS_ITEMS = {"revenue": ["Revenue"], "profit": ["ProfitLossAttributableToOwnersOfParent", "ProfitLoss"],
              "operating_cash": ["CashFlowsFromUsedInOperatingActivities"],
              "capex": ["PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities"]}


def sec_ifrs():
    """Annual figures of the three big diversified miners (Part 9), ArcelorMittal and Cemex (Part 11) and ICL (Part 12)
    from their Forms 20-F (SEC company facts, IFRS tags, US dollars): BHP's fiscal years end in June, the others' in
    December."""
    import time

    out = []
    for cik, tic in IFRS_COMPANIES:
        facts = json.loads(_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"))["facts"]
        ifrs = facts.get("ifrs-full", {})
        time.sleep(0.5)
        years: dict = {}
        for item, tags in IFRS_ITEMS.items():
            tags = IFRS_OVERRIDES.get(tic, {}).get(item, tags)
            for tag in tags:
                best: dict = {}
                for v in ifrs.get(tag, {}).get("units", {}).get("USD", []):
                    if v.get("form") not in ("20-F", "20-F/A") or "start" not in v:
                        continue
                    d = (dt.date.fromisoformat(v["end"]) - dt.date.fromisoformat(v["start"])).days
                    if not 350 <= d <= 380:
                        continue
                    if v["end"] not in best or v["filed"] > best[v["end"]]["filed"]:
                        best[v["end"]] = v
                for end, v in best.items():
                    years.setdefault(end, {}).setdefault(item, v["val"] / 1e9)
        for end in sorted(years):
            out.append([tic, end] + [years[end].get(k) for k in IFRS_ITEMS])
    return _write("sec_ifrs", ["ticker", "year_end"] + list(IFRS_ITEMS), out,
                  ["https://data.sec.gov/api/xbrl/companyfacts/ (Forms 20-F, IFRS; US$ billions; tags: " +
                   "; ".join(f"{k}: {'/'.join(v)}" for k, v in IFRS_ITEMS.items()) + ")"])



NE_LAND = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson"


def ne_land():
    """Natural Earth's 1:110m land outlines (public domain) for the series' schematic world map (``draw.world_map``):
    Antarctica and polygons smaller than two square degrees dropped, coordinates rounded to a tenth of a degree."""
    g = json.loads(_get(NE_LAND))
    polys = []
    for f in g["features"]:
        geom = f["geometry"]
        for poly in ([geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]):
            ring = poly[0]
            xs, ys = [q[0] for q in ring], [q[1] for q in ring]
            if max(ys) < -60:
                continue
            if 0.5 * abs(sum(xs[i] * ys[i + 1] - xs[i + 1] * ys[i] for i in range(len(ring) - 1))) < 2.0:
                continue
            pts = [[round(q[0], 1), round(q[1], 1)] for q in ring]
            polys.append([pts[0]] + [q for a, q in zip(pts, pts[1:]) if q != a])
    path = HERE / "world_land.json"
    path.write_text(json.dumps({"source": "Natural Earth, 1:110m land (public domain), naturalearthdata.com, via " +
                                NE_LAND + "; polygons smaller than 2 square degrees and Antarctica dropped, coordinates "
                                "rounded to 0.1 degree", "retrieved": TODAY, "polygons": polys}, separators=(",", ":")))
    return path


ERS = "https://www.ers.usda.gov/media/"
ERS_FOOD_DOLLAR = ERS + "7052/food-dollar-nominal-data-in-machine-readable-format.zip"
ERS_FOOD_DOLLAR_OLD = ERS + "7055/food-dollar-nominal-data-2011-model-1993-2023.csv"


def ers_food_dollar():
    """USDA ERS's food dollar: where a dollar spent on food in the US goes.  The new Ag-FEDS model (released November
    2026, 2007-2025): the farm and marketing shares for all food, food at home and food away from home, and the bill of
    thirteen industry groups for all food, in cents per domestic food dollar and in millions; and the farm share from
    the 2011 model (1993-2023), which ERS says is not directly comparable."""
    z = zipfile.ZipFile(io.BytesIO(_get(ERS_FOOD_DOLLAR)))
    name = next(n for n in z.namelist() if n.endswith(".csv"))
    rows = csv.DictReader(io.StringIO(z.read(name).decode("utf-8-sig")))
    out = []
    for r in rows:
        if r["Type"] != "Food" or r["ValueTypeDesc"] != "Total":
            continue
        top = (r["Aggregation"] == "Type total" and r["Channel"] == "All") or r["Aggregation"] == "Channel total"
        if not top or r["Series"] not in ("Marketing bill", "Industry group bill", "Total spending by production source",
                                          "Industry group total"):
            continue
        unit = "cents" if r["Unit"].startswith("Cents") else "usd_m"
        try:
            v = float(r["Value"])
        except ValueError:
            continue
        out.append(["agfeds", int(r["Year"]), r["Channel"], r["Series"], r["CategoryName"], unit, v])
    old = csv.DictReader(io.StringIO(_get(ERS_FOOD_DOLLAR_OLD).decode("utf-8-sig")))
    for r in old:
        if r["Table_name"] == "Food dollar" and r["Category_desc"] in ("Farm production", "Total") and \
                r["Units"].startswith("Cents"):
            try:
                out.append(["model2011", int(r["Year"]), "All", "Industry group bill", r["Category_desc"], "cents",
                            float(r["Total"])])
            except ValueError:
                continue
    out.sort(key=lambda q: (q[0], q[1], q[2], q[3], q[4], q[5]))
    return _write("ers_food_dollar", ["model", "year", "channel", "series", "category", "unit", "value"], out,
                  [ERS_FOOD_DOLLAR, ERS_FOOD_DOLLAR_OLD])


ERS_COSTS = {"corn": ERS + "4962/corn.csv", "soybeans": ERS + "4976/soybeans.csv", "wheat": ERS + "4978/wheat.csv"}


def ers_costs():
    """USDA ERS's commodity costs and returns for corn, soybeans and wheat, US total, every item a year (dollars per
    planted acre, and the yield, price and size that go with them)."""
    out = []
    for crop, url in ERS_COSTS.items():
        for r in csv.DictReader(io.StringIO(_get(url).decode("utf-8-sig"))):
            if r["Region"] != "U.S. total" or r["Size"] != "No specific size":
                continue
            try:
                v = float(r["Value"])
            except ValueError:
                continue
            out.append([crop, int(r["Year"]), r["Category"].strip(), r["Item"].strip(), r["Units"].strip(), v])
    out.sort(key=lambda q: (q[0], q[1], q[2], q[3]))
    return _write("ers_costs", ["crop", "year", "category", "item", "units", "value"], out, list(ERS_COSTS.values()))


ERS_FIWS = ERS + "29517/september-3-2026-release.zip"
FIWS_KEEP = ("Net farm income", "Net cash farm income", "Gross cash income", "Cash receipts value, all commodities",
             "Value of government payments, total", "Dec. 31 value of real estate assets, excl. operator dwellings",
             "Dec. 31 value of farm assets, excl. operator dwellings", "Dec. 31 value of farm debt, all, excl.",
             "Dec. 31 value of farm equity, all", "Intermediate product expenses, fertilizer",
             "Rate of return on farm assets", "Net rent, nonoperator landlords, incl.")


def ers_farm_income():
    """USDA ERS's farm income and wealth statistics (release of 3 September 2026), US totals since 1910 for a few lines
    of the farm sector's accounts, in thousands of dollars, with the GDP deflator ERS supplies (2026 = 100)."""
    z = zipfile.ZipFile(io.BytesIO(_get(ERS_FIWS)))
    name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
    out = []
    for r in csv.DictReader(io.StringIO(z.read(name).decode("latin-1"))):
        d = (r.get("VariableDescriptionTotal") or "").strip()
        if r.get("State") != "US" or not any(d.startswith(k) for k in FIWS_KEEP):
            continue
        try:
            v = float(r["Amount"])
            defl = float(r["ChainType_GDP_Deflator"]) if r.get("ChainType_GDP_Deflator") not in (None, "", "NA") else None
        except ValueError:
            continue
        out.append([d, int(r["Year"]), v, defl])
    out.sort(key=lambda q: (q[0], q[1]))
    return _write("ers_farm_income", ["variable", "year", "value_kusd", "gdp_deflator"], out, [ERS_FIWS])


OWID_AG = {"wheat-yields": "wheat_yield", "maize-yields": "maize_yield", "rice-yields": "rice_yield",
           "daily-per-capita-caloric-supply": None, "cereal-production": None}
OWID_ENTITIES = ("World", "India", "Mexico", "Pakistan", "United States", "China", "Brazil", "Africa", "Nigeria",
                 "Ethiopia", "Bangladesh", "Indonesia")


def owid_ag():
    """Our World in Data's crop yields, food supply per person and cereal output (from FAOSTAT), for a few countries
    and the world, every year (CC BY 4.0)."""
    out = []
    for slug in OWID_AG:
        txt = _get(f"https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true").decode()
        rows = list(csv.reader(io.StringIO(txt)))
        head = rows[0]
        col = len(head) - 1
        for r in rows[1:]:
            if r[0] in OWID_ENTITIES and r[col] not in ("", None):
                out.append([slug, r[0], int(r[2]), float(r[col])])
    return _write("owid_ag", ["series", "entity", "year", "value"], out,
                  ["https://ourworldindata.org/grapher/" + s for s in OWID_AG])


FRED_FOOD = {"PWHEAMTUSDM": "wheat ($/t)", "PMAIZMTUSDM": "maize ($/t)", "PSOYBUSDM": "soybeans ($/t)",
             "PRICENPQUSDM": "rice ($/t)", "PCOCOUSDM": "cocoa ($/t)", "PCOFFOTMUSDM": "coffee, other milds (c/lb)",
             "PBEEFUSDM": "beef (c/lb)", "PPOILUSDM": "palm oil ($/t)", "PSUGAISAUSDM": "sugar (c/lb)",
             "PCU325311325311": "PPI, nitrogenous fertilizer manufacturing (Dec 1979 = 100)",
             "PSMEAUSDM": "soybean meal ($/t)", "PSOILUSDM": "soybean oil ($/t)",
             "APU0000702111": "white bread, a pound (US city average, $)", "APU0000703112": "ground beef, a pound ($)",
             "APU0000708111": "eggs, a dozen ($)", "CUSR0000SAF11": "CPI food at home (1982-84 = 100)",
             "CPIAUCSL": "CPI, all items (1982-84 = 100)"}


def fred_food():
    """Monthly food and fertilizer prices: the IMF's world prices of grains, oilseeds, cocoa, coffee, beef, palm oil,
    sugar, urea and potash, the BLS's average retail prices of bread, ground beef and eggs, and the CPI for food at
    home and all items, via FRED."""
    out = []
    for sid in FRED_FOOD:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            parts = line.split(",")
            if len(parts) == 2 and parts[1] not in (".", ""):
                try:
                    out.append([sid, parts[0][:7], float(parts[1])])
                except ValueError:
                    continue
    return _write("fred_food", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_FOOD.items()) + ")"])



DS140_HEAVY = {"cement": "ds140-cement-2021", "steel": "ds140-iron-steel-2021", "scrap": "ds140-iron-steel-scrap-2021",
               "aluminum": "ds140-aluminum-2021", "crushed_stone": "ds140-crushed_stone-2022",
               "sand_gravel": "ds140-construction_sand_and%20gravel_2022", "nitrogen": "ds140-nitrogen-2022"}
DS140_COLS = {"production": ("production", "raw steel production", "primary production"),
              "consumption": ("apparent consumption", "reported consumption"),
              "unit_value": ("unit value ($/t)",), "unit_value_98": ("unit value (98$/t)",),
              "world_production": ("world production",)}


def usgs_heavy():
    """US Geological Survey, Data Series 140, for the heavy materials of Part 11: US production, apparent consumption,
    unit value (dollars a metric ton, of the year and of 1998) and world production of cement, raw steel, iron and
    steel scrap, aluminium, crushed stone and construction sand and gravel, every year since 1900 (or the first year
    recorded) to 2021 or 2022.  Long format: one row per (material, year, item)."""
    import io

    import openpyxl

    out = []
    for mat, f in DS140_HEAVY.items():
        wb = openpyxl.load_workbook(io.BytesIO(_get(DS140_BASE + f + ".xlsx")), data_only=True, read_only=True)
        ws = wb["Steel"] if mat == "steel" else wb[wb.sheetnames[0]]
        data = list(ws.iter_rows(values_only=True))
        hi = next(i for i, r in enumerate(data) if r[0] == "Year")
        hdr = [" ".join(str(c or "").split()).lower() for c in data[hi]]
        cols = {item: next(j for j, h in enumerate(hdr) if h in names) for item, names in DS140_COLS.items()
                if any(h in names for h in hdr)}
        for r in data[hi + 1:]:
            if isinstance(r[0], (int, float)) and 1800 < r[0] < 2100:
                for item, j in cols.items():
                    v = r[j]
                    if isinstance(v, (int, float)):
                        out.append([mat, int(r[0]), item, float(v)])
    return _write("usgs_heavy", ["material", "year", "item", "value"], out,
                  ["https://www.usgs.gov/centers/national-minerals-information-center/historical-statistics-mineral-and-"
                   "material-commodities (USGS Data Series 140; " + ", ".join(f.replace("%20", " ") + ".xlsx"
                                                                              for f in DS140_HEAVY.values()) +
                   "; metric tons; unit values in dollars a metric ton and in 1998 dollars; for steel, production is "
                   "raw steel; for aluminium, primary production)"])


FRED_HEAVY = {"WPU1017": "PPI steel mill products (1982=100)", "WPU101704": "PPI hot-rolled steel sheet and strip",
              "WPU1012": "PPI iron and steel scrap", "PCU327310327310": "PPI cement manufacturing",
              "PCU327320327320": "PPI ready-mix concrete", "WPU1321": "PPI construction sand, gravel and crushed stone",
              "PCU212312212312": "PPI crushed and broken limestone", "WPU102502": "PPI aluminium mill shapes",
              "PCU322211322211": "PPI corrugated and solid fiber boxes", "PCU322130322130": "PPI paperboard mills",
              "PCU327213327213": "PPI glass containers", "PCU332431332431": "PPI metal cans",
              "IPG3311A2S": "industrial production: iron and steel products", "CAPUTLG3311A2S":
              "capacity utilization: iron and steel products", "IPG3313S": "industrial production: alumina and "
              "aluminum", "IPN32731S": "industrial production: cement (not seasonally adjusted)",
              "IPG3221S": "industrial production: pulp, paper and paperboard mills", "TTLCONS": "total US construction "
              "spending ($m, annual rate)", "APU0000711211": "average price, bananas ($ a pound)",
              "CPIAUCSL": "CPI, all items"}


def fred_heavy():
    """Monthly series for Part 11 (via FRED): producer prices of steel, scrap, cement, concrete, stone, aluminium,
    boxes, glass and cans (BLS), industrial production and capacity utilization (Federal Reserve G.17), construction
    spending (Census), the average price of bananas and the CPI (BLS)."""
    out = []
    for sid in FRED_HEAVY:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_heavy", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_HEAVY.items()) + ")"])


OWID_CO2 = ["annual-co2-cement", "annual-co2-emissions-per-country"]
OWID_CO2_ENTITIES = ("World", "China", "India", "United States")


def owid_co2():
    """The Global Carbon Budget's CO2 from cement (the chemistry of the kiln, not its fuel) and all fossil and industrial
    CO2, by year, for the world, China, India and the US (tonnes; via Our World in Data, CC BY 4.0)."""
    out = []
    for slug in OWID_CO2:
        txt = _get(f"https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true").decode()
        rows = list(csv.reader(io.StringIO(txt)))
        col = len(rows[0]) - 1
        for r in rows[1:]:
            if r[0] in OWID_CO2_ENTITIES and r[col] not in ("", None) and int(r[2]) >= 1900:
                out.append([slug, r[0], int(r[2]), float(r[col])])
    return _write("owid_co2", ["series", "entity", "year", "value"], out,
                  ["https://ourworldindata.org/grapher/" + s for s in OWID_CO2] +
                  ["Global Carbon Budget (2025), Friedlingstein et al.; cement: Andrew (2019)"])



FRED_CHEM = {"WPU06": "PPI chemicals and allied products", "PCU325110325110": "PPI petrochemical manufacturing",
             "PCU325211325211": "PPI plastics material and resins", "PCU325120325120": "PPI industrial gases",
             "PCU325510325510": "PPI paints and coatings", "PCU325412325412": "PPI pharmaceutical preparations",
             "PCU325311325311": "PPI nitrogenous fertilizers", "IPG325S": "industrial production: chemicals",
             "CAPUTLG325S": "capacity utilization: chemicals", "IPG3251S": "industrial production: basic chemicals",
             "IPG3252S": "industrial production: resins, synthetic rubber, fibers",
             "PNGASEUUSDM": "natural gas, Europe (IMF; $ per million Btu)",
             "PNGASUSUSDM": "natural gas, US Henry Hub (IMF; $ per million Btu)",
             "PNGASJPUSDM": "LNG, Asia (IMF; $ per million Btu)", "POILBREUSDM": "Brent crude (IMF; $ a barrel)",
             "CPIAUCSL": "CPI, all items"}


def fred_chem():
    """Monthly series for Part 12 (via FRED): producer prices of chemicals, petrochemicals, resins, industrial gases,
    paints, medicines and nitrogen fertilizer (BLS); industrial production and capacity utilization of chemicals
    (Federal Reserve G.17); the IMF's gas prices in Europe, the US and Asia and the Brent price; the CPI."""
    out = []
    for sid in FRED_CHEM:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_chem", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_CHEM.items()) + ")"])


EIA_NGL = {"PET.M_EPLLEA_FPF_NUS_MBBLD.M": "US field production of ethane (thousand barrels a day)",
           "PET.M_EPLLPA_FPF_NUS_MBBLD.M": "US field production of propane (thousand barrels a day)",
           "PET.M_EPL2_FPF_NUS_MBBLD.M": "US field production of natural gas liquids (thousand barrels a day)",
           "PET.M_EPLLEA_EEX_NUS-Z00_2.M": "US exports of ethane (thousand barrels a day)",
           "PET.MPAEX_NUS-Z00_2.M": "US exports of propane (thousand barrels a day)",
           "PET.EER_EPLLPA_PF4_Y44MB_DPG.M": "Mont Belvieu propane spot price (dollars a gallon)"}


def eia_ngl():
    """US natural gas liquids from EIA's petroleum bulk file: field production of ethane, propane and all NGLs,
    exports of ethane and propane, and the Mont Belvieu propane price, month by month."""
    got = _eia_bulk("PET", lambda sid: sid in EIA_NGL)
    rows = []
    for sid in EIA_NGL:
        for per, v in sorted(got[sid]["data"]):
            if v is not None:
                rows.append([sid, f"{per[:4]}-{per[4:6]}", float(v)])
    return _write("eia_ngl", ["series", "month", "value"], rows,
                  ["https://api.eia.gov/bulk/PET.zip (" + "; ".join(f"{k} {v}" for k, v in EIA_NGL.items()) + ")"])


def eurostat_chem():
    """Eurostat's monthly index of production in the chemical industry (NACE C20), seasonally and calendar adjusted,
    2021 = 100, for Germany and the EU (dataset sts_inpr_m)."""
    url = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inpr_m?geo=DE&geo=EU27_2020"
           "&nace_r2=C20&s_adj=SCA&unit=I21&format=JSON&lang=EN")
    d = json.loads(_get(url))
    t = d["dimension"]["time"]["category"]["index"]
    g = d["dimension"]["geo"]["category"]["index"]
    nt = len(t)
    rows = []
    for geo, gi in g.items():
        for month, ti in sorted(t.items(), key=lambda kv: kv[1]):
            v = d["value"].get(str(gi * nt + ti))
            if v is not None:
                rows.append([geo, month, float(v)])
    return _write("eurostat_chem", ["geo", "month", "value"], rows, [url + " (Eurostat, CC BY 4.0)"])



OWID_CHEM = ["global-plastics-production", "plastic-fate", "population",
             "nitrogen-fertilizer-application-per-hectare-of-cropland"]


def owid_chem():
    """Our World in Data, for Part 12: world plastics production since 1950 and what became of 2000-2019's plastic
    waste (OECD, Global Plastics Outlook), the world's population, and nitrogen fertilizer per hectare of cropland
    (FAO).  World only (CC BY 4.0)."""
    out = []
    for slug in OWID_CHEM:
        txt = _get(f"https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true").decode()
        rows = list(csv.reader(io.StringIO(txt)))
        head = rows[0]
        for r in rows[1:]:
            if r[0] == "World" and int(r[2]) >= 1800:
                for j in range(3, len(head)):
                    if r[j] not in ("", None):
                        out.append([slug, head[j], int(r[2]), float(r[j])])
    return _write("owid_chem", ["series", "column", "year", "value"], out,
                  ["https://ourworldindata.org/grapher/" + s for s in OWID_CHEM] +
                  ["OECD Global Plastics Outlook (2022); HYDE and UN WPP (population); FAO (fertilizer)"])



# Part 13 -----------------------------------------------------------------------------------------------------------
# EIA-930 six-month balance files: (balancing authority, first date, last date exclusive) to keep from each
EIA930 = {
    "EIA930_BALANCE_2019_Jan_Jun": [("CISO", "2019-04-01", "2019-05-01")],
    "EIA930_BALANCE_2021_Jan_Jun": [("ERCO", "2021-02-01", "2021-03-01")],
    "EIA930_BALANCE_2025_Jan_Jun": [("ERCO", "2025-01-01", "2025-07-01")],
    "EIA930_BALANCE_2025_Jul_Dec": [("ERCO", "2025-07-01", "2026-01-01")],
    "EIA930_BALANCE_2026_Jan_Jun": [("CISO", "2026-04-01", "2026-05-01")],
}
# our column: the EIA-930 columns that add up to it (the "(Adjusted)" version is used where the file has one)
EIA930_COLS = {
    "forecast": ["Demand Forecast (MW)"],
    "demand": ["Demand (MW)"],
    "net_gen": ["Net Generation (MW)"],
    "coal": ["Net Generation (MW) from Coal"],
    "gas": ["Net Generation (MW) from Natural Gas"],
    "nuclear": ["Net Generation (MW) from Nuclear"],
    "oil": ["Net Generation (MW) from All Petroleum Products"],
    "hydro": ["Net Generation (MW) from Hydropower and Pumped Storage",
              "Net Generation (MW) from Hydropower Excluding Pumped Storage", "Net Generation (MW) from Pumped Storage"],
    "solar": ["Net Generation (MW) from Solar", "Net Generation (MW) from Solar without Integrated Battery Storage",
              "Net Generation (MW) from Solar with Integrated Battery Storage"],
    "wind": ["Net Generation (MW) from Wind", "Net Generation (MW) from Wind without Integrated Battery Storage",
             "Net Generation (MW) from Wind with Integrated Battery Storage"],
    "battery": ["Net Generation (MW) from Battery Storage"],
    "other": ["Net Generation (MW) from Other Fuel Sources", "Net Generation (MW) from Unknown Fuel Sources",
              "Net Generation (MW) from Geothermal", "Net Generation (MW) from Other Energy Storage",
              "Net Generation (MW) from Unknown Energy Storage"],
}


def eia_930():
    """EIA's Hourly Electric Grid Monitor (Form EIA-930), from its six-month balance files: hourly demand, the day-ahead
    demand forecast and net generation by source for ERCOT (February 2021 and all of 2025) and the California ISO
    (April 2019 and April 2026).  Megawatts, each hour ending at the local time given."""
    import datetime as _dt
    out = []
    for f, wants in EIA930.items():
        txt = _get(f"https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/{f}.csv").decode("utf-8", "replace")
        rd = csv.reader(io.StringIO(txt))
        head = [h.strip() for h in next(rd)]

        def pick(name):
            a = name + " (Adjusted)"
            return head.index(a) if a in head else (head.index(name) if name in head else None)
        cols = {k: [i for i in (pick(n) for n in v) if i is not None] for k, v in EIA930_COLS.items()}
        for r in rd:
            if not r or len(r) < len(head) - 1:
                continue
            for ba, lo, hi in wants:
                if r[0] != ba:
                    continue
                d = _dt.datetime.strptime(r[1], "%m/%d/%Y").date().isoformat()
                if not lo <= d < hi:
                    continue
                row = [ba, d, int(r[2])]
                for k in EIA930_COLS:
                    vals = [r[i].replace(",", "") for i in cols[k] if i < len(r) and r[i].strip() not in ("",)]
                    row.append(sum(float(v) for v in vals) if vals else None)
                out.append(row)
    return _write("eia_930", ["ba", "date", "hour"] + list(EIA930_COLS), out,
                  ["https://www.eia.gov/electricity/gridmonitor/ (six-month balance files: " + ", ".join(EIA930) + ")"])


# Monthly Energy Review: electricity retail sales and end use (Table 7.6), average retail prices (Table 9.8)
MER_TABLES = {"T07.06": "electricity end use", "T09.08": "average retail prices of electricity"}


def eia_mer():
    """EIA's Monthly Energy Review, Tables 7.6 (electricity end use, million kWh, since 1949) and 9.8 (average retail
    prices of electricity, cents per kWh, since 1960): annual (month 13) and monthly values."""
    out = []
    for t in MER_TABLES:
        txt = _get(f"https://www.eia.gov/totalenergy/data/browser/csv.php?tbl={t}").decode("utf-8", "replace")
        for r in csv.DictReader(io.StringIO(txt)):
            try:
                v = float(r["Value"])
            except (TypeError, ValueError):
                continue
            ym = r["YYYYMM"]
            out.append([t, r["MSN"], r["Description"], int(ym[:4]), int(ym[4:]), v, r["Unit"]])
    return _write("eia_mer", ["table", "msn", "description", "year", "month", "value", "unit"], out,
                  [f"https://www.eia.gov/totalenergy/data/browser/csv.php?tbl={t} ({d})" for t, d in MER_TABLES.items()])


FRED_POWER = {"APU000072610": "average price of electricity per kWh, US city average (BLS, dollars)",
              "CUSR0000SEHF01": "CPI, electricity (seasonally adjusted)", "CPIAUCSL": "CPI, all items",
              "PNGASUSUSDM": "natural gas, US Henry Hub (IMF; $ per million Btu)",
              "PNGASEUUSDM": "natural gas, Europe (IMF; $ per million Btu)",
              "IPG2211S": "industrial production: electric power generation, transmission and distribution",
              "PCU221122221122": "PPI electric power distribution"}


def fred_power():
    """Monthly series for Part 13 (via FRED): the BLS's average price of a kWh and the CPI for electricity, the CPI,
    the IMF's gas prices in the US and Europe, the Federal Reserve's output of electric power, and the PPI for
    electric power distribution."""
    out = []
    for sid in FRED_POWER:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_power", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_POWER.items()) + ")"])


OWID_ELEC = ["electricity-generation", "per-capita-electricity-generation", "share-electricity-solar",
             "share-electricity-wind", "share-electricity-coal"]
OWID_ELEC_ENTITIES = ("World", "China", "United States", "India", "European Union (27)", "Japan", "Russia", "Brazil",
                      "Africa", "France", "Germany", "United Kingdom")


def owid_elec():
    """Our World in Data (Ember and the Energy Institute): electricity generation, generation per person, and the
    shares of solar, wind and coal, for the world, the largest users and a few others (CC BY 4.0)."""
    out = []
    for slug in OWID_ELEC:
        txt = _get(f"https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true").decode()
        rows = list(csv.reader(io.StringIO(txt)))
        head = rows[0]
        for r in rows[1:]:
            if r[0] in OWID_ELEC_ENTITIES:
                for j in range(3, len(head)):
                    if r[j] not in ("", None):
                        out.append([slug, r[0], int(r[2]), float(r[j])])
    return _write("owid_elec", ["series", "entity", "year", "value"], out,
                  ["https://ourworldindata.org/grapher/" + s for s in OWID_ELEC] +
                  ["Ember (2026); Energy Institute, Statistical Review of World Energy (2025)"])


BLS_CPI = {"SA0": "All items", "SEHG01": "Water and sewerage maintenance", "SEHG02": "Garbage and trash collection",
           "SEHF01": "Electricity", "SEHF02": "Utility (piped) gas service", "SEHA": "Rent of primary residence"}
BLS_CU = "https://download.bls.gov/pub/time.series/cu/"


def bls_water():
    """Consumer price indexes, US city average, all urban consumers, not seasonally adjusted: annual averages of all
    items, water and sewerage maintenance (since 1953), garbage and trash collection (since 1984), electricity, piped
    gas and rent (BLS CPI flat files)."""
    want = {f"CUUR0000{k}": v for k, v in BLS_CPI.items()}
    out = []
    for f in ("cu.data.1.AllItems", "cu.data.12.USHousing"):
        for line in _get(BLS_CU + f).decode().splitlines()[1:]:
            p = [x.strip() for x in line.split("\t")]
            if len(p) >= 4 and p[0] in want and p[2] == "M13":
                out.append([p[0][8:], want[p[0]], int(p[1]), float(p[3])])
    out.sort()
    return _write("bls_water", ["item", "name", "year", "value"], out,
                  [BLS_CU + "cu.data.1.AllItems", BLS_CU + "cu.data.12.USHousing",
                   "CPI-U, US city average, not seasonally adjusted, annual average (period M13)"])


FRED_WASTE = {"PCU562111562111": "PPI solid waste collection (Dec 2003 = 100)",
              "WPU0912": "PPI recyclable paper (1982 = 100)",
              "WPU091201": "PPI news and other low grade recyclable paper",
              "WPU1012": "PPI iron and steel scrap (1982 = 100)",
              "CUSR0000SEHG": "CPI water and sewer and trash collection services (Dec 1997 = 100)",
              "CPIAUCSL": "CPI, all items"}


def fred_waste():
    """Monthly series for Part 14 (via FRED): the PPI for solid waste collection, recyclable paper, low-grade
    recyclable paper and iron and steel scrap, and the CPI for water, sewer and trash services and all items."""
    out = []
    for sid in FRED_WASTE:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_waste", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_WASTE.items()) + ")"])


EPA_MSW = "https://www.epa.gov/sites/default/files/2021-01/historical_ff_data_1960-2018_12312020.xlsx"


def epa_msw():
    """EPA, Advancing Sustainable Materials Management: Facts and Figures, municipal solid waste 1960-2018 (thousand
    short tons): landfilled, combusted with energy recovery, composted, other food management, recycled, generated,
    and pounds per person per day.  EPA's national series ends in 2018."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(EPA_MSW)), read_only=True, data_only=True)
    out = []
    for r in wb.worksheets[0].iter_rows(values_only=True):
        if isinstance(r[0], int) and 1960 <= r[0] <= 2030 and r[8] is not None:
            out.append([r[0], r[1], r[3], r[4], r[5], r[6], r[7], r[8], None if r[9] is None else round(r[9], 3)])
        if r[0] and isinstance(r[0], str) and r[0].startswith("Population"):
            break
    return _write("epa_msw", ["year", "landfill", "combustion_er", "combustion_total", "food_other", "composting",
                              "recycling", "generation", "lb_per_person_day"], out,
                  [EPA_MSW, "thousand US short tons; landfill includes combustion without energy recovery in "
                   "1960, 1970, 1980 and 1990; combustion series incomplete before 2000"])



FRED_CHIPS = {"IPG3344S": "Industrial production: semiconductors and other electronic components (2017 = 100)",
              "CAPUTLG3344S": "Capacity utilization: semiconductors and other electronic components (%)",
              "PCU334413334413": "PPI: semiconductor and related device manufacturing (Dec 1998 = 100)",
              "PCU33443344": "PPI: semiconductor and other electronic component manufacturing (Dec 1984 = 100)",
              "CPIAUCSL": "CPI, all items"}


def fred_chips():
    """Monthly series for Part 15 (via FRED): the Federal Reserve's output and capacity utilization of semiconductors
    and other electronic components since 1972, the BLS's producer price indexes for semiconductors, and the CPI."""
    out = []
    for sid in FRED_CHIPS:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_chips", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_CHIPS.items()) + ")"])


def owid_chips():
    """Transistors per microprocessor, 1971-2021 (Karl Rupp's compilation via Our World in Data, CC BY 4.0)."""
    txt = _get("https://ourworldindata.org/grapher/transistors-per-microprocessor.csv?v=1&csvType=full"
               "&useColumnShortNames=true").decode()
    rows = list(csv.reader(io.StringIO(txt)))
    out = [[int(r[2]), float(r[3])] for r in rows[1:] if r[0] == "World" and r[3]]
    return _write("owid_chips", ["year", "transistors"], out,
                  ["https://ourworldindata.org/grapher/transistors-per-microprocessor (Karl Rupp, 'Microprocessor "
                   "Trend Data' (2022), via Our World in Data, CC BY 4.0)"])


BLS_CHIPS = {"CES3133441301": ("ce.data.31a.ManufacturingDurableGoods.Employment",
                               "All employees, semiconductor and related device manufacturing (thousands, SA)"),
             "CES3133441310": ("ce.data.31a.ManufacturingDurableGoods.Employment",
                               "Women employees, semiconductor and related device manufacturing (thousands, SA)"),
             "CES3133441303": ("ce.data.31b.ManufacturingDurableGoods.AllEmployeeHoursAndEarnings",
                               "Average hourly earnings of all employees, semiconductor and related device manufacturing ($, SA)"),
             "CES3000000003": ("ce.data.30b.Manufacturing.AllEmployeeHoursAndEarnings",
                               "Average hourly earnings of all employees, manufacturing ($, SA)"),
             "CES0500000003": ("ce.data.05b.TotalPrivate.AllEmployeeHoursAndEarnings",
                               "Average hourly earnings of all employees, total private ($, SA)")}


def bls_chips():
    """Monthly employment and pay in American chipmaking for Part 15 (BLS Current Employment Statistics flat files):
    all and women employees in semiconductor and related device manufacturing (NAICS 334413) since 1972, and the
    average hourly earnings of all its employees since 2006 beside manufacturing's and the private economy's."""
    base = "https://download.bls.gov/pub/time.series/ce/"
    out = []
    for f in sorted({v[0] for v in BLS_CHIPS.values()}):
        for line in _get(base + f).decode().splitlines()[1:]:
            p = [x.strip() for x in line.split("\t")]
            if len(p) >= 4 and p[0] in BLS_CHIPS and p[2].startswith("M") and p[2] != "M13" and p[3]:
                out.append([p[0], f"{p[1]}-{p[2][1:]}", float(p[3])])
    out.sort()
    return _write("bls_chips", ["series", "month", "value"], out,
                  [base + " (" + "; ".join(f"{k} {v[1]}" for k, v in BLS_CHIPS.items()) + ")"])


FOREIGN_CHIPS =[(1046179, "TSM", "ifrs-full", "TWD"), (1033767, "UMC", "ifrs-full", "TWD"), (1709048, "GFS", "ifrs-full", "USD"),
                 (937966, "ASML", "us-gaap", "EUR"), (932787, "STM", "us-gaap", "USD"),
                 # Part 16: electronics
                 (313838, "SONY", "ifrs-full", "JPY"), (1290109, "LPL", "ifrs-full", "KRW"), (1122411, "ASX", "ifrs-full", "TWD")]
FOREIGN_ITEMS = {"ifrs-full": {"revenue": ["Revenue", "RevenueFromContractsWithCustomers"],
                               "operating_income": ["ProfitLossFromOperatingActivities"],
                               "profit": ["ProfitLossAttributableToOwnersOfParent", "ProfitLoss"],
                               "capex": ["PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities"],
                               "depreciation": ["DepreciationExpense", "DepreciationAndAmortisationExpense"]},
                 "us-gaap": {"revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet"],
                             "operating_income": ["OperatingIncomeLoss"],
                             "profit": ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"],
                             "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"],
                             "depreciation": ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization",
                                              "Depreciation"]}}


def sec_foreign():
    """Annual figures of the foreign chip and electronics makers that file Forms 20-F with the SEC, in their reporting
    currency (billions): TSMC and UMC (IFRS, NT dollars), GlobalFoundries (IFRS, US dollars), ASML (US GAAP, euros) and
    STMicroelectronics (US GAAP, US dollars) for Part 15; Sony (IFRS, yen), LG Display (IFRS, won) and ASE (IFRS, NT
    dollars) for Part 16."""
    import time

    out = []
    for cik, tic, tax, cur in FOREIGN_CHIPS:
        facts = json.loads(_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"))["facts"].get(tax, {})
        time.sleep(0.5)
        years: dict = {}
        for item, tags in FOREIGN_ITEMS[tax].items():
            for tag in tags:
                best: dict = {}
                for v in facts.get(tag, {}).get("units", {}).get(cur, []):
                    if v.get("form") not in ("20-F", "20-F/A", "10-K", "10-K/A") or "start" not in v:
                        continue
                    d = (dt.date.fromisoformat(v["end"]) - dt.date.fromisoformat(v["start"])).days
                    if not 350 <= d <= 380:
                        continue
                    if v["end"] not in best or v["filed"] > best[v["end"]]["filed"]:
                        best[v["end"]] = v
                for end, v in best.items():
                    years.setdefault(end, {}).setdefault(item, v["val"] / 1e9)
        for end in sorted(years):
            out.append([tic, end, cur] + [years[end].get(k) for k in FOREIGN_ITEMS["ifrs-full"]])
    return _write("sec_foreign", ["ticker", "year_end", "currency"] + list(FOREIGN_ITEMS["ifrs-full"]), out,
                  ["https://data.sec.gov/api/xbrl/companyfacts/ (Forms 20-F and 10-K of foreign issuers; billions of the "
                   "reporting currency; IFRS tags: " + "; ".join(f"{k}: {'/'.join(v)}" for k, v in FOREIGN_ITEMS["ifrs-full"].items())
                   + "; US GAAP tags: " + "; ".join(f"{k}: {'/'.join(v)}" for k, v in FOREIGN_ITEMS["us-gaap"].items()) + ")"])


WB_WATER = {"SH.H2O.SMDW.ZS": "safely managed drinking water", "SH.STA.SMSS.ZS": "safely managed sanitation",
            "SH.H2O.BASW.ZS": "at least basic drinking water", "SH.STA.BASS.ZS": "at least basic sanitation"}
WB_WATER_COUNTRIES = "WLD;USA;GBR;FRA;DEU;JPN;BRA;MEX;CHN;IND;IDN;PAK;BGD;NGA;ETH;ZAF;EGY;SSF;SAS"


def wb_water():
    """The share of people using safely managed (and at least basic) drinking water and sanitation, 2000-2024, for
    the world, its regions and a set of countries (WHO/UNICEF Joint Monitoring Programme via the World Bank's World
    Development Indicators)."""
    out = []
    for code, name in WB_WATER.items():
        url = (f"https://api.worldbank.org/v2/country/{WB_WATER_COUNTRIES}/indicator/{code}?format=json"
               "&date=2000:2025&per_page=2000")
        for x in json.loads(_get(url))[1]:
            if x["value"] is not None:
                out.append([code, name, x["country"]["value"], int(x["date"]), round(x["value"], 2)])
    out.sort()
    return _write("wb_water", ["indicator", "name", "country", "year", "value"], out,
                  ["https://api.worldbank.org (World Development Indicators: " + ", ".join(WB_WATER) +
                   "; WHO/UNICEF Joint Monitoring Programme, % of population)"])


# ---------------------------------------------------------------------------------------------------------- Part 16
BLS_ELEC = {"SA0": "All items", "SERA01": "Televisions (Dec 2024 = 100)",
            "SEEE01": "Computers, peripherals, and smart home assistants (Dec 2007 = 100)",
            "SEEE04": "Telephone hardware, calculators, and other consumer information items (Dec 2024 = 100)",
            "SSEE041": "Smartphones (Dec 2019 = 100)"}


def bls_elec():
    """Consumer price indexes for electronics, US city average, all urban consumers, not seasonally adjusted, annual
    averages (BLS CPI flat files): televisions since 1951, computers and telephone hardware since 1998, smartphones since
    2020, and all items.  The indexes are quality-adjusted."""
    want = {f"CUUR0000{k}": v for k, v in BLS_ELEC.items()}
    out = []
    files = ("cu.data.1.AllItems", "cu.data.16.USRecreation", "cu.data.17.USEducationAndCommunication")
    for f in files:
        for line in _get(BLS_CU + f).decode().splitlines()[1:]:
            p = [x.strip() for x in line.split("\t")]
            if len(p) >= 4 and p[0] in want and p[2] == "M13":
                out.append([p[0][8:], want[p[0]], int(p[1]), float(p[3])])
    out.sort()
    return _write("bls_elec", ["item", "name", "year", "value"], out,
                  [BLS_CU + f for f in files] + ["CPI-U, US city average, not seasonally adjusted, annual average (period M13)"])


FRED_ELEC = {"IPG3341S": "Industrial production: computers and peripheral equipment (2017 = 100)",
             "IPG3342S": "Industrial production: communications equipment (2017 = 100)",
             "IPG3343S": "Industrial production: audio and video equipment (2017 = 100)",
             "CEU3133400001": "All employees, computer and electronic products manufacturing (thousands, not seasonally adjusted)",
             "PCU334111334111": "PPI: electronic computer manufacturing (Dec 1990 = 100)",
             "AEXTAUS": "Taiwan dollars to one US dollar, annual average (Federal Reserve H.10)",
             "AEXJPUS": "Japanese yen to one US dollar, annual average (Federal Reserve H.10)",
             "AEXKOUS": "South Korean won to one US dollar, annual average (Federal Reserve H.10)"}


def fred_elec():
    """Monthly series for Part 16 (via FRED): the Federal Reserve's output of computers, communications equipment and
    audio and video equipment since 1972, employment in computer and electronic products manufacturing since 1990, and
    the producer price index for computers."""
    out = []
    for sid in FRED_ELEC:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_elec", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_ELEC.items()) + ")"])


COMTRADE_PARTNERS = {0: "World", 156: "China", 704: "Vietnam", 699: "India", 484: "Mexico", 490: "Taiwan",
                     458: "Malaysia", 764: "Thailand", 410: "South Korea", 392: "Japan"}
COMTRADE_HS = {"851712": "telephones for cellular networks (to 2021: all mobile phones; from 2022: other than smartphones)",
               "851713": "smartphones (from 2022)", "847130": "portable computers of 10 kg or less (laptops)",
               "847150": "processing units (servers and other computer units)", "852872": "colour television receivers"}


def comtrade_us(years=range(2015, 2026)):
    """US imports by partner of phones, laptops, servers and televisions, 2015-2025, as reported by the United States
    to UN Comtrade (annual, HS six-digit, US dollars; UN Comtrade's public preview API).  Taiwan is 'Other Asia, nes'
    (code 490) in Comtrade."""
    import time

    out = []
    partners = ",".join(str(k) for k in COMTRADE_PARTNERS)
    for y in years:
        url = ("https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=842&period={}&partnerCode={}&cmdCode={}"
               "&flowCode=M").format(y, partners, ",".join(COMTRADE_HS))
        j = json.loads(_get(url))
        for r in j.get("data", []):
            if r.get("customsCode") != "C00" or r.get("motCode") != 0 or r.get("partner2Code") != 0:
                continue
            out.append([y, r["cmdCode"], COMTRADE_PARTNERS.get(r["partnerCode"], r["partnerCode"]),
                        round(r["primaryValue"] / 1e9, 4), r.get("qty")])
        time.sleep(1.5)
    out.sort(key=lambda r: (r[0], r[1], str(r[2])))
    return _write("comtrade_us", ["year", "hs", "partner", "imports_usd_bn", "qty"], out,
                  ["https://comtradeapi.un.org/public/v1/preview/C/A/HS (UN Comtrade, reporter United States (842), "
                   "imports, annual; " + "; ".join(f"{k} {v}" for k, v in COMTRADE_HS.items()) + ")"])



def comtrade_us_m(start="2025-01", end=None):
    """US imports of smartphones (HS 851713) and laptops (847130) by month from the world, China, India and Vietnam,
    as reported by the United States to UN Comtrade (public preview API), from ``start`` to the latest month published."""
    import time

    y, m = map(int, start.split("-"))
    today = dt.date.today()
    out = []
    partners = {0: "World", 156: "China", 699: "India", 704: "Vietnam"}
    while (y, m) <= (today.year, today.month):
        per = f"{y}{m:02d}"
        url = ("https://comtradeapi.un.org/public/v1/preview/C/M/HS?reporterCode=842&period={}&partnerCode={}"
               "&cmdCode=851713,847130&flowCode=M").format(per, ",".join(str(k) for k in partners))
        j = json.loads(_get(url))
        for r in j.get("data", []):
            if r.get("customsCode") != "C00" or r.get("motCode") != 0 or r.get("partner2Code") != 0:
                continue
            out.append([f"{y}-{m:02d}", r["cmdCode"], partners[r["partnerCode"]], round(r["primaryValue"] / 1e9, 4)])
        time.sleep(1.5)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    out.sort()
    return _write("comtrade_us_m", ["month", "hs", "partner", "imports_usd_bn"], out,
                  ["https://comtradeapi.un.org/public/v1/preview/C/M/HS (UN Comtrade, reporter United States (842), "
                   "imports, monthly; 851713 smartphones, 847130 laptops)"])


# Part 17: automobiles
AUTO_COMPANIES = [(1467858, "GM", "USD"), (37996, "F", "USD"), (1318605, "TSLA", "USD"), (1874178, "RIVN", "USD"),
                  (1811210, "LCID", "USD"), (1094517, "TM", "JPY"), (715153, "HMC", "JPY"), (1605484, "STLA", "EUR"),
                  (1648416, "RACE", "EUR"), (75362, "PCAR", "USD"), (1736541, "NIO", "CNY"), (1791706, "LI", "CNY"),
                  (1810997, "XPEV", "CNY"),
                  (908255, "BWA", "USD"), (1521332, "APTV", "USD"), (842162, "LEA", "USD"), (1034670, "ALV", "USD"),
                  (42582, "GT", "USD"), (749098, "MGA", "USD"),
                  (350698, "AN", "USD"), (1023128, "LAD", "USD"), (1019849, "PAG", "USD"), (1170010, "KMX", "USD"),
                  (1690820, "CVNA", "USD")]
AUTO_ITEMS = {"revenue": [("ifrs-full", "Revenue"), ("us-gaap", "Revenues"),
                          ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"), ("us-gaap", "SalesRevenueNet"),
                          ("us-gaap", "SalesRevenueGoodsNet")],
              "cost": [("ifrs-full", "CostOfSales"), ("us-gaap", "CostOfRevenue"), ("us-gaap", "CostOfGoodsAndServicesSold"),
                       ("us-gaap", "CostOfGoodsSold")],
              "operating_income": [("ifrs-full", "ProfitLossFromOperatingActivities"), ("us-gaap", "OperatingIncomeLoss")],
              "profit": [("ifrs-full", "ProfitLossAttributableToOwnersOfParent"), ("ifrs-full", "ProfitLoss"),
                         ("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")],
              "rnd": [("ifrs-full", "ResearchAndDevelopmentExpense"), ("us-gaap", "ResearchAndDevelopmentExpense"),
                      ("us-gaap", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost")],
              "capex": [("ifrs-full", "PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities"),
                        ("us-gaap", "PaymentsToAcquirePropertyPlantAndEquipment"),
                        ("us-gaap", "PaymentsToAcquireProductiveAssets")],
              "inventory": [("ifrs-full", "Inventories"), ("us-gaap", "InventoryNet")],
              "assets": [("ifrs-full", "Assets"), ("us-gaap", "Assets")]}


def _sec_table(companies, items):
    """Rows [ticker, year_end, currency, item...] from SEC company facts for (cik, ticker, currency) companies: for each
    item the first (taxonomy, tag) present in a year wins; duration items need a year-long period."""
    import time

    out = []
    for cik, tic, cur in companies:
        facts = json.loads(_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"))["facts"]
        time.sleep(0.5)
        years: dict = {}
        for item, tags in items.items():
            for tax, tag in tags:
                best: dict = {}
                for v in facts.get(tax, {}).get(tag, {}).get("units", {}).get(cur, []):
                    if v.get("form") not in ("10-K", "10-K/A", "20-F", "20-F/A", "40-F", "40-F/A"):
                        continue
                    if "start" in v:
                        d = (dt.date.fromisoformat(v["end"]) - dt.date.fromisoformat(v["start"])).days
                        if not 350 <= d <= 380:
                            continue
                    if v["end"] not in best or v["filed"] > best[v["end"]]["filed"]:
                        best[v["end"]] = v
                for end, v in best.items():
                    years.setdefault(end, {}).setdefault(item, v["val"] / 1e9)
        for end in sorted(years):
            if end >= "2009":
                out.append([tic, end, cur] + [years[end].get(k) for k in items])
    return out


def _sec_source(items) -> str:
    return ("https://data.sec.gov/api/xbrl/companyfacts/ (Forms 10-K, 20-F and 40-F; billions of the reporting "
            "currency; tags in order of preference: " + "; ".join(f"{k}: {'/'.join(t for _, t in v)}"
                                                                 for k, v in items.items()) + ")")


def sec_auto():
    """Annual figures of carmakers, suppliers and dealers from their Forms 10-K, 20-F and 40-F (SEC company facts), in
    their reporting currency (billions): for each item the first tag present in a year wins, IFRS before US GAAP (Toyota
    and Honda moved from US GAAP to IFRS).  Duration items need a year-long period; balance items are taken at year end.
    Profit is attributable to the parent where tagged (Stellantis tags only profit including non-controlling interests;
    Ford tags only that in 2016-2020 and 2025)."""
    return _write("sec_auto", ["ticker", "year_end", "currency"] + list(AUTO_ITEMS),
                  _sec_table(AUTO_COMPANIES, AUTO_ITEMS), [_sec_source(AUTO_ITEMS)])


FRED_AUTO = {"TOTALSA": "Total vehicle sales (millions, seasonally adjusted annual rate; BEA)",
             "LAUTOSA": "Light weight vehicle sales: autos (millions, SAAR; BEA)",
             "LTRUCKSA": "Light weight vehicle sales: light trucks (millions, SAAR; BEA)",
             "MVAAUTLTTS": "Motor vehicle assemblies: autos and light trucks (millions of units, SAAR; Federal Reserve G.17)",
             "CAPUTLG3361T3S": "Capacity utilization: motor vehicles and parts (percent of capacity; Federal Reserve G.17)",
             "IPG3361S": "Industrial production: motor vehicles (2017 = 100; Federal Reserve G.17)",
             "AISRSA": "Auto inventory/sales ratio (months of supply, seasonally adjusted; BEA)",
             "CES3133600101": "All employees, motor vehicles and parts manufacturing (thousands, SA; BLS)",
             "CUUR0000SETA01": "CPI-U: new vehicles (1982-84 = 100, NSA; BLS)",
             "CUUR0000SETA02": "CPI-U: used cars and trucks (1982-84 = 100, NSA; BLS)",
             "CUUR0000SETD": "CPI-U: motor vehicle maintenance and repair (1982-84 = 100, NSA; BLS)",
             "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
             "TERMCBAUTO48NS": "Finance rate on consumer installment loans at commercial banks, new autos, 48 months "
                               "(percent; Federal Reserve G.19)",
             "AEXUSEU": "US dollars to one euro, annual average (Federal Reserve H.10)",
             "AEXJPUS": "Japanese yen to one US dollar, annual average (Federal Reserve H.10)",
             "AEXCHUS": "Chinese yuan to one US dollar, annual average (Federal Reserve H.10)"}


def fred_auto():
    """Monthly and quarterly series for Part 17 (via FRED): US light vehicle sales since 1976 and assemblies since 1977,
    the industry's capacity utilization since 1948, dealers' months of supply, employment, the consumer prices of new
    and used cars and of repairs against all items, the rate on a new-car loan, and the dollar's annual rates against the
    euro, yen and yuan."""
    out = []
    for sid in FRED_AUTO:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return _write("fred_auto", ["series", "month", "value"], out,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_AUTO.items()) + ")"])


OWID_EV = {"electric-car-sales-share": "ev_sales_share", "electric-car-sales": "ev_sales", "electric-car-stocks": "ev_stock"}
OWID_EV_ENTITIES = ("World", "China", "Europe", "United States", "Norway", "Germany", "France", "United Kingdom", "India",
                    "Japan", "Korea", "Brazil", "Rest of the world")


def owid_ev():
    """Electric cars (battery electric and plug-in hybrid): share of new car sales (percent), sales and stock, by
    country and region, from the IEA's Global EV Outlook via Our World in Data."""
    out = []
    for slug, col in OWID_EV.items():
        txt = _get(f"https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true").decode()
        rows = list(csv.DictReader(io.StringIO(txt)))
        for r in rows:
            if r["entity"] in OWID_EV_ENTITIES and r.get(col) not in (None, ""):
                out.append([col, r["entity"], int(r["year"]), float(r[col])])
    out.sort()
    return _write("owid_ev", ["series", "entity", "year", "value"], out,
                  ["https://ourworldindata.org/grapher/" + s for s in OWID_EV] +
                  ["IEA, Global EV Outlook 2026, via Our World in Data (CC BY 4.0); electric = battery electric and "
                   "plug-in hybrid cars"])


COMTRADE_CAR_REPORTERS = {156: "China", 392: "Japan", 276: "Germany", 410: "South Korea", 484: "Mexico", 842: "United States"}
COMTRADE_CAR_HS = {"8703": "motor cars and other passenger vehicles", "870380": "passenger cars with only an electric motor "
                   "(from HS 2017)"}


def comtrade_cars(years=range(2015, 2026)):
    """Exports of passenger cars (HS 8703) and battery electric cars (870380) to the world by six large exporters, as each
    reported them to UN Comtrade (annual; US dollars and units; UN Comtrade's public preview API)."""
    import time

    out = []
    for y in years:
        url = ("https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode={}&period={}&partnerCode=0&cmdCode={}"
               "&flowCode=X").format(",".join(str(k) for k in COMTRADE_CAR_REPORTERS), y, ",".join(COMTRADE_CAR_HS))
        j = json.loads(_get(url))
        for r in j.get("data", []):
            if r.get("customsCode") != "C00" or r.get("motCode") != 0 or r.get("partner2Code") != 0:
                continue
            out.append([y, r["cmdCode"], COMTRADE_CAR_REPORTERS[r["reporterCode"]], round(r["primaryValue"] / 1e9, 4),
                        r.get("qty")])
        time.sleep(1.5)
    out.sort(key=lambda r: (r[0], r[1], r[2]))
    return _write("comtrade_cars", ["year", "hs", "reporter", "exports_usd_bn", "qty"], out,
                  ["https://comtradeapi.un.org/public/v1/preview/C/A/HS (UN Comtrade; exports to the world as reported "
                   "by each country, annual; " + "; ".join(f"{k} {v}" for k, v in COMTRADE_CAR_HS.items()) + ")"])


AEO17 = "https://www.eia.gov/outlooks/archive/aeo17/supplement/excel/suptab_39.xlsx"


def eia_aeo17():
    """The EIA's Annual Energy Outlook 2017 (Reference case, released January 2017), supplement table 39: projected US
    sales of new light-duty vehicles by technology, 2015-2050 (thousands)."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(AEO17)), read_only=True, data_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    head = next(r for r in rows if r[1] and str(r[1]).strip() == "Technology Type")
    keep = {"Total New Car Sales": "cars", "Total New Light Truck Sales": "light_trucks", "   Electric": "electric",
            "   Plug-in Electric Hybrid": "plugin_hybrid", "   Conventional Gasoline": "gasoline"}
    out, section = [], ""
    for r in rows:
        if r[1] and str(r[1]).strip() == "Total Sales, Cars and Light Trucks":
            section = "total"
        lab = str(r[1]) if r[1] else ""
        name = keep.get(lab.rstrip()) if lab.rstrip() in keep else None
        if name in ("electric", "plugin_hybrid", "gasoline") and section != "total":
            continue
        if name:
            for y, v in zip(head[2:], r[2:]):
                if isinstance(y, int) and isinstance(v, (int, float)):
                    out.append([name, y, round(float(v), 3)])
    return _write("eia_aeo17", ["series", "year", "thousands"], out,
                  [AEO17 + " (EIA, Annual Energy Outlook 2017, Reference case, 'Light-Duty Vehicle Sales by Technology "
                   "Type'; electric = 100- and 200-mile battery electric; plug-in electric hybrid = PHEV10 and PHEV40)"])


ECN22 = "https://www2.census.gov/programs-surveys/economic-census/data/2022/API_Datasets/"
CENSUS_AUTO_NAICS = ("31-33", "336", "3361", "336110", "3362", "3363", "33631", "33632", "33633", "33634", "33635",
                     "33636", "33637", "33639", "4411", "441110", "441120")
# Census materials codes are the NAICS product codes of what is bought, plus two digits; names are read from them
AUTO_MATERIALS = {"00772000": "total materials, parts, containers and supplies", "33637000": "metal stampings",
                  "33635000": "transmissions and power-train parts", "33631000": "engines and engine parts",
                  "33639000": "other motor vehicle parts", "33636000": "seats and interior trim",
                  "33632000": "electrical and electronic equipment", "32721000": "glass",
                  "32610001": "plastics products", "33200091": "fabricated metal products",
                  "33633000": "steering and suspension parts", "33431000": "audio and video equipment",
                  "33441310": "semiconductors and related devices", "33451400": "instruments and gauges",
                  "32620100": "tyres", "33341500": "air-conditioning and refrigeration equipment",
                  "33211000": "forgings", "00970099": "all other materials and components"}


def census_auto():
    """The 2022 Economic Census for the car industry: firms, establishments, shipments or sales, payroll, employees,
    cost of materials and inventories for car and light-vehicle assembly (NAICS 336110), bodies, parts (3363 and its
    branches) and dealers (4411); and the materials car assemblers consumed, by kind (US totals, $ thousands)."""
    z = zipfile.ZipFile(io.BytesIO(_get(ECN22 + "ECNBASIC2022.zip")))
    out = []
    with z.open("ECNBASIC2022.dat") as f:
        head = f.readline().decode("latin-1").lstrip("#").strip().split("|")
        ix = {k: head.index(k) for k in ("NAICS2022", "NAICS2022_LABEL", "TAXSTAT", "TYPOP", "FIRM", "ESTAB",
                                         "RCPTOT", "PAYANN", "EMP", "CSTMTOT", "INVTOTE")}
        for b in f:
            if not b.startswith(b"0100000US|"):
                continue
            p = b.decode("latin-1").rstrip("\n").split("|")
            if p[ix["NAICS2022"]] in CENSUS_AUTO_NAICS and p[ix["TAXSTAT"]] == "00" and p[ix["TYPOP"]] == "00":
                out.append(["basic", p[ix["NAICS2022"]], p[ix["NAICS2022_LABEL"]]] +
                           [p[ix[k]] for k in ("FIRM", "ESTAB", "RCPTOT", "PAYANN", "EMP", "CSTMTOT", "INVTOTE")])
    z = zipfile.ZipFile(io.BytesIO(_get(ECN22 + "ECNMATFUEL2022.zip")))
    lines = z.read("ECNMATFUEL2022.dat").decode("latin-1").splitlines()
    head = lines[0].lstrip("#").split("|")
    for ln in lines[1:]:
        d = dict(zip(head, ln.split("|")))
        if d["GEOTYPE"] == "01" and d["NAICS2022"] == "336110" and d["MATFUEL"] in AUTO_MATERIALS:
            out.append(["materials", d["MATFUEL"], AUTO_MATERIALS[d["MATFUEL"]], "", "",
                        d["MATFUELCOST"] if d["MATFUELCOST_F"] != "D" else "", "", "", "", ""])
    return _write("census_auto", ["table", "code", "name", "firms", "establishments", "receipts", "payroll",
                                  "employees", "materials", "inventories"], out,
                  [ECN22 + "ECNBASIC2022.zip (2022 Economic Census, core statistics, United States, all firms; "
                   "$ thousands)", ECN22 + "ECNMATFUEL2022.zip (materials consumed by kind, NAICS 336110; delivered "
                   "cost in the 'receipts' column, $ thousands; names read from the materials codes, which are NAICS "
                   "product codes; withheld cells blank)"])


# Part 18: aerospace and defence
AERO_COMPANIES = [(12927, "BA", "USD"), (40545, "GE", "USD"), (101829, "RTX", "USD"), (936468, "LMT", "USD"),
                  (1133421, "NOC", "USD"), (40533, "GD", "USD"), (202058, "LHX", "USD"), (1501585, "HII", "USD"),
                  (4281, "HWM", "USD"), (1260221, "TDG", "USD"), (46619, "HEI", "USD"), (1364885, "SPR", "USD"),
                  (217346, "TXT", "USD"), (1378789, "AER", "USD"), (1355444, "ERJ", "USD")]


def sec_aero():
    """Annual figures of airframers, engine makers, defence primes, suppliers and a lessor from their Forms 10-K and
    20-F (SEC company facts), in US dollars (billions), with the same items and tag preferences as ``sec_auto``."""
    return _write("sec_aero", ["ticker", "year_end", "currency"] + list(AUTO_ITEMS),
                  _sec_table(AERO_COMPANIES, AUTO_ITEMS), [_sec_source(AUTO_ITEMS)])


def _fred_rows(series: dict) -> list:
    out = []
    for sid in series:
        txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        for line in txt.splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                out.append([sid, d[:7], float(v)])
    return out


def _fred_write(name: str, series: dict) -> Path:
    return _write(name, ["series", "month", "value"], _fred_rows(series),
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in series.items()) + ")"])


MACH_COMPANIES = [(18230, "CAT", "USD"), (315189, "DE", "USD"), (1567094, "CNH", "USD"), (880266, "AGCO", "USD"),
                  (26172, "CMI", "USD"), (1781335, "OTIS", "USD"), (1783180, "CARR", "USD"), (1466258, "TT", "USD"),
                  (833444, "JCI", "USD"), (1024478, "ROK", "USD"), (32604, "EMR", "USD"), (773840, "HON", "USD"),
                  (49826, "ITW", "USD"), (76334, "PH", "USD"), (1551182, "ETN", "USD"), (29905, "DOV", "USD"),
                  (1067701, "URI", "USD"), (97216, "TEX", "USD"), (775158, "OSK", "USD"), (66740, "MMM", "USD"),
                  (1996810, "GEV", "USD"), (1699150, "IR", "USD"), (1524472, "XYL", "USD")]


def sec_mach():
    """Annual figures of machinery makers (construction, farm, engines, elevators, climate, automation, components), a
    rental company and the conglomerates from their Forms 10-K and 20-F (SEC company facts), in US dollars (billions),
    with the same items and tag preferences as ``sec_auto``."""
    return _write("sec_mach", ["ticker", "year_end", "currency"] + list(AUTO_ITEMS),
                  _sec_table(MACH_COMPANIES, AUTO_ITEMS), [_sec_source(AUTO_ITEMS)])


FRED_MACH = {"A33SNO": "New orders: machinery ($ million a month, SA; Census M3)",
             "A33SVS": "Shipments: machinery ($ million a month, SA; Census M3)",
             "NEWORDER": "New orders: nondefense capital goods excluding aircraft ($ million a month, SA; Census M3)",
             "IPG333S": "Industrial production: machinery (2017 = 100; Federal Reserve G.17)",
             "CAPUTLG333S": "Capacity utilization: machinery (percent of capacity; Federal Reserve G.17)",
             "PCU333111333111": "PPI: farm machinery and equipment manufacturing (1982 = 100; BLS)",
             "PCU333120333120": "PPI: construction machinery manufacturing (Dec 1976 = 100; BLS)",
             "CES3133300001": "All employees: machinery manufacturing (thousands, SA; BLS)",
             "Y033RC1Q027SBEA": "Private fixed investment in equipment ($ billion, SAAR; BEA)",
             "GDP": "Gross domestic product ($ billion, SAAR; BEA)",
             "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_mach():
    return _fred_write("fred_mach", FRED_MACH)


OWID_ROBOTS = "https://ourworldindata.org/grapher/annual-industrial-robots-installed.csv"


def owid_robots():
    """New industrial robots installed per year by country (China, Germany, Japan, South Korea, the United States, the
    world), from the International Federation of Robotics via the AI Index Report 2026, as published by Our World in
    Data."""
    import csv as _csv
    rows = list(_csv.reader(io.StringIO(_get(OWID_ROBOTS).decode())))
    out = [[r[0], int(r[2]), float(r[3])] for r in rows[1:] if r[3]]
    return _write("owid_robots", ["entity", "year", "robots_installed"], out,
                  [OWID_ROBOTS + " (International Federation of Robotics via AI Index Report 2026; Our World in Data; "
                   "CC BY 4.0)"])


COMTRADE_MACH_REPORTERS = {156: "China", 392: "Japan", 276: "Germany", 410: "South Korea", 842: "United States"}
COMTRADE_MACH_HS = {"842952": "excavators and shovels with a 360-degree revolving superstructure",
                    "847950": "industrial robots, not elsewhere specified (from HS 2007)"}


def comtrade_mach(years=range(2010, 2026)):
    """Exports of excavators (HS 842952) and industrial robots (847950) to the world by five large exporters, as each
    reported them to UN Comtrade (annual; US dollars and units; UN Comtrade's public preview API)."""
    import time

    out = []
    for y in years:
        url = ("https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode={}&period={}&partnerCode=0&cmdCode={}"
               "&flowCode=X").format(",".join(str(k) for k in COMTRADE_MACH_REPORTERS), y, ",".join(COMTRADE_MACH_HS))
        j = json.loads(_get(url))
        for r in j.get("data", []):
            if r.get("customsCode") != "C00" or r.get("motCode") != 0 or r.get("partner2Code") != 0:
                continue
            out.append([y, r["cmdCode"], COMTRADE_MACH_REPORTERS[r["reporterCode"]], round(r["primaryValue"] / 1e9, 4),
                        r.get("qty")])
        time.sleep(1.5)
    out.sort(key=lambda r: (r[0], r[1], r[2]))
    return _write("comtrade_mach", ["year", "hs", "reporter", "exports_usd_bn", "qty"], out,
                  ["https://comtradeapi.un.org/public/v1/preview/C/A/HS (UN Comtrade; exports to the world as reported "
                   "by each country, annual; " + "; ".join(f"{k} {v}" for k, v in COMTRADE_MACH_HS.items()) + ")"])


PHARMA_COMPANIES = [(78003, "PFE", "USD"), (310158, "MRK", "USD"), (200406, "JNJ", "USD"), (59478, "LLY", "USD"),
                    (1551152, "ABBV", "USD"), (14272, "BMY", "USD"), (318154, "AMGN", "USD"), (882095, "GILD", "USD"),
                    (875320, "VRTX", "USD"), (872589, "REGN", "USD"), (875045, "BIIB", "USD"), (1682852, "MRNA", "USD"),
                    (818686, "TEVA", "USD"), (1792044, "VTRS", "USD"), (901832, "AZN", "USD"), (1114448, "NVS", "USD"),
                    (1395064, "TAK", "JPY"), (1135951, "RDY", "INR"), (353278, "NVO", "DKK")]  # Japan, India, Denmark (20-F)


def sec_pharma():
    """Annual figures of large drug makers, biotechs and generics makers from their Forms 10-K and 20-F (SEC company
    facts), in US dollars (billions), with the same items and tag preferences as ``sec_auto`` (research and development
    included)."""
    return _write("sec_pharma", ["ticker", "year_end", "currency"] + list(AUTO_ITEMS),
                  _sec_table(PHARMA_COMPANIES, AUTO_ITEMS), [_sec_source(AUTO_ITEMS)])


FRED_PHARMA = {"PCU325412325412": "PPI: pharmaceutical preparation manufacturing (June 1981 = 100; BLS)",
               "IPG3254S": "Industrial production: pharmaceutical and medicine manufacturing (2017 = 100; Federal Reserve G.17)",
               "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_pharma():
    return _fred_write("fred_pharma", FRED_PHARMA)


MEDTECH_COMPANIES = [(1613103, "MDT", "USD"), (1800, "ABT", "USD"), (885725, "BSX", "USD"), (310764, "SYK", "USD"),
                     (1035267, "ISRG", "USD"), (1099800, "EW", "USD"), (1932393, "GEHC", "USD"), (10795, "BDX", "USD"),
                     (1136869, "ZBH", "USD"), (10456, "BAX", "USD"), (1093557, "DXCM", "USD"), (1145197, "PODD", "USD"),
                     (943819, "RMD", "USD"), (313616, "DHR", "USD"), (97745, "TMO", "USD"), (1110803, "ILMN", "USD"),
                     (920148, "LH", "USD"), (1022079, "DGX", "USD"), (1478242, "IQV", "USD"), (1090872, "A", "USD"),
                     (313216, "PHG", "EUR"), (1097149, "ALGN", "USD"), (1757898, "STE", "USD"),
                     (1167379, "ALC", "USD")]  # Alcon (Switzerland), Form 20-F


def sec_medtech():
    """Annual figures of device, imaging, diagnostics, tools and contract research companies from their Forms 10-K and
    20-F (SEC company facts), in their reporting currency (billions; Philips in euros), with the same items and tag
    preferences as ``sec_auto``.  Medtronic's fiscal year ends in late April."""
    return _write("sec_medtech", ["ticker", "year_end", "currency"] + list(AUTO_ITEMS),
                  _sec_table(MEDTECH_COMPANIES, AUTO_ITEMS), [_sec_source(AUTO_ITEMS)])


FRED_MEDTECH = {"PCU339112339112": "PPI: surgical and medical instrument manufacturing (June 1985 = 100; BLS)",
                "PCU339113339113": "PPI: surgical appliance and supplies manufacturing (June 1983 = 100; BLS)",
                "IPN3391S": "Industrial production: medical equipment and supplies (2017 = 100, SA; Federal Reserve G.17)",
                "CES3133900001": "All employees: miscellaneous durable goods manufacturing, which includes medical "
                                 "equipment and supplies (thousands, SA; BLS)",
                "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_medtech():
    return _fred_write("fred_medtech", FRED_MEDTECH)


OPENFDA = "https://api.fda.gov/device/"
FDA_DEVICE_COUNTS = {
    "k510_se": ("510k.json", 'decision_description:"Substantially Equivalent"', "decision_date",
                "510(k) decisions found substantially equivalent (cleared)"),
    "k510_all": ("510k.json", "", "decision_date", "all 510(k) decisions (including De Novo and not equivalent)"),
    "denovo": ("510k.json", "k_number:DEN*", "decision_date", "De Novo decisions (numbers beginning DEN)"),
    "pma_orig": ("pma.json", 'supplement_number:"" AND decision_code:APPR', "decision_date",
                 "original premarket approvals (PMA, not supplements) approved"),
    "pma_supp": ("pma.json", "decision_code:APPR AND _exists_:supplement_number", "decision_date",
                 "PMA records approved, originals and supplements"),
    "recall_c1": ("enforcement.json", 'classification:"Class I"', "report_date",
                  "Class I recall enforcement reports (the most serious class)"),
    "recall_all": ("enforcement.json", "", "report_date", "all device recall enforcement reports"),
}


def fda_devices():
    """Counts by year from openFDA's device endpoints (510(k), PMA and enforcement reports), each from a count query on
    the decision or report date, summed by calendar year.  openFDA's data are unvalidated by the FDA (its disclaimer)."""
    import time
    import urllib.parse

    years: dict = {}
    for key, (ep, search, field, _) in FDA_DEVICE_COUNTS.items():
        q = (f"search={urllib.parse.quote(search)}&" if search else "") + f"count={field}"
        res = json.loads(_get(f"{OPENFDA}{ep}?{q}"))["results"]
        time.sleep(0.5)
        for x in res:
            years.setdefault(int(x["time"][:4]), {}).setdefault(key, 0)
            years[int(x["time"][:4])][key] += x["count"]
    rows = [[y] + [years[y].get(k, 0) for k in FDA_DEVICE_COUNTS] for y in sorted(years) if y >= 1976]
    src = [OPENFDA + " (count queries; " + "; ".join(f"{k}: {v[3]}" for k, v in FDA_DEVICE_COUNTS.items()) + ")"]
    return _write("fda_devices", ["year"] + list(FDA_DEVICE_COUNTS), rows, src)


def fda_510k_panels(year: int = 2025):
    """510(k) clearances in one year by review panel (openFDA, advisory committee)."""
    import urllib.parse

    s = urllib.parse.quote(f'decision_description:"Substantially Equivalent" AND decision_date:[{year}0101 TO {year}1231]')
    res = json.loads(_get(f"{OPENFDA}510k.json?search={s}&count=advisory_committee_description.exact"))["results"]
    return _write("fda_510k_panels", ["panel", "count"], [[x["term"], x["count"]] for x in res],
                  [f"{OPENFDA}510k.json (510(k) clearances decided in {year}, by advisory committee)"])


CONSUMER_COMPANIES = [(80424, "PG", "USD"), (217410, "UL", "EUR"), (21665, "CL", "USD"), (55785, "KMB", "USD"),
                      (21076, "CLX", "USD"), (313927, "CHD", "USD"), (1001250, "EL", "USD"), (21344, "KO", "USD"),
                      (77476, "PEP", "USD"), (1103982, "MDLZ", "USD"), (1637459, "KHC", "USD"), (40704, "GIS", "USD"),
                      (47111, "HSY", "USD"), (764180, "MO", "USD"), (1413329, "PM", "USD"), (16918, "STZ", "USD"),
                      (14693, "BF-B", "USD"), (835403, "DEO", "USD"), (1668717, "BUD", "USD"), (1418135, "KDP", "USD"),
                      (23217, "CAG", "USD"), (91419, "SJM", "USD"), (16732, "CPB", "USD"), (865752, "MNST", "USD"),
                      (317540, "COKE", "USD")]
CONSUMER_ITEMS = dict(AUTO_ITEMS, advertising=[("us-gaap", "AdvertisingExpense"), ("us-gaap", "MarketingAndAdvertisingExpense"),
                                               ("us-gaap", "SellingAndMarketingExpense")])


HOME_COMPANIES = [(882184, "DHI", "USD"), (920760, "LEN", "USD"), (822416, "PHM", "USD"), (906163, "NVR", "USD"),
                  (794170, "TOL", "USD"), (795266, "KBH", "USD"), (833079, "MTH", "USD"), (1576940, "CCS", "USD"),
                  (799292, "MHO", "USD"), (1825088, "DFH", "USD"), (1580670, "LGIH", "USD"), (278166, "CVCO", "USD"),
                  (90896, "SKY", "USD"), (1316835, "BLDR", "USD"), (354950, "HD", "USD"), (60667, "LOW", "USD"),
                  (1805284, "RKT", "USD"), (1783398, "UWMC", "USD"), (310522, "FNMA", "USD"), (1026214, "FMCC", "USD"),
                  (1617640, "Z", "USD"), (1563190, "COMP", "USD"), (1801169, "OPEN", "USD"), (1687229, "INVH", "USD"),
                  (1562401, "AMH", "USD"), (1809587, "BEKE", "CNY")]


def sec_homes():
    """Annual figures of homebuilders, manufactured-home makers, a building-products distributor, the home-improvement
    stores, mortgage lenders and the two government-sponsored enterprises, the portals and brokers, and single-family
    landlords, from their Forms 10-K (SEC company facts), with ``sec_fashion``'s items and tags; and KE Holdings, China's
    housing-transaction platform, from its Forms 20-F (in yuan)."""
    return _write("sec_homes", ["ticker", "year_end", "currency"] + list(FASHION_ITEMS),
                  _sec_table(HOME_COMPANIES, FASHION_ITEMS), [_sec_source(FASHION_ITEMS)])


FRED_HOMES = {"CSUSHPINSA": "S&P CoreLogic Case-Shiller U.S. National Home Price Index (Jan 2000 = 100, NSA)",
              "MSPNHSUS": "Median sales price of new houses sold ($, NSA; Census and HUD)",
              "MSPUS": "Median sales price of houses sold, quarterly ($, NSA; Census and HUD)",
              "HOUST": "Housing starts: total (thousands of units, SAAR; Census)",
              "PERMIT": "New private housing units authorized by building permits (thousands, SAAR; Census)",
              "HSN1F": "New one-family houses sold (thousands, SAAR; Census)",
              "MSACSR": "Monthly supply of new houses (months' supply, SA; Census)",
              "MORTGAGE30US": "30-year fixed-rate mortgage average (percent, weekly; Freddie Mac PMMS)",
              "CUSR0000SEHA": "CPI-U: rent of primary residence (1982-84 = 100, SA; BLS)",
              "RHORUSQ156N": "Homeownership rate (percent, quarterly, NSA; Census HVS)",
              "RRVRUSQ156N": "Rental vacancy rate (percent, quarterly, NSA; Census HVS)",
              "HHMSDODNS": "Households and nonprofits: one-to-four-family residential mortgages, liability ($ billion, quarterly; Federal Reserve Z.1)",
              "MEHOINUSA646N": "Median household income ($, annual, current dollars; Census)",
              "DRSFRMACBS": "Delinquency rate on single-family residential mortgages, all commercial banks (percent, quarterly, SA)",
              "WPUIP2311001": "PPI: inputs to residential construction, goods (index, NSA; BLS)",
              "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_homes():
    return _fred_write("fred_homes", FRED_HOMES)


AIR_COMPANIES = [(6201, "AAL", "USD"), (27904, "DAL", "USD"), (100517, "UAL", "USD"), (92380, "LUV", "USD"),
                 (1158463, "JBLU", "USD"), (766421, "ALK", "USD"), (1670076, "ULCC", "USD"), (1498710, "SAVE", "USD"),
                 (1362468, "ALGT", "USD"), (793733, "SKYW", "USD"), (1345105, "CPA", "USD"), (1038683, "RYAAY", "EUR"),
                 (1047716, "LTM", "USD"), (1378789, "AER", "USD"), (1487712, "AL", "USD"), (1597033, "SABR", "USD"),
                 (1172222, "HA", "USD")]


def sec_air():
    """Annual figures of American and other airlines, an aircraft lessor pair and a reservation system, from their Forms
    10-K and 20-F (SEC company facts), in their reporting currency (billions; Ryanair in euros, its fiscal year ending in
    March), with ``sec_fashion``'s items and tags.  Spirit's last filings are under Spirit Aviation Holdings from 2025."""
    return _write("sec_air", ["ticker", "year_end", "currency"] + list(FASHION_ITEMS),
                  _sec_table(AIR_COMPANIES, FASHION_ITEMS), [_sec_source(FASHION_ITEMS)])


FRED_AIR = {"ASM": "Available seat-miles, US air carriers, domestic and international, scheduled passenger flights (thousands, monthly, NSA; BTS)",
            "RPM": "Revenue passenger-miles, US air carriers, domestic and international (thousands, monthly, NSA; BTS)",
            "LOADFACTOR": "Load factor, US air carriers, domestic and international (percent, monthly, NSA; BTS)",
            "ENPLANE": "Enplanements, US air carriers, domestic and international (thousands, monthly, NSA; BTS)",
            "MJFUELUSGULF": "Kerosene-type jet fuel, US Gulf Coast ($ a gallon, monthly; EIA)",
            "CUUR0000SETG01": "CPI-U: airline fares (1982-84 = 100, NSA; BLS)",
            "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
            "CES4348100001": "All employees: air transportation (thousands, SA; BLS)",
            "PCU481111481111": "PPI by industry: scheduled passenger air transportation (Dec 1989 = 100, NSA; BLS)"}


def fred_air():
    return _fred_write("fred_air", FRED_AIR)


DOT_DATA = "https://data.transportation.gov/resource/"
DOT_FARES_SRC = ("US Department of Transportation, Office of the Secretary, Domestic Airline Consumer Airfare Report "
                 "(airlines' ticket data reported to the BTS), {t}, data.transportation.gov dataset {d}")


def _dot_rows(dataset: str, where: str, fields: str) -> list[dict]:
    """Every row of a DOT open-data (Socrata) dataset matching ``where``, paged."""
    import urllib.parse

    out: list = []
    while True:
        q = urllib.parse.urlencode({"$select": fields, "$where": where, "$order": ":id", "$limit": 50000,
                                    "$offset": len(out)})
        page = json.loads(_get(f"{DOT_DATA}{dataset}.json?{q}"))
        out += page
        if len(page) < 50000:
            return out


def dot_hubs():
    """Table 7 of the Consumer Airfare Report, 'Fare Premiums for Select Cities', each airport and quarter from 2024:
    passengers in its markets among the top 1,000 city pairs, the share of them in markets with low-cost service, the
    average fare and the percent fare premium (discount), as fractions."""
    f = "year,quarter,cityname,apt,totalfaredpax,totalperlfmkts,totalavghubfare,totalperprem"
    rows = [[r.get(k, "") for k in f.split(",")] for r in _dot_rows("d6nc-s8v6", "year >= '2024'", f)]
    return _write("dot_hubs", ["year", "quarter", "city", "airport", "passengers", "lcc_share", "fare", "premium"],
                  sorted(rows, key=lambda r: (r[0], r[1], r[3])), [DOT_FARES_SRC.format(t="Table 7", d="d6nc-s8v6")])


def dot_routes():
    """Table 6 of the Consumer Airfare Report (contiguous-state city-pair markets averaging at least 10 passengers a day),
    summed for each city, year and the carrier with the largest share of each of its markets: markets, passengers a day
    (quarters averaged), passengers a day weighted by that carrier's share, and passenger-weighted sums of the fare and
    the distance.  Carrier 'ALL' is the city's total.  Markets are directionless; each counts for both its cities."""
    f = "year,quarter,city1,city2,nsmiles,passengers,fare,carrier_lg,large_ms"
    acc: dict = {}
    for r in _dot_rows("yj5y-b2ir", "year >= '2024'", f):
        p = float(r["passengers"]) / 4  # quarterly averages of passengers a day: four quarters make the year's average
        for city in (r["city1"], r["city2"]):
            for c in (r["carrier_lg"], "ALL"):
                a = acc.setdefault((r["year"], city, c), [0, 0.0, 0.0, 0.0, 0.0])
                a[0] += 1
                a[1] += p
                a[2] += p * float(r["large_ms"]) if c != "ALL" else 0.0
                a[3] += p * float(r["fare"])
                a[4] += p * float(r["nsmiles"])
    rows = [[y, city, c, a[0], round(a[1], 3), round(a[2], 3), round(a[3], 1), round(a[4], 1)]
            for (y, city, c), a in sorted(acc.items())]
    return _write("dot_routes", ["year", "city", "carrier", "markets", "pax_day", "pax_day_x_share", "pax_x_fare",
                                 "pax_x_miles"], rows, [DOT_FARES_SRC.format(t="Table 6", d="yj5y-b2ir")])


GROCERY_COMPANIES = [(104169, "WMT", "USD"), (909832, "COST", "USD"), (56873, "KR", "USD"), (1646972, "ACI", "USD"),
                     (27419, "TGT", "USD"), (29534, "DG", "USD"), (935703, "DLTR", "USD"), (1531152, "BJ", "USD"),
                     (1575515, "SFM", "USD"), (105418, "WMK", "USD"), (50493, "IMKTA", "USD"), (1771515, "GO", "USD"),
                     (726958, "CASY", "USD"), (1177609, "FIVE", "USD"), (1639300, "OLLI", "USD"), (1041803, "PSMT", "USD"),
                     (103595, "VLGEA", "USD"), (1547459, "NGVC", "USD"), (1018724, "AMZN", "USD")]
def _grocery_items() -> dict:
    return dict(FASHION_ITEMS, payables=[("us-gaap", "AccountsPayableCurrent")],
                inventory=[("us-gaap", "InventoryNet"), ("us-gaap", "RetailRelatedInventoryMerchandise")])


def sec_grocery():
    """Annual figures of American grocers, mass merchants, warehouse clubs, dollar stores, convenience and discount chains
    and Amazon, from their Forms 10-K (SEC company facts), in billions of dollars, with ``sec_fashion``'s items and
    accounts payable; most fiscal years end around the end of January (Costco's and PriceSmart's around the end of August)."""
    items = _grocery_items()
    return _write("sec_grocery", ["ticker", "year_end", "currency"] + list(items),
                  _sec_table(GROCERY_COMPANIES, items), [_sec_source(items)])


FRED_GROCERY = {"RSGCS": "Retail sales: grocery stores ($ million a month, SA; Census Bureau)",
                "RSXFS": "Advance retail sales: retail trade and food services excluding motor vehicles ($ million, SA; Census)",
                "ECOMPCTSA": "E-commerce retail sales as a percent of total sales (quarterly, SA; Census Bureau)",
                "CUUR0000SAF11": "CPI-U: food at home (1982-84 = 100, NSA; BLS)",
                "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
                "CES4244500001": "All employees: food and beverage stores (thousands, SA; BLS)",
                "USTRADE": "All employees: retail trade (thousands, SA; BLS)"}


def fred_grocery():
    return _fred_write("fred_grocery", FRED_GROCERY)


REST_COMPANIES = [(63908, "MCD", "USD"), (1041061, "YUM", "USD"), (1618756, "QSR", "USD"), (1286681, "DPZ", "USD"),
                  (1058090, "CMG", "USD"), (829224, "SBUX", "USD"), (940944, "DRI", "USD"), (1636222, "WING", "USD"),
                  (901491, "PZZA", "USD"), (30697, "WEN", "USD"), (807882, "JACK", "USD"), (1620533, "SHAK", "USD"),
                  (1477815, "SG", "USD"), (1639438, "CAVA", "USD"), (1289460, "TXRH", "USD"), (703351, "EAT", "USD"),
                  (49754, "DIN", "USD"), (1508478, "ARCO", "USD"), (1673358, "YUMC", "USD"), (1866581, "BROS", "USD"),
                  (887596, "CAKE", "USD"), (1546417, "BLMN", "USD"), (1067294, "CBRL", "USD"), (1871509, "PTLO", "USD"),
                  (1606366, "LOCO", "USD"), (1789940, "FWRG", "USD"), (1857154, "DNUT", "USD"), (1792789, "DASH", "USD"),
                  (1767582, "LKNCY", "CNY")]


def sec_rest():
    """Annual figures of restaurant franchisors and chains (quick service, coffee, pizza, fast casual and full service),
    two master franchisees (Arcos Dorados and Yum China), China's Luckin Coffee and DoorDash, from their Forms 10-K and
    20-F (SEC company facts), in billions of the reporting currency (dollars; Luckin in yuan), with ``sec_ecom``'s items.
    Darden's fiscal years end in late May, Starbucks's around the end of September, Jack in the Box's around the end of
    September, Cracker Barrel's around the end of July."""
    items = _ecom_items()
    return _write("sec_rest", ["ticker", "year_end", "currency"] + list(items),
                  _sec_table(REST_COMPANIES, items), [_sec_source(items)])


FRED_REST = {"RSFSDP": "Advance retail sales: food services and drinking places ($ million a month, SA; Census Bureau)",
             "MRTSSM7225USN": "Retail sales: restaurants and other eating places ($ million a month, NSA; Census Bureau)",
             "CUUR0000SEFV": "CPI-U: food away from home (1982-84 = 100, NSA; BLS)",
             "CUUR0000SAF11": "CPI-U: food at home (1982-84 = 100, NSA; BLS)",
             "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
             "CES7072200001": "All employees: food services and drinking places (thousands, SA; BLS)",
             "CES7000000003": "Average hourly earnings of all employees: leisure and hospitality ($, SA; BLS)",
             "FEDMINNFRWG": "Federal minimum hourly wage for nonfarm workers ($; Department of Labor)"}


def fred_rest():
    return _fred_write("fred_rest", FRED_REST)


MIDDLE_COMPANIES = [(927653, "MCK", "USD"), (1140859, "COR", "USD"), (721371, "CAH", "USD"), (1000228, "HSIC", "USD"),
                    (75252, "OMI", "USD"), (96021, "SYY", "USD"), (1665918, "USFD", "USD"), (1618673, "PFGC", "USD"),
                    (1020859, "UNFI", "USD"), (1517175, "CHEF", "USD"), (7536, "ARW", "USD"), (8858, "AVT", "USD"),
                    (1177394, "SNX", "USD"), (918965, "SCSC", "USD"), (1402057, "CDW", "USD"), (929008, "WCC", "USD"),
                    (277135, "GWW", "USD"), (815556, "FAST", "USD"), (1003078, "MSM", "USD"), (109563, "AIT", "USD"),
                    (945114, "GIC", "USD"), (40987, "GPC", "USD"), (1856525, "CNM", "USD"), (105016, "WSO", "USD"),
                    (945841, "POOL", "USD"), (1650729, "SITE", "USD"), (1996862, "BG", "USD"), (7084, "ADM", "USD"),
                    (821026, "ANDE", "USD")]


def _middle_items() -> dict:
    return dict(_grocery_items(), receivables=[("us-gaap", "AccountsReceivableNetCurrent"),
                                               ("us-gaap", "ReceivablesNetCurrent")])


def sec_middle():
    """Annual figures of American distributors and wholesalers (drugs, medical and dental supplies, food service,
    electronics and IT, electrical, industrial MRO, auto parts, water, HVAC, pool and landscape supplies) and three
    agricultural traders, from their Forms 10-K (SEC company facts), in billions of dollars, with ``sec_grocery``'s items
    and receivables.  McKesson's fiscal years end in March, Cardinal's, Sysco's and Avnet's around June, Cencora's in
    September; Bunge is Bunge Global SA's filings (from 2023; earlier years as restated in them)."""
    items = _middle_items()
    return _write("sec_middle", ["ticker", "year_end", "currency"] + list(items),
                  _sec_table(MIDDLE_COMPANIES, items), [_sec_source(items)])


FRED_MIDDLE = {"WHLSLRSMSA": "Merchant wholesalers except manufacturers' sales branches: sales ($ million a month, SA; Census Bureau)",
               "I42IMSM144SCEN": "Merchant wholesalers: inventories ($ million, SA; Census Bureau)",
               "WHLSLRIRSA": "Merchant wholesalers: inventories to sales ratio (SA; Census Bureau)",
               "S4242SM144SCEN": "Merchant wholesalers: drugs and druggists' sundries, sales ($ million a month, SA; Census Bureau)",
               "S4244SM144SCEN": "Merchant wholesalers: grocery and related products, sales ($ million a month, SA; Census Bureau)",
               "S4236SM144SCEN": "Merchant wholesalers: electrical and electronic goods, sales ($ million a month, SA; Census Bureau)",
               "S4238SM144SCEN": "Merchant wholesalers: machinery, equipment and supplies, sales ($ million a month, SA; Census Bureau)",
               "USWTRADE": "All employees: wholesale trade (thousands, SA; BLS)",
               "PCU423423": "PPI by industry: merchant wholesalers, durable goods (margins; June 2004 = 100, NSA; BLS)",
               "PCU424424": "PPI by industry: merchant wholesalers, nondurable goods (margins; June 2005 = 100, NSA; BLS)",
               "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_middle():
    return _fred_write("fred_middle", FRED_MIDDLE)


ECOM_COMPANIES = [(1018724, "AMZN", "USD"), (1065088, "EBAY", "USD"), (1370637, "ETSY", "USD"), (1594805, "SHOP", "USD"),
                  (1616707, "W", "USD"), (1766502, "CHWY", "USD"), (1099590, "MELI", "USD"), (1834584, "CPNG", "USD"),
                  (1737806, "PDD", "CNY"), (1549802, "JD", "CNY"), (1577552, "BABA", "CNY"), (1703399, "SE", "USD"),
                  (1529192, "VIPS", "CNY"), (1756708, "JMIA", "USD"), (1835963, "GLBE", "USD"), (1746618, "RVLV", "USD"),
                  (1504776, "WRBY", "USD"), (1653909, "BIRD", "USD"), (1822250, "WISH", "USD"), (1130713, "BYON", "USD"),
                  (1690820, "CVNA", "USD"), (1579091, "CART", "USD"), (1792789, "DASH", "USD"), (1846576, "FIGS", "USD"),
                  (104169, "WMT", "USD")]


def _ecom_items() -> dict:
    return dict(FASHION_ITEMS,
                marketing=[("us-gaap", "SellingAndMarketingExpense"), ("us-gaap", "MarketingExpense"),
                           ("us-gaap", "MarketingAndAdvertisingExpense"), ("us-gaap", "AdvertisingExpense"),
                           ("ifrs-full", "SellingExpense")],
                ocf=[("us-gaap", "NetCashProvidedByUsedInOperatingActivities"),
                     ("ifrs-full", "CashFlowsFromUsedInOperatingActivities")])


def sec_ecom():
    """Annual figures of online retailers and marketplaces in America, China, Latin America, South Korea, Southeast Asia
    and Africa, cross-border and delivery platforms, direct-to-consumer brands and Walmart, from their Forms 10-K and 20-F
    (SEC company facts), in their reporting currency (billions; PDD, JD, Alibaba and Vipshop in yuan), with
    ``sec_fashion``'s items, selling and marketing expense and cash from operations.  Wish is ContextLogic's filings."""
    items = _ecom_items()
    return _write("sec_ecom", ["ticker", "year_end", "currency"] + list(items),
                  _sec_table(ECOM_COMPANIES, items), [_sec_source(items)])


FRED_ECOM = {"ECOMSA": "E-commerce retail sales ($ million a quarter, SA; Census Bureau)",
             "ECOMPCTSA": "E-commerce retail sales as a percent of total sales (quarterly, SA; Census Bureau)",
             "ECOMNSA": "E-commerce retail sales ($ million a quarter, NSA; Census Bureau)",
             "MRTSSM4541USS": "Retail sales: electronic shopping and mail-order houses ($ million a month, SA; Census Bureau)",
             "CES4349300001": "All employees: warehousing and storage (thousands, SA; BLS)",
             "CES4349200001": "All employees: couriers and messengers (thousands, SA; BLS)",
             "RSXFS": "Advance retail sales: retail trade and food services excluding motor vehicles ($ million, SA; Census)"}


def fred_ecom():
    return _fred_write("fred_ecom", FRED_ECOM)


TEL_COMPANIES = [(732712, "VZ", "USD"), (732717, "T", "USD"), (1283699, "TMUS", "USD"), (1166691, "CMCSA", "USD"),
                 (1091667, "CHTR", "USD"), (1053507, "AMT", "USD"), (1051470, "CCI", "USD"), (1034054, "SBAC", "USD"),
                 (18926, "LUMN", "USD"), (20520, "FYBR", "USD"), (1051512, "TDS", "USD"), (821130, "USM", "USD"),
                 (1415404, "SATS", "USD"), (1632127, "CABO", "USD"), (1570585, "LBTYA", "USD"), (912958, "TIGO", "USD"),
                 (839923, "VOD", "EUR"), (814052, "TEF", "EUR"), (1129137, "AMX", "MXN"), (1132924, "CHT", "TWD"),
                 (1015650, "SKM", "KRW"), (892450, "KT", "KRW"), (868675, "TU", "CAD"), (718940, "BCE", "CAD"),
                 (733099, "RCI", "CAD"), (717826, "ERIC", "SEK"), (924613, "NOK", "EUR"), (1418819, "IRDM", "USD"),
                 (797721, "VSAT", "USD"), (1780312, "ASTS", "USD"), (1366868, "GSAT", "USD"), (1652044, "GOOGL", "USD"),
                 (1326801, "META", "USD"), (1065280, "NFLX", "USD")]


def sec_tel():
    """Annual figures of American and foreign telecom operators, cable companies, tower companies, equipment makers,
    satellite operators and three companies whose services run over the networks (Alphabet, Meta, Netflix), from their
    Forms 10-K, 20-F and 40-F (SEC company facts), in their reporting currency (billions), with ``sec_fashion``'s items."""
    return _write("sec_tel", ["ticker", "year_end", "currency"] + list(FASHION_ITEMS),
                  _sec_table(TEL_COMPANIES, FASHION_ITEMS), [_sec_source(FASHION_ITEMS)])


FRED_TEL = {"CUUR0000SEED": "CPI-U: telephone services (December 1997 = 100, NSA; BLS)",
            "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
            "CES5051700001": "All employees: telecommunications (thousands, SA; BLS)",
            "PCU517311517311": "PPI by industry: wired telecommunications carriers (NSA; BLS)",
            "PCU517210517210": "PPI by industry: wireless telecommunications carriers (June 1999 = 100, NSA; BLS; ends 2017)"}


def fred_tel():
    return _fred_write("fred_tel", FRED_TEL)


FREIGHT_COMPANIES = [(100885, "UNP", "USD"), (934612, "BNSF", "USD"), (277948, "CSX", "USD"), (702165, "NSC", "USD"),
                     (16868, "CNI", "CAD"), (16875, "CP", "CAD"), (1090727, "UPS", "USD"), (1048911, "FDX", "USD"),
                     (728535, "JBHT", "USD"), (1492691, "KNX", "USD"), (878927, "ODFL", "USD"), (1177702, "SAIA", "USD"),
                     (1166003, "XPO", "USD"), (1692063, "SNDR", "USD"), (793074, "WERN", "USD"), (1929561, "RXO", "USD"),
                     (853816, "LSTR", "USD"), (894405, "ARCB", "USD"), (1852244, "GXO", "USD"), (940942, "HUBG", "USD"),
                     (799233, "HTLD", "USD"), (1588823, "TFII", "USD"), (716006, "YELL", "USD"), (1677250, "ZTO", "CNY"),
                     (799167, "MRTN", "USD"), (1828108, "AUR", "USD")]


def sec_freight():
    """Annual figures of America's and Canada's freight railways (BNSF Railway's parent files its own 10-K), the parcel
    integrators, truckload, less-than-truckload and intermodal carriers, brokers, a contract-logistics firm, China's
    largest express firm and a driverless-truck developer, from their Forms 10-K, 40-F and 20-F (SEC company facts), in
    their reporting currency (billions; CN and CPKC in Canadian dollars, ZTO in yuan), with ``sec_fashion``'s items."""
    rows = _sec_table(FREIGHT_COMPANIES, FASHION_ITEMS)
    # BNSF tags only its related-party revenue as Revenues: take revenue as operating expenses plus operating income
    bnsf = _sec_table([(934612, "BNSF", "USD")], {"opex": [("us-gaap", "OperatingExpenses")],
                                                  "opinc": [("us-gaap", "OperatingIncomeLoss")]})
    fix = {r[1]: r[3] + r[4] for r in bnsf if r[3] is not None and r[4] is not None}
    k = 3 + list(FASHION_ITEMS).index("revenue")
    for r in rows:
        if r[0] == "BNSF":
            r[k] = fix.get(r[1])
    return _write("sec_freight", ["ticker", "year_end", "currency"] + list(FASHION_ITEMS), rows,
                  [_sec_source(FASHION_ITEMS) + "; BNSF's revenue is its operating expenses plus operating income"])


FRED_FREIGHT = {"RAILFRTCARLOADSD11": "Rail freight carloads (monthly, SA; BTS)",
                "RAILFRTINTERMODALD11": "Rail freight intermodal traffic, containers and trailers (monthly, SA; BTS)",
                "TRUCKD11": "Truck tonnage index (2015 = 100, SA; American Trucking Associations via BTS)",
                "FRGSHPUSM649NCIS": "Cass Freight Index: shipments (January 1990 = 1, NSA; Cass Information Systems)",
                "FRGEXPUSM649NCIS": "Cass Freight Index: expenditures (January 1990 = 1, NSA; Cass Information Systems)",
                "TSIFRGHT": "Transportation Services Index: freight (2000 = 100, SA; BTS)",
                "PCU484121484121": "PPI by industry: general freight trucking, long-distance truckload (Dec 2003 = 100, NSA; BLS)",
                "PCU484122484122": "PPI by industry: general freight trucking, long-distance less than truckload (Dec 2003 = 100, NSA; BLS)",
                "PCU482111482111": "PPI by industry: line-haul railroads (Dec 1996 = 100, NSA; BLS)",
                "PCU492110492110": "PPI by industry: couriers and express delivery services (Dec 2003 = 100, NSA; BLS)",
                "CES4348400001": "All employees: truck transportation (thousands, SA; BLS)",
                "CES4348200001": "All employees: rail transportation (thousands, SA; BLS)",
                "CES4349200001": "All employees: couriers and messengers (thousands, SA; BLS)",
                "GASDESW": "US No 2 diesel retail price ($ a gallon, weekly; EIA)",
                "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
                "ECOMSA": "E-commerce retail sales ($ million a quarter, SA; Census Bureau)"}


def fred_freight():
    return _fred_write("fred_freight", FRED_FREIGHT)


SHIP_COMPANIES = [(1654126, "ZIM", "USD"), (3453, "MATX", "USD"), (56047, "KEX", "USD"), (913290, "FRO", "USD"),
                  (1386716, "SBLK", "USD"), (1369241, "DAC", "USD"), (1430725, "GSL", "USD"), (1503584, "CMRE", "USD"),
                  (1483934, "STNG", "USD"), (1679049, "INSW", "USD"), (1326200, "GNK", "USD"), (1419945, "TNK", "USD"),
                  (1331284, "DHT", "USD"), (1772253, "FLNG", "USD"), (746515, "EXPD", "USD"), (1043277, "CHRW", "USD"),
                  (1604481, "CMBT", "USD"), (1000177, "NAT", "USD"), (1655891, "TRMD", "USD"), (1289877, "SFL", "USD"),
                  (1318885, "DSX", "USD"), (1415921, "NMM", "USD")]


def sec_ship():
    """Annual figures of container lines, shipowners (containerships let to the lines, crude and product tankers, dry
    bulk carriers, gas carriers), a barge operator and two freight forwarders, from their Forms 10-K and 20-F (SEC company
    facts), in US dollars (billions), with ``sec_fashion``'s items and tags (IFRS first, then US GAAP)."""
    return _write("sec_ship", ["ticker", "year_end", "currency"] + list(FASHION_ITEMS),
                  _sec_table(SHIP_COMPANIES, FASHION_ITEMS), [_sec_source(FASHION_ITEMS)])


FRED_SHIP = {"PCU483111483111": "PPI by industry: deep sea freight transportation (June 1988 = 100, NSA; BLS)",
             "PCU483483": "PPI by industry: water transportation (Dec 2003 = 100, NSA; BLS)",
             "MCOILBRENTEU": "Brent crude oil, Europe ($ a barrel, monthly average; EIA)",
             "BOPTIMP": "US imports of goods, balance of payments basis ($ million, monthly, SA; Census Bureau and BEA)",
             "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_ship():
    return _fred_write("fred_ship", FRED_SHIP)


PORTWATCH = ("https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0/"
             "query")
CHOKEPOINTS = {"chokepoint1": "Suez Canal", "chokepoint2": "Panama Canal", "chokepoint4": "Bab el-Mandeb Strait",
               "chokepoint5": "Malacca Strait", "chokepoint6": "Strait of Hormuz", "chokepoint7": "Cape of Good Hope"}


def imf_portwatch():
    """IMF PortWatch's daily transit calls through six chokepoints (from AIS ship positions), averaged by month: all ships,
    container ships and tankers, and their capacity (deadweight tonnes); and every day for the Suez Canal from 10 March to
    10 April 2021, the week the Ever Given blocked it."""
    import urllib.parse

    out = []
    for pid, name in CHOKEPOINTS.items():
        rows, off = [], 0
        while True:
            q = urllib.parse.urlencode({"where": f"portid='{pid}'", "outFields": "date,n_total,n_container,n_tanker,capacity",
                                        "orderByFields": "date", "resultOffset": off, "resultRecordCount": 2000, "f": "json"})
            d = json.loads(_get(PORTWATCH + "?" + q))
            feats = d.get("features", [])
            rows += [f["attributes"] for f in feats]
            if len(feats) < 2000:
                break
            off += 2000
        by: dict = {}
        for r in rows:
            day = str(r["date"])[:10]
            by.setdefault(day[:7], []).append(r)
            if pid == "chokepoint1" and "2021-03-10" <= day <= "2021-04-10":
                for k in ("n_total", "n_container", "n_tanker"):
                    out.append([name, day, k, r[k]])
        for mth, rs in sorted(by.items()):
            for k in ("n_total", "n_container", "n_tanker", "capacity"):
                v = [r[k] for r in rs if r[k] is not None]
                if v:
                    out.append([name, mth, k + "_mean", round(sum(v) / len(v), 3)])
            out.append([name, mth, "days", len(rs)])
    return _write("imf_portwatch", ["chokepoint", "period", "measure", "value"], out,
                  ["https://portwatch.imf.org (IMF PortWatch, Daily Chokepoint Transit Calls; ArcGIS service "
                   "Daily_Chokepoints_Data; monthly means of daily values, daily values for the Suez Canal 10 March-10 April "
                   "2021; capacity in deadweight tonnes; estimates from AIS data)"])


def wb_ports():
    """Container port traffic (TEU: 20-foot equivalent units) for the world and selected countries, World Development
    Indicators IS.SHP.GOOD.TU (Lloyd's List Intelligence via the World Bank)."""
    url = ("https://api.worldbank.org/v2/country/WLD;CHN;USA;SGP;KOR;MYS;NLD;ARE;DEU;JPN;VNM;IND;BEL;ESP;GBR;EGY/indicator/"
           "IS.SHP.GOOD.TU?format=json&per_page=2000&date=2000:2025")
    d = json.loads(_get(url))
    out = [[r["country"]["value"], int(r["date"]), r["value"]] for r in d[1] if r["value"] is not None]
    return _write("wb_ports", ["country", "year", "teu"], sorted(out),
                  ["https://api.worldbank.org (World Development Indicators: IS.SHP.GOOD.TU, container port traffic, TEU)"])


PROPERTY_COMPANIES = [(1045609, "PLD", "USD"), (1571283, "REXR", "USD"), (49600, "EGP", "USD"), (1053507, "AMT", "USD"),
                      (1051470, "CCI", "USD"), (1034054, "SBAC", "USD"), (1101239, "EQIX", "USD"), (1297996, "DLR", "USD"),
                      (1063761, "SPG", "USD"), (726728, "O", "USD"), (879101, "KIM", "USD"), (910606, "REG", "USD"),
                      (912242, "MAC", "USD"), (34903, "FRT", "USD"), (1037540, "BXP", "USD"), (899689, "VNO", "USD"),
                      (1040971, "SLG", "USD"), (1025996, "KRC", "USD"), (1482512, "HPP", "USD"), (1364250, "DEI", "USD"),
                      (1035443, "ARE", "USD"), (915912, "AVB", "USD"), (906107, "EQR", "USD"), (912595, "MAA", "USD"),
                      (1393311, "PSA", "USD"), (1289490, "EXR", "USD"), (766704, "WELL", "USD"), (740260, "VTR", "USD"),
                      (1393818, "BX", "USD"), (1138118, "CBRE", "USD"), (1037976, "JLL", "USD"), (1628369, "CWK", "USD"),
                      (1465128, "STWD", "USD"), (1813756, "WE", "USD")]
PROPERTY_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                              ("us-gaap", "RealEstateRevenueNet"), ("us-gaap", "OperatingLeaseLeaseIncome")],
                  "operating_income": [("us-gaap", "OperatingIncomeLoss")],
                  "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")],
                  "interest": [("us-gaap", "InterestExpense"), ("us-gaap", "InterestExpenseNonoperating"),
                               ("us-gaap", "InterestExpenseDebt"), ("us-gaap", "InterestExpenseOperating")],
                  "depreciation": [("us-gaap", "DepreciationDepletionAndAmortization"), ("us-gaap", "DepreciationAndAmortization"),
                                   ("us-gaap", "DepreciationAmortizationAndAccretionNet")],
                  "impairment": [("us-gaap", "ImpairmentOfRealEstate"), ("us-gaap", "AssetImpairmentCharges")],
                  "real_estate": [("us-gaap", "RealEstateInvestmentPropertyNet")],
                  "assets": [("us-gaap", "Assets")]}


def sec_property():
    """Annual figures of property companies (logistics, towers, data centres, malls and shopping centres, net lease,
    offices, life-science campuses, flats, self-storage, senior housing), an alternative-asset manager, the services firms,
    a property lender and WeWork, from their Forms 10-K (SEC company facts), in US dollars (billions): revenue, operating
    income, net income, interest expense, depreciation, impairments, net real estate and assets.  REITs' revenue is
    mostly rent; interest and depreciation are tagged differently by different companies, so the first tag present wins."""
    return _write("sec_property", ["ticker", "year_end", "currency"] + list(PROPERTY_ITEMS),
                  _sec_table(PROPERTY_COMPANIES, PROPERTY_ITEMS), [_sec_source(PROPERTY_ITEMS)])


FRED_PROPERTY = {"BOGZ1FL075035503Q": "Commercial real estate price index, level (quarterly; Federal Reserve Z.1, Financial Accounts of the United States)",
                 "CREACBM027NBOG": "Commercial real estate loans, all commercial banks ($ billion, monthly, NSA; Federal Reserve H.8)",
                 "DRCRELEXFACBS": "Delinquency rate on commercial real estate loans excluding farmland, all commercial banks (percent, quarterly, SA; Federal Reserve)",
                 "GS10": "10-year Treasury constant maturity rate (percent, monthly average; Federal Reserve H.15)",
                 "BAA": "Moody's seasoned Baa corporate bond yield (percent, monthly average; via FRED)",
                 "TLOFCONS": "Construction spending: office, including data centres ($ million, SAAR; Census Bureau)",
                 "TLCOMCONS": "Construction spending: commercial, including warehouses and shops ($ million, SAAR; Census Bureau)",
                 "ECOMPCTSA": "E-commerce retail sales as a percent of total retail sales (quarterly, SA; Census Bureau)",
                 "PCU531120531120": "PPI by industry: lessors of nonresidential buildings (Dec 1995 = 100, NSA; BLS)",
                 "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_property():
    return _fred_write("fred_property", FRED_PROPERTY)


CONSTRUCTION_COMPANIES = [(1124198, "FLR", "USD"), (52988, "J", "USD"), (868857, "ACM", "USD"), (1050915, "PWR", "USD"),
                          (105634, "EME", "USD"), (15615, "MTZ", "USD"), (861459, "GVA", "USD"), (77543, "TPC", "USD"),
                          (67215, "DY", "USD"), (1035983, "FIX", "USD"), (874238, "STRL", "USD"), (1357615, "KBR", "USD"),
                          (1361538, "PRIM", "USD"), (700923, "MYRG", "USD"), (100591, "AGX", "USD"),
                          (1796209, "APG", "USD"), (831641, "TTEK", "USD"), (1718227, "ROAD", "USD"),
                          (1396009, "VMC", "USD"), (916076, "MLM", "USD"), (849395, "CRH", "USD"), (918646, "EXP", "USD"),
                          (1364479, "HRI", "USD"), (1468522, "FER", "EUR")]


def sec_construction():
    """Annual figures of contractors, engineering firms, building-materials companies, an equipment renter and a
    concession owner (Ferrovial, in euros) from their Forms 10-K and 20-F (SEC company facts), with ``sec_fashion``'s
    items and tags."""
    return _write("sec_construction", ["ticker", "year_end", "currency"] + list(FASHION_ITEMS),
                  _sec_table(CONSTRUCTION_COMPANIES, FASHION_ITEMS), [_sec_source(FASHION_ITEMS)])


FRED_CONSTRUCTION = {"TTLCONS": "Total construction spending ($ million, SAAR; Census, value put in place)",
                     "TLRESCONS": "Construction spending: residential ($ million, SAAR; Census)",
                     "TLNRESCONS": "Construction spending: nonresidential ($ million, SAAR; Census)",
                     "TLPBLCONS": "Construction spending: public ($ million, SAAR; Census)",
                     "PRMFGCONS": "Construction spending: private manufacturing ($ million, SAAR; Census)",
                     "TLHWYCONS": "Construction spending: highway and street ($ million, SAAR; Census)",
                     "TLPWRCONS": "Construction spending: power ($ million, SAAR; Census)",
                     "TLCOMCONS": "Construction spending: commercial ($ million, SAAR; Census)",
                     "TLOFCONS": "Construction spending: office ($ million, SAAR; Census)",
                     "USCONS": "All employees: construction (thousands, SA; BLS)",
                     "MANEMP": "All employees: manufacturing (thousands, SA; BLS)",
                     "PAYEMS": "All employees: total nonfarm (thousands, SA; BLS)",
                     "AWHAECON": "Average weekly hours of all employees: construction (SA; BLS)",
                     "WPUSI012011": "PPI: inputs to construction industries, materials and components (1982 = 100, NSA; BLS)",
                     "PCU236221236221": "PPI: new warehouse building construction (Dec 2004 = 100, NSA; BLS)",
                     "WPU081": "PPI: lumber (1982 = 100, NSA; BLS)",
                     "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_construction():
    return _fred_write("fred_construction", FRED_CONSTRUCTION)


def bea_long():
    """Real value added (chain-type quantity index) and its price index for construction, manufacturing and all
    industries, 1947-2025: BEA's historical tables (1947-1997) linked at 1997 to its current release (1997-2025, 2017 =
    100)."""
    import openpyxl

    z = zipfile.ZipFile(io.BytesIO(_get(BEA + "iTables%20Static%20Files/AllTablesHist.zip")))
    old = openpyxl.load_workbook(io.BytesIO(z.read("GDPbyInd_VA_1947-1997.xlsx")), read_only=True)
    new = openpyxl.load_workbook(io.BytesIO(_get(BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx")), read_only=True)
    names = {"construction": "Construction", "manufacturing": "Manufacturing", "all": "Gross domestic product"}
    out = []
    for measure, osheet, nsheet in (("quantity", "ChainQtyIndexes", "TVA103-A"), ("price", "ChainPriceIndexes", "TVA104-A")):
        def series(ws, first_col):
            rows = list(ws.iter_rows(values_only=True))
            hdr = [r for r in rows if r and r[0] == "Line"][0]
            years = [int(y) for y in hdr[first_col:] if y]
            got = {}
            for r in rows:
                if r and r[1]:
                    nm = str(r[1]).strip()
                    for k, target in names.items():
                        if nm.startswith(target) and k not in got:
                            got[k] = {y: v for y, v in zip(years, r[first_col:first_col + len(years)])
                                      if isinstance(v, (int, float))}
            return got
        o, n = series(old[osheet], 2), series(new[nsheet], 3)
        for k in names:
            link = n[k][1997] / o[k][1997]
            for y in range(1947, 2026):
                v = n[k].get(y) if y >= 1997 else (o[k][y] * link if y in o[k] else None)
                out.append([measure, k, y, round(v, 4) if v is not None else None])
    return _write("bea_long", ["measure", "industry", "year", "index_2017"], out,
                  [BEA + "iTables%20Static%20Files/AllTablesHist.zip (GDPbyInd_VA_1947-1997: ChainQtyIndexes, "
                         "ChainPriceIndexes)", BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx (TVA103-A, TVA104-A, 2017=100)"])


FASHION_COMPANIES = [(320187, "NKE", "USD"), (1397187, "LULU", "USD"), (103379, "VFC", "USD"), (78239, "PVH", "USD"),
                     (1037038, "RL", "USD"), (1116132, "TPR", "USD"), (1530721, "CPRI", "USD"), (94845, "LEVI", "USD"),
                     (39911, "GAP", "USD"), (109198, "TJX", "USD"), (745732, "ROST", "USD"), (1579298, "BURL", "USD"),
                     (1336917, "UAA", "USD"), (910521, "DECK", "USD"), (1050797, "COLM", "USD"), (1018840, "ANF", "USD"),
                     (919012, "AEO", "USD"), (912615, "URBN", "USD"), (832988, "SIG", "USD"), (1858985, "ONON", "CHF"),
                     (1977102, "BIRK", "EUR"), (794367, "M", "USD"), (885639, "KSS", "USD")]


FASHION_ITEMS = dict(AUTO_ITEMS,
                     revenue=AUTO_ITEMS["revenue"] + [("ifrs-full", "RevenueFromContractsWithCustomers"),
                                                      ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax")],
                     cost=AUTO_ITEMS["cost"] + [("us-gaap", "CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization")])


def sec_fashion():
    """Annual figures of apparel, footwear, luxury and off-price companies from their Forms 10-K and 20-F (SEC company
    facts), in their reporting currency (billions; On in Swiss francs, Birkenstock in euros), with ``sec_auto``'s items and three
    more tags (On and Birkenstock tag revenue from contracts; TJX tags its sales including assessed taxes; Capri and
    Abercrombie tag the cost of goods excluding depreciation).
    Most of these companies' fiscal years end around the end of January or early February of the next calendar year."""
    return _write("sec_fashion", ["ticker", "year_end", "currency"] + list(FASHION_ITEMS),
                  _sec_table(FASHION_COMPANIES, FASHION_ITEMS), [_sec_source(FASHION_ITEMS)])


FRED_FASHION = {"CPIAPPNS": "CPI-U: apparel (1982-84 = 100, NSA; BLS)",
                "CES3231500001": "All employees: apparel manufacturing (thousands, SA; BLS)",
                "IPG315S": "Industrial production: apparel and leather goods (2017 = 100, SA; Federal Reserve G.17)",
                "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
                "EXUSEU": "US dollars to one euro (monthly average of noon buying rates in New York; Federal Reserve H.10)",
                "EXSZUS": "Swiss francs to one US dollar (monthly average of noon buying rates in New York; Federal Reserve H.10)"}


def fred_fashion():
    return _fred_write("fred_fashion", FRED_FASHION)


COMTRADE_APPAREL_REPORTERS = {156: "China", 50: "Bangladesh", 704: "Vietnam", 699: "India", 792: "Turkey", 380: "Italy",
                              116: "Cambodia"}
COMTRADE_APPAREL_HS = {"61": "articles of apparel, knitted or crocheted", "62": "articles of apparel, not knitted or crocheted"}


def comtrade_apparel(years=range(2010, 2026)):
    """Exports of clothing (HS chapters 61 and 62) to the world by seven large exporters, as each reported them to UN
    Comtrade (annual; US dollars; UN Comtrade's public preview API).  Bangladesh reports late and with gaps."""
    import time

    out = []
    for y in years:
        url = ("https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode={}&period={}&partnerCode=0&cmdCode={}"
               "&flowCode=X").format(",".join(str(k) for k in COMTRADE_APPAREL_REPORTERS), y, ",".join(COMTRADE_APPAREL_HS))
        j = json.loads(_get(url))
        for r in j.get("data", []):
            if r.get("customsCode") != "C00" or r.get("motCode") != 0 or r.get("partner2Code") != 0:
                continue
            out.append([y, r["cmdCode"], COMTRADE_APPAREL_REPORTERS[r["reporterCode"]], round(r["primaryValue"] / 1e9, 4)])
        time.sleep(1.5)
    out.sort(key=lambda r: (r[0], r[1], r[2]))
    return _write("comtrade_apparel", ["year", "hs", "reporter", "exports_usd_bn"], out,
                  ["https://comtradeapi.un.org/public/v1/preview/C/A/HS (UN Comtrade; exports to the world as reported "
                   "by each country, annual; " + "; ".join(f"HS {k}: {v}" for k, v in COMTRADE_APPAREL_HS.items()) + ")"])


FRED_CONSUMER = {"CUUR0000SAG1": "CPI-U: personal care (1982-84 = 100, NSA; BLS)",
                 "CUUR0000SEGA": "CPI-U: tobacco and smoking products (1982-84 = 100, NSA; BLS)",
                 "CUUR0000SAF11": "CPI-U: food at home (1982-84 = 100, NSA; BLS)",
                 "PCU32563256": "PPI: soap, cleaning compound and toilet preparation manufacturing (Dec 1984 = 100; BLS)",
                 "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_consumer():
    return _fred_write("fred_consumer", FRED_CONSUMER)


def sec_consumer():
    """Annual figures of household, personal-care, food, drink and tobacco makers from their Forms 10-K and 20-F (SEC
    company facts), in their reporting currency (billions; Unilever in euros), with ``sec_auto``'s items and tag
    preferences and advertising (AdvertisingExpense, else MarketingAndAdvertisingExpense, else SellingAndMarketingExpense).
    Procter & Gamble's fiscal year ends in June, Clorox's in June, General Mills' in May, Constellation's in February,
    Brown-Forman's in April, Diageo's in June, Conagra's in May, Smucker's in April, Campbell's in July or August."""
    return _write("sec_consumer", ["ticker", "year_end", "currency"] + list(CONSUMER_ITEMS),
                  _sec_table(CONSUMER_COMPANIES, CONSUMER_ITEMS), [_sec_source(CONSUMER_ITEMS)])


FRED_AERO = {"ANAPNO": "New orders: nondefense aircraft and parts ($ million a month, SA; Census M3)",
             "ANAPVS": "Shipments: nondefense aircraft and parts ($ million a month, SA; Census M3)",
             "ADAPNO": "New orders: defense aircraft and parts ($ million a month, SA; Census M3)",
             "ADAPVS": "Shipments: defense aircraft and parts ($ million a month, SA; Census M3)",
             "IPG3364S": "Industrial production: aerospace products and parts (2017 = 100; Federal Reserve G.17)",
             "PCU336411336411": "PPI: aircraft manufacturing (Dec 1985 = 100; BLS)",
             "FDEFX": "Federal government: national defense consumption expenditures and gross investment ($ billion, "
                      "SAAR; BEA)",
             "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_aero():
    """Monthly series for Part 18 (via FRED): orders and shipments of civil and defence aircraft since 1992, aerospace
    output since 1972, aircraft producer prices since 1985, and America's defence spending since 1947."""
    return _fred_write("fred_aero", FRED_AERO)


SIPRI = "https://www.sipri.org/sites/default/files/SIPRI-Milex-data-1949-2025_v1.2.xlsx"


def sipri_milex():
    """SIPRI's military expenditure by country, 1949-2025: constant (2024) US$ million, and share of GDP (sheets of the
    SIPRI Military Expenditure Database, release of April 2026, v1.2)."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(SIPRI)), read_only=True, data_only=True)
    out = []
    for sheet, measure in (("Constant (2024) US$", "usd2024_m"), ("Share of GDP", "share_gdp")):
        ws = wb[sheet]
        years = None
        for r in ws.iter_rows(values_only=True):
            if r and r[0] == "Country":
                years = r
                continue
            if years is None or not r or not r[0] or not isinstance(r[0], str):
                continue
            for y, v in zip(years, r):
                if isinstance(y, int) and isinstance(v, (int, float)):
                    out.append([measure, r[0].strip(), y, round(float(v), 6)])
    ws = wb["Regional totals"]
    years = None
    for r in ws.iter_rows(values_only=True):
        if r and r[0] == "Region":
            years = r
            continue
        if years is not None and r and isinstance(r[0], str) and r[0].strip() == "World":
            for y, v in zip(years, r):
                if isinstance(y, int) and isinstance(v, (int, float)):
                    out.append(["usd2024_m", "World", y, round(float(v) * 1000, 3)])
            break
    return _write("sipri_milex", ["measure", "country", "year", "value"], out,
                  [SIPRI + " (SIPRI Military Expenditure Database; constant 2024 US$ m and share of GDP; SIPRI "
                   "estimates included as published)"])


TRAVEL_COMPANIES = [(1048286, "MAR", "USD"), (1585689, "HLT", "USD"), (1468174, "H", "USD"), (858446, "IHG", "USD"),
                    (1722684, "WH", "USD"), (1046311, "CHH", "USD"), (1483994, "HTHT", "CNY"), (1853717, "ATAT", "CNY"),
                    (1070750, "HST", "USD"), (1617406, "PK", "USD"), (1418121, "APLE", "USD"), (1040829, "RHP", "USD"),
                    (1075531, "BKNG", "USD"), (1324424, "EXPE", "USD"), (1559720, "ABNB", "USD"), (1526520, "TRIP", "USD"),
                    (1269238, "TCOM", "CNY"), (1495153, "MMYT", "USD"), (815097, "CCL", "USD"), (884887, "RCL", "USD"),
                    (1513761, "NCLH", "USD"), (1300514, "LVS", "USD"), (1174922, "WYNN", "USD"), (789570, "MGM", "USD"),
                    (1590895, "CZR", "USD"), (1883685, "DKNG", "USD"), (1635327, "FLUT", "USD"), (1564902, "PRKS", "USD"),
                    (1999001, "FUN", "USD"), (1524358, "VAC", "USD"), (1674168, "HGV", "USD"), (1597033, "SABR", "USD")]


def _travel_items() -> dict:
    return dict(_ecom_items(),
                profit=AUTO_ITEMS["profit"] + [("us-gaap", "NetIncomeLossAvailableToCommonStockholdersBasic")],
                debt=[("us-gaap", "LongTermDebt"), ("us-gaap", "LongTermDebtNoncurrent"),
                      ("us-gaap", "LongTermDebtAndCapitalLeaseObligations"), ("ifrs-full", "NoncurrentPortionOfNoncurrentLoansReceived")],
                depreciation=[("us-gaap", "DepreciationDepletionAndAmortization"), ("us-gaap", "DepreciationAndAmortization"),
                              ("us-gaap", "DepreciationAmortizationAndAccretionNet"),
                              ("ifrs-full", "DepreciationAndAmortisationExpense")])


def sec_travel():
    """Annual figures of hotel brands (asset-light and Chinese), hotel REITs, online travel agents and Sabre, cruise lines,
    casino companies and online betting, theme parks and timeshare companies, from their Forms 10-K and 20-F (SEC company
    facts), in billions of the reporting currency (H World, Atour and Trip.com in yuan; IHG and MakeMyTrip report in
    dollars under IFRS), with ``sec_ecom``'s items, long-term debt and depreciation (Booking tags its profit only as net income
    available to common stockholders).  MakeMyTrip's years end in March,
    Carnival's in November; Flutter has filed Forms 10-K since 2024 and the new Six Flags since 2024."""
    items = _travel_items()
    return _write("sec_travel", ["ticker", "year_end", "currency"] + list(items),
                  _sec_table(TRAVEL_COMPANIES, items), [_sec_source(items)])


FRED_TRAVEL = {"CUUR0000SEHB": "CPI-U: lodging away from home (December 1997 = 100, NSA; BLS)",
               "CUUR0000SETG01": "CPI-U: airline fares (1982-84 = 100, NSA; BLS)",
               "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
               "PCU721110721110": "PPI: hotels and motels, except casino hotels (December 2003 = 100, NSA; BLS)",
               "CES7072100001": "All employees: accommodation (thousands, SA; BLS)",
               "CES7071300001": "All employees: amusements, gambling and recreation (thousands, SA; BLS)",
               "ENPLANE": "Enplanements: domestic and international, US airlines (thousands, NSA; BTS)",
               "LOADFACTOR": "Load factor: domestic and international, US airlines (percent, NSA; BTS)",
               "EXCHUS": "Chinese yuan to one US dollar (monthly average; Federal Reserve H.10)"}


def fred_travel():
    return _fred_write("fred_travel", FRED_TRAVEL)


SOFT_COMPANIES = [(789019, "MSFT", "USD"), (1341439, "ORCL", "USD"), (1108524, "CRM", "USD"), (796343, "ADBE", "USD"),
                  (1373715, "NOW", "USD"), (1327811, "WDAY", "USD"), (896878, "INTU", "USD"), (1640147, "SNOW", "USD"),
                  (1650372, "TEAM", "USD"), (1327567, "PANW", "USD"), (1535527, "CRWD", "USD"), (1561550, "DDOG", "USD"),
                  (1441816, "MDB", "USD"), (1713683, "ZS", "USD"), (1404655, "HUBS", "USD"), (1261333, "DOCU", "USD"),
                  (1585521, "ZM", "USD"), (1660134, "OKTA", "USD"), (1447669, "TWLO", "USD"), (1544522, "FRSH", "USD"),
                  (769397, "ADSK", "USD"), (813672, "CDNS", "USD"), (883241, "SNPS", "USD"), (1393052, "VEEV", "USD"),
                  (860731, "TYL", "USD"), (1321655, "PLTR", "USD"), (1477333, "NET", "USD"), (1653482, "GTLB", "USD"),
                  (1000184, "SAP", "EUR"), (1773383, "DT", "USD"), (1372612, "BOX", "USD")]


def _soft_items() -> dict:
    return dict(_ecom_items(),
                deferred=[("us-gaap", "ContractWithCustomerLiabilityCurrent"), ("us-gaap", "DeferredRevenueCurrent"),
                          ("ifrs-full", "CurrentContractLiabilities")],
                rpo=[("us-gaap", "RevenueRemainingPerformanceObligation")],
                sbc=[("us-gaap", "ShareBasedCompensation"), ("us-gaap", "AllocatedShareBasedCompensationExpense"),
                     ("ifrs-full", "AdjustmentsForSharebasedPayments")])


def sec_soft():
    """Annual figures of software companies (platforms, applications, data, security, design and developer tools) and SAP,
    from their Forms 10-K and 20-F (SEC company facts), in billions of the reporting currency (SAP in euros under IFRS),
    with ``sec_ecom``'s items (marketing is sales and marketing where tagged), current deferred revenue, remaining
    performance obligations and stock-based compensation.  Fiscal years end in June (Microsoft, Atlassian), May (Oracle),
    January (Salesforce, Workday, Snowflake, CrowdStrike, Zscaler (July), Okta, GitLab, Box, DocuSign, Zoom, Veeva, Autodesk),
    July (Intuit, Palo Alto Networks), late November or early December (Adobe) or December."""
    items = _soft_items()
    return _write("sec_soft", ["ticker", "year_end", "currency"] + list(items),
                  _sec_table(SOFT_COMPANIES, items), [_sec_source(items)])


FRED_SOFT = {"B985RC1Q027SBEA": "Private fixed investment: intellectual property products: software (billions of dollars, SAAR; BEA)",
             "A679RC1Q027SBEA": "Private fixed investment in information processing equipment and software (billions, SAAR; BEA)",
             "CES6054150001": "All employees: computer systems design and related services (thousands, SA; BLS)",
             "USINFO": "All employees: information (thousands, SA; BLS)",
             "PCU511210511210": "PPI: software publishers (December 1997 = 100, NSA; BLS)",
             "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
             "GDP": "Gross domestic product (billions of dollars, SAAR; BEA)",
             "AEXUSEU": "US dollars to one euro, annual average (Federal Reserve H.10)"}


def fred_soft():
    return _fred_write("fred_soft", FRED_SOFT)


NCES_DIGEST = "https://nces.ed.gov/programs/digest/{d}/tables/xls/tabn{t}.xlsx"
PRO_COMPANIES = [(1467373, "ACN", "USD"), (1443646, "BAH", "USD"), (887936, "FCN", "USD"), (1289848, "HURN", "USD"),
                 (1053706, "CRAI", "USD"), (1362004, "ICFI", "USD"), (851520, "EXPO", "USD"), (52988, "J", "USD"),
                 (868857, "ACM", "USD"), (831641, "TTEK", "USD"), (275880, "PSN", "USD"), (56679, "KFY", "USD"),
                 (1066605, "HSII", "USD"), (749251, "IT", "USD"), (944148, "CBZ", "USD"), (12659, "HRB", "USD")]


PRO_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                         ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax")],
             "opinc": [("us-gaap", "OperatingIncomeLoss")],
             "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                        ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
             "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")]}


def sec_pro():
    """Annual figures of listed professional-services firms from their Forms 10-K (SEC company facts): consultancies
    (Accenture, Booz Allen Hamilton, FTI Consulting, Huron, CRA International, ICF, Exponent), engineering and design
    firms (Jacobs, AECOM, Tetra Tech, Parsons), executive search (Korn Ferry, Heidrick & Struggles), research and advice
    (Gartner) and accounting and tax (CBIZ, H&R Block): revenue, operating income where tagged, pre-tax income and
    profit, in US dollars (billions)."""
    return _write("sec_pro", ["ticker", "year_end", "currency"] + list(PRO_ITEMS), _sec_table(PRO_COMPANIES, PRO_ITEMS),
                  [_sec_source(PRO_ITEMS)])


FRED_PRO = {"CES6054000001": "All employees: professional, scientific and technical services (thousands, monthly, SA; BLS)",
            "CES6054110001": "All employees: legal services (thousands, monthly, SA; BLS)",
            "CES6054120001": "All employees: accounting, tax preparation, bookkeeping and payroll services (thousands, SA; BLS)",
            "CES6054130001": "All employees: architectural, engineering and related services (thousands, SA; BLS)",
            "CES6054150001": "All employees: computer systems design and related services (thousands, SA; BLS)",
            "CES6054160001": "All employees: management and technical consulting services (thousands, SA; BLS)",
            "PCU54115411": "Producer price index: legal services (Dec 1996 = 100, monthly, NSA; BLS)",
            "PCU541211541211": "Producer price index: offices of certified public accountants (Dec 2003 = 100, NSA; BLS)",
            "PCU541610541610": "Producer price index: management consulting services (Jun 2006 = 100, NSA; BLS)",
            "CPIAUCNS": "CPI: all items, not seasonally adjusted (1982-84 = 100; BLS)",
            "EXUSUK": "US dollars to one pound sterling (monthly average; Federal Reserve H.10)",
            "REVEF54111ALLEST": "Revenue: offices of lawyers, all establishments (US$ million, annual; Census Services Annual Survey)",
            "REVEF541211TAXABL": "Revenue: offices of certified public accountants, taxable (US$ million, annual; Census SAS)",
            "REVEF54161TAXABL": "Revenue: management consulting services, taxable (US$ million, annual; Census SAS)",
            "REVEF54133TAXABL": "Revenue: engineering services, taxable (US$ million, annual; Census SAS)",
            "REVEF54131TAXABL": "Revenue: architectural services, taxable (US$ million, annual; Census SAS)",
            "REVEF5415TAXABL": "Revenue: computer systems design and related services, taxable (US$ million, annual; Census SAS)"}


def fred_pro():
    return _fred_write("fred_pro", FRED_PRO)


OES_OCCS = {"00-0000": "All occupations", "23-1011": "Lawyers", "23-2011": "Paralegals and legal assistants",
            "43-6012": "Legal secretaries (and administrative assistants, from 2021)", "23-1012": "Judicial law clerks",
            "13-2011": "Accountants and auditors", "13-2082": "Tax preparers", "43-3031": "Bookkeeping, accounting and auditing clerks",
            "13-1111": "Management analysts", "17-1011": "Architects", "17-2051": "Civil engineers",
            "13-1161": "Market research analysts and marketing specialists"}
OES_YEARS = (2013, 2019, 2024, 2025)


def bls_oes():
    """National employment and annual wages of professional occupations from the BLS's Occupational Employment and Wage
    Statistics (May estimates, all industries), for 2013, 2019, 2024 and 2025: total employment, median and mean annual wage, and the 10th and 90th percentiles (blank where the BLS
    top-codes or suppresses them)."""
    import openpyxl
    import xlrd

    out, urls = [], []
    for y in OES_YEARS:
        url = f"https://www.bls.gov/oes/special-requests/oesm{y % 100:02d}nat.zip"
        urls.append(url)
        z = zipfile.ZipFile(io.BytesIO(_get(url)))
        name = [n for n in z.namelist() if "national" in n.lower() and n.lower().endswith((".xls", ".xlsx"))][0]
        if name.lower().endswith(".xlsx"):
            rows = list(openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True).active.iter_rows(values_only=True))
        else:
            sh = xlrd.open_workbook(file_contents=z.read(name)).sheet_by_index(0)
            rows = [sh.row_values(i) for i in range(sh.nrows)]
        ix = {str(h).strip().upper(): i for i, h in enumerate(rows[0])}
        grp = ix.get("O_GROUP", ix.get("OCC_GROUP"))
        seen = set()
        for r in rows[1:]:
            code = str(r[ix["OCC_CODE"]]).strip()
            if code not in OES_OCCS or code in seen:
                continue
            if grp is not None and str(r[grp]).strip().lower() not in ("total", "detailed", "", "none"):
                continue
            seen.add(code)

            def num(k):
                try:
                    return float(str(r[ix[k]]).replace(",", ""))
                except (KeyError, ValueError):
                    return None
            out.append([code, OES_OCCS[code], y, num("TOT_EMP"), num("A_MEDIAN"), num("A_MEAN"), num("A_PCT10"), num("A_PCT90")])
    out.sort()
    return _write("bls_oes", ["occ", "name", "year", "employment", "median_wage", "mean_wage", "pct10_wage", "pct90_wage"], out, urls)


GCAT = "https://planet4589.org/space/gcat/tsv/"


def gcat_launch():
    """Jonathan McDowell's General Catalog of Artificial Space Objects (GCAT, CC BY 4.0): every orbital launch attempt
    since 1957, counted by year and launching organization (attempts, successes and payload mass in tonnes), with the
    organization's short name, country code and class from GCAT's organizations table (B business, C civil government,
    D defence), and the attempts and payload whose flight or mission name is Starlink.  An orbital attempt is a launch
    coded OS or OF (orbital success or failure) or DS or DF (to deep space, which passes through orbit); pad explosions
    (OE) and pad aborts (OA) are not launches.  A success is OS or DS."""
    orgs = {}
    for line in _get(GCAT + "tables/orgs.tsv").decode("utf-8", "replace").splitlines():
        if line.startswith("#"):
            continue
        f = line.split("\t")
        if len(f) > 7:
            orgs[f[0].strip()] = (f[7].strip(), f[2].strip(), f[4].strip())
    agg: dict = {}
    for line in _get(GCAT + "launch/launch.tsv").decode("utf-8", "replace").splitlines():
        if line.startswith("#"):
            continue
        f = line.split("\t")
        if len(f) < 27 or f[26].strip()[:2] not in ("OS", "OF", "DS", "DF"):
            continue
        year, agency = f[2].strip()[:4], f[25].strip()
        try:
            pay = float(f[24])
        except ValueError:
            pay = 0.0
        a = agg.setdefault((int(year), agency), [0, 0, 0.0, 0, 0.0])
        a[0] += 1
        a[1] += 1 if f[26].strip()[:2] in ("OS", "DS") else 0
        a[2] += pay
        if "starlink" in (f[7] + f[8]).lower():
            a[3] += 1
            a[4] += pay
    rows = []
    for (y, ag), (n, ok, pay, sl, slpay) in sorted(agg.items()):
        first = ag.split("/")[0]
        name, state, cls = orgs.get(first, (first, "", ""))
        rows.append([y, ag, name, state, cls, n, ok, round(pay, 3), sl, round(slpay, 3)])
    return _write("gcat_launch", ["year", "agency", "name", "state", "class", "attempts", "successes", "payload_t",
                                  "starlink_attempts", "starlink_payload_t"], rows,
                  [GCAT + "launch/launch.tsv (orbital launch attempts)", GCAT + "tables/orgs.tsv",
                   "J. McDowell, General Catalog of Artificial Space Objects, https://planet4589.org/space/gcat (CC BY 4.0)"])


def owid_launch_cost():
    """Our World in Data: the cost of a launch to low Earth orbit per kilogram of payload capacity, by launch vehicle and
    the year of its first launch, in inflation-adjusted dollars (from Roberts, CSIS Aerospace Security, 2022), CC BY 4.0."""
    slug = "cost-space-launches-low-earth-orbit"
    txt = _get(f"https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true").decode()
    rows = list(csv.reader(io.StringIO(txt)))
    out = [[r[0], int(r[1]), float(r[2]), r[3] if len(r) > 3 else ""] for r in rows[1:] if r[2] not in ("", None)]
    return _write("owid_launch_cost", ["vehicle", "year", "cost_per_kg", "launch_class"], out,
                  ["https://ourworldindata.org/grapher/" + slug,
                   "Roberts, 'Space Launch to Low Earth Orbit: How Much Does It Cost?', CSIS Aerospace Security (2022), "
                   "via Our World in Data (CC BY 4.0)"])


BDS_AGE = "https://www2.census.gov/programs-surveys/bds/tables/time-series/2023/bds2023_fa.csv"


def bds_age():
    """The Census Bureau's Business Dynamics Statistics, 2023 release: American firms by firm age (0, 1, ..., 5, 6-10, ...
    years) and year, 1978-2023: firms, employment and firm deaths."""
    rows = list(csv.reader(io.StringIO(_get(BDS_AGE).decode())))
    head = rows[0]
    k = {c: head.index(c) for c in ("year", "fage", "firms", "emp", "firmdeath_firms")}
    out = [[r[k["year"]], r[k["fage"]], r[k["firms"]], r[k["emp"]], r[k["firmdeath_firms"]]] for r in rows[1:]]
    return _write("bds_age", ["year", "fage", "firms", "emp", "firmdeath_firms"], out,
                  [BDS_AGE + " (US Census Bureau, Business Dynamics Statistics, firm age; 'X' or 'D' marks a suppressed or "
                   "undefined cell)"])


BIRTH_COMPANIES = [(1824920, "IONQ", "USD"), (1838359, "RGTI", "USD"), (1907982, "QBTS", "USD"), (1819848, "JOBY", "USD"),
                   (1824502, "ACHR", "USD"), (1819994, "RKLB", "USD"), (1780312, "ASTS", "USD"), (1844452, "LUNR", "USD"),
                   (1860160, "FLY", "USD"), (1969302, "PONY", "USD"), (1867729, "WRD", "CNY"), (1811414, "QS", "USD"),
                   (1706946, "SPCE", "USD"), (1836833, "PL", "USD")]
BIRTH_ITEMS = {"revenue": [("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"), ("us-gaap", "Revenues"),
                           ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax"),
                           ("ifrs-full", "Revenue")],
               "opinc": [("us-gaap", "OperatingIncomeLoss"), ("ifrs-full", "ProfitLossFromOperatingActivities")],
               "ocf": [("us-gaap", "NetCashProvidedByUsedInOperatingActivities")],
               "equity_raised": [("us-gaap", "ProceedsFromIssuanceOfCommonStock"),
                                 ("us-gaap", "ProceedsFromIssuanceOrSaleOfEquity")],
               "rd": [("us-gaap", "ResearchAndDevelopmentExpense")],
               "cash": [("us-gaap", "CashAndCashEquivalentsAtCarryingValue")]}


def sec_birth():
    """Annual figures of listed companies in industries still being born, from their Forms 10-K and 20-F (SEC company
    facts): quantum computers (IonQ, Rigetti, D-Wave), electric air taxis (Joby, Archer), launch and space (Rocket Lab,
    AST SpaceMobile, Intuitive Machines, Firefly, Virgin Galactic, Planet), robotaxis (Pony.ai; WeRide in yuan) and
    solid-state batteries (QuantumScape): revenue, operating income, operating cash flow, equity raised, research and
    development and cash, in billions of the reporting currency."""
    return _write("sec_birth", ["ticker", "year_end", "currency"] + list(BIRTH_ITEMS),
                  _sec_table(BIRTH_COMPANIES, BIRTH_ITEMS), [_sec_source(BIRTH_ITEMS)])


WB_REGIMES = {"FS.AST.PRVT.GD.ZS": "domestic credit to the private sector (% of GDP)",
              "CM.MKT.LCAP.GD.ZS": "market capitalization of listed domestic companies (% of GDP)",
              "NV.IND.MANF.ZS": "manufacturing, value added (% of GDP)",
              "SL.IND.EMPL.ZS": "employment in industry (% of total employment, modeled ILO estimate)",
              "NY.GDP.PCAP.PP.KD": "GDP per person, PPP (constant 2021 international $)",
              "NE.EXP.GNFS.ZS": "exports of goods and services (% of GDP)"}



DEATHCARE_COMPANIES = [(89089, "SCI", "USD"), (1016281, "CSV", "USD"), (63296, "MATW", "USD")]
DEATHCARE_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                               ("us-gaap", "SalesRevenueNet")],
                   "gross_profit": [("us-gaap", "GrossProfit")],
                   "opinc": [("us-gaap", "OperatingIncomeLoss")],
                   "net_income": [("us-gaap", "NetIncomeLoss")],
                   "equity": [("us-gaap", "StockholdersEquity")],
                   "debt": [("us-gaap", "LongTermDebtNoncurrent"), ("us-gaap", "LongTermDebt")],
                   "assets": [("us-gaap", "Assets")],
                   "rd": [("us-gaap", "ResearchAndDevelopmentExpense")]}


def sec_deathcare():
    """Annual figures of America's listed death-care companies from their Forms 10-K (SEC company facts): Service
    Corporation International (funeral homes and cemeteries), Carriage Services and Matthews International (memorials and
    caskets among its segments): revenue, gross profit, operating income, net income, equity, long-term debt, assets and
    research and development, in billions of dollars."""
    return _write("sec_deathcare", ["ticker", "year_end", "currency"] + list(DEATHCARE_ITEMS),
                  _sec_table(DEATHCARE_COMPANIES, DEATHCARE_ITEMS), [_sec_source(DEATHCARE_ITEMS)])


POPEST = "https://www2.census.gov/programs-surveys/popest/datasets/"
POPPROJ = "https://www2.census.gov/programs-surveys/popproj/datasets/"


def census_deaths():
    """America's deaths by year: the Census Bureau's population estimates (Vintage 2020 for the years to mid-2011 to
    mid-2020, Vintage 2024 for mid-2021 to mid-2024, each a year ending 30 June) and its national projections of 2017 and
    2023 (middle series, all races, both sexes)."""
    out = []
    for url, vintage, years in ((POPEST + "2010-2020/state/totals/nst-est2020-alldata.csv", "estimate V2020", range(2011, 2021)),
                                (POPEST + "2020-2024/state/totals/NST-EST2024-ALLDATA.csv", "estimate V2024", range(2021, 2025))):
        rows = list(csv.DictReader(io.StringIO(_get(url).decode("latin-1"))))
        us = [r for r in rows if r["NAME"] == "United States"][0]
        for y in years:
            out.append([vintage, y, int(us[f"DEATHS{y}"])])
    for url, vintage in ((POPPROJ + "2017/2017-popproj/np2017_d3_mid.csv", "projection 2017"),
                         (POPPROJ + "2023/2023-popproj/np2023_d3_mid.csv", "projection 2023")):
        rows = list(csv.DictReader(io.StringIO(_get(url).decode("latin-1"))))
        k = list(rows[0].keys())
        for r in rows:
            if r[k[0]] == "0" and r[k[1]] == "0":
                out.append([vintage, int(r["YEAR"]), int(r["TOTAL_DEATHS"])])
    return _write("census_deaths", ["series", "year", "deaths"], out,
                  [POPEST + "2010-2020/state/totals/nst-est2020-alldata.csv", POPEST + "2020-2024/state/totals/NST-EST2024-ALLDATA.csv",
                   POPPROJ + "2017/2017-popproj/np2017_d3_mid.csv", POPPROJ + "2023/2023-popproj/np2023_d3_mid.csv"])


SUSB_DEATH = ("812210", "812220", "8122", "81")


def census_deathcare():
    """Firms, establishments, employment, payroll and receipts of funeral homes (NAICS 812210) and of cemeteries and
    crematories (812220) by enterprise size, 2022 (Statistics of US Businesses; payroll and receipts in $1,000)."""
    out = []
    for line in _get(SUSB + "us_state_6digitnaics_2022.txt").decode("latin-1").splitlines()[1:]:
        r = next(csv.reader([line]))
        if len(r) < 14 or r[0] != "00" or r[1] not in SUSB_DEATH:
            continue
        if r[1] in ("8122", "81") and r[2] != "01":
            continue

        def num(x):
            try:
                return int(x)
            except ValueError:
                return None
        out.append([r[1], r[12], r[13], num(r[3]), num(r[4]), num(r[5]), num(r[7]), num(r[9])])
    return _write("census_deathcare", ["naics", "industry", "size", "firms", "establishments", "employment", "payroll_k",
                                       "receipts_k"], out,
                  [SUSB + "us_state_6digitnaics_2022.txt (Statistics of US Businesses, 2022: United States, 6-digit "
                          "NAICS, by enterprise employment size; payroll and receipts in $1,000)"])


FUNERAL_OCCS = {"00-0000": "All occupations", "11-9171": "Funeral home managers", "39-4011": "Embalmers",
                "39-4012": "Crematory operators", "39-4021": "Funeral attendants",
                "39-4031": "Morticians, undertakers, and funeral arrangers"}


def bls_funeral():
    """Prices and people: the consumer price index for funeral expenses and for all items (CPI-U, US city average, not
    seasonally adjusted, annual averages, BLS flat files) and the employment and wages of funeral occupations in May 2025
    (Occupational Employment and Wage Statistics)."""
    import openpyxl
    import xlrd

    out = []
    for f, sid in (("cu.data.18.USOtherGoodsAndServices", "CUUR0000SEGD02"), ("cu.data.1.AllItems", "CUUR0000SA0")):
        for line in _get(BLS_CU + f).decode().splitlines()[1:]:
            p = [x.strip() for x in line.split("\t")]
            if len(p) >= 4 and p[0] == sid and p[2] == "M13":
                out.append(["cpi", sid, int(p[1]), float(p[3]), None])
    url = "https://www.bls.gov/oes/special-requests/oesm25nat.zip"
    z = zipfile.ZipFile(io.BytesIO(_get(url)))
    name = [n for n in z.namelist() if "national" in n.lower() and n.lower().endswith((".xls", ".xlsx"))][0]
    if name.lower().endswith(".xlsx"):
        rows = list(openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True).active.iter_rows(values_only=True))
    else:
        sh = xlrd.open_workbook(file_contents=z.read(name)).sheet_by_index(0)
        rows = [sh.row_values(i) for i in range(sh.nrows)]
    ix = {str(h).strip().upper(): i for i, h in enumerate(rows[0])}
    grp = ix.get("O_GROUP", ix.get("OCC_GROUP", ix.get("GROUP")))
    seen = set()
    for r in rows[1:]:
        code = str(r[ix["OCC_CODE"]]).strip()
        if code not in FUNERAL_OCCS or code in seen:
            continue
        if grp is not None and str(r[grp]).strip().lower() not in ("total", "detailed", "", "none"):
            continue
        seen.add(code)

        def num(k):
            try:
                return float(str(r[ix[k]]).replace(",", ""))
            except (KeyError, ValueError):
                return None
        out.append(["oews", FUNERAL_OCCS[code], 2025, num("TOT_EMP"), num("A_MEDIAN")])
    return _write("bls_funeral", ["kind", "series", "year", "value", "median_wage"], out,
                  [BLS_CU + "cu.data.18.USOtherGoodsAndServices (CUUR0000SEGD02, funeral expenses)",
                   BLS_CU + "cu.data.1.AllItems (CUUR0000SA0)", url])


FRED_DEATHCARE = {"REVEF81221ALLEST": "Total revenue, funeral homes and funeral services, all establishments (millions of "
                                      "dollars, annual, Census Services Annual Survey)",
                  "REVEF81222ALLEST": "Total revenue, cemeteries and crematories, all establishments (millions of dollars, "
                                      "annual)"}


def fred_deathcare():
    return _fred_write("fred_deathcare", FRED_DEATHCARE)


SUSB_HEALTH = ("62", "621", "6211", "621111", "621112", "6212", "621210", "6213", "621310", "621320", "621330", "621340",
               "621391", "621399", "6214", "6215", "6216", "6219")


def census_dental():
    """Firms, establishments, employment, payroll and receipts of America's health offices in 2022, by industry, and of
    offices of dentists by enterprise size (Statistics of US Businesses, national, 6-digit NAICS; payroll and receipts
    in $1,000)."""
    out = []
    for line in _get(SUSB + "us_state_6digitnaics_2022.txt").decode("latin-1").splitlines()[1:]:
        r = next(csv.reader([line]))
        if len(r) < 14 or r[0] != "00" or r[1] not in SUSB_HEALTH:
            continue
        if r[2] != "01" and r[1] != "621210":
            continue

        def num(x):
            try:
                return int(x)
            except ValueError:
                return None
        out.append([r[1], r[12], r[13], num(r[3]), num(r[4]), num(r[5]), num(r[7]), num(r[9])])
    return _write("census_dental", ["naics", "industry", "size", "firms", "establishments", "employment", "payroll_k",
                                    "receipts_k"], out,
                  [SUSB + "us_state_6digitnaics_2022.txt (Statistics of US Businesses, 2022: United States, 6-digit "
                          "NAICS, by enterprise employment size; payroll and receipts in $1,000)"])


FRED_DILIGENCE = {"REVEF6212ALLEST": "Total revenue, offices of dentists, all establishments (millions of dollars, annual, "
                                     "Census Services Annual Survey)",
                  "REVEF621ALLEST": "Total revenue, ambulatory health care services, all establishments (millions of "
                                    "dollars, annual)"}


def fred_diligence():
    return _fred_write("fred_diligence", FRED_DILIGENCE)


ANALYST_COMPANIES = [(354950, "HD"), (60667, "LOW")]
ANALYST_ITEMS = {"revenue": SEC_ITEMS["revenue"], "gross_profit": ["GrossProfit"], "operating_income": ["OperatingIncomeLoss"],
                 "net_income": ["NetIncomeLoss"]}


def sec_analyst():
    """Quarterly net sales, gross profit, operating income and net earnings of The Home Depot and Lowe's from their Forms
    10-Q and 10-K (SEC company facts), US$ billions: three-month values as filed (the latest filing wins), and each fiscal
    fourth quarter as the year less its first three quarters (q4_derived).  The number of weeks in each quarter is
    counted from the quarter-end dates (a fourteen-week fourth quarter falls in each 53-week fiscal year)."""
    import time

    out = []
    for cik, tic in ANALYST_COMPANIES:
        facts = json.loads(_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"))["facts"]["us-gaap"]
        time.sleep(0.5)
        rows: dict = {}
        for item, tags in ANALYST_ITEMS.items():
            q: dict = {}
            ann: dict = {}
            for tag in tags:
                for v in facts.get(tag, {}).get("units", {}).get("USD", []):
                    if "start" not in v or v.get("form") not in ("10-Q", "10-K", "10-Q/A", "10-K/A"):
                        continue
                    d = (dt.date.fromisoformat(v["end"]) - dt.date.fromisoformat(v["start"])).days
                    if 80 <= d <= 100 and (v["end"] not in q or v["filed"] > q[v["end"]][1]):
                        q[v["end"]] = (v["val"] / 1e9, v["filed"], v["start"])
                    elif 350 <= d <= 380 and (v["end"] not in ann or v["filed"] > ann[v["end"]][2]):
                        ann[v["end"]] = (v["val"] / 1e9, v["start"], v["filed"])
            for end, (val, start, _) in ann.items():
                inside = [x[0] for e, x in q.items() if start < e < end]
                if end not in q and len(inside) == 3:
                    prev = max(e for e in q if start < e < end)
                    q[end] = (val - sum(inside), "derived", (dt.date.fromisoformat(prev) + dt.timedelta(days=1)).isoformat())
            for end, (val, how, start) in q.items():
                rows.setdefault(end, {})[item] = (val, how == "derived", start)
        for end in sorted(rows):
            r = rows[end]
            start = next(iter(r.values()))[2]
            weeks = round(((dt.date.fromisoformat(end) - dt.date.fromisoformat(start)).days + 1) / 7)
            out.append([tic, start, end, weeks] + [None if k not in r else round(r[k][0], 4) for k in ANALYST_ITEMS]
                       + [int(any(x[1] for x in r.values()))])
    return _write("sec_analyst", ["ticker", "quarter_start", "quarter_end", "weeks"] + list(ANALYST_ITEMS) + ["q4_derived"],
                  out, ["https://data.sec.gov/api/xbrl/companyfacts/ (Forms 10-Q and 10-K; US$ billions; three-month "
                        "values; a fiscal fourth quarter is the year less its first three, marked q4_derived; tags: "
                        + "; ".join(f"{k}: {'/'.join(v)}" for k, v in ANALYST_ITEMS.items()) + ")"])


FRED_ANALYST = {"MRTSSM444USN": "Retail sales: building materials and garden equipment and supplies dealers (NAICS 444), "
                                "millions of dollars, not seasonally adjusted",
                "MRTSSM4441USN": "Retail sales: building materials and supplies dealers (NAICS 4441), millions of dollars, "
                                 "not seasonally adjusted",
                "HOUST": "Housing starts, total (thousands of units, seasonally adjusted annual rate)",
                "MORTGAGE30US": "30-year fixed rate mortgage average, Freddie Mac (percent; weekly, averaged by month)",
                "IHLIDXUS": "Indeed job postings index, United States (1 February 2020 = 100; daily, averaged by month)",
                "JTSJOL": "Job openings, total nonfarm, JOLTS (thousands, seasonally adjusted)"}


# the driver as it stood the day before The Home Depot reported its third quarter of fiscal 2026 (17 November 2026)
ANALYST_VINTAGES = [("MRTSSM444USN", "2026-11-16")]


def fred_analyst():
    """The public series Part 62's forecasts use: Census retail sales at building-material and garden dealers, housing
    starts, mortgage rates, Indeed's job postings and the JOLTS job openings (FRED), monthly; weekly and daily series are
    averaged by month."""
    import collections

    acc = collections.defaultdict(list)
    for sid, month, v in _fred_rows(FRED_ANALYST):
        acc[(sid, month)].append(v)
    rows = [[sid, m, round(sum(v) / len(v), 4)] for (sid, m), v in sorted(acc.items())]
    urls = []
    for sid, vintage in ANALYST_VINTAGES:
        url = f"https://alfred.stlouisfed.org/graph/alfredgraph.csv?id={sid}&vintage_date={vintage}"
        urls.append(url)
        for line in _get(url).decode().splitlines()[1:]:
            d, v = line.split(",")
            if v not in (".", ""):
                rows.append([f"{sid}@{vintage}", d[:7], float(v)])
    return _write("fred_analyst", ["series", "month", "value"], rows,
                  ["https://fred.stlouisfed.org (" + "; ".join(f"{k} {v}" for k, v in FRED_ANALYST.items()) + ")"]
                  + [u + " (ALFRED: the series as published on that date, named SERIES@DATE)" for u in urls])


ANALYST_OCCS = {"00-0000": "All occupations", "13-2051": "Financial and investment analysts",
                "13-2054": "Financial risk specialists", "13-2041": "Credit analysts",
                "13-1111": "Management analysts", "13-1161": "Market research analysts and marketing specialists",
                "19-3011": "Economists", "15-2051": "Data scientists",
                "27-3023": "News analysts, reporters, and journalists", "13-2052": "Personal financial advisors"}
ANALYST_YEARS = (2019, 2025)


def bls_analysts():
    """National employment and annual wages of the occupations that analyse companies and industries, May 2019 and May
    2025 (BLS Occupational Employment and Wage Statistics, all industries): employment, median and mean annual wage and
    the 10th and 90th percentiles (blank where the BLS top-codes or suppresses them, or where a code is not yet used)."""
    import openpyxl
    import xlrd

    out, urls = [], []
    for y in ANALYST_YEARS:
        url = f"https://www.bls.gov/oes/special-requests/oesm{y % 100:02d}nat.zip"
        urls.append(url)
        z = zipfile.ZipFile(io.BytesIO(_get(url)))
        name = [n for n in z.namelist() if "national" in n.lower() and n.lower().endswith((".xls", ".xlsx"))][0]
        if name.lower().endswith(".xlsx"):
            rows = list(openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True).active.iter_rows(values_only=True))
        else:
            sh = xlrd.open_workbook(file_contents=z.read(name)).sheet_by_index(0)
            rows = [sh.row_values(i) for i in range(sh.nrows)]
        ix = {str(h).strip().upper(): i for i, h in enumerate(rows[0])}
        grp = ix.get("O_GROUP", ix.get("OCC_GROUP", ix.get("GROUP")))
        seen = set()
        for r in rows[1:]:
            code = str(r[ix["OCC_CODE"]]).strip()
            if code not in ANALYST_OCCS or code in seen:
                continue
            if grp is not None and str(r[grp]).strip().lower() not in ("total", "detailed", "", "none"):
                continue
            seen.add(code)

            def num(k):
                try:
                    return float(str(r[ix[k]]).replace(",", ""))
                except (KeyError, ValueError):
                    return None
            out.append([code, ANALYST_OCCS[code], y, num("TOT_EMP"), num("A_MEDIAN"), num("A_MEAN"), num("A_PCT10"),
                        num("A_PCT90")])
    out.sort()
    return _write("bls_analysts", ["occ", "name", "year", "employment", "median_wage", "mean_wage", "pct10_wage",
                                   "pct90_wage"], out, urls)


WB_REGIMES_COUNTRIES = "USA;DEU;JPN;KOR;CHN;IND"


def wb_regimes():
    """How five economies (and Germany) finance and organize industry, 1970-2025 (World Bank, World Development
    Indicators): bank credit to the private sector and stock-market capitalization against GDP, manufacturing's share of
    output, industry's share of jobs, GDP per person and exports' share of GDP."""
    out = []
    for code, name in WB_REGIMES.items():
        url = (f"https://api.worldbank.org/v2/country/{WB_REGIMES_COUNTRIES}/indicator/{code}?format=json"
               "&date=1970:2025&per_page=3000")
        for x in json.loads(_get(url))[1]:
            if x["value"] is not None:
                out.append([code, name, x["countryiso3code"] or x["country"]["id"], x["country"]["value"], int(x["date"]),
                            round(x["value"], 3)])
    out.sort()
    return _write("wb_regimes", ["indicator", "name", "iso3", "country", "year", "value"], out,
                  ["https://api.worldbank.org (World Development Indicators: " + ", ".join(WB_REGIMES) + ")"])


PEW_NEWSPAPERS = "https://www.pewresearch.org/journalism/fact-sheet/newspapers/"


def pew_newspapers():
    """Pew Research Center's Newspapers Fact Sheet: the estimated total circulation of US daily newspapers, weekday and
    Sunday, 1940-2022 (Editor & Publisher, then the Alliance for Audited Media), and the industry's estimated advertising
    and circulation revenue, 1956-2022 (the Newspaper Association of America, then Pew's analysis of public companies'
    filings), in nominal dollars; and digital advertising's share of advertising revenue.  Read from the data behind the
    page's charts.  Estimated values (Pew's extrapolations) are flagged."""
    import html as _html
    import json as _json

    t = _html.unescape(_get(PEW_NEWSPAPERS).decode("utf-8", "replace"))
    out, seen = [], set()
    i = t.find('[{"x":')
    while i >= 0:
        depth, j = 0, i
        while j < len(t):
            depth += {"[": 1, "]": -1}.get(t[j], 0)
            if depth == 0:
                break
            j += 1
        try:
            arr = _json.loads(t[i:j + 1])
        except ValueError:
            arr = []
        for d in arr:
            for k, v in d.items():
                if k == "x" or v in ("", None):
                    continue
                measure = k.replace(" (estimated)", "").replace(", estimated)", ")")
                key = (int(d["x"]), measure)
                if key in seen:
                    continue
                seen.add(key)
                out.append([int(d["x"]), measure, float(v), int("estimated" in k)])
        i = t.find('[{"x":', j)
    out.sort()
    return _write("pew_newspapers", ["year", "measure", "value", "estimated"], out,
                  [PEW_NEWSPAPERS, "Pew Research Center, Newspapers Fact Sheet (circulation: Editor & Publisher and the "
                   "Alliance for Audited Media; revenue: the Newspaper Association of America and Pew's analysis of "
                   "financial statements); used with attribution"])


AEO_TAB15 = {2006: "https://www.eia.gov/outlooks/archive/aeo06/excel/aeotab_15.xls",
             2008: "https://www.eia.gov/outlooks/archive/aeo08/excel/aeotab_15.xls",
             2010: "https://www.eia.gov/outlooks/archive/aeo10/excel/aeotab_15.xls"} | {
    y: f"https://www.eia.gov/outlooks/archive/aeo{y % 100}/excel/aeotab_15.xlsx" for y in (2012, 2014, 2016, 2018, 2020)}
MER_COAL = "https://www.eia.gov/totalenergy/data/browser/csv.php?tbl=T06.01"


def eia_coal():
    """US coal production and consumption by year (EIA, Monthly Energy Review, Table 6.1, thousand short tons, converted
    to million), with the months of the latest year so far; and the total US coal production that the EIA's Annual Energy
    Outlooks of 2006 to 2020 projected, Reference case, Table 15 (million short tons), each row with its edition."""
    out = []
    txt = _get(MER_COAL).decode("utf-8", "replace")
    for r in csv.DictReader(io.StringIO(txt)):
        if r["MSN"] in ("CLPRPUS", "CLTCPUS") and r["Value"] not in ("", "Not Available"):
            ym = r["YYYYMM"]
            what = {"CLPRPUS": "production", "CLTCPUS": "consumption"}[r["MSN"]]
            if ym.endswith("13"):
                out.append(["actual", "", what, int(ym[:4]), "", round(float(r["Value"]) / 1000, 3)])
            elif int(ym[:4]) >= 2024:
                out.append(["actual", "", what, int(ym[:4]), int(ym[4:]), round(float(r["Value"]) / 1000, 3)])
    for ed, url in AEO_TAB15.items():
        raw = _get(url)
        if url.endswith(".xls"):
            import xlrd
            sh = xlrd.open_workbook(file_contents=raw).sheet_by_index(0)
            rows = [sh.row_values(i) for i in range(sh.nrows)]
        else:
            import openpyxl
            rows = [list(r) for r in openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True).worksheets[0]
                    .iter_rows(values_only=True)]

        def num(c):
            try:
                return float(c)
            except (TypeError, ValueError):
                return None
        hdr = next(r for r in rows if sum(1 for c in r if num(c) is not None and 2000 <= num(c) <= 2050) > 10)
        k = next(i for i, r in enumerate(rows) if any(isinstance(c, str) and c.strip().startswith("Production") for c in r))
        tot = next(r for r in rows[k:] if any(isinstance(c, str) and c.strip() == "Total" for c in r))
        seen = set()
        for h, v in zip(hdr, tot):       # the first column of each year; a later one is the growth-rate column
            if num(h) is not None and 2000 <= num(h) <= 2050 and num(v) is not None and int(num(h)) not in seen:
                seen.add(int(num(h)))
                out.append(["projection", ed, "production", int(num(h)), "", round(num(v), 3)])
    return _write("eia_coal", ["kind", "edition", "measure", "year", "month", "value"], out,
                  [MER_COAL + " (MSN CLPRPUS, CLTCPUS)", "https://www.eia.gov/outlooks/archive/aeoNN/excel/aeotab_15.xls(x) "
                   "(NN = 06, 08, 10, 12, 14, 16, 18, 20)", "EIA, Monthly Energy Review, Table 6.1, and Annual Energy "
                   "Outlook, Reference case, Table 15: Coal Supply, Disposition, and Prices (public domain)"])


FRED_DECLINE = {"IPG3122S": "Industrial production: tobacco manufacturing (2017 = 100, SA; Federal Reserve G.17)",
                "CES1021210001": "All employees: coal mining (thousands, SA; BLS)",
                "RSDSELD": "Retail sales: department stores ($ million, SA; Census Bureau)",
                "RSNSR": "Retail sales: nonstore retailers ($ million, SA; Census Bureau)",
                "CPIAUCSL": "Consumer price index for all urban consumers (1982-84 = 100, SA; BLS)",
                "USREC": "NBER recession indicator"}


def fred_decline():
    return _fred_write("fred_decline", FRED_DECLINE)


DECLINE_COMPANIES = [(31235, "KODK", "USD"), (764180, "MO", "USD"), (1064728, "BTU", "USD"), (1037676, "ARCH", "USD"),
                     (71691, "NYT", "USD"), (58361, "LEE", "USD"), (1579684, "GCI", "USD"), (1056087, "MNI", "USD"),
                     (1310067, "SHLD", "USD"), (1166126, "JCP", "USD"), (794367, "M", "USD"), (885639, "KSS", "USD")]
DECLINE_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                             ("us-gaap", "SalesRevenueNet"), ("us-gaap", "SalesRevenueGoodsNet"),
                             ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax")],
                 "opinc": [("us-gaap", "OperatingIncomeLoss")],
                 "ocf": [("us-gaap", "NetCashProvidedByUsedInOperatingActivities"),
                         ("us-gaap", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations")],
                 "capex": [("us-gaap", "PaymentsToAcquirePropertyPlantAndEquipment"),
                           ("us-gaap", "PaymentsToAcquireProductiveAssets")],
                 "dividends": [("us-gaap", "PaymentsOfDividendsCommonStock"), ("us-gaap", "PaymentsOfDividends")],
                 "buybacks": [("us-gaap", "PaymentsForRepurchaseOfCommonStock")],
                 "aro": [("us-gaap", "AssetRetirementObligation")],
                 "debt": [("us-gaap", "LongTermDebt"), ("us-gaap", "LongTermDebtNoncurrent")]}


def sec_decline():
    """Annual figures of companies in shrinking industries, from their Forms 10-K (SEC company facts): film (Eastman
    Kodak), cigarettes (Altria), coal (Peabody, Arch), newspapers (The New York Times, Lee, Gannett, McClatchy) and
    department stores (Sears Holdings, J.C. Penney, Macy's, Kohl's): revenue, operating income, operating cash flow,
    capital spending, dividends, buybacks, asset retirement obligations and long-term debt, in billions of dollars."""
    return _write("sec_decline", ["ticker", "year_end", "currency"] + list(DECLINE_ITEMS),
                  _sec_table(DECLINE_COMPANIES, DECLINE_ITEMS), [_sec_source(DECLINE_ITEMS)])


GIANT_COMPANIES = [(1652044, "GOOGL", "USD"), (1018724, "AMZN", "USD"), (320193, "AAPL", "USD"), (789019, "MSFT", "USD"),
                   (1326801, "META", "USD"), (1067983, "BRK", "USD"), (40545, "GE", "USD"), (773840, "HON", "USD"),
                   (66740, "MMM", "USD"), (200406, "JNJ", "USD"), (313616, "DHR", "USD"), (1045810, "NVDA", "USD"),
                   (1318605, "TSLA", "USD"), (1744489, "DIS", "USD"), (1166691, "CMCSA", "USD"), (32604, "EMR", "USD")]
GIANT_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                           ("us-gaap", "SalesRevenueNet")],
               "opinc": [("us-gaap", "OperatingIncomeLoss")],
               "ocf": [("us-gaap", "NetCashProvidedByUsedInOperatingActivities"),
                       ("us-gaap", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations")],
               "capex": [("us-gaap", "PaymentsToAcquirePropertyPlantAndEquipment"), ("us-gaap", "PaymentsToAcquireProductiveAssets")],
               "acquisitions": [("us-gaap", "PaymentsToAcquireBusinessesNetOfCashAcquired"),
                                ("us-gaap", "PaymentsToAcquireBusinessesAndInterestInAffiliates")],
               "buybacks": [("us-gaap", "PaymentsForRepurchaseOfCommonStock")],
               "dividends": [("us-gaap", "PaymentsOfDividendsCommonStock"), ("us-gaap", "PaymentsOfDividends"),
                             ("us-gaap", "PaymentsOfOrdinaryDividends")],
               "rd": [("us-gaap", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"),
                      ("us-gaap", "ResearchAndDevelopmentExpense")]}


def sec_giants():
    """Annual figures of the largest American groups and of the old and new conglomerates from their Forms 10-K (SEC
    company facts): Alphabet, Amazon, Apple, Microsoft, Meta, Berkshire Hathaway, GE, Honeywell, 3M, Johnson & Johnson,
    Danaher, Nvidia, Tesla, Disney, Comcast and Emerson: revenue, operating income, operating cash flow, capital
    expenditure, acquisitions, share buybacks, dividends and research and development, in billions of dollars."""
    return _write("sec_giants", ["ticker", "year_end", "currency"] + list(GIANT_ITEMS),
                  _sec_table(GIANT_COMPANIES, GIANT_ITEMS), [_sec_source(GIANT_ITEMS)])


# (ticker, cik, accession without dashes, primary document): Forms 10-K whose inline XBRL tags segment results
SEGMENT_FILINGS = [("META", 1326801, "000162828026003942", "meta-20251231.htm"),
                   ("META", 1326801, "000132680123000013", "meta-20221231.htm"),
                   ("GOOGL", 1652044, "000165204426000018", "goog-20251231.htm"),
                   ("GOOGL", 1652044, "000165204423000016", "goog-20221231.htm"),
                   ("AMZN", 1018724, "000101872426000004", "amzn-20251231.htm"),
                   ("AMZN", 1018724, "000101872423000004", "amzn-20221231.htm"),
                   ("MSFT", 789019, "000119312526323660", "msft-20260630.htm"),
                   ("MSFT", 789019, "000095017023035122", "msft-20230630.htm"),
                   ("BRK", 1067983, "000119312526083899", "brka-20251231.htm"),
                   ("BRK", 1067983, "000095017023004451", "brka-20221231.htm"),
                   ("GE", 40545, "000004054523000023", "ge-20221231.htm"),
                   ("HON", 773840, "000077384026000013", "hon-20251231.htm"),
                   ("SONY", 313838, "000119312526274893", "d28719d20f.htm"),
                   ("BABA", 1577552, "000119312526231755", "baba-20260331.htm")]
SEGMENT_CURRENCY = {"SONY": "JPY", "BABA": "CNY"}
SEGMENT_ITEMS = {"revenue": ("us-gaap:Revenues", "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax",
                             "ifrs-full:Revenue"),
                 "opinc": ("us-gaap:OperatingIncomeLoss", "ifrs-full:ProfitLossFromOperatingActivities"),
                 "ebita": ("baba:BABAAdjustedEBITAAdjustedEarningsBeforeInterestTaxesAndAmortization",),
                 "pretax": ("us-gaap:IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",),
                 "capex": ("us-gaap:SegmentExpenditureAdditionToLongLivedAssets", "us-gaap:PropertyPlantAndEquipmentAdditions")}


def _ix_segments(text: str) -> list:
    """(tag, start, end, member, value) for every numeric fact of an inline-XBRL document whose context has the business
    segment axis and nothing else, except the operating-segments member of the consolidation axis."""
    import html as _html
    import re

    ctx = {}
    for m in re.finditer(r'<xbrli:context id="([^"]+)">(.*?)</xbrli:context>', text, re.S):
        body = m.group(2)
        dims = dict(re.findall(r'<xbrldi:explicitMember dimension="([^"]+)">([^<]+)</xbrldi:explicitMember>', body))
        seg = dims.pop("us-gaap:StatementBusinessSegmentsAxis", None) or dims.pop("ifrs-full:SegmentsAxis", None)
        op = dims.pop("srt:ConsolidationItemsAxis", None) or dims.pop("ifrs-full:SegmentConsolidationItemsAxis", None)
        if not seg or dims or op not in (None, "us-gaap:OperatingSegmentsMember", "ifrs-full:OperatingSegmentsMember"):
            continue
        st = re.search(r"<xbrli:startDate>([^<]+)</xbrli:startDate>", body)
        en = re.search(r"<xbrli:endDate>([^<]+)</xbrli:endDate>", body)
        if st and en:
            ctx[m.group(1)] = (st.group(1), en.group(1), seg.split(":")[-1], op is not None)
    out = []
    for m in re.finditer(r"<ix:nonFraction([^>]*)>(.*?)</ix:nonFraction>", text, re.S):
        a = dict(re.findall(r'([\w:]+)="([^"]*)"', m.group(1)))
        c = ctx.get(a.get("contextRef"))
        if not c:
            continue
        v = _html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip().replace(",", "")
        try:
            x = float(v) if v not in ("", "-", "—") else 0.0
        except ValueError:
            continue
        x *= 10 ** int(a.get("scale", "0"))
        out.append((a.get("name"), c[0], c[1], c[2], c[3], -x if a.get("sign") == "-" else x))
    return out


def sec_segments():
    """Segment revenue, operating income (Berkshire: pre-tax earnings) and additions to long-lived assets, by business
    segment and year, from the inline XBRL of Forms 10-K: Meta, Alphabet, Amazon and Microsoft (two filings each, six
    years), Berkshire Hathaway (two), GE before its break-up (2020-2022), Honeywell before its own (2023-2025), and from
    Forms 20-F Sony (IFRS, billions of yen) and Alibaba (billions of yuan, with its adjusted EBITA), fiscal years to March.
    Only year-long periods; where a figure is tagged both for the operating segment and without the consolidation axis
    the operating segment's wins, and a later filing's figure wins over an earlier one.  Billions of the reporting
    currency."""
    import datetime as _dt
    import time

    best: dict = {}
    for order, (tic, cik, acc, doc) in enumerate(SEGMENT_FILINGS):     # each company's latest filing is listed first
        text = _get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/{doc}").decode("utf-8", "replace")
        time.sleep(0.5)
        for item, tags in SEGMENT_ITEMS.items():
            for tag, st, en, seg, opseg, x in _ix_segments(text):
                if tag not in tags:
                    continue
                if not 350 <= (_dt.date.fromisoformat(en) - _dt.date.fromisoformat(st)).days <= 380:
                    continue
                key = (tic, en, seg, item)
                rank = (-tags.index(tag), opseg, -order)
                if key not in best or rank > best[key][0]:
                    best[key] = (rank, x / 1e9)
    rows = [[t, e, SEGMENT_CURRENCY.get(t, "USD"), s, i, round(v[1], 4)] for (t, e, s, i), v in sorted(best.items())]
    src = ("https://www.sec.gov/Archives/edgar/data/ (inline XBRL of Forms 10-K: " +
           "; ".join(f"{t} {d}" for t, _, _, d in SEGMENT_FILINGS) + "; facts on the business segment axis)")
    return _write("sec_segments", ["ticker", "year_end", "currency", "segment", "item", "value"], rows, [src])


FRED_CHOKE = {"IMPCH": "US imports of goods from China (US$ million, monthly, NSA; Census)",
              "IMPMX": "US imports of goods from Mexico (US$ million, monthly, NSA; Census)",
              "IMP5520": "US imports of goods from Vietnam (US$ million, monthly, NSA; Census)",
              "BOPGIMP": "US imports of goods, balance of payments basis (US$ million, monthly, SA; BEA/Census)",
              "TLMFGCONS": "Total construction spending: manufacturing (US$ million, SAAR; Census)",
              "MVAAUTLTTS": "Motor vehicle assemblies: autos and light trucks (millions of units, SAAR; Federal Reserve)",
              "IPG3344S": "Industrial production: semiconductors and other electronic components (2017 = 100, SA)",
              "AISRSA": "Auto inventory/sales ratio (SA; BEA)",
              "PNGASEUUSDM": "Global price of natural gas, Europe (US$ per MMBtu, monthly; IMF)",
              "USREC": "NBER-based recession indicator (1 = recession month)"}


def fred_choke():
    return _fred_write("fred_choke", FRED_CHOKE)


OWID_TRANSITION = {"solar-pv-prices-vs-cumulative-capacity": ["World"],
                   "levelized-cost-of-energy": ["World"],
                   "installed-solar-pv-capacity": ["World", "China", "United States", "European Union (27)", "India", "Japan",
                                                   "Germany", "Brazil"],
                   "cumulative-installed-wind-energy-capacity-gigawatts": ["World", "China", "United States",
                                                                           "European Union (27)", "India", "Germany",
                                                                           "United Kingdom"]}


def owid_transition():
    """Our World in Data: the average price of solar modules (IRENA and others, inflation-adjusted US$ per watt) against
    cumulative solar capacity (Nemet; IRENA, MW); IRENA's global levelized costs of electricity by technology (US$ per
    kWh); and installed solar and wind capacity (GW) for the world and the largest markets (CC BY 4.0)."""
    out = []
    for slug, ents in OWID_TRANSITION.items():
        txt = _get(f"https://ourworldindata.org/grapher/{slug}.csv?v=1&csvType=full&useColumnShortNames=true").decode()
        rows = list(csv.reader(io.StringIO(txt)))
        head = rows[0]
        for r in rows[1:]:
            if r[0] in ents:
                for j in range(3, len(head)):
                    if r[j] not in ("", None):
                        out.append([slug, head[j], r[0], int(r[2]), float(r[j])])
    return _write("owid_transition", ["series", "column", "entity", "year", "value"], out,
                  ["https://ourworldindata.org/grapher/" + s for s in OWID_TRANSITION] +
                  ["IRENA (2025, 2026); Nemet (2009); Energy Institute; via Our World in Data (CC BY 4.0)"])


DOE_BATTERY = "https://www.energy.gov/sites/default/files/2024-08/FOTW_1354_web.xlsx"


def doe_battery():
    """The DOE Vehicle Technologies Office's estimates of the cost of a light-duty electric vehicle's lithium-ion battery
    pack, 2008-2023, in current and 2023 dollars per kWh of usable energy, for production at scale (Fact of the Week
    #1354, 5 August 2024; BatPaC for 2018-2023, the National Academies for 2008-2015)."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(DOE_BATTERY)), read_only=True, data_only=True)
    out = []
    for r in wb.worksheets[0].iter_rows(values_only=True):
        if isinstance(r[0], (int, float)) and 2000 < r[0] < 2100 and isinstance(r[1], (int, float)):
            out.append([int(r[0]), round(float(r[1]), 2), round(float(r[2]), 2)])
    return _write("doe_battery", ["year", "current_usd_kwh", "usd2023_kwh"], out,
                  [DOE_BATTERY + " (DOE Vehicle Technologies Office, Fact of the Week #1354)"])


AEO_TAB16 = {2010: "https://www.eia.gov/outlooks/archive/aeo10/excel/aeotab_16.xls"} | {
    y: f"https://www.eia.gov/outlooks/archive/aeo{y % 100}/excel/aeotab_16.xlsx" for y in range(2012, 2021)}


def eia_aeo_solar():
    """The EIA's Annual Energy Outlooks of 2010 and 2012-2020, Reference case, Table 16 (renewable energy generating
    capacity and generation): projected US solar and wind capacity (GW) and generation (billion kWh), all sectors,
    year by year.  Each row records the outlook's edition, so the projections can be laid against what happened."""
    import re

    out = []
    for ed, url in AEO_TAB16.items():
        raw = _get(url)
        if url.endswith(".xls"):
            import xlrd
            sh = xlrd.open_workbook(file_contents=raw).sheet_by_index(0)
            rows = [sh.row_values(i) for i in range(sh.nrows)]
        else:
            import openpyxl
            rows = [list(r) for r in openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True).worksheets[0]
                    .iter_rows(values_only=True)]
        hdr = next(r for r in rows if sum(1 for c in r if isinstance(c, (int, float)) and 2010 <= c <= 2050) > 10)
        section = ""
        for r in rows:
            labels = [str(c).strip() for c in r if isinstance(c, str) and str(c).strip()]
            lab = " ".join(labels)
            if "All Sectors" in lab:
                section = "all"
            if section != "all":
                continue
            if "Capacity" in lab and not any(isinstance(c, (int, float)) for c in r[2:]):
                block = "capacity_gw"
            elif "Generation" in lab and not any(isinstance(c, (int, float)) for c in r[2:]):
                block = "generation_bkwh"
            m = re.search(r"\b(Solar|Wind)\b", " ".join(l for l in labels if not l.startswith("REN")))
            if m and section == "all" and any(isinstance(c, (int, float)) for c in r[2:]):
                tech = m.group(1).lower()
                for h, v in zip(hdr, r):
                    if isinstance(h, (int, float)) and 2000 < h < 2100 and isinstance(v, (int, float)):
                        out.append([ed, tech, block, int(h), round(float(v), 3)])
    return _write("eia_aeo_solar", ["edition", "tech", "measure", "year", "value"], out,
                  [AEO_TAB16[2010], "https://www.eia.gov/outlooks/archive/aeoNN/excel/aeotab_16.xlsx (NN = 12 to 20)",
                   "EIA, Annual Energy Outlook, Reference case, Table 16: Renewable Energy Generating Capacity and Generation, "
                   "all sectors"])


TRANSITION_COMPANIES = [(1274494, "FSLR", "USD"), (1375877, "CSIQ", "USD"), (1481513, "JKS", "CNY"), (1477641, "DQ", "USD"),
                        (1463101, "ENPH", "USD"), (1419612, "SEDG", "USD"), (1820721, "ARRY", "USD"), (1852131, "NXT", "USD"),
                        (1469367, "RUN", "USD"), (753308, "NEE", "USD"), (1533232, "BEP", "USD"), (874761, "AES", "USD"),
                        (1996810, "GEV", "USD"), (1868941, "FLNC", "USD"), (1318605, "TSLA", "USD"), (915913, "ALB", "USD"),
                        (909037, "SQM", "USD"), (1093691, "PLUG", "USD"), (1664703, "BE", "USD"), (1868275, "CEG", "USD"),
                        (1009001, "CCJ", "CAD"), (1822966, "SMR", "USD"), (1849056, "OKLO", "USD"), (1065059, "LEU", "USD"),
                        (92122, "SO", "USD"), (1777393, "CHPT", "USD")]
TRANSITION_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                                ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax"), ("ifrs-full", "Revenue"),
                                ("ifrs-full", "RevenueFromContractsWithCustomers")],
                    "gross": [("us-gaap", "GrossProfit"), ("ifrs-full", "GrossProfit")],
                    "opinc": [("us-gaap", "OperatingIncomeLoss"), ("ifrs-full", "ProfitLossFromOperatingActivities")],
                    "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                               ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"),
                               ("ifrs-full", "ProfitLossBeforeTax")],
                    "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss"), ("ifrs-full", "ProfitLossAttributableToOwnersOfParent"),
                               ("ifrs-full", "ProfitLoss")],
                    "capex": [("us-gaap", "PaymentsToAcquirePropertyPlantAndEquipment"),
                              ("ifrs-full", "PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities")]}


def sec_transition():
    """Annual figures of the energy transition's listed equipment makers, developers and suppliers from their Forms 10-K,
    20-F and 40-F (SEC company facts): solar (First Solar, Canadian Solar, JinkoSolar in yuan, Daqo), inverters and
    trackers (Enphase, SolarEdge, Array, Nextpower, formerly Nextracker), developers and owners (Sunrun, NextEra,
    Brookfield Renewable, AES), turbines and grid equipment (GE Vernova), storage and cars (Fluence, Tesla), lithium
    (Albemarle, SQM), hydrogen and fuel cells (Plug Power, Bloom), nuclear (Constellation, Cameco in Canadian dollars,
    NuScale, Oklo, Centrus, Southern Company) and charging (ChargePoint): revenue, gross profit, operating income,
    pre-tax income, profit and capital expenditure, in billions of the reporting currency."""
    return _write("sec_transition", ["ticker", "year_end", "currency"] + list(TRANSITION_ITEMS),
                  _sec_table(TRANSITION_COMPANIES, TRANSITION_ITEMS), [_sec_source(TRANSITION_ITEMS)])


FRED_TRANSITION = {"GS10": "Market yield on 10-year US Treasury securities (percent, monthly; Federal Reserve H.15)",
                   "BAA": "Moody's seasoned Baa corporate bond yield (percent, monthly)",
                   "CPIAUCSL": "CPI-U, all items (1982-84 = 100, SA)",
                   "APU000072610": "Average price of electricity per kWh, US city average (BLS, dollars)",
                   "USREC": "NBER-based recession indicator (1 = recession month)"}


def fred_transition():
    return _fred_write("fred_transition", FRED_TRANSITION)


SPORT_COMPANIES = [(1549107, "MANU", "GBP"), (1636519, "MSGS", "USD"), (1958140, "BATRA", "USD"), (1973266, "TKO", "USD"),
                   (1091907, "WWE", "USD"), (1766363, "EDR", "USD"), (1560385, "LMCA", "USD"), (1335258, "LYV", "USD"),
                   (1795250, "SPHR", "USD"), (1952073, "MSGE", "USD"), (1856031, "SEAT", "USD"), (1475115, "EB", "USD"),
                   (1883685, "DKNG", "USD"), (1635327, "FLUT", "USD"), (20212, "CHDN", "USD"), (1836470, "SRAD", "EUR"),
                   (1834489, "GENI", "USD")]
SPORT_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                           ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax"), ("ifrs-full", "Revenue"),
                           ("ifrs-full", "RevenueFromContractsWithCustomers")],
               "opinc": [("us-gaap", "OperatingIncomeLoss"), ("ifrs-full", "ProfitLossFromOperatingActivities")],
               "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                          ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"),
                          ("ifrs-full", "ProfitLossBeforeTax")],
               "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss"), ("ifrs-full", "ProfitLossAttributableToOwnersOfParent"),
                          ("ifrs-full", "ProfitLoss")]}


def sec_sport():
    """Annual figures of listed clubs, leagues' owners, promoters, venues, ticket sellers, bookmakers and sports-data firms
    from their Forms 10-K and 20-F (SEC company facts): Manchester United (pounds), MSG Sports (since 2026 MSG
    Knickerbockers), Atlanta Braves Holdings, TKO, the old WWE and Endeavor, Liberty Media (Formula One), Live Nation,
    Sphere and MSG Entertainment, Vivid Seats and Eventbrite, DraftKings, Flutter, Churchill Downs, Sportradar (euros) and
    Genius Sports: revenue, operating income, pre-tax income and profit, in billions of the reporting currency."""
    return _write("sec_sport", ["ticker", "year_end", "currency"] + list(SPORT_ITEMS), _sec_table(SPORT_COMPANIES, SPORT_ITEMS),
                  [_sec_source(SPORT_ITEMS)])


FRED_SPORT = {"CUUR0000SS62031": "CPI-U: admission to sporting events (Dec 1997 = 100, monthly, NSA; BLS)",
              "CPIAUCNS": "CPI-U: all items (1982-84 = 100, monthly, NSA; BLS)",
              "CES7071100001": "All employees: spectator sports (thousands, monthly, SA; BLS)",
              "CES7071000001": "All employees: performing arts, spectator sports and related industries (thousands, SA; BLS)",
              "CES7071300001": "All employees: amusements, gambling and recreation (thousands, SA; BLS)",
              "REVEF711211TAXABL": "Revenue: sports teams and clubs, taxable employer firms ($ million a year; Census SAS)",
              "REVEF7113TAXABL": "Revenue: promoters of performing arts, sports and similar events ($ million a year; Census SAS)",
              "REVEF7111TAXABL": "Revenue: performing arts companies ($ million a year; Census SAS)",
              "USREC": "NBER-based recession indicator (1 = recession month)"}


def fred_sport():
    return _fred_write("fred_sport", FRED_SPORT)


OUT_COMPANIES = [(1067491, "INFY", "USD"), (1123799, "WIT", "INR"), (1058290, "CTSH", "USD"), (1352010, "EPAM", "USD"),
                 (1867072, "KD", "USD"), (1688568, "DXC", "USD"), (1398659, "G", "USD"), (1297989, "EXLS", "USD"),
                 (1356570, "WNS", "USD"), (1803599, "CNXC", "USD"), (1013880, "TTEC", "USD"), (1829864, "TASK", "USD"),
                 (315213, "RHI", "USD"), (871763, "MAN", "USD"), (55135, "KELYA", "USD"), (930420, "KFRC", "USD"),
                 (768899, "TBI", "USD"), (890564, "EFOR", "USD"), (1000753, "NSP", "USD"), (1584509, "ARMK", "USD"),
                 (771497, "ABM", "USD"), (1543151, "UBER", "USD"), (1792789, "DASH", "USD"), (1627475, "UPWK", "USD"),
                 (1762301, "FVRR", "USD")]
OUT_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                         ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax"), ("ifrs-full", "Revenue"),
                         ("ifrs-full", "RevenueFromContractsWithCustomers")],
             "gross": [("us-gaap", "GrossProfit"), ("ifrs-full", "GrossProfit")],
             "opinc": [("us-gaap", "OperatingIncomeLoss"), ("ifrs-full", "ProfitLossFromOperatingActivities")],
             "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                        ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"),
                        ("ifrs-full", "ProfitLossBeforeTax")],
             "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss"), ("ifrs-full", "ProfitLossAttributableToOwnersOfParent"),
                        ("ifrs-full", "ProfitLoss")]}


def sec_out():
    """Annual figures of outsourcing, staffing, facilities and labour-platform companies from their Forms 10-K and 20-F (SEC
    company facts): IT services (Infosys, Wipro in rupees, Cognizant, EPAM, Kyndryl, DXC), business process outsourcing
    (Genpact, EXL, WNS, Concentrix, TTEC, TaskUs), staffing (Robert Half, ManpowerGroup, Kelly, Kforce, TrueBlue, Everforth,
    formerly ASGN) and a professional employer organization (Insperity), facilities and food services (Aramark, ABM) and
    labour platforms (Uber, DoorDash, Upwork, Fiverr): revenue, gross profit where tagged, operating income, pre-tax income
    and profit, in billions of the reporting currency."""
    return _write("sec_out", ["ticker", "year_end", "currency"] + list(OUT_ITEMS), _sec_table(OUT_COMPANIES, OUT_ITEMS),
                  [_sec_source(OUT_ITEMS)])


FRED_OUT = {"TEMPHELPS": "All employees: temporary help services (thousands, monthly, SA; BLS)",
            "CES6056130001": "All employees: employment services (thousands, monthly, SA; BLS)",
            "CES6056140001": "All employees: business support services, including call centres (thousands, SA; BLS)",
            "CES6056170001": "All employees: services to buildings and dwellings (thousands, SA; BLS)",
            "PAYEMS": "All employees: total nonfarm (thousands, monthly, SA; BLS)",
            "USREC": "NBER-based recession indicator (1 = recession month)",
            "EXINUS": "Indian rupees to one US dollar (monthly average; Federal Reserve H.10)"}


def fred_out():
    return _fred_write("fred_out", FRED_OUT)


WB_OUT = {"BX.GSR.CCIS.CD": "ICT service exports (BoP, current US$)",
          "BX.GSR.NFSV.CD": "service exports (BoP, current US$)",
          "NY.GDP.PCAP.CD": "GDP per person (current US$)"}
WB_OUT_COUNTRIES = "IND;PHL;IRL;ISR;POL;CHN;USA;GBR;DEU;ROU;VNM;MEX;BRA;EGY;UKR;CRI;LKA;BGD;WLD"


def wb_out():
    """ICT service exports, all service exports and GDP per person for countries that sell services across borders, 2000-2025
    (World Bank, World Development Indicators, from IMF balance-of-payments statistics)."""
    out = []
    for code, name in WB_OUT.items():
        url = (f"https://api.worldbank.org/v2/country/{WB_OUT_COUNTRIES}/indicator/{code}?format=json"
               "&date=2000:2025&per_page=3000")
        for x in json.loads(_get(url))[1]:
            if x["value"] is not None:
                out.append([code, name, x["countryiso3code"] or x["country"]["id"], x["country"]["value"], int(x["date"]),
                            round(x["value"], 3)])
    out.sort()
    return _write("wb_out", ["indicator", "name", "iso3", "country", "year", "value"], out,
                  ["https://api.worldbank.org (World Development Indicators: " + ", ".join(WB_OUT) + ")"])


OFFSHORE_OCCS = {  # Blinder's occupation (2000 SOC, used in May 2004) -> the 2018 SOC codes used in May 2025
    "computer programmers": (["15-1021"], ["15-1251"]),
    "data entry keyers": (["43-9021"], ["43-9021"]),
    "medical transcriptionists": (["31-9094"], ["31-9094"]),
    "telemarketers": (["41-9041"], ["41-9041"]),
    "computer systems analysts": (["15-1051"], ["15-1211"]),
    "customer service representatives": (["43-4051"], ["43-4051"]),
    "computer support specialists": (["15-1041"], ["15-1231", "15-1232"]),
    "billing and posting clerks": (["43-3021"], ["43-3021"]),
    "bookkeeping, accounting and auditing clerks": (["43-3031"], ["43-3031"]),
    "software developers and testers": (["15-1031", "15-1032"], ["15-1252", "15-1253"]),
    "accountants and auditors": (["13-2011"], ["13-2011"]),
    "welders, cutters, solderers and brazers": (["51-4121"], ["51-4121"]),
    "bill and account collectors": (["43-3011"], ["43-3011"]),
    "machinists": (["51-4041"], ["51-4041"]),
    "all occupations": (["00-0000"], ["00-0000"])}


def bls_offshore():
    """US employment in the occupations Alan Blinder ranked most offshorable in 2007, May 2004 against May 2025 (BLS
    Occupational Employment and Wage Statistics, national, all industries), with 2000 SOC codes mapped to their 2018
    successors, with the May 2025 median annual wage of the first 2018 code (computer programmers 15-1021 to 15-1251, systems analysts 15-1051 to 15-1211, support specialists 15-1041 to
    15-1231 and 15-1232, software engineers 15-1031 and 15-1032 to software developers and testers 15-1252 and 15-1253)."""
    import openpyxl
    import xlrd

    def table(y):
        z = zipfile.ZipFile(io.BytesIO(_get(f"https://www.bls.gov/oes/special-requests/oesm{y % 100:02d}nat.zip")))
        name = [n for n in z.namelist() if "national" in n.lower() and n.lower().endswith((".xls", ".xlsx"))][0]
        if name.lower().endswith(".xlsx"):
            rows = list(openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True).active.iter_rows(values_only=True))
        else:
            sh = xlrd.open_workbook(file_contents=z.read(name)).sheet_by_index(0)
            rows = [sh.row_values(i) for i in range(sh.nrows)]
        ix = {str(h).strip().upper(): i for i, h in enumerate(rows[0])}
        grp = ix.get("O_GROUP", ix.get("OCC_GROUP", ix.get("GROUP")))
        emp, med = {}, {}
        for r in rows[1:]:
            code = str(r[ix["OCC_CODE"]]).strip()
            if grp is not None and str(r[grp]).strip().lower() not in ("total", "detailed", "", "none"):
                continue
            try:
                emp.setdefault(code, float(str(r[ix["TOT_EMP"]]).replace(",", "")))
                med.setdefault(code, float(str(r[ix["A_MEDIAN"]]).replace(",", "")))
            except (ValueError, KeyError):
                pass
        return emp, med
    (e04, _), (e25, m25) = table(2004), table(2025)
    out = []
    for name, (c04, c25) in OFFSHORE_OCCS.items():
        out.append([name, ";".join(c04), ";".join(c25), sum(e04.get(c, 0) for c in c04), sum(e25.get(c, 0) for c in c25),
                    m25.get(c25[0])])
    return _write("bls_offshore", ["occupation", "soc_2004", "soc_2025", "employment_2004", "employment_2025",
                                   "median_wage_2025"], out,
                  ["https://www.bls.gov/oes/special-requests/oesm04nat.zip", "https://www.bls.gov/oes/special-requests/oesm25nat.zip"])


AUDIT_GROUPS = (("deloitte", "Deloitte"), ("pricewaterhouse", "PwC"), ("ernst & young", "EY"), ("ernst &young", "EY"),
                ("kpmg", "KPMG"), ("bdo", "BDO"), ("grant thornton", "Grant Thornton"), ("rsm", "RSM"), ("crowe", "Crowe"),
                ("forvis", "Forvis Mazars"), ("mazars", "Forvis Mazars"), ("marcum", "Marcum"), ("baker tilly", "Baker Tilly"),
                ("moss adams", "Moss Adams"))


def pcaob_ap():
    """Who audits America's listed companies: the PCAOB's Form AP filings (every audit report on an SEC issuer since
    2017), latest filing per report, operating companies only (not investment companies or benefit plans), counted by
    fiscal year and audit network (each issuer once a year, by the firm that signed its audit report).  For fiscal 2024
    the issuers are also weighted by their calendar-2024 revenue in the SEC's XBRL frames (us-gaap Revenues or
    RevenueFromContractWithCustomerExcludingAssessedTax, the larger), and those with $1bn or more are counted."""
    import collections

    rev: dict = {}
    for tag in ("RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues"):
        for x in json.loads(_get(f"https://data.sec.gov/api/xbrl/frames/us-gaap/{tag}/USD/CY2024.json"))["data"]:
            rev[int(x["cik"])] = max(rev.get(int(x["cik"]), 0), x["val"])
    z = zipfile.ZipFile(io.BytesIO(_get("https://pcaobus.org/assets/PCAOBFiles/FirmFilings.zip")))
    rows = csv.DictReader(io.TextIOWrapper(z.open("FirmFilings.csv"), encoding="utf-8-sig", errors="ignore"))

    def group(name):
        n = name.lower()
        return next((g for k, g in AUDIT_GROUPS if k in n), "other")
    who: dict = collections.defaultdict(dict)
    for r in rows:
        if r["Latest Form AP Filing"] != "1" or not r["Audit Report Type"].startswith("Issuer") or not r["Issuer CIK"].strip():
            continue
        fy = int(r["Fiscal Period End Date"].split()[0].split("/")[-1])
        who[fy][int(r["Issuer CIK"])] = group(r["Firm Name"])
    out = []
    for fy in sorted(who):
        if fy < 2017:
            continue
        n = collections.Counter(who[fy].values())
        for g, c in sorted(n.items()):
            out.append([fy, "issuers", g, c])
    w, big = collections.Counter(), collections.Counter()
    for cik, g in who.get(2024, {}).items():
        v = rev.get(cik)
        if v:
            w[g] += v
            if v >= 1e9:
                big[g] += 1
    for g, v in sorted(w.items()):
        out.append([2024, "revenue_usd_bn", g, round(v / 1e9, 1)])
    for g, c in sorted(big.items()):
        out.append([2024, "issuers_revenue_1bn", g, c])
    return _write("pcaob_ap", ["fiscal_year", "measure", "network", "value"], out,
                  ["https://pcaobus.org/assets/PCAOBFiles/FirmFilings.zip (PCAOB Form AP data)",
                   "https://data.sec.gov/api/xbrl/frames/us-gaap/{Revenues,RevenueFromContractWithCustomerExcludingAssessedTax}/USD/CY2024.json"])


NCES_TABLES = {
    # table: (digest edition, {section label (or None): {column index: series}})
    "330.10": ("d24", {"All institutions": {1: "cost_all", 4: "tuition_all", 16: "tuition_all_real"},
                       "Public institutions": {1: "cost_public", 4: "tuition_public", 5: "tuition_public4", 16: "tuition_public_real"},
                       "Nonprofit": {1: "cost_nonprofit", 4: "tuition_nonprofit", 16: "tuition_nonprofit_real"},
                       "For-profit": {1: "cost_forprofit", 4: "tuition_forprofit", 16: "tuition_forprofit_real"}}),
    "303.10": ("d24", {None: {1: "enrol_total", 9: "enrol_public", 10: "enrol_private", 11: "enrol_nonprofit", 12: "enrol_forprofit"}}),
    "317.10": ("d23", {"Including branch campuses": {1: "inst_total", 4: "inst_public", 7: "inst_private"}}),
    "333.10": ("d23", {"All levels": {1: "pub_rev_total", 2: "pub_rev_tuition", 3: "pub_rev_fed_grants", 7: "pub_rev_hospital",
                                      6: "pub_rev_auxiliary", 11: "pub_rev_state_approp", 13: "pub_rev_fed_nonop", 16: "pub_rev_gifts",
                                      17: "pub_rev_investment"}}),
    "333.40": ("d23", {"All levels": {1: "pnp_rev_total", 2: "pnp_rev_tuition", 3: "pnp_rev_federal", 5: "pnp_rev_gifts_grants",
                                      8: "pnp_rev_investment", 10: "pnp_rev_auxiliary", 11: "pnp_rev_hospital"}}),
    "334.10": ("d23", {"All levels": {1: "pub_exp_total", 2: "pub_exp_instruction", 4: "pub_exp_research", 7: "pub_exp_student",
                                      8: "pub_exp_institutional", 9: "pub_exp_auxiliary", 10: "pub_exp_aid", 11: "pub_exp_hospital",
                                      6: "pub_exp_academic", 5: "pub_exp_public_service"}}),
    "334.30": ("d23", {"All levels": {1: "pnp_exp_total", 2: "pnp_exp_instruction", 3: "pnp_exp_research", 6: "pnp_exp_student",
                                      7: "pnp_exp_institutional", 8: "pnp_exp_auxiliary", 9: "pnp_exp_aid", 10: "pnp_exp_hospital",
                                      5: "pnp_exp_academic", 4: "pnp_exp_public_service"}}),
    "331.20": ("d24", {"All institutions": {3: "aid_any_all", 6: "aid_inst_share_all", 10: "aid_inst_avg_all", 7: "aid_loan_share_all",
                                            11: "aid_loan_avg_all"},
                       "Public": {6: "aid_inst_share_public", 10: "aid_inst_avg_public"},
                       "Private nonprofit": {6: "aid_inst_share_nonprofit", 10: "aid_inst_avg_nonprofit", 7: "aid_loan_share_nonprofit",
                                             11: "aid_loan_avg_nonprofit"},
                       "Private for-profit": {6: "aid_inst_share_forprofit", 10: "aid_inst_avg_forprofit", 7: "aid_loan_share_forprofit",
                                              11: "aid_loan_avg_forprofit"}}),
    "236.10": ("d23", {None: {1: "k12_exp_total", 2: "k12_exp_current", 3: "k12_exp_instruction"}}),
    "203.10": ("d24", {None: {1: "k12_enrol_total"}}),
}


def _nces_year(label):
    """'2023-24' -> 2024, '1999-2000' -> 2000, '2023' -> 2023 (footnote marks removed); None if not a year."""
    import re
    m = re.match(r"\s*(\d{4})(?:-(\d{2,4}))?", str(label).replace("\n", " "))
    if not m:
        return None
    a, b = m.group(1), m.group(2)
    return int(a) + 1 if b else int(a)


def _nces_num(v):
    """A cell as a number: numbers as they are, text such as '$1,248' parsed; None otherwise."""
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        t = v.replace("$", "").replace(",", "").strip()
        try:
            return float(t)
        except ValueError:
            return None
    return None


def nces_edu():
    """Tables of the Digest of Education Statistics (NCES, 2023 and 2024 editions): average undergraduate tuition and fees
    (and with room and board) by control, current and constant 2023-24 dollars (330.10); fall enrolment in degree-granting
    institutions by control (303.10); the number of degree-granting institutions (317.10, including branch campuses);
    revenue and expenditure of public and private nonprofit institutions by source and function (333.10, 333.40, 334.10,
    334.30; US$ thousand); public elementary and secondary expenditure (236.10, US$ thousand) and enrolment (203.10,
    thousands).  Academic years are keyed by the year they end (2023-24 is 2024); fall enrolment by the fall."""
    import openpyxl
    out = []
    urls = []
    for t, (d, spec) in NCES_TABLES.items():
        url = NCES_DIGEST.format(d=d, t=t)
        urls.append(url)
        ws = openpyxl.load_workbook(io.BytesIO(_get(url)), read_only=True, data_only=True).active
        section = None
        done = set()
        for row in ws.iter_rows(values_only=True):
            if not row or row[0] is None:
                continue
            lab = " ".join(str(row[0]).replace("\xa0", " ").split())
            if any(k in lab for k in ("Percentage distribution", "Percent distribution", "Average annual", "Annual percent")):
                section = "__stop__"
                continue
            nums = [v for v in row[1:] if _nces_num(v) is not None]
            y = _nces_year(lab)
            if None not in spec and not nums and y is None:
                section = lab if lab in spec else "__other__"
                continue
            key = None if None in spec else section
            if y is None or section == "__stop__" or key not in spec:
                continue
            for col, name in spec[key].items():
                v = _nces_num(row[col]) if col < len(row) else None
                if v is not None and (name, y) not in done:
                    done.add((name, y))
                    out.append([name, y, v])
    return _write("nces_edu", ["series", "year", "value"], out, urls + ["NCES, Digest of Education Statistics"])


EDU_COMPANIES = [(1434588, "LOPE", "USD"), (730464, "ATGE", "USD"), (1013934, "STRA", "USD"), (1046568, "PRDO", "USD"),
                 (1201792, "APEI", "USD"), (912766, "LAUR", "USD"), (1261654, "UTI", "USD"), (1651562, "COUR", "USD"),
                 (1562088, "DUOL", "USD"), (1364954, "CHGG", "USD"), (1157408, "LRN", "USD"), (1437578, "BFAM", "USD"),
                 (104889, "GHC", "USD"), (1951070, "MH", "USD"), (1372920, "EDU", "USD"), (1499620, "TAL", "USD"),
                 (1258602, "NNI", "USD"), (1032033, "SLM", "USD"), (1593538, "NAVI", "USD")]
EDU_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax")],
             "opinc": [("us-gaap", "OperatingIncomeLoss")],
             "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                        ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
             "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")]}


def sec_edu():
    """Annual figures of listed education companies from their Forms 10-K and 20-F (SEC company facts): university and
    college operators (Grand Canyon, Adtalem, Strategic Education, Perdoceo, American Public Education, Laureate,
    Universal Technical Institute), online learning (Coursera, Duolingo, Chegg), schools and childcare (Stride, Bright
    Horizons), Graham Holdings (Kaplan), McGraw Hill, China's tutoring companies (New Oriental and TAL, fiscal years
    ending May and February) and student lenders and servicers (Nelnet, Sallie Mae, Navient): revenue, operating
    income where tagged, pre-tax income and profit."""
    return _write("sec_edu", ["ticker", "year_end", "currency"] + list(EDU_ITEMS), _sec_table(EDU_COMPANIES, EDU_ITEMS),
                  [_sec_source(EDU_ITEMS)])


FRED_EDU = {"CUSR0000SEEB": "CPI: tuition, other school fees, and childcare (index, monthly, SA; BLS)",
            "CPIAUCSL": "CPI: all items (index 1982-84 = 100, monthly, SA; BLS)",
            "SLOAS": "Student loans owned and securitized (US$ million, quarterly, NSA; Federal Reserve G.19)",
            "CES6561000001": "All employees: educational services, private (thousands, monthly, SA; BLS)",
            "CES9093161101": "All employees: local government education (thousands, monthly, SA; BLS)",
            "CES9092161101": "All employees: state government education (thousands, monthly, SA; BLS)"}


def fred_edu():
    return _fred_write("fred_edu", FRED_EDU)


WB_EDU = {"SE.XPD.TOTL.GD.ZS": "government expenditure on education (% of GDP)",
          "SE.TER.ENRR": "school enrolment, tertiary (% gross)",
          "SE.XPD.TERT.PC.ZS": "government expenditure per tertiary student (% of GDP per capita)"}
WB_EDU_COUNTRIES = "USA;GBR;DEU;FRA;JPN;CAN;AUS;KOR;CHN;IND;BRA;MEX;FIN;NLD;SWE;ITA;ESP;WLD"


def wb_edu():
    """Government spending on education, tertiary enrolment and spending per tertiary student for seventeen countries and
    the world, 2000-2024 (UNESCO Institute for Statistics via the World Bank's World Development Indicators)."""
    out = []
    for code, name in WB_EDU.items():
        url = (f"https://api.worldbank.org/v2/country/{WB_EDU_COUNTRIES}/indicator/{code}?format=json"
               "&date=2000:2025&per_page=2000")
        for x in json.loads(_get(url))[1]:
            if x["value"] is not None:
                out.append([code, name, x["countryiso3code"] or x["country"]["id"], x["country"]["value"], int(x["date"]),
                            round(x["value"], 3)])
    out.sort()
    return _write("wb_edu", ["indicator", "name", "iso3", "country", "year", "value"], out,
                  ["https://api.worldbank.org (World Development Indicators: " + ", ".join(WB_EDU) + ")"])


NHE_DRUGS = ["drugs_total", "drugs_oop", "drugs_insurance", "drugs_private", "drugs_medicare", "drugs_medicaid", "drugs_other_ins",
             "drugs_other_3p"]
NHE_PHI = {"Health Consumption Expenditures": "phi_total", "Personal Health Care": "phi_benefits", "Hospital": "phi_hospital",
           "Physician and Clinical Services": "phi_physician", "Prescription Drugs": "phi_drugs",
           "Non-Medical Insurance Expenditures": "phi_nonmedical"}
NHE_ENROL = ["enr_private", "enr_direct", "enr_other_direct", "enr_marketplace", "enr_medigap", "enr_employer", "enr_medicare",
             "enr_medicaid", "enr_chip", "enr_other_public", "enr_uninsured"]


def cms_ins():
    """Health insurance in the National Health Expenditure Accounts (CMS Office of the Actuary, 1960-2024, released
    December 2025): retail prescription drug spending by source of funds (Table 16; US$ billion), private health
    insurance's benefits by type and its non-medical expenditures (administration and profit; Table 20; US$ billion), and
    enrolment by type of coverage with the uninsured (Table 22; millions, 1987-2024)."""
    import openpyxl
    out = []
    z = zipfile.ZipFile(io.BytesIO(_get(NHE_TABLES)))

    def sheet(prefix):
        name = next(n for n in z.namelist() if n.startswith(prefix))
        return list(openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True, data_only=True).active.iter_rows(values_only=True))

    for row in sheet("Table 16"):
        if row and isinstance(row[1], str) and "Percent Change" in row[1]:
            break
        if row and isinstance(row[0], int) and isinstance(row[1], (int, float)):
            for k, v in zip(NHE_DRUGS, row[1:9]):
                if isinstance(v, (int, float)):
                    out.append([k, row[0], float(v)])
    rows = sheet("Table 20")
    hdr = rows[1]
    seen = set()
    for row in rows[2:]:
        if row and isinstance(row[1], str) and "Percent Change" in row[1]:
            break
        label = row[0].strip() if row and isinstance(row[0], str) else None
        k = NHE_PHI.get(label)
        if k and k not in seen:
            seen.add(k)
            for y, v in zip(hdr[1:], row[1:]):
                if isinstance(y, int) and isinstance(v, (int, float)):
                    out.append([k, y, float(v)])
    for row in sheet("Table 22"):
        if row and isinstance(row[1], str) and "Percent Change" in row[1]:
            break
        if row and isinstance(row[0], int) and isinstance(row[1], (int, float)):
            for k, v in zip(NHE_ENROL, row[1:12]):
                if isinstance(v, (int, float)):
                    out.append([k, row[0], float(v)])
    return _write("cms_ins", ["series", "year", "value"], out,
                  [NHE_TABLES + " (Table 16, Table 20, Table 22)",
                   "CMS Office of the Actuary, National Health Expenditure Accounts, 1960-2024"])


PLAN_COMPANIES = [(731766, "UNH", "USD"), (64803, "CVS", "USD"), (1739940, "CI", "USD"), (1156039, "ELV", "USD"),
                 (1071739, "CNC", "USD"), (49071, "HUM", "USD"), (1179929, "MOH", "USD"), (1568651, "OSCR", "USD"),
                 (927653, "MCK", "USD"), (1140859, "COR", "USD"), (721371, "CAH", "USD")]
PLAN_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax")],
             "premiums": [("us-gaap", "PremiumsEarnedNet")],
             "claims": [("us-gaap", "PolicyholderBenefitsAndClaimsIncurredNet")],
             "opinc": [("us-gaap", "OperatingIncomeLoss")],
             "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                        ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
             "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")]}


def sec_plans():
    """Annual figures of health insurers (UnitedHealth, CVS Health, Cigna, Elevance, Centene, Humana, Molina, Oscar) and
    the three drug wholesalers (McKesson, Cencora, Cardinal Health) from their Forms 10-K (SEC company facts): revenue,
    premiums and medical claims where tagged, operating income where tagged, pre-tax income and profit.  The wholesalers'
    fiscal years end in March (McKesson), September (Cencora) and June (Cardinal)."""
    return _write("sec_plans", ["ticker", "year_end", "currency"] + list(PLAN_ITEMS), _sec_table(PLAN_COMPANIES, PLAN_ITEMS),
                  [_sec_source(PLAN_ITEMS)])


WB_PAYERS = {"SH.XPD.GHED.CH.ZS": "domestic general government health expenditure (% of current health expenditure)",
             "SH.XPD.PVTD.CH.ZS": "domestic private health expenditure (% of current health expenditure)",
             "SH.XPD.OOPC.CH.ZS": "out-of-pocket expenditure (% of current health expenditure)",
             "SH.XPD.EHEX.CH.ZS": "external health expenditure (% of current health expenditure)"}


def wb_payers():
    """Who pays for health care in nineteen countries and the world, 2000-2024: government, private (out of pocket,
    insurance and others) and external shares of current health expenditure (WHO Global Health Expenditure Database via
    the World Bank's World Development Indicators)."""
    out = []
    for code, name in WB_PAYERS.items():
        url = (f"https://api.worldbank.org/v2/country/{WB_HEALTH_COUNTRIES}/indicator/{code}?format=json"
               "&date=2000:2025&per_page=2000")
        for x in json.loads(_get(url))[1]:
            if x["value"] is not None:
                out.append([code, name, x["countryiso3code"] or x["country"]["id"], x["country"]["value"], int(x["date"]),
                            round(x["value"], 3)])
    out.sort()
    return _write("wb_payers", ["indicator", "name", "iso3", "country", "year", "value"], out,
                  ["https://api.worldbank.org (World Development Indicators: " + ", ".join(WB_PAYERS) + ")"])


NHE_SUMMARY = "https://www.cms.gov/files/zip/nhe-summary-including-share-gdp-cy-1960-2024.zip"
NHE_TABLES = "https://www.cms.gov/files/zip/nhe-tables.zip"
NHE_TYPES = {"Hospital Care": "hospital", "Physician and Clinical Services": "physician", "Prescription Drugs": "drugs",
             "Nursing Care Facilities and Continuing Care Retirement Communities": "nursing", "Home Health Care": "home",
             "Dental Services": "dental", "Government Administration": "govadmin",
             "Non-Medical Insurance Expenditures": "insurance_admin", "Government Public Health Activities": "public_health",
             "Investment": "investment"}
NHE_HOSP = ["hosp_total", "hosp_oop", "hosp_insurance", "hosp_private", "hosp_medicare", "hosp_medicaid", "hosp_other_ins",
            "hosp_other_3p"]


def cms_nhe():
    """National Health Expenditures (CMS Office of the Actuary, 1960-2024, released December 2025): the total, GDP and
    population every year; spending by type for selected years (1960, 1970, 1980, 1990, then every year from 2000); and
    hospital care by source of funds (1970, 1980, 1990, then every year from 2000).  US$ billion (population in millions)."""
    import csv
    import openpyxl
    out = []
    z = zipfile.ZipFile(io.BytesIO(_get(NHE_SUMMARY)))
    rows = list(csv.reader(io.StringIO(z.read("NHE24_Summary.csv").decode("utf-8-sig"))))
    years = None
    keys = {"National Health Expenditures (Amount in Billions)": "nhe", "U.S. Population1 (Millions)": "population",
            "Gross Domestic Product2  (Amount in Billions)": "gdp"}
    for r in rows:
        if r and r[0].strip() == "Expenditure Amount":
            years = [int(y) for y in r[1:] if y.strip()]
        k = keys.get(r[0].strip()) if r else None
        if k and years:
            for y, v in zip(years, r[1:]):
                if v.strip():
                    out.append([k, y, float(v.replace(",", ""))])
            keys.pop(r[0].strip())
    z = zipfile.ZipFile(io.BytesIO(_get(NHE_TABLES)))
    name = next(n for n in z.namelist() if n.startswith("Table 02"))
    ws = openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True, data_only=True).active
    hdr = None
    seen = set()
    for row in ws.iter_rows(values_only=True):
        if row and row[0] == "Type of Expenditure":
            hdr = [c for c in row[1:]]
            continue
        if hdr and row and isinstance(row[0], str):
            label = row[0].strip().rstrip("0123456789, ").strip()
            k = NHE_TYPES.get(label)
            if k and k not in seen:
                seen.add(k)
                for y, v in zip(hdr, row[1:]):
                    if isinstance(y, int) and isinstance(v, (int, float)):
                        out.append([k, y, float(v)])
    name = next(n for n in z.namelist() if n.startswith("Table 07"))
    ws = openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True, data_only=True).active
    for row in ws.iter_rows(values_only=True):
        if row and isinstance(row[0], int) and isinstance(row[1], (int, float)) and row[1] > 2:
            for k, v in zip(NHE_HOSP, row[1:9]):
                if isinstance(v, (int, float)):
                    out.append([k, row[0], float(v)])
        if row and row[1] == "Average Annual Percent Change from Previous Year Shown":
            break
    return _write("cms_nhe", ["series", "year", "value"], out,
                  [NHE_SUMMARY + " (NHE24_Summary.csv)", NHE_TABLES + " (Table 02, Table 07)",
                   "CMS Office of the Actuary, National Health Expenditure Accounts, 1960-2024"])


CARE_COMPANIES = [(860730, "HCA", "USD"), (70318, "THC", "USD"), (1108109, "CYH", "USD"), (352915, "UHS", "USD"),
                  (1756655, "ARDT", "USD"), (927066, "DVA", "USD"), (785161, "EHC", "USD"), (1320414, "SEM", "USD"),
                  (1638833, "SGRY", "USD"), (1520697, "ACHC", "USD"), (1125376, "ENSG", "USD"), (1142750, "AMN", "USD")]
CARE_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                          ("us-gaap", "HealthCareOrganizationRevenue")],
              "opinc": [("us-gaap", "OperatingIncomeLoss")],
              "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                         ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
              "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")],
              "salaries": [("us-gaap", "LaborAndRelatedExpense"), ("us-gaap", "SalariesWagesAndOfficersCompensation")]}


def sec_care():
    """Annual figures of listed hospital and care operators (HCA, Tenet, Community Health Systems, Universal Health
    Services, Ardent), dialysis (DaVita), rehabilitation and specialty hospitals (Encompass Health, Select Medical), surgery
    centres (Surgery Partners), behavioural health (Acadia), nursing homes (Ensign) and a staffing firm (AMN Healthcare),
    from their Forms 10-K (SEC company facts): revenue, operating income where tagged, pre-tax income, profit and labour
    costs where tagged."""
    return _write("sec_care", ["ticker", "year_end", "currency"] + list(CARE_ITEMS), _sec_table(CARE_COMPANIES, CARE_ITEMS),
                  [_sec_source(CARE_ITEMS)])


FRED_CARE = {"CES6562200001": "All employees: hospitals (thousands, monthly, SA; BLS)",
             "CES6562100001": "All employees: ambulatory health care services (thousands, monthly, SA; BLS)",
             "CUSR0000SEMD": "CPI: hospital and related services (index, monthly, SA; BLS)",
             "CUSR0000SAM2": "CPI: medical care services (index 1982-84 = 100, monthly, SA; BLS)",
             "CPIAUCSL": "CPI: all items (index 1982-84 = 100, monthly, SA; BLS)",
             "PCU622622": "PPI: hospitals (index Dec 1992 = 100, monthly; BLS)"}


def fred_care():
    return _fred_write("fred_care", FRED_CARE)


WB_HEALTH = {"SH.XPD.CHEX.GD.ZS": "current health expenditure (% of GDP)",
             "SH.XPD.CHEX.PC.CD": "current health expenditure per capita (current US$)",
             "SH.XPD.OOPC.CH.ZS": "out-of-pocket expenditure (% of current health expenditure)",
             "SP.DYN.LE00.IN": "life expectancy at birth, total (years)"}
WB_HEALTH_COUNTRIES = "USA;GBR;DEU;FRA;JPN;CAN;AUS;SGP;KOR;CHN;IND;BRA;MEX;CHE;NLD;SWE;ITA;ESP;WLD"


def wb_health():
    """Health spending, its out-of-pocket share and life expectancy for nineteen countries and the world, 2000-2024
    (WHO Global Health Expenditure Database and UN data via the World Bank's World Development Indicators)."""
    out = []
    for code, name in WB_HEALTH.items():
        url = (f"https://api.worldbank.org/v2/country/{WB_HEALTH_COUNTRIES}/indicator/{code}?format=json"
               "&date=2000:2025&per_page=2000")
        for x in json.loads(_get(url))[1]:
            if x["value"] is not None:
                out.append([code, name, x["countryiso3code"] or x["country"]["id"], x["country"]["value"], int(x["date"]),
                            round(x["value"], 3)])
    out.sort()
    return _write("wb_health", ["indicator", "name", "iso3", "country", "year", "value"], out,
                  ["https://api.worldbank.org (World Development Indicators: " + ", ".join(WB_HEALTH) + ")"])


TOLL_COMPANIES = [(1156375, "CME", "USD"), (1571949, "ICE", "USD"), (1120193, "NDAQ", "USD"), (1374310, "CBOE", "USD"),
                  (64040, "SPGI", "USD"), (1059556, "MCO", "USD"), (1408198, "MSCI", "USD"), (1013237, "FDS", "USD"),
                  (1289419, "MORN", "USD"), (33185, "EFX", "USD"), (1552033, "TRU", "USD"), (814547, "FICO", "USD"),
                  (1390777, "BK", "USD"), (93751, "STT", "USD")]
TOLL_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax")],
              "opinc": [("us-gaap", "OperatingIncomeLoss")],
              "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                         ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
              "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")]}


def sec_tolls():
    """Annual figures of the toll collectors: exchanges (CME, ICE, Nasdaq, Cboe), ratings, index and data companies (S&P
    Global, Moody's, MSCI, FactSet, Morningstar), credit bureaus and scores (Equifax, TransUnion, FICO) and custodians (BNY,
    State Street), from their Forms 10-K (SEC company facts): revenue as tagged (ICE's and Nasdaq's before the rebates and
    fees they pass on), operating income where tagged, pre-tax income and profit.  FactSet's fiscal year ends in August,
    FICO's in September."""
    return _write("sec_tolls", ["ticker", "year_end", "currency"] + list(TOLL_ITEMS), _sec_table(TOLL_COMPANIES, TOLL_ITEMS),
                  [_sec_source(TOLL_ITEMS)])


FRED_TOLLS = {"AAA": "Moody's seasoned Aaa corporate bond yield (percent, monthly; Moody's via FRED)",
              "BAA": "Moody's seasoned Baa corporate bond yield (percent, monthly; Moody's via FRED)"}


def fred_tolls():
    return _fred_write("fred_tolls", FRED_TOLLS)


CARD_COMPANIES = [(1403161, "V", "USD"), (1141391, "MA", "USD"), (4962, "AXP", "USD"), (1633917, "PYPL", "USD"), (798354, "FI", "USD"),
                 (1123360, "GPN", "USD"), (1512673, "XYZ", "USD"), (1820953, "AFRM", "USD"), (1365135, "WU", "USD"),
                 (1650164, "TOST", "USD"), (1794669, "FOUR", "USD")]
CARD_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                         ("us-gaap", "RevenuesNetOfInterestExpense")],
             "opinc": [("us-gaap", "OperatingIncomeLoss")],
             "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                        ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
             "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "ProfitLoss")],
             "assets": [("us-gaap", "Assets")]}


def sec_cards():
    """Annual figures of the payments companies: the card networks (Visa, Mastercard, American Express), the wallets and
    processors (PayPal, Fiserv, Global Payments, Block, Toast, Shift4), a buy-now-pay-later lender (Affirm) and a money
    transmitter (Western Union), from their Forms 10-K (SEC company facts): revenue, operating income where tagged, pre-tax
    income, profit and assets.  Visa's fiscal year ends in September, Affirm's in June."""
    return _write("sec_cards", ["ticker", "year_end", "currency"] + list(CARD_ITEMS), _sec_table(CARD_COMPANIES, CARD_ITEMS),
                  [_sec_source(CARD_ITEMS)])


FRED_CARDS = {"REVOLSL": "Revolving consumer credit owned and securitized ($ million, monthly, SA; Federal Reserve G.19)",
            "TERMCBCCALLNS": "Commercial bank interest rate on credit card plans, all accounts (percent, quarterly; Federal Reserve G.19)",
            "DRCCLACBS": "Delinquency rate on credit card loans, all commercial banks (percent, quarterly, SA; Federal Reserve)",
            "MBCURRCIR": "Monetary base: currency in circulation ($ billion, monthly; Federal Reserve)",
            "GDP": "Gross domestic product ($ billion, quarterly, SAAR; BEA)"}


def fred_cards():
    return _fred_write("fred_cards", FRED_CARDS)


PE_COMPANIES = [(1393818, "BX", "USD"), (1404912, "KKR", "USD"), (1858681, "APO", "USD"), (1527166, "CG", "USD"),
                (1176948, "ARES", "USD"), (1880661, "TPG", "USD"), (1823945, "OWL", "USD"), (1433642, "HLNE", "USD"),
                (1796022, "STEP", "USD"), (1287750, "ARCC", "USD")]
PE_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                        ("us-gaap", "GrossInvestmentIncomeOperating")],
            "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                       ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
            "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "NetIncomeLossAvailableToCommonStockholdersBasic"), ("us-gaap", "ProfitLoss")],
            "assets": [("us-gaap", "Assets")],
            "equity": [("us-gaap", "StockholdersEquity"), ("us-gaap", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest")]}


def sec_pe():
    """Annual figures of America's listed private markets managers (Blackstone, KKR, Apollo, Carlyle, Ares, TPG, Blue Owl),
    two advisers to private markets investors (Hamilton Lane, StepStone) and the largest business development company, a
    listed private credit fund (Ares Capital), from their Forms 10-K (SEC company facts): revenue (total investment income
    for Ares Capital), pre-tax income, profit, assets and equity.  KKR and Apollo consolidate their insurers (Global
    Atlantic, Athene), so their revenue and assets include insurance."""
    return _write("sec_pe", ["ticker", "year_end", "currency"] + list(PE_ITEMS), _sec_table(PE_COMPANIES, PE_ITEMS),
                  [_sec_source(PE_ITEMS)])


FRED_PE = {"FEDFUNDS": "Federal funds effective rate (percent, monthly; Federal Reserve)",
           "BAA": "Moody's seasoned Baa corporate bond yield (percent, monthly; Moody's via FRED)",
           "DGS10": "10-year Treasury constant maturity rate (percent, daily; Federal Reserve)"}


def fred_pe():
    return _fred_write("fred_pe", FRED_PE)


AM_BLK = [(2012383, "BLK", "USD"), (1364742, "BLK0", "USD")]
AM_COMPANIES = [(1113169, "TROW", "USD"), (38777, "BEN", "USD"),
                (914208, "IVZ", "USD"), (1004434, "AMG", "USD"), (1274173, "JHG", "USD"), (1109448, "AB", "USD"),
                (1517302, "APAM", "USD"), (1056288, "FHI", "USD"), (1284812, "CNS", "USD"), (1570827, "VCTR", "USD"),
                (883237, "VRTS", "USD"), (880631, "WT", "USD"), (350894, "SEIC", "USD"), (93751, "STT", "USD"),
                (316709, "SCHW", "USD"), (1397911, "LPLA", "USD"), (820027, "AMP", "USD")]
AM_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
                        ("us-gaap", "RevenuesNetOfInterestExpense"), ("us-gaap", "RevenueFromContractWithCustomerIncludingAssessedTax")],
            "opinc": [("us-gaap", "OperatingIncomeLoss")],
            "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                       ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments")],
            "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "NetIncomeLossAvailableToCommonStockholdersBasic"), ("us-gaap", "ProfitLoss")],
            "equity": [("us-gaap", "StockholdersEquity"), ("us-gaap", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"),
                       ("us-gaap", "PartnersCapital")]}


def sec_am():
    """Annual figures of America's listed asset managers (BlackRock under its new and its old registrant, T. Rowe Price,
    Franklin Resources, Invesco, Affiliated Managers Group, Janus Henderson, AllianceBernstein, Artisan Partners, Federated
    Hermes, Cohen & Steers, Victory Capital, Virtus, WisdomTree, SEI), a custody bank that runs index funds (State Street),
    and the platforms and wealth managers (Charles Schwab, LPL Financial, Ameriprise), from their Forms 10-K (SEC company
    facts): revenue, operating income where tagged, pre-tax income, profit and shareholders' (or partners') equity.
    BlackRock's revenue is read from RevenueFromContractWithCustomerExcludingAssessedTax first, because its Revenues tag
    holds a narrower total in some years; BLK0 is the holding company it replaced in October 2024 (years to 2023)."""
    blk = dict(AM_ITEMS, revenue=[("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"), ("us-gaap", "Revenues")])
    return _write("sec_am", ["ticker", "year_end", "currency"] + list(AM_ITEMS),
                  _sec_table(AM_BLK, blk) + _sec_table(AM_COMPANIES, AM_ITEMS), [_sec_source(AM_ITEMS)])


FRED_AM = {"BOGZ1LM654090000Q": "Mutual funds; total financial assets, market value ($ million, quarterly; Federal Reserve Z.1)",
           "BOGZ1FL564090005Q": "Exchange-traded funds; total financial assets ($ million, quarterly; Federal Reserve Z.1)",
           "MMMFFAQ027S": "Money market funds; total financial assets ($ million, quarterly; Federal Reserve Z.1)",
           "BOGZ1LM653064100Q": "Mutual funds; corporate equities; asset, market value ($ million, quarterly; Federal Reserve Z.1)",
           "BOGZ1LM563064100Q": "Exchange-traded funds; corporate equities; asset, market value ($ million, quarterly; Federal Reserve Z.1)",
           "BOGZ1LM893064105Q": "All sectors; corporate equities; asset, market value ($ million, quarterly; Federal Reserve Z.1)",
           "HNOCEAQ027S": "Households and nonprofit organizations; corporate equities; asset ($ million, quarterly; Federal Reserve Z.1)",
           "BOGZ1FL594090005Q": "Pension funds; total financial assets ($ million, quarterly; Federal Reserve Z.1)",
           "BOGZ1FL574090005Q": "Private pension funds; total financial assets ($ million, quarterly; Federal Reserve Z.1)",
           "BOGZ1FL224090005Q": "State and local government employee pension funds; total financial assets ($ million, quarterly; Federal Reserve Z.1)"}


def fred_am():
    return _fred_write("fred_am", FRED_AM)


INS_COMPANIES = [(1067983, "BRK", "USD"), (80661, "PGR", "USD"), (899051, "ALL", "USD"), (86312, "TRV", "USD"), (896159, "CB", "USD"),
                 (5272, "AIG", "USD"), (874766, "HIG", "USD"), (20286, "CINF", "USD"), (11544, "WRB", "USD"), (1096343, "MKL", "USD"),
                 (913144, "RNR", "USD"), (1095073, "EG", "USD"), (947484, "ACGL", "USD"), (1099219, "MET", "USD"), (1137774, "PRU", "USD"),
                 (4977, "AFL", "USD"), (62709, "MMC", "USD"), (315293, "AON", "USD"), (354190, "AJG", "USD"), (1140536, "WTW", "USD"),
                 (1691421, "LMND", "USD"), (1788882, "ROOT", "USD")]
INS_ITEMS = {"revenue": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax")],
             "premiums": [("us-gaap", "PremiumsEarnedNet"), ("us-gaap", "PremiumsEarnedNetPropertyAndCasualty")],
             "claims": [("us-gaap", "PolicyholderBenefitsAndClaimsIncurredNet"), ("us-gaap", "IncurredClaimsPropertyCasualtyAndLiability"),
                        ("us-gaap", "BenefitsLossesAndExpenses")],
             "invest": [("us-gaap", "NetInvestmentIncome"), ("us-gaap", "InvestmentIncomeInterestAndDividend")],
             "profit": [("us-gaap", "NetIncomeLoss"), ("us-gaap", "NetIncomeLossAvailableToCommonStockholdersBasic"), ("us-gaap", "ProfitLoss")],
             "assets": [("us-gaap", "Assets")],
             "equity": [("us-gaap", "StockholdersEquity"), ("us-gaap", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest")]}


def sec_ins():
    """Annual figures of America's property-casualty insurers (Berkshire Hathaway, Progressive, Allstate, Travelers, Chubb,
    AIG, Hartford, Cincinnati Financial, W. R. Berkley, Markel), reinsurers (RenaissanceRe, Everest, Arch), life insurers
    (MetLife, Prudential, Aflac), brokers (Marsh McLennan, Aon, Arthur J. Gallagher, WTW) and two newer motor and renters
    insurers (Lemonade, Root), from their Forms 10-K (SEC company facts): revenue, premiums earned, claims and benefits
    incurred, net investment income, profit, assets and shareholders' equity."""
    return _write("sec_ins", ["ticker", "year_end", "currency"] + list(INS_ITEMS), _sec_table(INS_COMPANIES, INS_ITEMS),
                  [_sec_source(INS_ITEMS)])


FRED_INS = {"PCU9241269241261": "PPI: premiums for private passenger auto insurance (June 1998 = 100, NSA; BLS)",
            "PCU9241269241262": "PPI: premiums for homeowner's insurance (June 1998 = 100, NSA; BLS)",
            "PCU9241269241263": "PPI: premiums for commercial auto insurance (June 1998 = 100, NSA; BLS)",
            "CPIAUCSL": "CPI-U: all items (1982-84 = 100, SA; BLS)",
            "CES5552400001": "All employees: insurance carriers and related activities (thousands, monthly, SA; BLS)",
            "BOGZ1FL514090005Q": "Property-casualty insurance companies; total financial assets ($ million, quarterly; Federal Reserve Z.1)",
            "BOGZ1FL544090005Q": "Life insurance companies; total financial assets ($ million, quarterly; Federal Reserve Z.1)"}


def fred_ins():
    return _fred_write("fred_ins", FRED_INS)


IB_COMPANIES = [(886982, "GS", "USD"), (895421, "MS", "USD"), (96223, "JEF", "USD"), (1360901, "EVR", "USD"),
                (1311370, "LAZ", "USD"), (1596967, "MC", "USD"), (1626115, "PJT", "USD"), (1302215, "HLI", "USD"),
                (1230245, "PIPR", "USD"), (720672, "SF", "USD"), (720005, "RJF", "USD"), (1592386, "VIRT", "USD"),
                (1381197, "IBKR", "USD"), (1163653, "NMR", "JPY"), (312069, "BCS", "GBP"), (1159508, "DB", "EUR"),
                (1159510, "CS", "CHF")]
IB_ITEMS = {"revenue": [("us-gaap", "RevenuesNetOfInterestExpense"), ("us-gaap", "Revenues"), ("ifrs-full", "Revenue"),
                        ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax")],
            "comp": [("us-gaap", "LaborAndRelatedExpense"), ("us-gaap", "EmployeeBenefitsAndShareBasedCompensation"),
                     ("ifrs-full", "EmployeeBenefitsExpense")],
            "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
                       ("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"),
                       ("ifrs-full", "ProfitLossBeforeTax")],
            "profit": [("ifrs-full", "ProfitLossAttributableToOwnersOfParent"), ("us-gaap", "NetIncomeLoss"),
                       ("us-gaap", "NetIncomeLossAvailableToCommonStockholdersBasic"), ("ifrs-full", "ProfitLoss"), ("us-gaap", "ProfitLoss")],
            "assets": [("ifrs-full", "Assets"), ("us-gaap", "Assets")],
            "equity": [("us-gaap", "StockholdersEquity"), ("ifrs-full", "EquityAttributableToOwnersOfParent")]}


def sec_ib():
    """Annual figures of investment banks and securities firms (Goldman Sachs, Morgan Stanley, Jefferies), advisory
    boutiques (Evercore, Lazard, Moelis, PJT, Houlihan Lokey), middle-market banks and brokers (Piper Sandler, Stifel,
    Raymond James), an electronic market maker (Virtu), an electronic broker (Interactive Brokers) and four foreign firms
    in their own currencies (Nomura in yen, Barclays in pounds, Deutsche Bank in euros, Credit Suisse in Swiss francs until
    it was taken over), from their Forms 10-K and 20-F (SEC company facts): revenue net of interest expense where tagged,
    compensation, pre-tax income, profit, assets and shareholders' equity."""
    return _write("sec_ib", ["ticker", "year_end", "currency"] + list(IB_ITEMS), _sec_table(IB_COMPANIES, IB_ITEMS),
                  [_sec_source(IB_ITEMS)])


FRED_IB = {"CES5552300001": "All employees: securities, commodity contracts, and other financial investments and related activities (thousands, monthly, SA; BLS)",
           "BOGZ1FL664090005Q": "Security brokers and dealers; total financial assets ($ million, quarterly; Federal Reserve Z.1)",
           "NCBEILQ027S": "Nonfinancial corporate business; corporate equities; liability, level ($ million, quarterly; Federal Reserve Z.1)",
           "NCBDBIQ027S": "Nonfinancial corporate business; debt securities; liability, level ($ million, quarterly; Federal Reserve Z.1)"}


def fred_ib():
    return _fred_write("fred_ib", FRED_IB)


BANK_COMPANIES = [(19617, "JPM", "USD"), (70858, "BAC", "USD"), (72971, "WFC", "USD"), (831001, "C", "USD"), (36104, "USB", "USD"),
                  (713676, "PNC", "USD"), (92230, "TFC", "USD"), (927628, "COF", "USD"), (40729, "ALLY", "USD"),
                  (35527, "FITB", "USD"), (91576, "KEY", "USD"), (1281761, "RF", "USD"), (36270, "MTB", "USD"),
                  (49196, "HBAN", "USD"), (759944, "CFG", "USD"), (1089113, "HSBC", "USD"), (1610520, "UBS", "USD"),
                  (719739, "SIVB", "USD"),
                  # the foreign banks that file Forms 20-F, in their own currencies (Part 43's landscape)
                  (67088, "MUFG", "JPY"), (1022837, "SMFG", "JPY"), (1335730, "MFG", "JPY"), (1445930, "KB", "KRW"),
                  (1263043, "SHG", "KRW"), (1264136, "WF", "KRW"), (1144967, "HDB", "INR"), (891478, "SAN", "EUR"),
                  (312069, "BCS", "GBP"), (842180, "BBVA", "EUR"), (1039765, "ING", "EUR")]


def sec_banks():
    """Annual figures of America's largest banks, its regionals, a card lender (Capital One), an online bank (Ally), Silicon
    Valley Bank until it failed, two foreign banks that report in dollars (HSBC, UBS), and the foreign banks that file
    Forms 20-F in their own currencies (MUFG, SMFG and Mizuho in yen, their years ending in March; KB, Shinhan and Woori in
    won; HDFC Bank in rupees, its years ending in March; Santander, BBVA and ING in euros; Barclays in pounds), from their
    Forms 10-K and 20-F (SEC company facts), with ``sec_travel``'s items.  Banks tag revenue in different ways, so the part
    uses profit and assets (return on assets) rather than operating margins.  Company facts can lag a 20-F by months (in
    November 2026 they held SMFG's, the Korean banks' and HDFC Bank's figures only to the year before their latest 20-F);
    the part enters the latest year from the filing itself as Register rows."""
    items = _travel_items()
    return _write("sec_banks", ["ticker", "year_end", "currency"] + list(items), _sec_table(BANK_COMPANIES, items), [_sec_source(items)])


FRED_BANKS = {"QBPBSTAS": "FDIC-insured institutions: total assets ($ thousand, quarterly; FDIC Quarterly Banking Profile)",
              "QBPBSTLKTEQK": "FDIC-insured institutions: total equity capital ($ thousand; FDIC QBP)",
              "QBPQYTIY": "FDIC-insured institutions: total interest income ($ thousand a quarter; FDIC QBP)",
              "QBPQYTIEX": "FDIC-insured institutions: total interest expense ($ thousand a quarter; FDIC QBP)",
              "QBPQYNTIY": "FDIC-insured institutions: net interest income ($ thousand a quarter; FDIC QBP)",
              "QBPQYTNIY": "FDIC-insured institutions: total noninterest income ($ thousand a quarter; FDIC QBP)",
              "QBPQYTNIEX": "FDIC-insured institutions: total noninterest expense ($ thousand a quarter; FDIC QBP)",
              "QBPQYLNLOSS": "FDIC-insured institutions: provision for loan and lease losses ($ thousand a quarter; FDIC QBP)",
              "QBPQYNTYBKNI": "FDIC-insured institutions: net income attributable to bank and noncontrolling interests ($ thousand a quarter; FDIC QBP)",
              "QBPBSNUMINST": "FDIC-insured institutions: number of institutions reporting (FDIC QBP)",
              "CORALACBN": "Charge-off rate on all loans, all commercial banks (percent, annualized, quarterly; Federal Reserve)",
              "DRALACBN": "Delinquency rate on all loans, all commercial banks (percent, quarterly; Federal Reserve)",
              "FEDFUNDS": "Effective federal funds rate (percent, monthly; Federal Reserve)",
              "SNDR": "National rate on savings deposits (percent, monthly; FDIC)",
              "GS10": "10-year Treasury constant maturity rate (percent, monthly; Federal Reserve)",
              "DPSACBM027SBOG": "Deposits, all commercial banks ($ billion, monthly, SA; Federal Reserve H.8)",
              "LOANS": "Loans and leases in bank credit, all commercial banks ($ billion, monthly, SA; Federal Reserve H.8)",
              # money: currency against deposits and reserves (Part 43's chapter on how a loan makes a deposit)
              "MBCURRCIR": "Currency in circulation ($ billion, monthly; Federal Reserve H.3/H.4.1)",
              "TOTRESNS": "Reserves of depository institutions ($ billion, monthly; Federal Reserve H.3)",
              # H.10 monthly averages, to put foreign banks' profits in dollars at the fiscal year's average rate
              "EXCHUS": "Chinese yuan renminbi to one US dollar (monthly average; Federal Reserve H.10)",
              "EXJPUS": "Japanese yen to one US dollar (monthly average; Federal Reserve H.10)",
              "EXKOUS": "South Korean won to one US dollar (monthly average; Federal Reserve H.10)",
              "EXINUS": "Indian rupees to one US dollar (monthly average; Federal Reserve H.10)",
              "EXUSEU": "US dollars to one euro (monthly average; Federal Reserve H.10)",
              "EXUSUK": "US dollars to one British pound (monthly average; Federal Reserve H.10)",
              "EXSZUS": "Swiss francs to one US dollar (monthly average; Federal Reserve H.10)"}


def fred_banks():
    return _fred_write("fred_banks", FRED_BANKS)


def fdic_hist():
    """America's banks year by year since 1934 from the FDIC's BankFind historical summary (all states and territories):
    commercial banks (CB) and savings institutions (SI), with the number of institutions, branches, employees and total
    assets ($ thousand)."""
    import json

    url = ("https://banks.data.fdic.gov/api/summary?filters=STNAME:%22All%20States%20and%20Territories%22"
           "&fields=YEAR,CB_SI,BANKS,BRANCHES,NUMEMP,ASSET&sort_by=YEAR&sort_order=ASC&limit=1000&format=json")
    rows = sorted([[int(d["YEAR"]), d["CB_SI"], d.get("BANKS"), d.get("BRANCHES"), d.get("NUMEMP"), d.get("ASSET")]
                   for d in (x["data"] for x in json.loads(_get(url))["data"])])
    return _write("fdic_hist", ["year", "type", "institutions", "branches", "employees", "assets"], rows,
                  ["https://banks.data.fdic.gov/api/summary (FDIC BankFind Suite, historical bank data; CB commercial "
                   "banks, SI savings institutions; assets in $ thousand)"])


def fdic_failures():
    """Every failure and assisted transaction of an FDIC-insured institution since 1934 from the FDIC's BankFind failures
    list, counted by year, with the failed banks' assets and the estimated cost to the insurance funds ($ thousand)."""
    import json

    url = ("https://banks.data.fdic.gov/api/failures?fields=FAILYR,QBFASSET,COST&sort_by=FAILDATE&sort_order=ASC"
           "&limit=10000&format=json")
    by = {}
    for d in (x["data"] for x in json.loads(_get(url))["data"]):
        y = by.setdefault(int(d["FAILYR"]), [0, 0.0, 0.0])
        y[0] += 1
        y[1] += float(d.get("QBFASSET") or 0)
        y[2] += float(d.get("COST") or 0)
    rows = [[y, n, round(a), round(c)] for y, (n, a, c) in sorted(by.items())]
    return _write("fdic_failures", ["year", "failures", "assets", "cost"], rows,
                  ["https://banks.data.fdic.gov/api/failures (FDIC BankFind Suite, bank failures and assistance "
                   "transactions since 1934; assets and estimated cost in $ thousand)"])


BIS_CREDIT = "US+XM+GB+JP+KR+CN+IN"


def bis_credit():
    """Credit to the private non-financial sector from all lenders (A) and from banks (B), as a percentage of GDP, at
    market value and adjusted for breaks (BIS total credit statistics, quarterly), for America, the euro area, Britain,
    Japan, Korea, China and India: the share that comes from banks tells a bank-based system from a market-based one."""
    import io

    url = (f"https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q.{BIS_CREDIT}.P.A+B.M.770.A"
           "?format=csv&startPeriod=2000-Q1")
    rows = [[d["BORROWERS_CTY"], d["TC_LENDERS"], d["TIME_PERIOD"], float(d["OBS_VALUE"])]
            for d in csv.DictReader(io.StringIO(_get(url).decode())) if d.get("OBS_VALUE")]
    return _write("bis_credit", ["economy", "lenders", "quarter", "pct_gdp"], rows,
                  ["https://stats.bis.org (BIS total credit statistics, WS_TC: credit to the private non-financial "
                   "sector, % of GDP; lenders A all sectors, B banks)"])


AI_COMPANIES = [(1045810, "NVDA", "USD"), (2488, "AMD", "USD"), (1730168, "AVGO", "USD"), (723125, "MU", "USD"),
                (1046179, "TSM", "TWD"), (1835632, "MRVL", "USD"), (1596532, "ANET", "USD"), (1375365, "SMCI", "USD"),
                (1571996, "DELL", "USD"), (1674101, "VRT", "USD"), (789019, "MSFT", "USD"), (1652044, "GOOGL", "USD"),
                (1018724, "AMZN", "USD"), (1326801, "META", "USD"), (1341439, "ORCL", "USD"), (1769628, "CRWV", "USD"),
                (1513845, "NBIS", "USD"), (1321655, "PLTR", "USD"),
                # beyond America (Forms 20-F, reporting currency): China, Europe, India
                (1577552, "BABA", "CNY"), (1329099, "BIDU", "CNY"), (937966, "ASML", "EUR"), (1000184, "SAP", "EUR"),
                (1067491, "INFY", "USD")]


def sec_ai():
    """Annual figures of the chip designers and makers (Nvidia, AMD, Broadcom, Micron, TSMC in New Taiwan dollars, Marvell),
    the builders of servers and networks (Arista, Super Micro, Dell, Vertiv), the clouds and platforms (Microsoft,
    Alphabet, Amazon, Meta, Oracle), the GPU clouds (CoreWeave, Nebius) and an AI software company (Palantir), from their
    Forms 10-K and 20-F (SEC company facts), with ``sec_travel``'s items.  Nvidia's years end in late January, Microsoft's
    in June, Oracle's in May, Broadcom's in early November, Micron's in early September, Dell's in early February."""
    items = _travel_items()
    return _write("sec_ai", ["ticker", "year_end", "currency"] + list(items), _sec_table(AI_COMPANIES, items), [_sec_source(items)])


FRED_AI = {"B935RC1Q027SBEA": "Private fixed investment: computers and peripheral equipment ($ billion, SAAR; BEA)",
           "B852RC1Q027SBEA": "Imports of goods: computers, peripherals and parts ($ billion, SAAR; BEA)",
           "CES5051800001": "All employees: computing infrastructure providers, data processing, web hosting and related services (thousands, SA; BLS)",
           "GDP": "Gross domestic product ($ billion, SAAR; BEA)",
           "EXCHUS": "Chinese yuan to one US dollar (monthly average; Federal Reserve H.10)",
           "EXUSEU": "US dollars to one euro (monthly average; Federal Reserve H.10)",
           "EXKOUS": "South Korean won to one US dollar (monthly average; Federal Reserve H.10)",
           "EXINUS": "Indian rupees to one US dollar (monthly average; Federal Reserve H.10)"}


def fred_ai():
    return _fred_write("fred_ai", FRED_AI)


MUSIC_COMPANIES = [(1639920, "SPOT", "EUR"), (1319161, "WMG", "USD"), (1335258, "LYV", "USD"), (1824403, "RSVR", "USD"),
                   (1744676, "TME", "CNY"), (908937, "SIRI", "USD"), (1400891, "IHRT", "USD"), (1952073, "MSGE", "USD"),
                   (1795250, "SPHR", "USD"), (1475115, "EB", "USD"), (1856031, "SEAT", "USD"), (1564708, "NWSA", "USD"),
                   (866729, "SCHL", "USD"), (107140, "WLY", "USD"), (938323, "PSO", "GBP"), (1634117, "BNED", "USD")]


def sec_music():
    """Annual figures of a streaming service (Spotify, in euros), a record and music-publishing company (Warner Music), a
    catalogue owner (Reservoir), Tencent Music (in yuan), radio (SiriusXM, iHeartMedia), live music and ticketing (Live
    Nation, Madison Square Garden Entertainment, Sphere, Eventbrite, Vivid Seats) and books (News Corp, whose segments
    include HarperCollins; Scholastic; Wiley; Pearson, in pounds; Barnes & Noble Education), from their Forms 10-K and 20-F
    (SEC company facts), with ``sec_travel``'s items.  Warner Music's years end in September, News Corp's in June,
    Scholastic's in May, Wiley's in April, Reservoir's in March."""
    items = _travel_items()
    return _write("sec_music", ["ticker", "year_end", "currency"] + list(items), _sec_table(MUSIC_COMPANIES, items), [_sec_source(items)])


FRED_MUSIC = {"REVEF51222ALLEST": "Revenue: integrated record production and distribution, NAICS 51222 ($ million, annual; Census SAS)",
              "REVEF51223ALLEST": "Revenue: music publishers, NAICS 51223 ($ million, annual; Census SAS)",
              "AIES51223RCT00US": "Revenue: music publishers, NAICS 51223 ($ thousand, annual; Census AIES)",
              "REVEF51113ALLEST": "Revenue: book publishers, NAICS 51113 ($ million, annual; Census SAS)",
              "AIES51113RCT00US": "Revenue: book publishers, NAICS 51113 ($ thousand, annual; Census AIES)",
              "REVEF7113ALLEST": "Revenue: promoters of performing arts, sports and similar events, NAICS 7113 ($ million, annual; Census SAS)",
              "AIES7113RCT00US": "Revenue: promoters of performing arts, sports and similar events, NAICS 7113 ($ thousand, annual; Census AIES)",
              "CUUR0000SS62031": "CPI-U: admission to movies, theaters and concerts (December 1997 = 100, NSA; BLS)",
              "CUUR0000SERG02": "CPI-U: recreational books (December 1997 = 100, NSA; BLS)",
              "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_music():
    return _fred_write("fred_music", FRED_MUSIC)


FRED_GAMES = {"PCU5112105112107": "PPI: software publishers, game software publishing (December 2013 = 100, NSA; BLS)",
              "CUUR0000SERE01": "CPI-U: toys (December 1977 = 100 rebased by the BLS, NSA)",
              "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_games():
    return _fred_write("fred_games", FRED_GAMES)


GAME_COMPANIES = [(946581, "TTWO", "USD"), (712515, "EA", "USD"), (718877, "ATVI", "USD"), (1315098, "RBLX", "USD"),
                  (1810806, "U", "USD"), (1828016, "PLTK", "USD"), (1326380, "GME", "USD"), (1743759, "CRSR", "USD"),
                  (1032975, "LOGI", "USD"), (1703399, "SE", "USD"), (1110646, "NTES", "CNY"), (1723690, "BILI", "CNY")]


def sec_games():
    """Annual figures of the game publishers (Take-Two, Electronic Arts until it was taken private in 2026, Activision
    Blizzard until Microsoft bought it in 2023), Roblox, Unity, Playtika, GameStop, Corsair and Logitech, Sea (Garena) and,
    in yuan, NetEase and Bilibili, from their Forms 10-K and 20-F (SEC company facts), with ``sec_travel``'s items.
    Take-Two's and Electronic Arts' years end in March, GameStop's in January, Logitech's in March."""
    items = _travel_items()
    return _write("sec_games", ["ticker", "year_end", "currency"] + list(items), _sec_table(GAME_COMPANIES, items), [_sec_source(items)])


FRED_MEDIA = {"CUUR0000SERA02": "CPI-U: cable, satellite and live streaming television service (December 1983 = 100, NSA; BLS)",
              "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
              "IPUJN5121W200000000": "Employment in motion picture and video industries, NAICS 5121 (thousands, annual; BLS)",
              "PCU515120515120": "PPI: television broadcasting stations (June 2001 = 100, NSA; BLS)"}


def fred_media():
    return _fred_write("fred_media", FRED_MEDIA)


MEDIA_COMPANIES = [(1065280, "NFLX", "USD"), (1744489, "DIS", "USD"), (1001039, "DIS0", "USD"), (1437107, "WBD", "USD"),
                   (813828, "PARA", "USD"), (1166691, "CMCSA", "USD"), (1091667, "CHTR", "USD"), (1754301, "FOXA", "USD"),
                   (1428439, "ROKU", "USD"), (1639920, "SPOT", "EUR"), (1411579, "AMC", "USD"), (1385280, "CNK", "USD"),
                   (921582, "IMAX", "USD"), (2052959, "LION", "USD"), (908937, "SIRI", "USD"), (1142417, "NXST", "USD"),
                   (1971213, "SBGI", "USD"), (43196, "GTN", "USD"), (1514991, "AMCX", "USD"), (1484769, "FUBO", "USD"),
                   (313838, "SONY", "JPY"), (1722608, "IQ", "CNY"), (2041610, "PSKY", "USD")]


def sec_media():
    """Annual figures of the streamers and media groups (Netflix, Disney and its predecessor company before 2019, Warner
    Bros. Discovery, Paramount, Comcast, Fox), a cable operator (Charter), Roku, Spotify (in euros), the cinema chains
    (AMC, Cinemark) and IMAX, a studio (Lionsgate), SiriusXM, broadcasters (Nexstar, Sinclair, Gray), AMC Networks, Fubo,
    Sony (in yen), iQiyi (in yuan) and Paramount Skydance (from 2025), from their Forms 10-K and 20-F (SEC company facts), in billions of the reporting
    currency, with ``sec_travel``'s items.  Disney's years end around 30 September, Sony's in March, Lionsgate's in March."""
    items = _travel_items()
    return _write("sec_media", ["ticker", "year_end", "currency"] + list(items), _sec_table(MEDIA_COMPANIES, items), [_sec_source(items)])


FRED_ADS = {"WPU36": "PPI: advertising space and time sales (June 2009 = 100, NSA; BLS)",
            "WPU362101": "PPI: broadcast and network television advertising time sales (December 2008 = 100, NSA; BLS)",
            "WPU361": "PPI: advertising space sales in periodicals, newspapers, directories and mailing lists (June 2009 = 100, NSA; BLS)",
            "WPU363": "PPI: radio advertising time sales (March 2009 = 100, NSA; BLS)",
            "WPU366101": "PPI: internet advertising sales (December 2022 = 100, NSA; BLS)",
            "PCU541810541810": "PPI: advertising agencies (June 1995 = 100, NSA; BLS)",
            "IPUJN511110W200000000": "Employment of newspaper publishers, NAICS 511110 (thousands, annual; BLS)",
            "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)"}


def fred_ads():
    return _fred_write("fred_ads", FRED_ADS)


AD_COMPANIES = [(1652044, "GOOGL", "USD"), (1326801, "META", "USD"), (1018724, "AMZN", "USD"), (789019, "MSFT", "USD"),
                (1671933, "TTD", "USD"), (1751008, "APP", "USD"), (1595974, "MGNI", "USD"), (1422930, "PUBM", "USD"),
                (1819928, "DV", "USD"), (1576427, "CRTO", "USD"), (29989, "OMC", "USD"), (51644, "IPG", "USD"),
                (806968, "WPP", "GBP"), (1506293, "PINS", "USD"), (1564408, "SNAP", "USD"), (1713445, "RDDT", "USD"),
                (71691, "NYT", "USD"), (1564708, "NWSA", "USD"), (1090425, "LAMR", "USD"), (1579877, "OUT", "USD"),
                (1840502, "TBLA", "USD"), (1084048, "ZD", "USD"), (1329099, "BIDU", "CNY")]


def sec_ads():
    """Annual figures of the two largest advertising platforms and the other sellers of ads (Amazon, Microsoft, Pinterest,
    Snap, Reddit, Baidu), the companies between advertiser and publisher (The Trade Desk, AppLovin, Magnite, PubMatic,
    DoubleVerify, Criteo, Taboola), the agency groups (Omnicom, Interpublic until Omnicom bought it in 2025, WPP in
    pounds), publishers (The New York Times, News Corp, Ziff Davis) and billboard owners (Lamar, Outfront), from their
    Forms 10-K and 20-F (SEC company facts), in billions of the reporting currency (Baidu in yuan), with ``sec_travel``'s
    items.  News Corp's years end in June."""
    items = _travel_items()
    return _write("sec_ads", ["ticker", "year_end", "currency"] + list(items), _sec_table(AD_COMPANIES, items), [_sec_source(items)])


CLOUD_COMPANIES = [(1018724, "AMZN", "USD"), (1652044, "GOOGL", "USD"), (789019, "MSFT", "USD"), (1326801, "META", "USD"),
                   (1341439, "ORCL", "USD"), (1101239, "EQIX", "USD"), (1297996, "DLR", "USD"), (1020569, "IRM", "USD"),
                   (1769628, "CRWV", "USD"), (1571996, "DELL", "USD"), (1375365, "SMCI", "USD"), (1645590, "HPE", "USD"),
                   (1674101, "VRT", "USD"), (1596532, "ANET", "USD"), (858877, "CSCO", "USD"), (1086222, "AKAM", "USD"),
                   (1477333, "NET", "USD"), (936395, "CIEN", "USD"), (1868275, "CEG", "USD"), (1692819, "VST", "USD"),
                   (1144879, "APLD", "USD"), (1577552, "BABA", "CNY")]


def sec_cloud():
    """Annual figures of the cloud providers and their parents, data-centre landlords, an AI cloud (CoreWeave), the makers
    of servers, networking and power and cooling equipment, content delivery networks and two power producers, from their
    Forms 10-K and 20-F (SEC company facts), in billions of the reporting currency (Alibaba in yuan), with ``sec_travel``'s
    items (long-term debt and depreciation).  Fiscal years end in June (Microsoft), May (Oracle, Applied Digital), January
    (Dell, Hewlett Packard Enterprise in October), late July (Cisco), late June (Super Micro), March (Alibaba) or December."""
    items = _travel_items()
    return _write("sec_cloud", ["ticker", "year_end", "currency"] + list(items),
                  _sec_table(CLOUD_COMPANIES, items), [_sec_source(items)])


def census_dc():
    """The Census Bureau's value of private construction put in place by month, seasonally adjusted annual rate, in
    millions of dollars: total nonresidential, office and its data-centre component (reported since 2014)."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get("https://www.census.gov/construction/c30/xlsx/privsatime.xlsx")), read_only=True,
                                data_only=True)
    rows = list(wb.worksheets[0].iter_rows(values_only=True))
    head = [str(c or "") for c in rows[3]]
    want = {"Nonresidential": "nonresidential", "Office": "office", "Data center": "data_center"}
    cols = {want[h]: i for i, h in enumerate(head) if h in want}
    mon = {m: k + 1 for k, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))}
    out = []
    for r in rows[4:]:
        d = str(r[0] or "")
        if len(d) < 6 or d[:3] not in mon:
            continue
        if not d[4:6].isdigit():
            continue
        yy = int(d[4:6])
        y = (2000 if yy < 70 else 1900) + yy
        for k, i in cols.items():
            if isinstance(r[i], (int, float)):
                out.append([k, f"{y}-{mon[d[:3]]:02d}", float(r[i])])
    return _write("census_dc", ["series", "month", "value"], out,
                  ["https://www.census.gov/construction/c30/xlsx/privsatime.xlsx (Value of Private Construction Put in Place, "
                   "seasonally adjusted annual rate, millions of dollars; p = preliminary, r = revised)"])


FRED_CLOUD = {"PCU518210518210": "PPI: computing infrastructure, data processing and web hosting (December 2000 = 100, NSA; BLS)",
              "CES5051800001": "All employees: computing infrastructure providers, data processing, web hosting (thousands, SA; BLS)",
              "APU000072610": "Average price: electricity per kWh, US city average (dollars, NSA; BLS)",
              "CPIAUCNS": "CPI-U: all items (1982-84 = 100, NSA; BLS)",
              "IPG2211A2N": "Industrial production: electric power generation, transmission and distribution (2017 = 100, NSA; Fed)"}


def fred_cloud():
    return _fred_write("fred_cloud", FRED_CLOUD)


# --- the Board (SYLLABUS §2.6): the same ten rows for every industry ---------------------------------------------------
def bea_va_lines():
    """Value added by industry in current dollars (BEA's TVA105-A), every line of the table, 2005-2025: the Board's value
    added, its share of GDP and its fall in the last two downturns.  Line numbers are those of ``bea_real.csv``, so a line's real growth sits beside it."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx")), read_only=True)
    rows = list(wb["TVA105-A"].iter_rows(values_only=True))
    hdr = [r for r in rows if r and r[0] == "Line"][0]
    years = [str(y) for y in range(2005, 2026)]
    idx = {str(h).strip(): i for i, h in enumerate(hdr) if h is not None}
    out = []
    for r in rows:
        if r and r[0] and str(r[0]).strip().isdigit():
            out.append([int(r[0]), str(r[1]).strip()] + [r[idx[y]] if isinstance(r[idx[y]], (int, float)) else ""
                                                         for y in years])
    return _write("bea_va_lines", ["line", "industry"] + years, out,
                  [BEA + "Release/XLS/GDPxInd/ValueAdded.xlsx (TVA105-A, value added by industry, millions of current "
                         "dollars; published 2026-09-30)"])


def susb_naics():
    """Statistics of US Businesses, 2022: employer firms, establishments, employment, payroll and receipts for the
    United States, every NAICS code from two to six digits, all enterprise sizes together: the Board's revenue pool and
    employment.  Not covered by the Census Bureau's survey: crop and animal production, railroads, the Postal Service,
    private households and public administration."""
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(_get(SUSB + "us_state_naics_detailedsizes_2022.xlsx")), read_only=True)
    out = []
    for r in wb.worksheets[0].iter_rows(values_only=True):
        if r and r[0] == "00" and r[4] == "01: Total":
            out.append([r[2], r[3], r[5], r[6], r[7], r[9], r[11]])
        elif out and r and r[0] not in ("00", None):
            break
    return _write("susb_naics_2022", ["naics", "industry", "firms", "establishments", "employment", "payroll_k",
                                      "receipts_k"], out,
                  [SUSB + "us_state_naics_detailedsizes_2022.xlsx (Statistics of US Businesses, 2022, United States, all "
                          "enterprise sizes; released 2025-04-10; payroll and receipts in $1,000)"])


def damodaran_board():
    """Aswath Damodaran's industry averages for US companies, January 2026: gross and operating margins and research
    and development as shares of revenue (``margin.xls``), and revenue per dollar of invested capital (``capex.xls``).
    Each is an aggregate over his industry's listed companies (summed numerators over summed denominators)."""
    import xlrd

    def sheet(name):
        book = xlrd.open_workbook(file_contents=_get(DAMODARAN + "datasets/" + name))
        s = book.sheet_by_index(book.nsheets - 1)
        out, cols = {}, None
        for r in range(s.nrows):
            row = [str(s.cell_value(r, c)).strip() for c in range(s.ncols)]
            if cols is None:
                if row and row[0].lower().startswith("industry"):
                    cols = row
                continue
            if row[0] and not row[0].lower().startswith("total"):
                out[row[0]] = {cols[c]: s.cell_value(r, c) for c in range(1, s.ncols)}
        return out
    m, c = sheet("margin.xls"), sheet("capex.xls")
    num = lambda v: v if isinstance(v, float) else ""  # noqa: E731
    out = [[k, num(v["Number of firms"]), num(v["Gross Margin"]), num(v["Pre-tax Unadjusted Operating Margin"]),
            num(v["R&D/Sales"]), num(c.get(k, {}).get("Sales/ Invested Capital (LTM)", ""))] for k, v in m.items()]
    return _write("damodaran_board", ["name", "firms", "gross_margin", "op_margin", "rnd_sales", "sales_to_capital"], out,
                  [DAMODARAN + "datasets/margin.xls and datasets/capex.xls (Aswath Damodaran, NYU Stern, 'Margins by "
                               "sector' and 'Capital expenditures by sector', US companies, data of January 2026)"])


JOBS = {"bea_va_lines": bea_va_lines, "susb_naics": susb_naics, "damodaran_board": damodaran_board, "sec_deathcare": sec_deathcare, "census_deaths": census_deaths, "census_deathcare": census_deathcare, "bls_funeral": bls_funeral, "fred_deathcare": fred_deathcare, "census_dental": census_dental, "fred_diligence": fred_diligence, "sec_analyst": sec_analyst, "fred_analyst": fred_analyst, "bls_analysts": bls_analysts, "wb_regimes": wb_regimes, "pew_newspapers": pew_newspapers, "eia_coal": eia_coal, "fred_decline": fred_decline, "sec_decline": sec_decline, "gcat_launch": gcat_launch, "owid_launch_cost": owid_launch_cost, "bds_age": bds_age, "sec_birth": sec_birth, "sec_giants": sec_giants, "sec_segments": sec_segments, "fred_choke": fred_choke, "owid_transition": owid_transition, "doe_battery": doe_battery, "eia_aeo_solar": eia_aeo_solar, "sec_transition": sec_transition, "fred_transition": fred_transition, "sec_sport": sec_sport, "fred_sport": fred_sport, "sec_out": sec_out, "fred_out": fred_out, "wb_out": wb_out, "bls_offshore": bls_offshore, "pcaob_ap": pcaob_ap, "sec_pro": sec_pro, "fred_pro": fred_pro, "bls_oes": bls_oes, "nces_edu": nces_edu, "sec_edu": sec_edu, "fred_edu": fred_edu, "wb_edu": wb_edu, "cms_ins": cms_ins, "sec_plans": sec_plans, "wb_payers": wb_payers, "cms_nhe": cms_nhe, "sec_care": sec_care, "fred_care": fred_care, "wb_health": wb_health, "sec_tolls": sec_tolls, "fred_tolls": fred_tolls, "sec_cards": sec_cards, "fred_cards": fred_cards, "sec_pe": sec_pe, "fred_pe": fred_pe, "sec_am": sec_am, "fred_am": fred_am, "sec_ins": sec_ins, "fred_ins": fred_ins, "sec_ib": sec_ib, "fred_ib": fred_ib, "sec_banks": sec_banks, "fred_banks": fred_banks, "sec_ai": sec_ai, "fred_ai": fred_ai, "sec_music": sec_music, "fred_music": fred_music, "sec_games": sec_games, "fred_games": fred_games, "sec_media": sec_media, "fred_media": fred_media, "sec_ads": sec_ads, "fred_ads": fred_ads, "sec_cloud": sec_cloud, "census_dc": census_dc, "fred_cloud": fred_cloud, "sec_soft": sec_soft, "fred_soft": fred_soft, "sec_travel": sec_travel, "fred_travel": fred_travel, "sec_rest": sec_rest, "fred_rest": fred_rest, "sec_middle": sec_middle, "fred_middle": fred_middle, "sec_ecom": sec_ecom, "fred_ecom": fred_ecom, "sec_grocery": sec_grocery, "fred_grocery": fred_grocery, "sec_tel": sec_tel, "fred_tel": fred_tel, "sec_freight": sec_freight, "fred_freight": fred_freight, "sec_air": sec_air, "fred_air": fred_air, "dot_hubs": dot_hubs, "dot_routes": dot_routes, "sec_ship": sec_ship, "fred_ship": fred_ship, "imf_portwatch": imf_portwatch, "wb_ports": wb_ports, "sec_property": sec_property, "fred_property": fred_property, "sec_homes": sec_homes, "fred_homes": fred_homes,
        "sec_construction": sec_construction, "fred_construction": fred_construction, "bea_long": bea_long,
        "sec_fashion": sec_fashion, "fred_fashion": fred_fashion, "comtrade_apparel": comtrade_apparel,
        "fred_consumer": fred_consumer, "sec_consumer": sec_consumer, "sec_medtech": sec_medtech, "fred_medtech": fred_medtech, "fda_devices": fda_devices, "fda_510k_panels": fda_510k_panels,
        "sec_aero": sec_aero, "fred_aero": fred_aero, "sipri_milex": sipri_milex, "census_auto": census_auto, "sec_auto": sec_auto, "fred_auto": fred_auto, "owid_ev": owid_ev, "comtrade_cars": comtrade_cars,
        "sec_pharma": sec_pharma, "fred_pharma": fred_pharma, "sec_mach": sec_mach, "fred_mach": fred_mach, "owid_robots": owid_robots, "comtrade_mach": comtrade_mach,
        "eia_aeo17": eia_aeo17, "comtrade_us_m": comtrade_us_m, "bls_elec": bls_elec, "fred_elec": fred_elec, "comtrade_us": comtrade_us, "fred_chips": fred_chips, "owid_chips": owid_chips, "bls_chips": bls_chips,"sec_foreign": sec_foreign, "wb_water": wb_water, "bls_water": bls_water, "fred_waste": fred_waste, "epa_msw": epa_msw, "eia_930": eia_930, "eia_mer": eia_mer, "fred_power": fred_power, "owid_elec": owid_elec, "owid_chem": owid_chem, "fred_chem": fred_chem, "eia_ngl": eia_ngl, "eurostat_chem": eurostat_chem, "usgs_heavy": usgs_heavy, "fred_heavy": fred_heavy, "owid_co2": owid_co2, "ers_food_dollar": ers_food_dollar, "ers_costs": ers_costs, "ers_farm_income": ers_farm_income, "owid_ag": owid_ag, "fred_food": fred_food, "ne_land": ne_land, "usgs_ds140": usgs_ds140, "fred_metals": fred_metals, "sec_ifrs": sec_ifrs, "eia_gas": eia_gas, "eia_petroleum": eia_petroleum, "eia_intl": eia_intl, "eia_pump": eia_pump, "fred_energy": fred_energy, "fred_market": fred_market, "owid_tech": owid_tech, "sec_quarterly": sec_quarterly, "fred_cycle": fred_cycle, "esef_maersk": esef_maersk, "damodaran_roc": damodaran_roc, "census_conc": census_conc, "eia_power": eia_power, "fred_pay": fred_pay, "bea_real": bea_real, "sec_annual": sec_annual, "fred_prices": fred_prices, "census_susb": census_susb, "bea_va": bea_va, "wb_mfg_usd": wb_mfg_usd, "bea_hist": bea_hist, "bea_io": bea_io, "fred_jobs": fred_jobs, "wb_shares": wb_shares}
JOBS.update({"fdic_hist": fdic_hist, "fdic_failures": fdic_failures, "bis_credit": bis_credit})  # Part 43


if __name__ == "__main__":
    names = list(JOBS) if "--all" in sys.argv else sys.argv[1:]
    for n in names:
        print("wrote", JOBS[n]())
