"""Register rows for Part 15, *Semiconductors*.  Checked 2026-11-27.

Gordon Moore's articles of 1965 and 1975; TSMC's Form 20-F for 2025 and its Forms 6-K of March 2025 and October 2026;
ASML's Form 20-F for 2025; Intel's, Nvidia's and General Motors' Forms 10-K; the World Semiconductor Trade Statistics'
forecasts and releases of 2023-2026 and the Semiconductor Industry Association's release of November 2026; the Bureau of
Industry and Security's rules in the Federal Register, 2022-2026.  Series are the Filing Room's FRED, Our World in Data
and SEC extracts.
"""

from explainer.industry.register import Row, add

C = "2026-11-27"
P = (15,)
MOORE65 = "https://archive.computerhistory.org/resources/access/text/2017/03/102770822-05-01-acc.pdf"
MOORE75 = "https://www.eng.auburn.edu/~agrawvd/COURSE/E7770_Spr07/READ/Gordon_Moore_1975_Speech.pdf"
TSM20F = "https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm"
TSMQ3 = "https://www.sec.gov/Archives/edgar/data/1046179/000104617926000726/a3q26e_withguidancexfinal.htm"
TSMQ3P = "https://www.sec.gov/Archives/edgar/data/1046179/000104617926000726/a3q26presentatione006.jpg"
TSMUS = "https://www.sec.gov/Archives/edgar/data/1046179/000104617925000024/tsmcexpandinvestmentintheu.htm"
ASML = "https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm"
INTC = "https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm"
NVDA = "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm"
GM = "https://www.sec.gov/Archives/edgar/data/1467858/000146785822000034/gm-20211231.htm"
WSTS26 = "https://www.wsts.org/esraCMS/extension/media/f/WST/7618/WSTS_FC-Release-2026-May.pdf"
WSTS25 = "https://www.wsts.org/esraCMS/extension/media/f/WST/7310/WSTS_FC-Release-2025_11.pdf"
WSTS23 = "https://www.wsts.org/esraCMS/extension/media/f/WST/6254/WSTS_nr-2023_11.pdf"
WSTSQ2 = "https://www.wsts.org/76/Global-Semiconductor-Market-records-exceptional-growth-in-Q2-2026"
WSTSQ4 = "https://www.wsts.org/76/103/Global-Semiconductor-Market-grows-26-in-2025-to-796B"
SIA = "https://www.semiconductors.org/global-semiconductor-sales-increase-24-1-from-q2-2026-to-q3-2026/"
FR = "https://www.federalregister.gov/d/"


def r(key, value, unit, definition, source, url, fact, kind="official", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def tsm(key, value, unit, definition, fact="2025", **kw):
    return r(key, value, unit, definition, "Taiwan Semiconductor Manufacturing Co., Form 20-F 2025", TSM20F, fact, "filing", **kw)


def tq3(key, value, unit, definition, **kw):
    return r(key, value, unit, definition, "TSMC, Form 6-K of 15 October 2026 (third quarter 2026 results)", TSMQ3, "3Q 2026",
             "filing", **kw)


def asml(key, value, unit, definition, fact="2025", **kw):
    return r(key, value, unit, definition, "ASML Holding N.V., Form 20-F 2025", ASML, fact, "filing", **kw)


def wsts(key, value, unit, definition, fact, url=WSTS26, src="WSTS, Spring 2026 forecast (May 2026)", **kw):
    return r(key, value, unit, definition, f"World Semiconductor Trade Statistics, {src}", url, fact, "tracker", **kw)


def fr(key, value, unit, definition, cite, doc, fact):
    return r(key, value, unit, definition, f"Bureau of Industry and Security, {cite}", FR + doc, fact)


add(
    # Moore
    r("moore.1965.rate", 2, "x a year", "growth of 'the complexity for minimum component costs': 'roughly a factor of two "
      "per year'", "G. E. Moore, 'Cramming more components onto integrated circuits', Electronics 38 (8), 19 April 1965",
      MOORE65, "1965-04-19", "study"),
    r("moore.1965.target", 65000, "components", "'by 1975, the number of components per integrated circuit for minimum "
      "cost will be 65,000'", "G. E. Moore, Electronics, 19 April 1965", MOORE65, "forecast for 1975", "study"),
    r("moore.1975.years", 2, "years", "the revised slope: 'a doubling every two years, rather than every year, by the end "
      "of the decade'", "G. E. Moore, 'Progress in Digital Integrated Electronics', IEDM Technical Digest 1975, pp. 11-13",
      MOORE75, "1975", "study"),
    r("moore.1975.chip", 16384, "bits", "the device plotted for 1975: a 16,384-bit charge-coupled memory chip, at the "
      "complexity the annual doubling predicted", "G. E. Moore, IEDM 1975", MOORE75, "1975", "study"),
    r("moore.1961.line", 25, "micrometres", "line width of the first integrated circuits of 1961 ('1 mil (~25 "
      "micrometers)')", "G. E. Moore, IEDM 1975", MOORE75, "1961", "study"),
    r("moore.1975.line", 5, "micrometres", "line width of the 1975 device", "G. E. Moore, IEDM 1975", MOORE75, "1975", "study"),
    # TSMC
    tsm("tsm.founded", 1987, "year", "TSMC 'pioneered the pure-play foundry business model when it was founded in 1987'",
        fact="1987"),
    tsm("tsm.customers", 534, "customers", "customers served in 2025 (12,682 products, 305 process technologies)"),
    tsm("tsm.products", 12682, "products", "products manufactured in 2025"),
    tsm("tsm.capacity", 17, "million wafers", "annual capacity in 12-inch equivalent wafers ('exceeded 17 million')"),
    tsm("tsm.ship.2023", 12.002, "million wafers", "12-inch equivalent wafer shipments", fact="2023"),
    tsm("tsm.ship.2024", 12.910, "million wafers", "12-inch equivalent wafer shipments", fact="2024"),
    tsm("tsm.ship.2025", 15.022, "million wafers", "12-inch equivalent wafer shipments"),
    tsm("tsm.rev.2025.usd", 121.423, "$ billion", "net revenue (NT$3,809,054 million)"),
    tsm("tsm.rev.2025", 3809.054, "NT$ billion", "net revenue"),
    tsm("tsm.rev.2024", 2894.308, "NT$ billion", "net revenue", fact="2024"),
    tsm("tsm.rev.2023", 2161.736, "NT$ billion", "net revenue", fact="2023"),
    tsm("tsm.gm.2023", 54.4, "%", "gross margin", fact="2023"),
    tsm("tsm.gm.2024", 56.1, "%", "gross margin", fact="2024"),
    tsm("tsm.gm.2025", 59.9, "%", "gross margin"),
    tsm("tsm.ni.2025.usd", 54.116, "$ billion", "net income attributable to shareholders of the parent"),
    tsm("tsm.capex.2025.usd", 40.895, "$ billion", "capital expenditures (NT$1,272,411 million)"),
    tsm("tsm.capex.2026", 54, "$ billion", "capital expenditures expected in 2026", fact="2026 plan", lo=52, hi=56),
    tsm("tsm.top10", 78, "%", "share of net revenue from its ten largest customers (2023: 70%; 2024: 76%)"),
    tsm("tsm.top1", 19, "%", "share of net revenue from its largest customer (2023: 25%; 2024: 22%)"),
    tsm("tsm.top2", 17, "%", "share of net revenue from its second largest customer (2023: 11%; 2024: 12%)"),
    tsm("tsm.staff", 90557, "employees", "employees at 31 December 2025"),
    tsm("tsm.staff.2023", 76478, "employees", "employees at 31 December 2023", fact="2023"),
    tsm("tsm.staff.2024", 83825, "employees", "employees at 31 December 2024", fact="2024"),
    tsm("tsm.chips_grant", 6.6, "$ billion", "CHIPS Act direct funding the US Department of Commerce agreed to award TSMC "
        "Arizona (November 2024), with up to $5 billion of loans", fact="2024-11"),
    tsm("tsm.esmc_aid", 5, "€ billion", "state aid Germany agreed for ESMC, TSMC's Dresden subsidiary, under the European "
        "Chips Act (December 2024)", fact="2024-12"),
    r("tsm.us_invest", 165, "$ billion", "TSMC's expected total investment in the United States: $65 billion under way in "
      "Phoenix plus $100 billion for three more fabs, two advanced packaging facilities and an R&D centre",
      "TSMC, Form 6-K of 4 March 2025", TSMUS, "2025-03-04", "filing"),
    tq3("tsm.q3.rev", 46.72, "$ billion", "third quarter 2026 revenue (up 41.2% on a year earlier)"),
    tq3("tsm.q3.gm", 66.4, "%", "gross margin"),
    tq3("tsm.q3.om", 58.7, "%", "operating margin"),
    tq3("tsm.q3.n2", 8, "% of wafer revenue", "2-nanometer"),
    tq3("tsm.q3.n3", 33, "% of wafer revenue", "3-nanometer"),
    tq3("tsm.q3.n5", 28, "% of wafer revenue", "5-nanometer"),
    tq3("tsm.q3.n7", 10, "% of wafer revenue", "7-nanometer"),
    r("tsm.q3.hpc", 68, "% of revenue", "high-performance computing's share of revenue (smartphone 21%, IoT 4%, automotive "
      "4%, digital consumer electronics 1%, other 2%)", "TSMC, 3Q26 earnings conference presentation, slide 5", TSMQ3P,
      "3Q 2026", "filing"),
    r("tsm.q3.phone", 21, "% of revenue", "smartphones' share of revenue", "TSMC, 3Q26 earnings conference presentation, "
      "slide 5", TSMQ3P, "3Q 2026", "filing"),
    *[r(f"tsm.q3.{k}", v, "% of revenue", f"{name}'s share of revenue", "TSMC, 3Q26 earnings conference presentation, "
        "slide 5", TSMQ3P, "3Q 2026", "filing") for k, v, name in (("iot", 4, "the internet of things"), ("auto", 4, "automotive"),
                                                                    ("dce", 1, "digital consumer electronics"), ("other", 2, "other"))],
    *[tsm(f"tsm.plat.{k}.{y}", v, "% of revenue", f"{name}'s share of net revenue in {y} (20-F table of net revenue by "
          "platform)", fact=str(y))
      for k, name, vals in (("hpc", "high-performance computing", (43, 51, 58)), ("phone", "smartphones", (38, 35, 29)),
                            ("iot", "the internet of things", (8, 6, 5)), ("auto", "automotive", (6, 5, 5)),
                            ("dce", "digital consumer electronics", (2, 1, 1)), ("other", "other", (3, 2, 2)))
      for y, v in zip((2023, 2024, 2025), vals)],
    tsm("tsm.plat.hpc.twd.2023", 934.769, "NT$ billion", "net revenue from high-performance computing, 2023", fact="2023"),
    tsm("tsm.plat.hpc.twd.2025", 2192.931, "NT$ billion", "net revenue from high-performance computing, 2025 (up 48% on 2024)"),
    # ASML
    asml("asml.rev", 32.7, "€ billion", "total net sales (2024: €28.3 billion)"),
    asml("asml.gm", 52.8, "%", "gross margin"),
    asml("asml.ni", 9.6, "€ billion", "net income"),
    asml("asml.units", 327, "systems", "lithography systems sold (2024: 418; 2023: 449)"),
    asml("asml.euv", 48, "systems", "EUV systems recognized (2024: 44)"),
    asml("asml.only", 1, "maker", "'ASML is currently the world's only manufacturer of EUV lithography systems'"),
    # Intel
    r("intc.foundry.loss.2023", 7.1, "$ billion", "Intel Foundry segment operating loss", "Intel Corporation, Form 10-K 2025",
      INTC, "2023", "filing"),
    r("intc.foundry.loss.2024", 13.3, "$ billion", "Intel Foundry segment operating loss", "Intel Corporation, Form 10-K 2025",
      INTC, "2024", "filing"),
    r("intc.foundry.loss.2025", 10.3, "$ billion", "Intel Foundry segment operating loss", "Intel Corporation, Form 10-K 2025",
      INTC, "2025", "filing"),
    r("intc.foundry.ext", 0.307, "$ billion", "Intel Foundry's revenue from external customers (2024: $159 million)",
      "Intel Corporation, Form 10-K 2025", INTC, "2025", "filing"),
    r("intc.foundry.rev", 17.8, "$ billion", "Intel Foundry segment revenue, almost all from Intel's own products",
      "Intel Corporation, Form 10-K 2025", INTC, "2025", "filing"),
    r("intc.usg.shares", 275, "million shares", "Intel shares issued to the US Department of Commerce on 27 August 2025, "
      "with 159 million more in escrow and a warrant for 241 million", "Intel Corporation, Form 10-K 2025", INTC,
      "2025-08-27", "filing"),
    # Nvidia
    r("nvda.rev", 215.938, "$ billion", "revenue, fiscal year to 25 January 2026 (FY2025: $130.5 billion)",
      "NVIDIA Corporation, Form 10-K FY2026", NVDA, "FY2026", "filing"),
    r("nvda.dc", 193.737, "$ billion", "Data Center revenue, FY2026 (FY2025: $115.2 billion; FY2024: $47.5 billion)",
      "NVIDIA Corporation, Form 10-K FY2026", NVDA, "FY2026", "filing"),
    r("nvda.dc.2024", 47.525, "$ billion", "Data Center revenue, FY2024", "NVIDIA Corporation, Form 10-K FY2026", NVDA,
      "FY2024", "filing"),
    r("nvda.gm", 71.1, "%", "gross margin, FY2026 (FY2025: 75.0%)", "NVIDIA Corporation, Form 10-K FY2026", NVDA, "FY2026",
      "filing"),
    r("nvda.h20", 4.5, "$ billion", "charge in the first quarter of FY2026 for H20 inventory and purchase obligations after "
      "the US required a licence to export it to China", "NVIDIA Corporation, Form 10-K FY2026", NVDA, "2025-04", "filing"),
    # GM, the shortage
    r("gm.shortage", 2021, "year", "'The impact on production in 2021 due to the ongoing semiconductor supply shortage "
      "exceeded the impact of production suspensions in 2020 due to the COVID-19 pandemic'", "General Motors, Form 10-K 2021",
      GM, "2021", "filing"),
    # WSTS and SIA
    wsts("wsts.2022", 574.084, "$ billion", "world semiconductor sales", "2022", url=WSTS23, src="Fall 2023 forecast"),
    wsts("wsts.mem.2022", 129.767, "$ billion", "world memory sales", "2022", url=WSTS23, src="Fall 2023 forecast"),
    wsts("wsts.2024", 630.549, "$ billion", "world semiconductor sales", "2024", url=WSTS25, src="Autumn 2025 forecast"),
    wsts("wsts.mem.2024", 165.516, "$ billion", "world memory sales (+79.3% on 2023)", "2024", url=WSTS25, src="Autumn 2025 forecast"),
    wsts("wsts.2025", 795.640, "$ billion", "world semiconductor sales (+26.2%)", "2025"),
    wsts("wsts.mem.2025", 230.042, "$ billion", "world memory sales", "2025"),
    wsts("wsts.logic.2025", 299.547, "$ billion", "world logic sales", "2025"),
    wsts("wsts.analog.2025", 86.519, "$ billion", "world analog sales", "2025"),
    wsts("wsts.micro.2025", 84.867, "$ billion", "world microprocessor and microcontroller sales", "2025"),
    wsts("wsts.other.2025", 94.664, "$ billion", "discretes, optoelectronics and sensors", "2025"),
    wsts("wsts.2026f", 1511.248, "$ billion", "forecast world semiconductor sales, 2026 (+89.9%)", "2026 forecast (May 2026)"),
    wsts("wsts.mem.2026f", 803.941, "$ billion", "forecast memory sales, 2026 (+249.5%)", "2026 forecast (May 2026)"),
    wsts("wsts.2027f", 1913.683, "$ billion", "forecast world semiconductor sales, 2027", "2027 forecast (May 2026)"),
    wsts("wsts.am.2026f", 112.0, "%", "forecast growth of sales in the Americas, 2026", "2026 forecast (May 2026)"),
    wsts("wsts.aut.2026f", 975.460, "$ billion", "the Autumn 2025 forecast of 2026 world sales ('Global Semiconductor "
         "Market Approaches $1T in 2026')", "forecast made December 2025", url=WSTS25, src="Autumn 2025 forecast"),
    wsts("wsts.aut.mem.2026f", 294.821, "$ billion", "the Autumn 2025 forecast of 2026 memory sales", "forecast made December 2025",
         url=WSTS25, src="Autumn 2025 forecast"),
    wsts("wsts.h1.2026", 702, "$ billion", "world semiconductor sales in the first half of 2026 (+102% on a year earlier)",
         "2026 H1", url=WSTSQ2, src="Q2 2026 release"),
    wsts("wsts.q2calc.2026", 1655, "$ billion", "WSTS's recalculated 2026 total after the second quarter (+108%)",
         "2026 estimate (August 2026)", url=WSTSQ2, src="Q2 2026 release"),
    r("sia.q3.2026", 517.7, "$ billion", "world semiconductor sales in the third quarter of 2026 (+24.1% on the second)",
      "Semiconductor Industry Association, press release of 3 November 2026 (WSTS data)", SIA, "3Q 2026", "tracker"),
    r("sia.sep.2026", 172.6, "$ billion", "world semiconductor sales in September 2026 (three-month moving average, +146.8% on "
      "a year earlier)", "Semiconductor Industry Association, press release of 3 November 2026", SIA, "2026-09", "tracker"),
    wsts("wsts.q4.2025", 238.9, "$ billion", "world semiconductor sales in the fourth quarter of 2025 (+38.4% on a year "
         "earlier)", "4Q 2025", url=WSTSQ4, src="Q4 2025 release (6 March 2026)"),
    r("sia.q3.growth", 24.1, "%", "growth of world sales from the second to the third quarter of 2026; 'more than 20% "
      "quarter-to-quarter for the third consecutive quarter'", "Semiconductor Industry Association, press release of 3 "
      "November 2026 (WSTS data)", SIA, "3Q 2026", "tracker"),
    # export controls
    fr("bis.2022", 2022, "year", "controls on advanced computing chips, computers containing them and certain chipmaking "
       "equipment for China (87 FR 62186, effective 7 October 2022)", "87 FR 62186 (13 October 2022)", "2022-21658", "2022-10-07"),
    fr("bis.2025", 2025, "year", "Framework for Artificial Intelligence Diffusion (90 FR 4544)", "90 FR 4544 (15 January 2025)",
       "2025-00636", "2025-01-15"),
    fr("bis.2026h200", 2026, "year", "licence review for the Nvidia H200 and lesser chips to China and Macau changed from a "
       "presumption of denial to case by case (91 FR 1684)", "91 FR 1684 (15 January 2026)", "2026-00789", "2026-01-15"),
    fr("bis.2026remote", 2026, "year", "rules on overseas data centres supplying compute to companies headquartered in "
       "countries of concern; licences for advanced chips to Indonesia, Malaysia, Singapore, Thailand and Brazil; formal "
       "rescission of the AI Diffusion Rule, 'never enforced' (91 FR 74970)", "91 FR 74970 (19 November 2026)", "2026-23529", "2026-11-19"),
    fr("bis.2023", 2023, "year", "updated controls on advanced computing chips and the computers that use them (88 FR 73458)",
       "88 FR 73458 (25 October 2023)", "2023-23055", "2023-10-25"),
    fr("bis.2024", 2024, "year", "foreign-produced direct product rule additions and refinements to controls on advanced "
       "computing and chipmaking items (89 FR 96790)", "89 FR 96790 (5 December 2024)", "2024-28270", "2024-12-05"),
    r("nvda.memsup", 3, "suppliers", "'We purchase memory from SK Hynix Inc., Micron Technology, Inc., and Samsung'; wafers "
      "from foundries 'such as' TSMC and Samsung; CoWoS packaging; assembly, testing and packaging by Hon Hai, Wistron and "
      "Fabrinet; cost of revenue covers wafer fabrication, assembly, testing and packaging, boards, memory and components",
      "NVIDIA Corporation, Form 10-K FY2026", NVDA, "FY2026", "filing"),
    r("nvda.h20.lic", 2025, "year", "in August 2025 the US government granted licences to ship certain H20 chips to certain "
      "customers in China, after requiring a licence in April 2025", "NVIDIA Corporation, Form 10-K FY2026", NVDA, "2025-08",
      "filing"),
    *[wsts(f"wsts.reg.{k}.{y}", v, "$ billion", f"semiconductor sales to {name}", y if y == "2025" else "2026 forecast (May 2026)")
      for k, name, vals in (("am", "the Americas", (256.476, 543.654)), ("ap", "Asia Pacific", (439.747, 823.900)),
                            ("eu", "Europe", (54.694, 86.643)), ("jp", "Japan", (44.723, 57.050)))
      for y, v in zip(("2025", "2026f"), vals)],
    asml("asml.nm.iline", 365, "nm", "wavelength of i-line light (mercury vapour lamps)"),
    asml("asml.nm.krf", 248, "nm", "wavelength of krypton fluoride laser light"),
    asml("asml.nm.arf", 193, "nm", "wavelength of argon fluoride laser light (deep ultraviolet)"),
    asml("asml.nm.euv", 13.5, "nm", "wavelength of extreme ultraviolet (EUV) light"),
    asml("asml.res", 100, "x", "improvement in resolution 'for over 40 years ... by two orders of magnitude'"),
    tsm("tsm.tool_life", 5, "years", "useful life over which TSMC depreciates its machinery and equipment (buildings: "
        "10-20 years)"),
)

# --- the chapters added in December 2026: the people, packaging and test, the price, the subsidy race; the landscape's
# other regions.  Checked 2026-12-03.
C2 = "2026-12-03"
ASE20F = "https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm"
AMKR = "https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm"
MU26 = "https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm"
TXN = "https://www.sec.gov/Archives/edgar/data/97476/000009747626000059/txn-20251231.htm"
CHIPSACT = "https://www.govinfo.gov/content/pkg/PLAW-117publ167/html/PLAW-117publ167.htm"
PL11921 = "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm"
EUIP = "https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_23_4518/IP_23_4518_EN.pdf"
ECA = "https://eca.europa.eu/ECAPublications/SR-2025-12/SR-2025-12_EN.pdf"
NEDO = "https://www.nedo.go.jp/content/800059304.pdf"
CCB = "https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0527/2024052700375.pdf"
PIB21 = "https://pib.gov.in/PressReleasePage.aspx?PRID=1781723"
PIB24 = "https://pib.gov.in/PressReleasePage.aspx?PRID=2010132"
SIAWF = "https://www.semiconductors.org/wp-content/uploads/2023/07/SIA_July2023_ExecSummary.pdf"
SKH = "https://news.skhynix.com/sk-hynix-announces-fy25-financial-results/"
SSQ = "https://news.samsung.com/global/samsung-electronics-announces-"
SMIC = "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0326/2026032601294.pdf"
TEL = "https://www.tel.com/ir/library/report/pjuomj00000000tf-att/fy26q4tanshin-e.pdf"
IFX = "https://www.infineon.com/row/public/documents/corporate/investors/annual-reports/2025/2025-annual-report-v01-00-en.pdf"


def r2(key, value, unit, definition, source, url, fact, kind="filing", **kw):
    return Row(key, value, unit, definition, source, url, fact, C2, kind, parts=P, **kw)


def tsm2(key, value, unit, definition, fact="2025", **kw):
    return r2(key, value, unit, definition, "Taiwan Semiconductor Manufacturing Co., Form 20-F 2025", TSM20F, fact, **kw)


def ase(key, value, unit, definition, fact="2025", **kw):
    return r2(key, value, unit, definition, "ASE Technology Holding Co., Form 20-F 2025", ASE20F, fact, **kw)


def amkr(key, value, unit, definition, fact="2025", **kw):
    return r2(key, value, unit, definition, "Amkor Technology, Form 10-K 2025", AMKR, fact, **kw)


def mu(key, value, unit, definition, fact="FY2026 (to 3 September 2026)", **kw):
    return r2(key, value, unit, definition, "Micron Technology, Form 10-K for fiscal 2026", MU26, fact, **kw)


add(
    # the people (TSMC's Form 20-F, Item 6, 'Employees')
    *[tsm2(f"tsm.staff.{k}", v, "employees", f"full-time employees at 31 December 2025: {name}")
      for k, v, name in (("managers", 9582, "managers"), ("prof", 44690, "professionals"),
                         ("assist", 11368, "assistant engineers and clericals"), ("tech", 24917, "technicians"))],
    tsm2("tsm.staff.phd", 3.6, "% of employees", "PhDs in the educational makeup at 31 December 2025 (masters 49.8%, "
         "university bachelors 29.7%, college degrees 7.0%, others 9.9%)"),
    tsm2("tsm.staff.masters", 49.8, "% of employees", "masters in the educational makeup at 31 December 2025"),
    *[tsm2(f"tsm.staff.loc.{k}", v, "employees", f"full-time employees at 31 December 2025 at {name}")
      for k, v, name in (("hsinchu", 33507, "Hsinchu Science Park"), ("south", 24702, "Southern Taiwan Science Park"),
                         ("central", 8830, "Central Taiwan Science Park"), ("taoyuan", 2413, "Taoyuan City, Taiwan"),
                         ("miaoli", 3985, "Miaoli County, Taiwan"), ("kaohsiung", 4756, "Kaohsiung Nanzih Technology Industrial Park"),
                         ("taipei", 14, "Taipei City"), ("china", 4402, "China"), ("namerica", 5290, "North America"),
                         ("europe", 209, "Europe"), ("japan", 2447, "Japan"), ("korea", 2, "Korea"))],
    tsm2("tsm.bonus.perf", 103.073, "NT$ billion", "employees' business performance bonus in relation to 2025 profits "
         "(US$3,286 million); an equal cash profit-sharing bonus of NT$103,073 million is paid in July 2026"),
    tsm2("tsm.bonus.cash", 103.073, "NT$ billion", "employees' cash profit sharing bonus in relation to 2025 profits"),
    tsm2("tsm.ecosystem", 1, "quote", "'An important aspect of our business operation is an ecosystem of interconnected "
         "semiconductor fabs, employees and suppliers ... we are able to temporarily reassign thousands of our engineers and "
         "other relevant personnel from one manufacturing site to another' (Item 3, risk factors)"),
    tsm2("tsm.abroad_costs", 1, "quote", "challenges of global expansion: 'higher costs associated with the construction of "
         "new fabs, establishing supply chains for various materials in different locations, sustaining our current level "
         "of productivity ... and recruiting and retaining talent'"),
    tsm2("tsm.wafer_share", 86, "% of net revenue", "wafer sales' share of net revenue in 2025; 'the rest ... was mainly "
         "derived from packaging and testing services, mask making, design, and royalty income'"),
    tsm2("tsm.pricing", 1, "quote", "'We establish pricing levels for specific periods of time with our customers, some of "
         "which are subject to adjustment during the course of that period to take into account market conditions'"),
    *[tsm2(f"tsm.grants.{y}", v, "NT$ billion", f"government grants received in {y} (TSMC Arizona, ESMC, JASM and TSMC "
           "Nanjing, from the US, Germany, Japan and China; note 30)", fact=str(y))
      for y, v in ((2023, 47.5459), (2024, 75.1643), (2025, 76.2588))],
    tsm2("tsm.capex.twd.2023", 949.8168, "NT$ billion", "payments for acquisition of property, plant and equipment",
         fact="2023"),
    tsm2("tsm.capex.twd.2024", 956.0065, "NT$ billion", "payments for acquisition of property, plant and equipment",
         fact="2024"),
    tsm2("tsm.capex.twd.2025", 1272.4105, "NT$ billion", "payments for acquisition of property, plant and equipment"),
    tsm2("tsm.48d", 25, "%", "'TSMC Arizona is also eligible to apply for a 25% investment grant for its qualified "
         "investments' (note 30)"),
    # the United States: chipmaking jobs and the shortfall
    r2("sia.wf.now", 345000, "jobs", "the US semiconductor industry's workforce in 2023 (design and manufacturing), "
       "projected to reach about 460,000 by 2030 (+114,800)", "SIA and Oxford Economics, 'Chipping Away' (July 2023), "
       "executive summary", SIAWF, "2023", "tracker"),
    r2("sia.wf.2030", 460000, "jobs", "projected US semiconductor workforce at the end of the decade", "SIA and Oxford "
       "Economics, 'Chipping Away' (July 2023)", SIAWF, "2030 projection", "tracker"),
    r2("sia.wf.gap", 67000, "jobs", "projected new jobs at risk of going unfilled at current degree completion rates (58% "
       "of new jobs; 39% technicians, 35% four-year engineers and computer scientists, 26% master's or PhD engineers)",
       "SIA and Oxford Economics, 'Chipping Away' (July 2023)", SIAWF, "2030 projection", "tracker"),
    # packaging and test
    ase("ase.rev", 645.3877, "NT$ billion", "operating revenues (US$20,573.4 million)"),
    ase("ase.rev.usd", 20.5734, "$ billion", "operating revenues in US dollars (the 20-F's convenience translation)"),
    ase("ase.pkg", 308.3426, "NT$ billion", "packaging revenues (gross margin 22.1%)"),
    ase("ase.test", 71.9002, "NT$ billion", "testing revenues (gross margin 31.0%)"),
    ase("ase.ems", 257.1927, "NT$ billion", "EMS (electronic manufacturing services) revenues (gross margin 9.2%)"),
    ase("ase.gm.pkg", 22.1, "%", "packaging gross margin"),
    ase("ase.gm.test", 31.0, "%", "testing gross margin"),
    ase("ase.gm", 17.7, "%", "gross margin, whole group"),
    ase("ase.labour", 11.3, "% of revenue", "labour's share of operating revenues (raw materials 48.4%, depreciation "
        "9.6%)"),
    ase("ase.staff", 105947, "employees", "employees at 31 December 2025 (direct labour 52,173; Taiwan 67,870; China "
        "19,020)"),
    ase("ase.staff.direct", 52173, "employees", "direct labour at 31 December 2025"),
    ase("ase.staff.taiwan", 67870, "employees", "employees in Taiwan at 31 December 2025"),
    amkr("amkr.rev", 6.707981, "$ billion", "net sales"),
    amkr("amkr.gm", 14.0, "%", "gross margin (2024: 14.8%; 2023: 14.5%)"),
    amkr("amkr.staff", 30800, "employees", "employees at 31 December 2025, about 95% in Asia-Pacific, 4% in Europe, 1% in "
         "the United States, across 12 countries"),
    amkr("amkr.asia", 95, "% of employees", "share of employees in the Asia-Pacific region"),
    amkr("amkr.chips", 407, "$ million", "CHIPS Act direct funding awarded by the Commerce Department in December 2024 for "
         "the Arizona Facility, under construction since the second half of 2025", fact="2024-12"),
    amkr("amkr.interposer", 1, "quote", "'2.5D technology, which utilizes high density silicon interposers to enable the "
         "integration of high-performance chips, such as high bandwidth memory and graphics processors, into a single "
         "package'"),
    amkr("amkr.prices", 1, "quote", "risk factor: 'the historical downward pressure on the prices of our packaging and "
         "test services'; 'we typically do not have long-term contracts that permit us to impose price adjustments'"),
    # the price
    mu("mu.asp.range", 200, "%", "'Over the past five fiscal years, annual percentage changes in DRAM and NAND average "
       "selling prices have ranged from an increase of approximately 200% to a decrease of approximately 50%'"),
    mu("mu.asp.dram", 180, "%", "approximate increase in DRAM average selling prices in fiscal 2026 (bit shipments up in "
       "the mid-20% range; NAND prices up about 200%)"),
    mu("mu.gm.2026", 81, "%", "gross margin, fiscal 2026"),
    mu("mu.gm.2025", 40, "%", "gross margin, fiscal 2025", fact="FY2025"),
    mu("mu.gm.2024", 22, "%", "gross margin, fiscal 2024", fact="FY2024"),
    mu("mu.dram.rev", 100.68, "$ billion", "DRAM revenue, fiscal 2026 (2025: $28.58 billion; 2024: $17.60 billion)"),
    mu("mu.sca", 1, "quote", "strategic customer agreements from the third quarter of fiscal 2026: 'take-or-pay agreements, "
       "with binding commitments for specific volumes over the multi-year contract terms ... the majority ... having "
       "pricing that is subject to minimum and maximum bands'"),
    r2("txn.products", 80000, "products", "'more than 80,000 products'; 'over 100,000 customers'; about half of revenue "
       "from customers outside the largest 50; more than 80% of 2025 revenue direct, including TI.com",
       "Texas Instruments, Form 10-K 2025", TXN, "2025"),
    r2("txn.customers", 100000, "customers", "customers ('over 100,000')", "Texas Instruments, Form 10-K 2025", TXN, "2025"),
    r2("txn.direct", 80, "% of revenue", "share of 2025 revenue sold direct, including TI.com ('more than 80%')",
       "Texas Instruments, Form 10-K 2025", TXN, "2025"),
    r2("txn.gm", 57.0, "%", "gross profit as a percentage of revenue, 2025 (2024: 58.1%)", "Texas Instruments, Form 10-K "
       "2025", TXN, "2025"),
    r2("nvda.gm.2025", 75.0, "%", "gross margin, fiscal 2025 (to January 2025)", "NVIDIA Corporation, Form 10-K FY2026",
       NVDA, "FY2025"),
    # the subsidy race
    r2("us.chips.fund", 50, "$ billion", "appropriations to the CHIPS for America Fund, fiscal 2022-2026 ($24bn, $7bn, "
       "$6.3bn, $6.1bn, $6.6bn; CHIPS Act of 2022, sec. 102)", "CHIPS Act of 2022, Public Law 117-167 (9 August 2022)",
       CHIPSACT, "2022-08-09", "official"),
    r2("us.chips.mfg", 39, "$ billion", "of the Fund, for manufacturing incentives (section 9902 of Public Law 116-283): "
       "$19bn in fiscal 2022 and $5bn a year for 2023-2026", "CHIPS Act of 2022, Public Law 117-167", CHIPSACT,
       "2022-08-09", "official"),
    r2("us.48d", 25, "%", "advanced manufacturing investment credit (26 USC 48D) as enacted", "CHIPS Act of 2022, Public "
       "Law 117-167, sec. 107", CHIPSACT, "2022-08-09", "official"),
    r2("us.48d.2026", 35, "%", "the credit raised from 25 to 35 percent for property placed in service after 31 December "
       "2025", "Public Law 119-21 (4 July 2025), sec. 70308", PL11921, "2025-07-04", "official"),
    r2("eu.chips.target", 20, "% of world market", "the Chips Act's aim 'to double its current global market share to 20% "
       "in 2030'", "European Commission, press release IP/23/4518 (21 September 2023)", EUIP, "2023-09-21", "official"),
    r2("eu.chips.budget", 3.3, "€ billion", "EU funds for the Chips for Europe Initiative, 'expected to be matched by funds "
       "from Member States'", "European Commission, press release IP/23/4518", EUIP, "2023-09-21", "official"),
    r2("eu.chips.policy", 43, "€ billion", "'a minimum of €43 billion in policy-driven investments matched by a commensurate "
       "amount of private investment', at least €86 billion in all", "European Court of Auditors, special report 12/2025, "
       "para. 05", ECA, "2025-04", "official"),
    r2("eu.chips.forecast", 11.7, "% of world market", "'It is currently predicted that its share will be only 11.7 % by "
       "2030' (a forecast in a study contracted by the Commission)", "European Court of Auditors, special report 12/2025, "
       "para. 07 and 91", ECA, "2030 forecast", "official"),
    r2("jp.nedo.budget", 2170.6, "¥ billion", "budget of the Specified Semiconductor Funding Program, FY2022-FY2030, "
       "subsidies of up to half under the 5G Promotion Act; certified plans of TSMC and JASM, Kioxia and Micron",
       "NEDO, 'Specified Semiconductor Funding Program' project sheet", NEDO, "FY2022-2030", "official"),
    r2("cn.bigfund3", 344, "RMB billion", "registered capital of China Integrated Circuit Industry Investment Fund Phase "
       "III, 'jointly established by 19 institutions including the Ministry of Finance', paid in within ten years",
       "China Construction Bank, HKEX announcement of 27 May 2024", CCB, "2024-05", "filing"),
    r2("in.ism", 76000, "₹ crore", "outlay of India's programme for semiconductors and display manufacturing ('>10 billion "
       "USD'), with fiscal support of up to 50% of a fab's project cost", "Press Information Bureau, Government of India, 15 "
       "December 2021", PIB21, "2021-12-15", "official"),
    r2("in.tata", 91000, "₹ crore", "investment in Tata Electronics' fab with PSMC at Dholera, Gujarat: 50,000 wafer starts "
       "a month, 28 nm, approved 29 February 2024", "Press Information Bureau, 29 February 2024", PIB24, "2024-02-29",
       "official"),
    r2("fx.inr.2025", 87.1468, "₹ per $", "Indian rupees to one US dollar, 2025 annual average (Federal Reserve H.10, "
       "FRED AEXINUS)", "FRED, AEXINUS", "https://fred.stlouisfed.org/series/AEXINUS", "2025", "official"),
    r2("smic.capex", 8.4035, "$ billion", "payments for property, plant and equipment, intangible assets and land-use "
       "rights, 2025 (revenue US$9,326.8 million)", "SMIC, announcement of 2025 annual results (HKEX, 26 March 2026)", SMIC,
       "2025"),
    # the landscape's other regions
    r2("skh.rev", 97.1467, "₩ trillion", "revenue, 2025 (operating profit ₩47.2063 trillion)", "SK hynix, 'SK hynix "
       "Announces FY25 Financial Results' (28 January 2026)", SKH, "2025"),
    r2("skh.ni", 42.9479, "₩ trillion", "net profit, 2025", "SK hynix, FY25 results (28 January 2026)", SKH, "2025"),
    r2("ss.ds.rev", 130.1, "₩ trillion", "Device Solutions (chips) Division revenue, 2025: the sum of its four quarters "
       "(25.1, 27.9, 33.1 and 44.0)", "Samsung Electronics, quarterly results releases for 2025", SSQ + "fourth-quarter-and-"
       "fy-2025-results", "2025"),
    r2("ss.ds.op", 24.9, "₩ trillion", "Device Solutions Division operating profit, 2025: the sum of its four quarters (1.1, "
       "0.4, 7.0 and 16.4)", "Samsung Electronics, quarterly results releases for 2025", SSQ + "fourth-quarter-and-"
       "fy-2025-results", "2025"),
    r2("smic.rev", 9.326799, "$ billion", "revenue, 2025 (2021-2024: $5.443bn, $7.273bn, $6.322bn, $8.030bn)", "SMIC, "
       "announcement of 2025 annual results (HKEX)", SMIC, "2025"),
    r2("smic.ni", 0.685131, "$ billion", "profit for the year attributable to owners of the company, 2025", "SMIC, 2025 "
       "annual results", SMIC, "2025"),
    *[r2(f"smic.{k}.{y}", v, "$ billion", f"{name}, {y} (five-year summary)", "SMIC, 2025 annual results", SMIC, str(y))
      for k, name, vals in (("rev", "revenue", (5.443112, 7.273284, 6.321560, 8.029921)),
                            ("ni", "profit attributable to owners", (1.701803, 1.817942, 0.902526, 0.492748)))
      for y, v in zip((2021, 2022, 2023, 2024), vals)],
    r2("tel.rev", 2443.533, "¥ billion", "net sales, year to 31 March 2026", "Tokyo Electron, summary of consolidated "
       "financial results for the year ended 31 March 2026", TEL, "FY to 2026-03"),
    r2("tel.ni", 574.454, "¥ billion", "net income attributable to owners of parent, year to 31 March 2026", "Tokyo "
       "Electron, results for the year ended 31 March 2026", TEL, "FY to 2026-03"),
    r2("ifx.rev", 14.662, "€ billion", "revenue, fiscal 2025 (to 30 September 2025)", "Infineon Technologies, Annual Report "
       "2025", IFX, "FY to 2025-09"),
    r2("ifx.ni", 1.015, "€ billion", "profit for the period, fiscal 2025", "Infineon Technologies, Annual Report 2025", IFX,
       "FY to 2025-09"),
)
add(
    *[r2(f"sia.wf.gap.{k}", v, "% of unfilled jobs", f"share of the projected 67,000 unfilled jobs that are {name}",
         "SIA and Oxford Economics, 'Chipping Away' (July 2023), executive summary", SIAWF, "2030 projection", "tracker")
      for k, v, name in (("tech", 39, "technicians (certificates or two-year degrees)"),
                         ("eng", 35, "four-year engineers and computer scientists"),
                         ("adv", 26, "engineers with master's degrees or PhDs"))],
    r2("sia.wf.gap.share", 58, "% of new jobs", "share of the projected new jobs at risk of going unfilled",
       "SIA and Oxford Economics, 'Chipping Away' (July 2023)", SIAWF, "2030 projection", "tracker"),
    tsm2("tsm.staff.loc.namerica.2023", 2668, "employees", "full-time employees in North America at 31 December 2023",
         fact="2023"),
    mu("mu.asp.low", -50, "%", "the low end of the five-year range of annual changes in DRAM and NAND average selling "
       "prices ('a decrease of approximately 50%')"),
    mu("mu.asp.nand", 200, "%", "approximate increase in NAND average selling prices in fiscal 2026"),
)
add(
    amkr("amkr.adv", 82.8, "% of net sales", "'Advanced Products' (flip chip, memory, wafer-level processing and related test) "
         "in 2025 net sales of $6,708 million (2023: 77.4%); 'Mainstream Products' (wirebond, power) the rest"),
    amkr("amkr.capital", 1, "quote", "'Test equipment is generally a more capital-intensive activity than packaging'; "
         "'the wafers that we receive from our customers are generally consigned to us'"),
    r2("eca.deadweight", 1, "quote", "'a risk of deadweight, by which public investment does not actually generate "
       "additional activity and innovation' (para. 92); the strategy 'is very unlikely to be sufficient' to reach the 20% "
       "target", "European Court of Auditors, special report 12/2025", ECA, "2025-04", "official"),
    r2("jp.nedo.spent", 831.1, "¥ billion", "actual expenditure of the Specified Semiconductor Funding Program in FY2022-"
       "FY2025 (¥60.7bn, ¥288.5bn, ¥259.0bn, ¥222.9bn); budgeted for FY2026-2029: ¥1,333.2bn", "NEDO, 'Specified "
       "Semiconductor Funding Program' project sheet", NEDO, "FY2022-2025", "official"),
    r2("in.morigaon", 48, "million chips a day", "capacity of Tata Semiconductor Assembly and Test's unit at Morigaon, "
       "Assam (₹27,000 crore), approved with the Dholera fab and CG Power's unit at Sanand (₹7,600 crore)",
       "Press Information Bureau, 29 February 2024", PIB24, "2024-02-29", "official"),
)
add(
    r2("eca.commission_share", 10, "% of public funding", "'the majority of these funds consist of the industry's own "
       "resources or member state budgets, with the Commission being responsible for just a small part (approximately 10 % "
       "of public funding) of the total'", "European Court of Auditors, special report 12/2025, executive summary",
       ECA, "2025-04", "official"),
)
