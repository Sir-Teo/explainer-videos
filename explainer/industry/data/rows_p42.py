"""Register rows for Part 42, *Artificial Intelligence*.  Checked 2026-11-29.

Nvidia's Forms 10-K for fiscal 2023 and 2026, its earnings releases from August 2025 to November 2026 and its Forms 8-K of
11 and 22 November 2026; Microsoft's 10-K for fiscal 2026 and 10-Q to September 2026; the 10-Qs to September 2026 of
Alphabet, Amazon and Meta; Oracle's 10-K for fiscal 2026 and 10-Q to August 2026; CoreWeave's 10-K for 2025 and 10-Q to
September 2026; Micron's 10-K for fiscal 2026; Reddit's 10-K for 2025; Krizhevsky, Sutskever and Hinton (2012); OpenAI's
announcements of 2023 and 2024 and the current price lists of OpenAI, Anthropic and DeepSeek.  Series are the Filing Room's
SEC and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (42,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
NV26 = SEC + "1045810/000104581026000021/nvda-20260125.htm"
NV23 = SEC + "1045810/000104581023000017/nvda-20230129.htm"
NVQ3 = SEC + "1045810/000104581026000088/q3fy27pr.htm"
NVCFO = SEC + "1045810/000104581026000088/q3fy27cfocommentary.htm"
NVQ2 = SEC + "1045810/000104581026000073/q2fy27pr.htm"
NVQ1 = SEC + "1045810/000104581026000051/q1fy27pr.htm"
NVQ4 = SEC + "1045810/000104581026000019/q4fy26pr.htm"
NVQ3P = SEC + "1045810/000104581025000228/q3fy26pr.htm"
NVQ2P = SEC + "1045810/000104581025000207/q2fy26pr.htm"
NV8K1 = SEC + "1045810/000104581026000082/nvda-20261111.htm"
NV8K2 = SEC + "1045810/000104581026000090/nvda-20261122.htm"
MS26 = SEC + "789019/000119312526323660/msft-20260630.htm"
MSQ = SEC + "789019/000119312526436133/msft-20260930.htm"
GGQ = SEC + "1652044/000165204426000084/goog-20260930.htm"
AMQ = SEC + "1018724/000101872426000040/amzn-20260930.htm"
MTQ = SEC + "1326801/000162828026066773/meta-20260930.htm"
OR26 = SEC + "1341439/000119312526277521/orcl-20260531.htm"
ORQ = SEC + "1341439/000119312526389274/orcl-20260831.htm"
CW25 = SEC + "1769628/000176962826000104/crwv-20251231.htm"
CWQ = SEC + "1769628/000176962826000465/crwv-20260930.htm"
MU26 = SEC + "723125/000072312526000023/mu-20260903.htm"
RD25 = SEC + "1713445/000171344526000022/rddt-20251231.htm"
ALEX = "https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf"
ALEXS = ("Krizhevsky, Sutskever and Hinton, 'ImageNet Classification with Deep Convolutional Neural Networks', Advances in "
         "Neural Information Processing Systems 25 (2012)")
OA23 = "https://openai.com/index/introducing-chatgpt-and-whisper-apis/"
OADEV = "https://openai.com/index/new-models-and-developer-products-announced-at-devday/"
OAMINI = "https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/"
OAP = "https://platform.openai.com/docs/pricing"
ANP = "https://docs.anthropic.com/en/docs/about-claude/pricing"
DSP = "https://api-docs.deepseek.com/quick_start/pricing"
PRICE = "the company's own announcement or price list"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def nv(key, value, unit, definition, url=NV26, fact="FY2026", source="NVIDIA, Form 10-K for fiscal 2026"):
    return r(key, value, unit, definition, source, url, fact)


def price(key, value, definition, source, url, fact):
    return r(key, value, "US$ per million tokens", definition, source, url, fact, kind="press", note=PRICE)


add(
    # 2012
    r("ax42.days", 6, "days", "'Our network takes between five and six days to train on two GTX 580 3GB GPUs'", ALEXS, ALEX, "2012", kind="study"),
    r("ax42.err", 15.3, "percent", "'a winning top-5 test error rate of 15.3%, compared to 26.2% achieved by the second-best entry' "
      "(ILSVRC-2012)", ALEXS, ALEX, "2012", kind="study"),
    r("ax42.err2", 26.2, "percent", "top-5 test error of the second-best entry, ILSVRC-2012", ALEXS, ALEX, "2012", kind="study"),

    # Nvidia
    nv("nv42.dc21", 6.696, "US$ billion", "Data Center revenue, fiscal 2021", NV23, "FY2021", "NVIDIA, Form 10-K for fiscal 2023"),
    nv("nv42.dc22", 10.613, "US$ billion", "Data Center revenue, fiscal 2022", NV23, "FY2022", "NVIDIA, Form 10-K for fiscal 2023"),
    nv("nv42.dc23", 15.005, "US$ billion", "'Data Center revenue for fiscal year 2023 was $15.01 billion'", NV23, "FY2023", "NVIDIA, Form 10-K for fiscal 2023"),
    nv("nv42.dc24", 47.525, "US$ billion", "Data Center revenue, fiscal 2024", fact="FY2024"),
    nv("nv42.dc25", 115.186, "US$ billion", "Data Center revenue, fiscal 2025", fact="FY2025"),
    nv("nv42.dc26", 193.737, "US$ billion", "Data Center revenue, fiscal 2026 (to 25 January 2026), of which compute $162.4bn"),
    nv("nv42.compute26", 162.361, "US$ billion", "Data Center compute revenue, fiscal 2026 (the rest is networking)"),
    nv("nv42.rev26", 215.938, "US$ billion", "total revenue, fiscal 2026 ($130,497m in fiscal 2025, $60,922m in fiscal 2024)"),
    nv("nv42.custA", 22, "percent", "'sales to one direct customer represented 22% of total revenue and sales to another direct customer "
       "represented 14%', fiscal 2026"),
    nv("nv42.custB", 14, "percent", "the second-largest direct customer's share of revenue, fiscal 2026"),
    nv("nv42.h20", 4.5, "US$ billion", "'we incurred a $4.5 billion charge in the first quarter of fiscal year 2026 associated with H20 for "
       "excess inventory and purchase obligations' after the US government required a licence for exports to China", fact="2025-04"),
    nv("nv42.h20rev", 60, "US$ million", "'We generated approximately $60 million in H20 revenue under those licenses' (licences granted "
       "August 2025); US officials 'expressed an expectation that the USG will receive 15% or more of the revenue'", fact="2025-08"),
    r("nv42.q3", 115.8, "US$ billion", "revenue, quarter to 25 October 2026 ($57.0bn a year before), 'up 103%'", "NVIDIA, press release of "
      "17 November 2026 (Form 8-K, exhibit 99.1)", NVQ3, "2026Q3"),
    r("nv42.q3dc", 107.6, "US$ billion", "Data Center revenue, quarter to 25 October 2026 ($51.2bn a year before)", "NVIDIA, press release "
      "of 17 November 2026", NVQ3, "2026Q3"),
    r("nv42.q2dc", 89.0, "US$ billion", "Data Center revenue, Q2 fiscal 2027 (to 26 July 2026)", "NVIDIA, CFO commentary on Q3 fiscal 2027 "
      "(Form 8-K, exhibit 99.2)", NVCFO, "2026Q2"),
    r("nv42.q1dc", 75.2, "US$ billion", "'Record Data Center revenue of $75.2 billion', Q1 fiscal 2027 (to 26 April 2026)", "NVIDIA, press "
      "release of 20 May 2026", NVQ1, "2026Q1"),
    r("nv42.q4dc", 62.3, "US$ billion", "'Record quarterly Data Center revenue of $62.3 billion', Q4 fiscal 2026 (to 25 January 2026)",
      "NVIDIA, press release of 25 February 2026", NVQ4, "2025Q4"),
    r("nv42.q3hyper", 60.1, "US$ billion", "Data Center revenue from 'Hyperscale', Q3 fiscal 2027 ($35.1bn a year before)", "NVIDIA, CFO "
      "commentary on Q3 fiscal 2027 (Form 8-K, exhibit 99.2)", NVCFO, "2026Q3"),
    r("nv42.q3cloud", 47.5, "US$ billion", "Data Center revenue from 'AI Clouds, Industrial, & Enterprise', Q3 fiscal 2027 ($16.1bn a year "
      "before)", "NVIDIA, CFO commentary on Q3 fiscal 2027", NVCFO, "2026Q3"),
    r("nv42.q3gm", 74.8, "percent", "GAAP gross margin, Q3 fiscal 2027", "NVIDIA, press release of 17 November 2026", NVQ3, "2026Q3"),
    r("nv42.q3oi", 77.5, "US$ billion", "GAAP operating income, Q3 fiscal 2027 ($36.0bn a year before)", "NVIDIA, press release of 17 "
      "November 2026", NVQ3, "2026Q3"),
    # outlooks and results: each release's revenue outlook for the next quarter
    r("nv42.g1", 54.0, "US$ billion", "outlook for Q3 fiscal 2026 revenue: '$54.0 billion, plus or minus 2%'", "NVIDIA, press release of "
      "27 August 2025", NVQ2P, "2025-08-27"),
    r("nv42.a1", 57.0, "US$ billion", "revenue, Q3 fiscal 2026 (to 26 October 2025)", "NVIDIA, press release of 19 November 2025", NVQ3P, "2025Q3"),
    r("nv42.g2", 65.0, "US$ billion", "outlook for Q4 fiscal 2026 revenue: '$65.0 billion, plus or minus 2%'", "NVIDIA, press release of "
      "19 November 2025", NVQ3P, "2025-11-19"),
    r("nv42.a2", 68.1, "US$ billion", "revenue, Q4 fiscal 2026 (to 25 January 2026)", "NVIDIA, press release of 25 February 2026", NVQ4, "2025Q4"),
    r("nv42.g3", 78.0, "US$ billion", "outlook for Q1 fiscal 2027 revenue: '$78.0 billion, plus or minus 2%'", "NVIDIA, press release of "
      "25 February 2026", NVQ4, "2026-02-25"),
    r("nv42.a3", 81.6, "US$ billion", "revenue, Q1 fiscal 2027 (to 26 April 2026)", "NVIDIA, press release of 20 May 2026", NVQ1, "2026Q1"),
    r("nv42.g4", 91.0, "US$ billion", "outlook for Q2 fiscal 2027 revenue: '$91.0 billion, plus or minus 2%'", "NVIDIA, press release of "
      "20 May 2026", NVQ1, "2026-05-20"),
    r("nv42.a4", 96.2, "US$ billion", "revenue, Q2 fiscal 2027 (to 26 July 2026)", "NVIDIA, press release of 26 August 2026", NVQ2, "2026Q2"),
    r("nv42.g5", 108.0, "US$ billion", "outlook for Q3 fiscal 2027 revenue: '$108.0 billion, plus or minus 2%'", "NVIDIA, press release "
      "of 26 August 2026", NVQ2, "2026-08-26"),
    r("nv42.a5", 115.8, "US$ billion", "revenue, Q3 fiscal 2027 (to 25 October 2026)", "NVIDIA, press release of 17 November 2026", NVQ3, "2026Q3"),
    r("nv42.g6", 130.0, "US$ billion", "outlook for Q4 fiscal 2027 revenue, a quarter 'which includes an additional week': '$130.0 "
      "billion, plus or minus 3%'; 'not assuming any Data Center compute revenue from China'", "NVIDIA, press release of 17 November "
      "2026", NVQ3, "2026-11-17"),
    r("nv42.ceo", 1, "flag", "'On November 11, 2026, the Board ... accepted the resignation of Jen-Hsun Huang, as NVIDIA's President, "
      "Chief Executive Officer and member of the Board'; on 22 November 2026 the Board 'reinstated' him", "NVIDIA, Forms 8-K of 12 and 23 "
      "November 2026", NV8K1, "2026-11-11"),

    # Microsoft (fiscal years to June)
    r("ms42.capex26", 115.948, "US$ billion", "additions to property and equipment, fiscal 2026 ($64,551m in fiscal 2025, $44,477m in "
      "fiscal 2024)", "Microsoft, Form 10-K for fiscal 2026", MS26, "FY2026"),
    r("ms42.capex25", 64.551, "US$ billion", "additions to property and equipment, fiscal 2025", "Microsoft, Form 10-K for fiscal 2026", MS26, "FY2025"),
    r("ms42.capex24", 44.477, "US$ billion", "additions to property and equipment, fiscal 2024", "Microsoft, Form 10-K for fiscal 2026", MS26, "FY2024"),
    r("ms42.capexq", 39.367, "US$ billion", "additions to property and equipment, quarter to September 2026 ($19,394m a year before)",
      "Microsoft, Form 10-Q for the quarter to 30 September 2026", MSQ, "2026Q3"),
    r("ms42.capexqp", 19.394, "US$ billion", "additions to property and equipment, quarter to September 2025", "Microsoft, Form 10-Q for "
      "the quarter to 30 September 2026", MSQ, "2025Q3"),
    r("ms42.servers", 6, "years", "'servers and network equipment, two to six years' (estimated useful lives)", "Microsoft, Form 10-K for "
      "fiscal 2026", MS26, "FY2026"),
    r("ms42.rpo", 677, "US$ billion", "commercial remaining performance obligations at 30 September 2026", "Microsoft, Form 10-Q for the "
      "quarter to 30 September 2026", MSQ, "2026-09-30"),
    r("ms42.azure", 48, "percent", "'Azure revenue increased 48%', quarter to September 2026", "Microsoft, Form 10-Q for the quarter to "
      "30 September 2026", MSQ, "2026Q3"),
    r("ms42.oa_rev", 10.0, "US$ billion", "'we recorded revenue from commercial arrangements with OpenAI, inclusive of revenue-sharing "
      "payments, of $10.0 billion', quarter to September 2026", "Microsoft, Form 10-Q for the quarter to 30 September 2026", MSQ, "2026Q3"),
    r("ms42.oa_stake", 24, "percent", "'an investment accounted for under the equity method that represents an approximate 24% interest "
      "on an as-converted basis' in OpenAI", "Microsoft, Form 10-Q for the quarter to 30 September 2026", MSQ, "2026-09-30"),
    r("ms42.oa_commit", 13.0, "US$ billion", "'total funding commitments of $13.0 billion related to our investment, of which $12.0 "
      "billion has been funded'", "Microsoft, Form 10-Q for the quarter to 30 September 2026", MSQ, "2026-09-30"),
    r("ms42.oa_loss", 4.1, "US$ billion", "net losses from investments in OpenAI, quarter to September 2025 (net gains of $272m a year "
      "later)", "Microsoft, Form 10-Q for the quarter to 30 September 2026", MSQ, "2025Q3"),

    # Alphabet
    r("gg42.capex9", 131.953, "US$ billion", "purchases of property and equipment, first nine months of 2026 ($63,596m a year before)",
      "Alphabet, Form 10-Q for the quarter to 30 September 2026", GGQ, "2026-09-30"),
    r("gg42.capex9p", 63.596, "US$ billion", "purchases of property and equipment, first nine months of 2025", "Alphabet, Form 10-Q for "
      "the quarter to 30 September 2026", GGQ, "2025-09-30"),
    r("gg42.cloud", 30.709, "US$ billion", "Google Cloud revenue, Q3 2026 ($15,157m a year before)", "Alphabet, Form 10-Q for the quarter "
      "to 30 September 2026", GGQ, "2026Q3"),
    r("gg42.cloudp", 15.157, "US$ billion", "Google Cloud revenue, Q3 2025", "Alphabet, Form 10-Q for the quarter to 30 September 2026", GGQ, "2025Q3"),
    r("gg42.cloud_oi", 11.121, "US$ billion", "Google Cloud operating income, Q3 2026 ($3,594m a year before)", "Alphabet, Form 10-Q for "
      "the quarter to 30 September 2026", GGQ, "2026Q3"),
    r("gg42.cloud_oip", 3.594, "US$ billion", "Google Cloud operating income, Q3 2025", "Alphabet, Form 10-Q for the quarter to 30 "
      "September 2026", GGQ, "2025Q3"),
    r("gg42.backlog", 560.8, "US$ billion", "revenue backlog related to Google Cloud at 30 September 2026 (of $567.7bn in all)", "Alphabet, "
      "Form 10-Q for the quarter to 30 September 2026", GGQ, "2026-09-30"),

    # Amazon
    r("am42.capex", 215.192, "US$ billion", "purchases of property and equipment, twelve months to September 2026 ($120,131m a year "
      "before)", "Amazon, Form 10-Q for the quarter to 30 September 2026", AMQ, "2026-09-30"),
    r("am42.capexp", 120.131, "US$ billion", "purchases of property and equipment, twelve months to September 2025", "Amazon, Form 10-Q "
      "for the quarter to 30 September 2026", AMQ, "2025-09-30"),
    r("am42.aws", 45.984, "US$ billion", "AWS net sales, Q3 2026 ($33,006m a year before)", "Amazon, Form 10-Q for the quarter to 30 "
      "September 2026", AMQ, "2026Q3"),
    r("am42.awsp", 33.006, "US$ billion", "AWS net sales, Q3 2025", "Amazon, Form 10-Q for the quarter to 30 September 2026", AMQ, "2025Q3"),
    r("am42.aws_oi", 17.773, "US$ billion", "AWS operating income, Q3 2026 ($11,434m a year before)", "Amazon, Form 10-Q for the quarter "
      "to 30 September 2026", AMQ, "2026Q3"),
    r("am42.aws_oip", 11.434, "US$ billion", "AWS operating income, Q3 2025", "Amazon, Form 10-Q for the quarter to 30 September 2026", AMQ, "2025Q3"),
    r("am42.aws_dep", 9.230, "US$ billion", "AWS depreciation and amortization, Q3 2026 ($5,648m a year before)", "Amazon, Form 10-Q for "
      "the quarter to 30 September 2026", AMQ, "2026Q3"),
    r("am42.aws_depp", 5.648, "US$ billion", "AWS depreciation and amortization, Q3 2025", "Amazon, Form 10-Q for the quarter to 30 "
      "September 2026", AMQ, "2025Q3"),
    r("am42.rpo", 578, "US$ billion", "commitments in customer contracts not yet recognized, 'primarily related to AWS', at 30 September "
      "2026; weighted-average remaining life 6.1 years", "Amazon, Form 10-Q for the quarter to 30 September 2026", AMQ, "2026-09-30"),
    r("am42.openai", 100.0, "US$ billion", "'In Q1 2026, AWS and OpenAI Group PBC ... announced an expansion of the existing $38.0 billion "
      "multi-year commitment ... by $100.0 billion over 8.0 years'", "Amazon, Form 10-Q for the quarter to 30 September 2026", AMQ, "2026Q1"),
    r("am42.openai0", 38.0, "US$ billion", "OpenAI's existing multi-year commitment to AWS before the 2026 expansion", "Amazon, Form 10-Q for "
      "the quarter to 30 September 2026", AMQ, "2026Q1"),
    r("am42.anthropic", 100.0, "US$ billion", "'In Q2 2026, AWS and Anthropic announced an expansion of the strategic collaboration and "
      "existing multi-year commitment by more than $100.0 billion over 10.0 years'", "Amazon, Form 10-Q for the quarter to 30 September "
      "2026", AMQ, "2026Q2"),
    r("am42.anth_gain", 62.9, "US$ billion", "upward adjustments to equity investments in private companies in the first nine months of "
      "2026, 'primarily from our nonvoting preferred stock in Anthropic'", "Amazon, Form 10-Q for the quarter to 30 September 2026", AMQ, "2026-09-30"),

    # Meta, Oracle, CoreWeave
    r("mt42.capex9", 83.055, "US$ billion", "purchases of property and equipment, first nine months of 2026 ($48,308m a year before)",
      "Meta Platforms, Form 10-Q for the quarter to 30 September 2026", MTQ, "2026-09-30"),
    r("mt42.capex9p", 48.308, "US$ billion", "purchases of property and equipment, first nine months of 2025", "Meta Platforms, Form 10-Q "
      "for the quarter to 30 September 2026", MTQ, "2025-09-30"),
    r("or42.capex26", 55.663, "US$ billion", "capital expenditures, fiscal 2026 (to May 2026; $21,215m and $6,866m in the two years before)",
      "Oracle, Form 10-K for fiscal 2026", OR26, "FY2026"),
    r("or42.capex25", 21.215, "US$ billion", "capital expenditures, fiscal 2025", "Oracle, Form 10-K for fiscal 2026", OR26, "FY2025"),
    r("or42.capex24", 6.866, "US$ billion", "capital expenditures, fiscal 2024", "Oracle, Form 10-K for fiscal 2026", OR26, "FY2024"),
    r("or42.capexq", 28.499, "US$ billion", "capital expenditures, quarter to August 2026 ($8,502m a year before)", "Oracle, Form 10-Q for "
      "the quarter to 31 August 2026", ORQ, "2026-08-31"),
    r("or42.capexqp", 8.502, "US$ billion", "capital expenditures, quarter to August 2025", "Oracle, Form 10-Q for the quarter to 31 August "
      "2026", ORQ, "2025-08-31"),
    r("or42.rpo", 664, "US$ billion", "'Remaining performance obligations were $664 billion and $455 billion as of August 31, 2026 and "
      "2025', the increase 'primarily attributable to certain significant cloud contracts'; about 13% to be recognized within twelve "
      "months", "Oracle, Form 10-Q for the quarter to 31 August 2026", ORQ, "2026-08-31"),
    r("or42.rpo_p", 455, "US$ billion", "remaining performance obligations at 31 August 2025", "Oracle, Form 10-Q for the quarter to 31 "
      "August 2026", ORQ, "2025-08-31"),
    r("or42.rpo25", 138, "US$ billion", "remaining performance obligations at 31 May 2025", "Oracle, Form 10-K for fiscal 2026", OR26, "2025-05-31"),
    r("or42.rpo_12m", 13, "percent", "share of remaining performance obligations expected to be recognized as revenue in the next twelve "
      "months, at 31 August 2026", "Oracle, Form 10-Q for the quarter to 31 August 2026", ORQ, "2026-08-31"),
    r("cw42.q3", 3.661, "US$ billion", "revenue, Q3 2026 ($1,365m a year before)", "CoreWeave, Form 10-Q for the quarter to 30 September "
      "2026", CWQ, "2026Q3"),
    r("cw42.q3p", 1.365, "US$ billion", "revenue, Q3 2025", "CoreWeave, Form 10-Q for the quarter to 30 September 2026", CWQ, "2025Q3"),
    r("cw42.top2", 54, "percent", "'approximately 30% and 24% of our revenue from our top two customers for the three months ended "
      "September 30, 2026'", "CoreWeave, Form 10-Q for the quarter to 30 September 2026", CWQ, "2026Q3"),
    r("cw42.life", 6, "years", "estimated useful life of 'Technology equipment' (its GPUs and servers)", "CoreWeave, Form 10-K for 2025",
      CW25, "FY2025"),

    # memory and data
    r("mu42.rev26", 133.188, "US$ billion", "revenue, fiscal 2026 (to 3 September 2026; $37,378m in fiscal 2025, $25,111m in fiscal 2024)",
      "Micron Technology, Form 10-K for fiscal 2026", MU26, "FY2026"),
    r("mu42.rev25", 37.378, "US$ billion", "revenue, fiscal 2025", "Micron Technology, Form 10-K for fiscal 2026", MU26, "FY2025"),
    r("mu42.cmbu", 43.09, "US$ billion", "'Total reported CMBU revenue was $43.09 billion in 2026, $13.52 billion in 2025, and $3.79 "
      "billion in 2024'; its sales to the data center market 'consisted primarily of our DDR5, HBM, and LPDDR5 products'", "Micron "
      "Technology, Form 10-K for fiscal 2026", MU26, "FY2026"),
    r("mu42.cmbu24", 3.79, "US$ billion", "Cloud Memory Business Unit revenue, fiscal 2024", "Micron Technology, Form 10-K for fiscal 2026", MU26, "FY2024"),
    r("rd42.lic", 140.026, "US$ million", "'Other revenue', which 'consists of revenue from content licensing and products sold directly to "
      "users', 2025 ($114.7m in 2024, $15.2m in 2023; total revenue $2,202.5m)", "Reddit, Form 10-K for 2025", RD25, "FY2025"),
    r("rd42.lic23", 15.247, "US$ million", "Other revenue (content licensing and direct products), 2023", "Reddit, Form 10-K for 2025", RD25, "FY2023"),

    # prices
    price("oa42.turbo35", 2.0, "gpt-3.5-turbo 'is priced at $0.002 per 1k tokens, which is 10x cheaper than our existing GPT-3.5 models' "
          "(1 March 2023)", "OpenAI, 'Introducing ChatGPT and Whisper APIs', 1 March 2023", OA23, "2023-03-01"),
    price("oa42.gpt4_in", 30.0, "GPT-4 input tokens, implied by 'GPT-4 Turbo input tokens are 3x cheaper than GPT-4 at $0.01' per 1,000 "
          "tokens", "OpenAI, 'New models and developer products announced at DevDay', 6 November 2023", OADEV, "2023-11-06"),
    price("oa42.gpt4_out", 60.0, "GPT-4 output tokens, implied by 'output tokens are 2x cheaper at $0.03' per 1,000 tokens", "OpenAI, 'New "
          "models and developer products announced at DevDay', 6 November 2023", OADEV, "2023-11-06"),
    price("oa42.turbo_in", 10.0, "GPT-4 Turbo input tokens, $0.01 per 1,000", "OpenAI, 'New models and developer products announced at "
          "DevDay', 6 November 2023", OADEV, "2023-11-06"),
    price("oa42.mini_in", 0.15, "GPT-4o mini: '15 cents per million input tokens and 60 cents per million output tokens'; it 'currently "
          "outperforms GPT-4 on chat preferences in LMSYS leaderboard'", "OpenAI, 'GPT-4o mini: advancing cost-efficient intelligence', "
          "18 July 2024", OAMINI, "2024-07-18"),
    price("oa42.mini_out", 0.60, "GPT-4o mini output tokens", "OpenAI, 'GPT-4o mini: advancing cost-efficient intelligence', 18 July 2024",
          OAMINI, "2024-07-18"),
    price("oa42.flag_in", 8.0, "gpt-6.2-astra, OpenAI's flagship model, standard input price (output $40)", "OpenAI, API pricing page, "
          "retrieved 29 November 2026", OAP, "2026-11-29"),
    price("oa42.flag_out", 40.0, "gpt-6.2-astra, standard output price", "OpenAI, API pricing page, retrieved 29 November 2026", OAP, "2026-11-29"),
    price("oa42.luna_in", 0.05, "gpt-6-luna, OpenAI's cheapest listed text model, input price (output $0.25)", "OpenAI, API pricing page, "
          "retrieved 29 November 2026", OAP, "2026-11-29"),
    price("an42.opus4_in", 15.0, "Claude Opus 4 input price (output $75), still listed", "Anthropic, pricing page, retrieved 29 November "
          "2026", ANP, "2026-11-29"),
    price("an42.opus_in", 4.0, "Claude Opus 5.5 input price (output $20)", "Anthropic, pricing page, retrieved 29 November 2026", ANP, "2026-11-29"),
    price("an42.haiku_in", 0.10, "Claude Haiku 5.5 input price for prompts up to 100,000 tokens (output $0.50)", "Anthropic, pricing page, "
          "retrieved 29 November 2026", ANP, "2026-11-29"),
    price("ds42.pro_in", 1.32, "DeepSeek-V4-Pro input price, cache miss, peak hours (output $3.96; off-peak $0.66 and $1.98)", "DeepSeek, "
          "API pricing page, retrieved 29 November 2026", DSP, "2026-11-29"),
    price("ds42.pro_out", 3.96, "DeepSeek-V4-Pro output price, peak hours", "DeepSeek, API pricing page, retrieved 29 November 2026", DSP, "2026-11-29"),
    price("ds42.flash_in", 0.30, "deepseek-flash input price, cache miss, peak hours (output $1.20)", "DeepSeek, API pricing page, retrieved "
          "29 November 2026", DSP, "2026-11-29"),

    # the Works
    wk("wk42.train", 5e9, "US$", "cost to train a frontier model", 1e9, 20e9),
    wk("wk42.serve", 1.5, "US$ per million tokens", "cost to serve a million tokens: compute, power and the data centre", 0.3, 4.0),
    wk("wk42.rival", 0.5, "US$ per million tokens", "the rival model's price", 0.1, 2.0),
    wk("wk42.half_life", 6.0, "months", "months for the lead in quality above its floor to halve as rivals catch up", 3.0, 12.0),
    wk("wk42.tokens", 400e12, "tokens a month", "tokens bought from the two models at launch, growing 5% a month", 100e12, 1500e12),
    wk("wk42.gpu", 50000.0, "US$", "cost of an accelerator with its share of servers and network", 30000.0, 70000.0),
    wk("wk42.rent", 2.5, "US$ an hour", "rent for an accelerator-hour", 1.5, 4.0),
    wk("wk42.life", 5.0, "years", "years over which accelerators are depreciated", 3.0, 7.0),
    wk("wk42.wacc", 0.10, "per year", "return required on the capital spent", 0.07, 0.14),
    wk("wk42.margin", 0.5, "share", "share of revenue left after running costs to repay the capital", 0.3, 0.7),
)
