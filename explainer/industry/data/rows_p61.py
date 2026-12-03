"""Register rows for Part 61, *One Industry, Five Countries*.  Checked 2026-12-02.

POSCO Holdings' Form 20-F for 2025; U. S. Steel's Forms 8-K of 18 December 2023 (with Nippon Steel's and U. S. Steel's
joint press release) and 18 June 2025; the World Steel Association's Short Range Outlook of 14 October 2024 and World
Steel in Figures 2026 (apparent steel use); Germany's Montan-Mitbestimmungsgesetz (1951) and Mitbestimmungsgesetz (1976);
the abstracts of Lane (2025), Juhász (2018) and Juhász, Lane and Rodrik (2024); and the assumptions of the Works'
regimes.  Steel production by country is in ``tables.py`` (``worldsteel.*``); the countries' finance, manufacturing and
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
    wk("wk61.call", 65, "percent", "this series' probability that India's crude steel production in 2027 exceeds 185 "
       "million tonnes", 50, 80),
)
