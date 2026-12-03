"""Register rows for Part 58, *The Giants*.  Checked 2026-12-02.

Berkshire Hathaway's, Danaher's, Alphabet's and Honeywell's Forms 10-K for 2025; Honeywell's 8-K of 6 February 2025 and
its 10-Q for the third quarter of 2026; GE's 8-K of 9 November 2021; Sony's Form 20-F for the year to March 2026; Meta's
10-Q for the third quarter of 2026; the abstracts of Lang and Stulz (1994) and Campa and Kedia (2002); and the
assumptions of the Works' group.  Segment results and the giants' cash flows are the Filing Room's SEC extracts
(``sec_segments``, ``sec_giants``); earlier parts' rows (Berkshire's float, GE's spin-off dates, Samsung's divisions,
FedEx Freight, Hilton, Amrize) are reused by key.
"""

from explainer.industry.register import Row, add

C = "2026-12-02"
P = (58,)
EDGAR = "https://www.sec.gov/Archives/edgar/data/"
BRK = EDGAR + "1067983/000119312526083899/brka-20251231.htm"
BRK_S = "Berkshire Hathaway Inc., Form 10-K for 2025"
DHR = EDGAR + "313616/000031361626000062/dhr-20251231.htm"
DHR_S = "Danaher Corporation, Form 10-K for 2025"
GOOG = EDGAR + "1652044/000165204426000018/goog-20251231.htm"
GOOG_S = "Alphabet Inc., Form 10-K for 2025 (Note 10, Commitments and Contingencies; Legal Matters)"
HON = EDGAR + "773840/000077384026000013/hon-20251231.htm"
HON_S = "Honeywell International Inc., Form 10-K for 2025"
HON8K = EDGAR + "773840/000077384025000005/hon-20250206.htm"
HON8K_S = "Honeywell International Inc., Form 8-K of 6 February 2025 (Item 8.01)"
HONQ = EDGAR + "773840/000077384026000143/hon-20260930.htm"
HONQ_S = "Honeywell International Inc., Form 10-Q for the quarter to 30 September 2026"
GE21 = EDGAR + "40545/000095014221003661/eh210200653_ex9901.htm"
GE21_S = "General Electric, press release of 9 November 2021, exhibit 99.1 to Form 8-K"
SONY = EDGAR + "313838/000119312526274893/d28719d20f.htm"
SONY_S = "Sony Group Corporation, Form 20-F for the year to 31 March 2026"
METAQ = EDGAR + "1326801/000162828026066773/meta-20260930.htm"
METAQ_S = "Meta Platforms, Inc., Form 10-Q for the quarter to 30 September 2026"
LS = "https://ideas.repec.org/a/ucp/jpolec/v102y1994i6p1248-80.html"
LS_S = "Lang and Stulz, 'Tobin's q, Corporate Diversification, and Firm Performance', Journal of Political Economy (1994), abstract"
CK = "https://ideas.repec.org/a/bla/jfinan/v57y2002i4p1731-1762.html"
CK_S = "Campa and Kedia, 'Explaining the Diversification Discount', Journal of Finance (2002), abstract"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # Berkshire Hathaway
    r("brk58.decentral", 1, "flag", "'Berkshire's numerous and diverse businesses are managed on an unusually decentralized "
      "basis'", BRK_S, BRK, "FY2025"),
    r("brk58.allocate", 1, "flag", "'Berkshire's Chief Executive Officer is ultimately responsible for significant capital "
      "allocation decisions and investment activities'", BRK_S, BRK, "FY2025"),
    r("brk58.rule", 1, "flag", "Berkshire may repurchase its shares 'any time that Berkshire's Chief Executive Officer, after "
      "consultation with the Chairman of the Board, believes that the repurchase price is below Berkshire's intrinsic value, "
      "conservatively determined'", BRK_S, BRK, "FY2025"),
    r("brk58.nobuy", 0, "US$ billion", "'There were no share repurchases in 2025.'", BRK_S, BRK, "FY2025"),
    r("brk58.people", 387800, "people", "people employed by Berkshire and its operating subsidiaries at the end of 2025, about "
      "80% in the United States", BRK_S, BRK, "2025-12-31"),

    # Danaher
    r("dhr58.dbs", 1, "flag", "the Danaher Business System: 'the set of business processes and tools our operating companies "
      "use on a daily basis in the pursuit of continuous improvement', in four pillars: Growth, Lean, Leadership and the "
      "DBS Fundamentals", DHR_S, DHR, "FY2025"),
    r("dhr58.fortive", 2016, "year", "Danaher's disposition of Fortive Corporation (a spin-off)", DHR_S, DHR, "2016"),
    r("dhr58.envista", 2019, "year", "Danaher's disposition of Envista Holdings", DHR_S, DHR, "2019"),
    r("dhr58.veralto", 2023, "year", "the separation of Danaher's Environmental & Applied Solutions business as Veralto, "
      "distributed to Danaher's stockholders", DHR_S, DHR, "2023"),

    # GE's plan and Honeywell's
    r("ge58.plan", 2021, "year", "GE announces 'its plan to form three industry-leading, global public companies focused on "
      "the growth sectors of aviation, healthcare, and energy', 9 November 2021", GE21_S, GE21, "2021-11-09"),
    r("ge58.plan.hc", 2023, "year", "'a tax-free spin-off of GE Healthcare ... in early 2023'", GE21_S, GE21, "2021-11-09"),
    r("ge58.plan.power", 2024, "year", "'a tax-free spin-off of this business [GE Renewable Energy, GE Power and GE Digital] in "
      "early 2024'", GE21_S, GE21, "2021-11-09"),
    r("hon58.plan", 2026, "year", "Honeywell's planned separation of Automation and Aerospace Technologies 'is targeted to be "
      "completed in the second half of 2026'", HON8K_S, HON8K, "2025-02-06"),
    r("hon58.solstice", 2025, "year", "'On October 30, 2025, we completed the spin-off of our Advanced Materials (AM) business "
      "into an independent, publicly traded company named Solstice Advanced Materials, Inc.'", HON_S, HON, "2025-10-30"),
    r("hon58.aero", 2026, "year", "Honeywell 'completed the previously announced separation of its Aerospace Technologies "
      "business into an independent, publicly traded company named Honeywell Aerospace Inc.' on 29 June 2026", HONQ_S, HONQ,
      "2026-06-29"),
    r("hon58.why", 1, "flag", "the separation 'is intended, among other things, to better position both companies to focus on "
      "and pursue opportunities for long-term growth and profitability unique to each company's sector'", HONQ_S, HONQ,
      "2026-09-30"),
    r("sony58.fin", 2025, "year", "Sony 'executed the Partial Spin-off of the Financial Services business as of October 1, "
      "2025'; SFGI was listed on the Prime Market of the Tokyo Stock Exchange in September 2025", SONY_S, SONY, "2025-10-01"),

    # Meta's Reality Labs
    r("meta58.rl26", 18.5, "US$ billion", "Meta's expected full-year 2026 Reality Labs operating loss, 'approximately $18 "
      "billion to $19 billion' (the midpoint)", METAQ_S, METAQ, "2026-09-30", lo=18, hi=19),
    r("meta58.rl9m", 12.775, "US$ billion", "Reality Labs' loss from operations, January-September 2026 ($13.171bn a year "
      "earlier)", METAQ_S, METAQ, "2026-09-30"),
    r("meta58.foa9m", 67.41, "US$ billion", "Family of Apps' income from operations, January-September 2026 ($71.702bn a year "
      "earlier)", METAQ_S, METAQ, "2026-09-30"),

    # Alphabet's antitrust cases, as its 10-K tells them
    r("goog58.shopping", 2.4, "EUR billion", "the European Commission's fine for Google's display and ranking of shopping "
      "results (June 2017); paid in cash, $3.0bn, in 2024", GOOG_S, GOOG, "2017-06"),
    r("goog58.android", 4.1, "EUR billion", "the Commission's fine over Android distribution agreements (July 2018, EUR 4.3bn), "
      "reduced to EUR 4.1bn by the General Court in September 2022; Google's appeal pending", GOOG_S, GOOG, "2022-09"),
    r("goog58.adsense", 1.5, "EUR billion", "the Commission's fine over AdSense for Search (March 2019), annulled by the General "
      "Court in September 2024; the Commission has appealed", GOOG_S, GOOG, "2024-09"),
    r("goog58.adtech", 3.0, "EUR billion", "the Commission's fine for 'self-preferencing' in advertising technology (September "
      "2025); Google appealed in November 2025", GOOG_S, GOOG, "2025-09"),
    r("goog58.search", 2024, "year", "the US District Court for the District of Columbia 'ruled against Google' in the DOJ's "
      "search case in August 2024; a final judgment of December 2025 restricts distribution and requires search data to be "
      "shared; both sides appealed in 2026", GOOG_S, GOOG, "2024-08"),
    r("goog58.adtech_us", 2025, "year", "a 'mixed decision' in the DOJ's advertising technology case (April 2025): publisher "
      "tools 'unfairly excluded rivals'; the DOJ's proposed remedies include structural ones", GOOG_S, GOOG, "2025-04"),

    # the diversification discount
    r("ls58.q", 1, "flag", "'Tobin's q and firm diversification are negatively related throughout the 1980s'; 'diversified "
      "firms have lower q's than comparable portfolios of pure-play firms'; 'firms that choose to diversify are poor "
      "performers relative to firms that do not'", LS_S, LS, "1978-1990", kind="study"),
    r("ck58.select", 1, "flag", "'Firms choose to diversify'; controlling for that choice, 'the diversification discount "
      "always drops, and sometimes turns into a premium'", CK_S, CK, "1978-1996", kind="study"),

    # the Works' group: five businesses (cash a year per dollar of capital; return on the first new dollar; scale)
    wk("wk58.r", 8, "percent", "the cost of capital", 6, 10),
    wk("wk58.wedge", 5, "percent", "the extra cost of money raised outside, for a business standing alone", 0, 10),
    wk("wk58.head", 0.2, "US$ billion a year", "the head office's cost", 0.05, 0.5),
    wk("wk58.noise", 1.0, "log points", "how badly an ill-informed head office misreads each business's returns", 0, 1.5),
    wk("wk58.soap.a", 10, "percent", "soap brands: return on the first new dollar (capital $20bn, cash 20% of capital)", 8, 14),
    wk("wk58.cloud.a", 30, "percent", "cloud: return on the first new dollar (capital $10bn, cash 10%, scale $4bn)", 20, 40),
    wk("wk58.steel.a", 7, "percent", "steel mill: return on the first new dollar (capital $15bn, cash 12%)", 4, 9),
    wk("wk58.drug.a", 25, "percent", "drug lab: return on the first new dollar (capital $8bn, cash 5%, scale $2bn)", 15, 35),
    wk("wk58.hotel.a", 9, "percent", "hotels: return on the first new dollar (capital $10bn, cash 10%, scale $3bn)", 7, 12),
    wk("wk58.stake", 51, "percent", "each holding's stake in the next company of the pyramid: just over half", 30, 60),
    wk("wk58.call", 60, "percent", "this series' probability that Reality Labs loses less in 2027 than in 2026", 40, 75),
)
