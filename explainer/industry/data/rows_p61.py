"""Register rows for Part 61, *One Industry, Five Countries*.  Checked 2026-12-02.

POSCO Holdings' Form 20-F for 2025; U. S. Steel's Forms 8-K of 18 December 2023 (with Nippon Steel's and U. S. Steel's
joint press release) and 18 June 2025; the World Steel Association's Short Range Outlook of 14 October 2024 and World
Steel in Figures 2026 (apparent steel use); Germany's Montan-Mitbestimmungsgesetz (1951) and Mitbestimmungsgesetz (1976);
the abstracts of Lane (2025), Juhász (2018) and Juhász, Lane and Rodrik (2024); the Federal Register's orders of 3 January
and 13 June 2025 and letter of 20 November 2025 on U. S. Steel, and Proclamations 9705 (2018) and 10947 (2025) on steel
tariffs; thyssenkrupp Steel's press release of 1 December 2025; China's State Council, Guofa [2016] No. 6; India's
National Steel Policy 2017; and the assumptions of the Works' regimes.  Steel production by country is in ``tables.py`` (``worldsteel.*``); the countries' finance, manufacturing and
trade are the Filing Room's World Bank extract (``wb_regimes``).
"""

from explainer.industry.register import Row, add

C = "2026-12-02"
P = (61,)
EDGAR = "https://www.sec.gov/Archives/edgar/data/"
PKX = EDGAR + "889132/000119312526188766/d26797d20f.htm"
PKX_S = "POSCO Holdings, Form 20-F for 2025"
X23 = EDGAR + "1163302/000110465923126579/tm2333110d1_ex99-2.htm"
X23_S = "Nippon Steel and U. S. Steel, joint press release of 18 December 2023 (exhibit 99.2 to U. S. Steel's Form 8-K)"
X25 = EDGAR + "1163302/000110465925060674/tm2517314d1_8k.htm"
X25_S = "United States Steel Corporation, Form 8-K of 18 June 2025"
SRO = "https://worldsteel.org/media/press-releases/2024/worldsteel-short-range-outlook-october-2024/"
SRO_S = "World Steel Association, Short Range Outlook, 14 October 2024"
WSIF = "https://worldsteel.org/wp-content/uploads/World-Steel-in-Figures-2026.pdf"
WSIF_S = "World Steel Association, World Steel in Figures 2026, 'Apparent steel use, 2021 to 2025'"
MONTAN = "https://www.gesetze-im-internet.de/montanmitbestg/__4.html"
MONTAN_S = "Montan-Mitbestimmungsgesetz of 21 May 1951, section 4 (gesetze-im-internet.de)"
MITB = "https://www.gesetze-im-internet.de/mitbestg/__7.html"
MITB_S = "Mitbestimmungsgesetz of 1976, sections 1 and 7 (gesetze-im-internet.de)"
LANE = "https://ideas.repec.org/a/oup/qjecon/v140y2025i3p1683-1741..html"
LANE_S = "Lane, 'Manufacturing Revolutions: Industrial Policy and Industrialization in South Korea', Quarterly Journal of Economics (2025), abstract"
JUH = "https://ideas.repec.org/a/aea/aecrev/v108y2018i11p3339-76.html"
JUH_S = "Juhász, 'Temporary Protection and Technology Adoption: Evidence from the Napoleonic Blockade', American Economic Review (2018), abstract"
JLR = "https://ideas.repec.org/a/anr/reveco/v16y2024p213-242.html"
JLR_S = "Juhász, Lane and Rodrik, 'The New Economics of Industrial Policy', Annual Review of Economics (2024), abstract"
GPO = "https://www.govinfo.gov/content/pkg/"
FR0103 = GPO + "FR-2025-01-13/html/2025-00621.htm"
FR0103_S = "Order of January 3, 2025, 'Regarding the Proposed Acquisition of United States Steel Corporation by Nippon Steel Corporation', 90 FR 2605"
FR0613 = GPO + "FR-2025-06-20/html/2025-11372.htm"
FR0613_S = "Order of June 13, 2025, 'Regarding the Proposed Acquisition of United States Steel Corporation by Nippon Steel Corporation', 90 FR 26185"
FR1120 = GPO + "FR-2025-11-25/html/2025-21204.htm"
FR1120_S = "Letter of November 20, 2025, from the President to U. S. Steel's General Counsel, 90 FR 54223"
P9705 = GPO + "FR-2018-03-15/html/2018-05478.htm"
P9705_S = "Proclamation 9705 of March 8, 2018, 'Adjusting Imports of Steel Into the United States', 83 FR 11625"
P10947 = GPO + "FR-2025-06-09/html/2025-10524.htm"
P10947_S = "Proclamation 10947 of June 3, 2025, 'Adjusting Imports of Aluminum and Steel Into the United States', 90 FR 24199"
TK = ("https://www.thyssenkrupp-steel.com/media/content_1/presse/dokumente/2025/dezember_10/"
      "251201_press_release_thyssenkrupp_steel_concludes_collective_restructuring_agreement_with_ig_metall_union.pdf")
TK_S = "thyssenkrupp Steel Europe, press release of 1 December 2025, 'thyssenkrupp Steel concludes collective restructuring agreement with the IG Metall union'"
GF16 = "https://www.gov.cn/zhengce/content/2016-02/04/content_5039353.htm"
GF16_S = "State Council of the People's Republic of China, Guofa [2016] No. 6, Opinions on Resolving Overcapacity in the Steel Industry (1 February 2016)"
NSP = "https://steel.gov.in/sites/default/files/2025-02/NATIONALSTEEL.pdf"
NSP_S = "Ministry of Steel, Government of India, National Steel Policy 2017 (Gazette of India, G.S.R. 452(E), 8 May 2017)"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # Korea
    r("pkx61.founded", 1968, "year", "POSCO 'was established by the Government on April 1, 1968 ... to manufacture and "
      "distribute steel rolled products and plates'; 'The Government owned more than 70% of our equity until 1988'",
      PKX_S, PKX, "1968-04-01"),
    r("pkx61.crude25", 38.6, "million tons", "crude steel produced by POSCO and its steel subsidiaries in 2025, 'a "
      "significant majority of which was produced at Pohang Works and Gwangyang Works' (capacity 44.5 million tons, 39.8 "
      "million in Korea)", PKX_S, PKX, "2025"),
    r("pkx61.cap25", 44.5, "million tons", "POSCO's annual crude steel capacity at 31 December 2025 (39.8 million tons in "
      "Korea)", PKX_S, PKX, "2025-12-31"),
    r("lane61.hci", 1973, "year", "South Korea's heavy and chemical industry (HCI) drive, 1973-1979: 'HCI policies "
      "promoted the expansion and dynamic comparative advantage of directly targeted industries', benefited downstream "
      "users, and 'the benefits of HCI persisted even after the policy ended'", LANE_S, LANE, "1973-1979", kind="study"),

    # America and Japan: one deal
    r("x61.price", 55.0, "US$ a share", "Nippon Steel to acquire U. S. Steel 'for $55.00 per share in an all-cash "
      "transaction representing 40% premium'", X23_S, X23, "2023-12-18"),
    r("x61.ev", 14.9, "US$ bn", "the deal's 'total enterprise value of $14.9 billion' (equity value about $14.1 billion)",
      X23_S, X23, "2023-12-18"),
    r("x61.founded", 1901, "year", "'Founded in 1901, U. S. Steel is a leading steel manufacturer'; it was to 'retain its "
      "iconic name, brand, and headquarters in Pittsburgh'; Nippon Steel is 'Japan's largest steelmaker', with 'a global "
      "crude steel production capacity of approximately 66 million tonnes'", X23_S, X23, "2023-12-18"),
    r("x61.expected", 2024, "year", "'The transaction is expected to close in the second or third quarter of calendar "
      "year 2024'", X23_S, X23, "2023-12-18"),
    r("x61.closed", 2025, "year", "'On June 18, 2025, United States Steel Corporation ... completed the transaction', "
      "becoming a subsidiary of Nippon Steel North America", X25_S, X25, "2025-06-18"),

    # Germany
    r("de61.montan", 11, "members", "a coal or steel company's supervisory board under the 1951 law: four shareholders' "
      "representatives and one further member, four workers' representatives and one further member, and one more "
      "further member", MONTAN_S, MONTAN, "1951", kind="official"),
    r("de61.mitb", 2000, "employees", "the 1976 law applies to companies that 'in der Regel mehr als 2.000 Arbeitnehmer "
      "beschäftigen'; their supervisory boards have equal numbers of shareholders' and workers' members (six, eight or "
      "ten each, by size)", MITB_S, MITB, "1976", kind="official"),

    # India
    r("ws61.sro_india", 8.0, "% a year", "worldsteel's October 2024 forecast: 'anticipating an 8.0% increase in [India's] "
      "steel demand over 2024 and 2025'", SRO_S, SRO, "2024-10-14", kind="official",
      note="an industry association's forecast, published on its own site"),
    r("ws61.driver", 2021, "year", "'India has emerged as the strongest driver of steel demand growth since 2021, and this "
      "trend is set to continue'", SRO_S, SRO, "2024-10-14", kind="official", note="an industry association's outlook"),
    r("ws61.asu_india", 159.8, "million tonnes", "India's apparent steel use (finished steel), 2025 (2021: 106.2; 2022: "
      "116.1; 2023: 132.8; 2024: 147.9)", WSIF_S, WSIF, "2025", kind="official",
      note="the industry association's own compilation"),
    r("ws61.asu_india24", 147.9, "million tonnes", "India's apparent steel use, 2024", WSIF_S, WSIF, "2024", kind="official",
      note="the industry association's own compilation"),
    r("ws61.asu_india23", 132.8, "million tonnes", "India's apparent steel use, 2023", WSIF_S, WSIF, "2023", kind="official",
      note="the industry association's own compilation"),

    # industrial policy, as studied
    r("jlr61.review", 1, "flag", "'On the whole, the recent crop of papers offers a more positive take on industrial "
      "policy'; the earlier empirical work was 'largely correlational and marred by interpretational problems'", JLR_S, JLR,
      "2024", kind="study"),
    r("juh61.cotton", 1803, "year", "regions of the French Empire better protected from British trade during the "
      "Napoleonic Wars (1803-1815) built more mechanized cotton spinning, and had higher industrial value added per head "
      "'up to the second half of the nineteenth century, but not later'", JUH_S, JUH, "1803-1815", kind="study"),

    # the Works' regimes
    wk("wk61.rate_us", 9, "percent", "cost of capital under America's rules", 7, 11),
    wk("wk61.rate_de", 7, "percent", "under Germany's (bank and family finance)", 5, 9),
    wk("wk61.rate_jk", 5, "percent", "under Japan's and Korea's (main banks, directed credit)", 3, 7),
    wk("wk61.rate_cn", 4, "percent", "under China's (state banks)", 2, 6),
    wk("wk61.rate_in", 10, "percent", "under India's licences", 8, 14),
    wk("wk61.fire_us", 10, "percent", "share of a desired layoff that cannot be made within a year, America", 0, 30),
    wk("wk61.fire_de", 60, "percent", "the same, Germany", 40, 80),
    wk("wk61.fire_jk", 80, "percent", "the same, Japan and Korea (lifetime employment)", 60, 95),
    wk("wk61.fire_cn", 40, "percent", "the same, China", 20, 60),
    wk("wk61.fire_in", 90, "percent", "the same, India under licences", 70, 100),
    wk("wk61.sub_jk", 10, "percent", "share of new capacity's cost paid by the state, Japan and Korea", 0, 25),
    wk("wk61.sub_cn", 25, "percent", "the same, China", 10, 40),
    wk("wk61.push_cn", 8, "percent", "capacity local governments add each boom year whatever the margin, China", 3, 12),
    r("x61.golden", 1, "share", "the National Security Agreement of 13 June 2025 among Nippon Steel, U. S. Steel and the "
      "U.S. Government provides that U. S. Steel 'will issue one share of Class G Preferred Stock (the \u201cGolden "
      "Share\u201d) to the U.S. Government', which 'will have certain rights with respect to non-ordinary course matters "
      "... including relating to governance, domestic production and trade matters'", X25_S, X25, "2025-06-13"),
    r("us61.prohibit", 2025, "year", "the President's order of 3 January 2025: 'The proposed acquisition of U.S. Steel by "
      "the Purchasers ... is prohibited', on a finding that Nippon Steel 'might take action that threatens to impair the "
      "national security of the United States'", FR0103_S, FR0103, "2025-01-03", kind="official"),
    r("us61.allow", 2025, "year", "the President's order of 13 June 2025: the threat to national security 'can be "
      "adequately mitigated if the conditions set forth in section 3 of this order are met'; CFIUS had received the "
      "parties' notice on 14 March 2024", FR0613_S, FR0613, "2025-06-13", kind="official"),
    r("us61.letter", 1, "director", "the President's letter of 20 November 2025 to U. S. Steel at 600 Grant Street, "
      "Pittsburgh: 'American national security depends on the continued operation of the United States Steel "
      "Corporation'; 'I, President Donald J. Trump, hold the Class G Preferred Stock (Golden Share) in U.S. Steel'; it "
      "appoints and elects one director (the Class G Director)", FR1120_S, FR1120, "2025-11-20", kind="official"),
    r("us61.s232_18", 25, "percent", "Section 232 tariff on imports of steel articles: 'a 25 percent ad valorem tariff on "
      "steel articles ... imported from all countries except Canada and Mexico', on the Secretary of Commerce's finding "
      "that imports 'threaten to impair the national security'", P9705_S, P9705, "2018-03-08", kind="official"),
    r("us61.s232_25", 50, "percent", "the Section 232 steel and aluminium tariffs raised 'from an additional 25 percent ad "
      "valorem to an additional 50 percent ad valorem' from 4 June 2025 (the United Kingdom's stayed at 25)", P10947_S,
      P10947, "2025-06-03", kind="official", note="later proclamations (April and June 2026) changed the regime again; "
      "the film gives the 2025 rate as a dated event"),
    r("tk61.jobs", 11000, "jobs", "thyssenkrupp Steel's industrial concept, presented in November 2024: 'cutting or "
      "outsourcing about 11,000 jobs'; the collective restructuring agreement with IG Metall, signed 1 December 2025, runs "
      "to 30 September 2030, and the company's head of human resources described it as 'without compulsory redundancies'",
      TK_S, TK, "2025-12-01"),
    r("tk61.ship", 8.85, "million tonnes", "thyssenkrupp Steel's 'market-related reduction in production capacity to a "
      "shipping level of 8.7 to 9 million metric tons'", TK_S, TK, "2025-12-01", lo=8.7, hi=9.0),
    r("cn61.cut", 125, "million tonnes", "China's State Council, 1 February 2016: 'from 2016, in five years, cut crude "
      "steel capacity by a further 100 to 150 million tonnes' (用5年时间再压减粗钢产能1亿—1.5亿吨); no new capacity to be "
      "approved 'under any name or in any way'; and an end to 'improper government intervention in the market and local "
      "protection of enterprises'; a special fund to resettle the workers", GF16_S, GF16, "2016-02-01", kind="official",
      lo=100, hi=150),
    r("in61.cap92", 22, "million tonnes", "India's steel capacity 'of 22 MT in FY 1991-92 prior to deregulation'", NSP_S,
      NSP, "FY1991-92", kind="official"),
    r("in61.cap16", 122, "million tonnes", "India's steel capacity in FY 2015-16 (production 90 MT): 'A significant portion "
      "of these investments were funded by banks and other forms of borrowings'", NSP_S, NSP, "FY2015-16", kind="official"),
    r("in61.target", 300, "million tonnes", "'Steelmaking capacity to reach 300 MT by 2030-31' (crude steel demand and "
      "production of 255 MT)", NSP_S, NSP, "2017-05-08", kind="official", note="a policy target, not a forecast of what "
      "will be built"),
    r("in61.percap", 61, "kg a person", "India's steel use per person 'of 61 Kg ... as compared to world average of 208 Kg' "
      "(target: 158 to 160 kg by 2030-31)", NSP_S, NSP, "FY2015-16", kind="official"),
    wk("wk61.usd", 1000, "US$ a tonne", "the dollar value of one of the Works' price units, and a quantity unit of a "
       "million tonnes a year: a variable cost of 0.6 is then $600 a tonne and a unit of capacity costs $2,000 a tonne a "
       "year to build; an illustration, chosen so that steel sells for roughly $600 to $1,300 a tonne", 800, 1200),
    wk("wk61.call", 65, "percent", "this series' probability that India's crude steel production in 2027 exceeds 185 "
       "million tonnes", 50, 80),
)
