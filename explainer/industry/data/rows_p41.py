"""Register rows for Part 41, *Music, Books and Creators*.  Checked 2026-11-29.

Spotify's Forms 20-F for 2018, 2020, 2022, 2024 and 2025 and its shareholder decks for the first three quarters of 2026
(Forms 6-K, exhibit 99.1); Warner Music Group's 10-K for fiscal 2026; Live Nation's 10-K for 2025 and its 10-Q to
September 2026; News Corp's 10-K for fiscal 2026 (HarperCollins); Wiley's 10-K for fiscal 2026; Reservoir Media's 10-K for
fiscal 2026; Sony's Form 20-F for the year to March 2026; Alphabet's 10-K for 2025 and its 10-Q to September 2026; and the
Copyright Royalty Judges' Phonorecords IV determination (87 Fed. Reg. 80448, 30 December 2022).  Series are the Filing
Room's SEC and FRED extracts.
"""

from explainer.industry.register import Row, add

C = "2026-11-29"
P = (41,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
SP25 = SEC + "1639920/000162828026006874/ck0001639920-20251231.htm"
SP18 = SEC + "1639920/000156459019002688/ck0001639920-20f_20181231.htm"
SP20 = SEC + "1639920/000163992021000006/ck0001639920-20201231.htm"
SP22 = SEC + "1639920/000163992023000004/ck0001639920-20221231.htm"
SP24 = SEC + "1639920/000163992025000003/ck0001639920-20241231.htm"
SPQ1 = SEC + "1639920/000114036126017211/ef20071303_ex99-1.htm"
SPQ2 = SEC + "1639920/000114036126031044/ef20078867_ex99-1.htm"
SPQ3 = SEC + "1639920/000114036126040435/ef20084028_ex99-1.htm"
WMG = SEC + "1319161/000131916126000042/wmg-20260930.htm"
LYV = SEC + "1335258/000133525826000009/lyv-20251231.htm"
LYVQ = SEC + "1335258/000133525826000053/lyv-20260930.htm"
NWS = SEC + "1564708/000156470826000175/nws-20260630.htm"
WLY = SEC + "107140/000162828026045111/jwa-20260430.htm"
RSVR = SEC + "1824403/000110465926067615/rsvr-20260331x10k.htm"
SONY = SEC + "313838/000119312526274893/d28719d20f.htm"
GOOGL = SEC + "1652044/000165204426000018/goog-20251231.htm"
GOOGLQ = SEC + "1652044/000165204426000084/goog-20260930.htm"
CRB = "https://www.govinfo.gov/content/pkg/FR-2022-12-30/html/2022-28316.htm"
CRBS = ("Copyright Royalty Judges, Determination of Royalty Rates and Terms for Making and Distributing Phonorecords "
        "(Phonorecords IV), 87 Fed. Reg. 80448 (30 December 2022), 37 CFR 385.21, Table 1")


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


def sp_users(key, value, definition, year, url):
    return r(key, value, "million", definition, f"Spotify, Form 20-F for {year if url != SP25 else 2025}", url, f"{year}-12-31")


def guide(key, value, unit, definition, url, q):
    return r(key, value, unit, definition, f"Spotify, shareholder deck for the {q} quarter of 2026 (Form 6-K, exhibit 99.1)", url,
             f"2026Q{ {'first': 1, 'second': 2, 'third': 3}[q] }")


add(
    # Spotify: users
    *[sp_users(f"sp41.mau{y}", v, f"monthly active users at the end of {y}", y, u) for y, v, u in
      ((2016, 124, SP18), (2017, 160, SP18), (2018, 207, SP18), (2019, 271, SP20), (2020, 345, SP20), (2021, 406, SP22),
       (2022, 489, SP22), (2023, 602, SP24), (2024, 675, SP24), (2025, 751, SP25))],
    *[sp_users(f"sp41.subs{y}", v, f"Premium Subscribers at the end of {y}", y, u) for y, v, u in
      ((2016, 48, SP18), (2017, 71, SP18), (2018, 96, SP18), (2019, 124, SP20), (2020, 155, SP20), (2021, 180, SP22),
       (2022, 205, SP22), (2023, 236, SP24), (2024, 263, SP24), (2025, 290, SP25))],
    r("sp41.premium", 89, "percent", "'Premium revenue comprised 89% and 88%, respectively, of our total revenue' (2025 and 2024)",
      "Spotify, Form 20-F for 2025", SP25, "FY2025"),
    r("sp41.gm", 32, "percent", "consolidated gross margin, 2025 (30% in 2024, 26% in 2023); Premium 34%, Ad-Supported 18%",
      "Spotify, Form 20-F for 2025", SP25, "FY2025"),
    r("sp41.gm23", 26, "percent", "consolidated gross margin, 2023", "Spotify, Form 20-F for 2025", SP25, "FY2023"),
    r("sp41.arpu", 4.63, "EUR a month", "Premium ARPU, 2025 (EUR 4.69 in 2024, EUR 4.39 in 2023)", "Spotify, Form 20-F for 2025", SP25, "FY2025"),
    r("sp41.arpu24", 4.69, "EUR a month", "Premium ARPU, 2024", "Spotify, Form 20-F for 2025", SP25, "FY2024"),
    r("sp41.majors", 72, "percent", "share of 'streams of audio content delivered by record labels' licensed under its agreements "
      "with Universal Music Group, Sony Music Entertainment, Warner Music Group and Merlin, 2025", "Spotify, Form 20-F for 2025", SP25, "FY2025"),
    r("sp41.cost", 1, "flag", "'Cost of revenue consists predominantly of royalty and distribution costs related to content streaming. "
      "We incur royalty costs, which we pay to certain record labels, music publishers, audiobook publishers, and other rights "
      "holders'", "Spotify, Form 20-F for 2025", SP25, "FY2025"),
    r("sp41.spp", 1, "flag", "'On January 2, 2025, in the U.S., U.K., Canada and Australia, we launched the Spotify Partner Program, "
      "a new monetization program that offers podcast creators audience-driven payouts for eligible video streaming'; available "
      "in 19 markets", "Spotify, Form 20-F for 2025", SP25, "2025-01-02"),
    # Spotify: 2026 quarters and guidance
    r("sp41.q3mau", 788, "million", "monthly active users, Q3 2026 (713 a year before)", "Spotify, shareholder deck for the third "
      "quarter of 2026 (Form 6-K, exhibit 99.1)", SPQ3, "2026-09-30"),
    r("sp41.q3subs", 306, "million", "Premium Subscribers, Q3 2026 (281 a year before)", "Spotify, shareholder deck for the third "
      "quarter of 2026 (Form 6-K, exhibit 99.1)", SPQ3, "2026-09-30"),
    r("sp41.q1rev", 4.533, "EUR billion", "total revenue, Q1 2026", "Spotify, shareholder deck for the third quarter of 2026", SPQ3, "2026Q1"),
    r("sp41.q2rev", 4.777, "EUR billion", "total revenue, Q2 2026", "Spotify, shareholder deck for the third quarter of 2026", SPQ3, "2026Q2"),
    r("sp41.q3rev", 4.969, "EUR billion", "total revenue, Q3 2026 (4.272 a year before)", "Spotify, shareholder deck for the third "
      "quarter of 2026", SPQ3, "2026Q3"),
    r("sp41.q3rev25", 4.272, "EUR billion", "total revenue, Q3 2025", "Spotify, shareholder deck for the third quarter of 2026", SPQ3, "2025Q3"),
    r("sp41.q4rev25", 4.531, "EUR billion", "total revenue, Q4 2025", "Spotify, shareholder deck for the third quarter of 2026", SPQ3, "2025Q4"),
    r("sp41.q3gm", 33.0, "percent", "gross margin, Q3 2026 (31.6% a year before; 33.1%, 33.0% and 33.4% in the three quarters "
      "between)", "Spotify, shareholder deck for the third quarter of 2026", SPQ3, "2026Q3"),
    r("sp41.q1gm", 33.0, "percent", "gross margin, Q1 2026", "Spotify, shareholder deck for the third quarter of 2026", SPQ3, "2026Q1"),
    r("sp41.q2gm", 33.4, "percent", "gross margin, Q2 2026", "Spotify, shareholder deck for the third quarter of 2026", SPQ3, "2026Q2"),
    r("sp41.q3oi", 672, "EUR million", "operating income, Q3 2026 (582 a year before)", "Spotify, shareholder deck for the third "
      "quarter of 2026", SPQ3, "2026Q3"),
    guide("sp41.fx", 0.8828, "EUR per US$", "exchange rate used for the Q4 2026 outlook: 'USD:Euro of 0.8828 as of September 30, 2026'",
          SPQ3, "third"),
    guide("sp41.g4rev", 5.2, "EUR billion", "outlook for Q4 2026 total revenue, 'as of October 22, 2026' (also 818 million MAUs, "
          "316 million subscribers, 33.8% gross margin, EUR 820 million operating income)", SPQ3, "third"),
    guide("sp41.g4gm", 33.8, "percent", "outlook for Q4 2026 gross margin", SPQ3, "third"),
    guide("sp41.g4subs", 316, "million", "outlook for Q4 2026 Premium Subscribers", SPQ3, "third"),
    # actuals against guidance, Q1-Q3 2026: (actual, guidance)
    *[guide(f"sp41.{m}{q}{w}", v, u, f"{name}, Q{q} 2026: {'actual' if w == 'a' else 'guidance'}", url, qq)
      for q, url, qq, rows in ((1, SPQ1, "first", (("mau", 761, 759, "million", "monthly active users"), ("subs", 293, 293, "million", "Premium Subscribers"),
                                                    ("rev", 4.5, 4.5, "EUR billion", "total revenue"), ("gm", 33.0, 32.8, "percent", "gross margin"),
                                                    ("oi", 715, 660, "EUR million", "operating income"))),
                               (2, SPQ2, "second", (("mau", 777, 778, "million", "monthly active users"), ("subs", 300, 299, "million", "Premium Subscribers"),
                                                     ("rev", 4.8, 4.8, "EUR billion", "total revenue"), ("gm", 33.4, 33.1, "percent", "gross margin"),
                                                     ("oi", 655, 630, "EUR million", "operating income"))),
                               (3, SPQ3, "third", (("mau", 788, 788, "million", "monthly active users"), ("subs", 306, 305, "million", "Premium Subscribers"),
                                                    ("rev", 5.0, 5.0, "EUR billion", "total revenue"), ("gm", 33.0, 32.9, "percent", "gross margin"),
                                                    ("oi", 672, 670, "EUR million", "operating income"))))
      for m, a, g, u, name in rows for w, v in (("a", a), ("g", g))],

    # Warner Music Group, fiscal 2026 (to 30 September)
    r("wm41.rec", 5.987, "US$ billion", "Recorded Music revenues, fiscal 2026 ($5,408m in fiscal 2025)", "Warner Music Group, Form 10-K "
      "for fiscal 2026", WMG, "FY2026"),
    r("wm41.pub", 1.455, "US$ billion", "Music Publishing revenues, fiscal 2026 ($1,306m in fiscal 2025)", "Warner Music Group, Form "
      "10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.digital", 4.041, "US$ billion", "Recorded Music digital revenue, fiscal 2026 (physical $593m, artist services and "
      "expanded-rights $876m, licensing $477m)", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.physical", 0.593, "US$ billion", "Recorded Music physical revenue, fiscal 2026", "Warner Music Group, Form 10-K for fiscal "
      "2026", WMG, "FY2026"),
    r("wm41.services", 0.876, "US$ billion", "Recorded Music artist services and expanded-rights revenue, fiscal 2026", "Warner Music "
      "Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.licensing", 0.477, "US$ billion", "Recorded Music licensing revenue, fiscal 2026", "Warner Music Group, Form 10-K for "
      "fiscal 2026", WMG, "FY2026"),
    r("wm41.pubdigital", 0.905, "US$ billion", "Music Publishing digital revenue, fiscal 2026 (performance $238m, mechanical $70m, "
      "synchronization $225m, other $17m)", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.perf", 0.238, "US$ billion", "Music Publishing performance revenue, fiscal 2026", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.mech", 0.070, "US$ billion", "Music Publishing mechanical revenue, fiscal 2026", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.sync", 0.225, "US$ billion", "Music Publishing synchronization revenue, fiscal 2026", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.ar", 2.600, "US$ billion", "artist and repertoire costs, fiscal 2026 ($2,342m in fiscal 2025), 'as a percentage of revenue "
      "remained constant at 35%'", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.product", 1.397, "US$ billion", "product costs, fiscal 2026", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.top3", 47, "percent", "share of Recorded Music revenues 'earned under our agreements with our top three digital music "
      "accounts, Spotify, YouTube and Apple'", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.recoi", 1.308, "US$ billion", "Recorded Music operating income, fiscal 2026 ($850m in fiscal 2025)", "Warner Music Group, "
      "Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.puboi", 0.262, "US$ billion", "Music Publishing operating income, fiscal 2026 ($224m in fiscal 2025)", "Warner Music Group, "
      "Form 10-K for fiscal 2026", WMG, "FY2026"),
    r("wm41.jv", 1.65, "US$ billion", "the Beethoven JV with Bain Capital, launched July 2025, 'to allow for the purchase of up to "
      "$1.65 billion of catalogs across both Recorded Music and Music Publishing'", "Warner Music Group, Form 10-K for fiscal 2026", WMG, "2025-07"),
    r("wm41.ifpi", 97, "percent", "'According to IFPI, streaming revenue ... accounted for approximately 97% of digital revenue in "
      "2025'", "Warner Music Group, Form 10-K for fiscal 2026 (citing IFPI)", WMG, "2025", kind="press", note="IFPI's figure as quoted in a filing"),

    # Sony Music (Sony's year to March 2026)
    r("so41.sales", 2120.110, "JPY billion", "Music segment sales, year to March 2026 (1,842.6 a year before)", "Sony Group, Form 20-F for "
      "the year to March 2026", SONY, "FY2025"),
    r("so41.op", 446.986, "JPY billion", "Music segment operating income, year to March 2026 (357.3 a year before)", "Sony Group, Form "
      "20-F for the year to March 2026", SONY, "FY2025"),
    r("so41.stream", 852.672, "JPY billion", "Recorded Music - Streaming sales, year to March 2026 (788.8 and 709.5 in the two years "
      "before)", "Sony Group, Form 20-F for the year to March 2026", SONY, "FY2025"),
    r("so41.stream23", 709.453, "JPY billion", "Recorded Music - Streaming sales, year to March 2024", "Sony Group, Form 20-F for the year "
      "to March 2026", SONY, "FY2023"),
    r("so41.pub", 419.864, "JPY billion", "Music Publishing sales, year to March 2026", "Sony Group, Form 20-F for the year to March 2026",
      SONY, "FY2025"),

    # Copyright Royalty Board
    *[r(f"cr41.rate{y}", v, "percent", f"headline rate for musical works in subscription and ad-supported streaming, royalty year {y}: "
        "'Percent of Service Provider Revenue'", CRBS, CRB, str(y), kind="official") for y, v in
      ((2023, 15.1), (2024, 15.2), (2025, 15.25), (2026, 15.3), (2027, 15.35))],

    # Live Nation, 2025 (thousands in the filing)
    r("ln41.concerts", 20.861, "US$ billion", "Concerts revenue, 2025 (AOI $687.1m)", "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.concerts_aoi", 0.687, "US$ billion", "Concerts adjusted operating income, 2025", "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.ticketing", 3.081, "US$ billion", "Ticketing revenue, 2025 (AOI $1,134.4m)", "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.ticketing_aoi", 1.134, "US$ billion", "Ticketing adjusted operating income, 2025", "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.sponsor", 1.329, "US$ billion", "Sponsorship & Advertising revenue, 2025 (AOI $845.2m)", "Live Nation Entertainment, Form "
      "10-K for 2025", LYV, "FY2025"),
    r("ln41.sponsor_aoi", 0.845, "US$ billion", "Sponsorship & Advertising adjusted operating income, 2025", "Live Nation Entertainment, "
      "Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.concerts23", 18.741, "US$ billion", "Concerts revenue, 2023 (AOI $320.4m)", "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2023"),
    r("ln41.concerts_aoi23", 0.320, "US$ billion", "Concerts adjusted operating income, 2023", "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2023"),
    r("ln41.fans", 159, "million", "fans connected 'to over 11,000 artists at 55,000 events in 2025' as a promoter", "Live Nation "
      "Entertainment, Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.tickets", 346, "million", "'we sold approximately 346 million tickets in 2025 on which we were paid fees for our services'",
      "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.venues", 460, "venues", "venues it 'owns, operates, has exclusive booking rights for or has an equity interest in'",
      "Live Nation Entertainment, Form 10-K for 2025", LYV, "FY2025"),
    r("ln41.settle", 280, "US$ million", "the settlement with the United States made public on 9 March 2026 'provide[s] for injunctive "
      "and structural relief addressing all of the United States' claims, and initially provided for a $280 million settlement fund'",
      "Live Nation Entertainment, Form 10-Q for the quarter to 30 September 2026", LYVQ, "2026-03-09"),
    r("ln41.verdict", 1, "flag", "'On April 15, 2026, the jury returned a verdict for the Litigating States on all claims that remained, "
      "including an award of damages measured on a per-ticket-sold basis'; the company's motions for judgment as a matter of law and "
      "a new trial 'are still pending'", "Live Nation Entertainment, Form 10-Q for the quarter to 30 September 2026", LYVQ, "2026-04-15"),

    # Books: HarperCollins (News Corp), Wiley
    r("hc41.rev", 2.288, "US$ billion", "Book Publishing segment revenues, fiscal 2026 ($2,149m in fiscal 2025)", "News Corp, Form 10-K for "
      "fiscal 2026", NWS, "FY2026"),
    r("hc41.rev25", 2.149, "US$ billion", "Book Publishing segment revenues, fiscal 2025", "News Corp, Form 10-K for fiscal 2026", NWS, "FY2025"),
    r("hc41.ebitda", 0.287, "US$ billion", "Book Publishing Segment EBITDA, fiscal 2026 ($296m in fiscal 2025)", "News Corp, Form 10-K for "
      "fiscal 2026", NWS, "FY2026"),
    r("hc41.digital", 23, "percent", "'Digital sales, comprising revenues generated through the sale of e-books and downloadable and "
      "streaming audiobooks, represented approximately 23% of global consumer revenues'", "News Corp, Form 10-K for fiscal 2026", NWS, "FY2026"),
    r("hc41.titles", 150000, "publications", "publications HarperCollins offered in digital formats at 30 June 2026", "News Corp, Form "
      "10-K for fiscal 2026", NWS, "2026-06-30"),
    r("hc41.nyt", 230, "titles", "HarperCollins U.S. titles on the New York Times bestseller lists in fiscal 2026, 37 of them at number "
      "one", "News Corp, Form 10-K for fiscal 2026", NWS, "FY2026"),
    r("wy41.research", 67, "percent", "'Research revenue accounted for approximately 67% of our consolidated revenue ... with a 33.2% "
      "Adjusted EBITDA margin'", "John Wiley & Sons, Form 10-K for fiscal 2026", WLY, "FY2026"),
    r("wy41.margin", 33.2, "percent", "Research segment Adjusted EBITDA margin, fiscal 2026", "John Wiley & Sons, Form 10-K for fiscal "
      "2026", WLY, "FY2026"),
    r("wy41.ai_r", 33.1, "US$ million", "'Research AI licensing revenue for the year ended April 30, 2026 was $33.1 million as compared "
      "to approximately $11 million in the prior year'", "John Wiley & Sons, Form 10-K for fiscal 2026", WLY, "FY2026"),
    r("wy41.ai_l", 16.0, "US$ million", "'Learning AI licensing revenue for the year end April 30, 2026 was $16.0 million compared to "
      "approximately $29 million in the prior year'", "John Wiley & Sons, Form 10-K for fiscal 2026", WLY, "FY2026"),
    r("wy41.oa", 25, "percent", "'Open access article output growth was approximately 25% as compared with the prior year'", "John "
      "Wiley & Sons, Form 10-K for fiscal 2026", WLY, "FY2026"),

    # catalogues
    r("rs41.buy", 101.6, "US$ million", "purchases of music catalogs, fiscal 2026 ($96.5m in fiscal 2025)", "Reservoir Media, Form 10-K "
      "for fiscal 2026", RSVR, "FY2026"),
    r("rs41.intang", 788.7, "US$ million", "intangible assets, net, at 31 March 2026 ($719.7m a year before)", "Reservoir Media, Form 10-K "
      "for fiscal 2026", RSVR, "2026-03-31"),

    # YouTube
    r("yt41.ads", 40.367, "US$ billion", "YouTube ads revenue, 2025 ($36,147m in 2024)", "Alphabet, Form 10-K for 2025", GOOGL, "FY2025"),
    r("yt41.ads24", 36.147, "US$ billion", "YouTube ads revenue, 2024", "Alphabet, Form 10-K for 2025", GOOGL, "FY2024"),
    r("yt41.q3", 11.207, "US$ billion", "YouTube ads revenue, Q3 2026 ($10,261m a year before)", "Alphabet, Form 10-Q for the quarter "
      "to 30 September 2026", GOOGLQ, "2026Q3"),
    r("yt41.tac", 1, "flag", "'content acquisition costs, which are payments to content providers from whom we license video and other "
      "content for distribution, primarily related to YouTube (we pay fees to these content providers based on revenues generated, "
      "subscriber counts, or a flat fee)'", "Alphabet, Form 10-K for 2025", GOOGL, "FY2025"),

    # the Works' assumptions
    wk("wk41.price", 11.0, "US$ a month", "a subscription's price before tax, in the Works' pool", 6.0, 13.0),
    wk("wk41.royalty", 0.20, "share", "an artist's royalty: share of the label's receipts paid to the artist under a record deal", 0.15, 0.50),
    wk("wk41.writer", 0.5, "share", "songwriters' share of the publishing money, the rest kept by the publisher", 0.5, 0.85),
    wk("wk41.rate", 0.07, "per year", "discount rate for a catalogue's future revenue", 0.05, 0.11),
    wk("wk41.fee", 0.22, "share of face value", "ticketing fees added on top of a ticket's face value", 0.10, 0.35),
    wk("wk41.zipf", 1.0, "exponent", "how steeply streams fall from the most played artist to the least (Zipf exponent)", 0.8, 1.2),
)

# The wider landscape (checked 2026-12-03): Tencent Music's Form 20-F for 2025.
C2 = "2026-12-03"
TME20F = SEC + "1744676/000119312526160257/tme-20251231.htm"
TMES = "Tencent Music Entertainment Group, Form 20-F for 2025 (filed 17 April 2026)"


def r2(key, value, unit, definition, fact, kind="filing", note=""):
    return Row(key, value, unit, definition, TMES, TME20F, fact, C2, kind, note=note, parts=P)


add(
    r2("tm41.rev25", 32.902, "RMB billion", "'Our revenues increased by 15.8% from RMB28,401 million in 2024 to RMB32,902 million (US$4,705 "
       "million) in 2025'", "FY2025"),
    r2("tm41.op25", 13.364, "RMB billion", "operating profit, 2025 (RMB8,710m in 2024), after 'Other gains, net' of RMB2,632m and interest "
       "income of RMB1,054m, which the company counts inside operating profit", "FY2025",
       note="IFRS operating profit as the company presents it, including interest income and other gains"),
    r2("tm41.music25", 26.726, "RMB billion", "'revenues generated from online music services increased by 22.9% from RMB21,742 million in "
       "2024 to RMB26,726 million (US$3,822 million) in 2025, mainly driven by an increase in music subscription revenues'", "FY2025"),
)

add(Row("wk41.cap", 5000, "plays a month", "option C of Run it: no account's plays count beyond this many a month under pro rata",
        "this series' assumption", "", "", C2, "assumption", lo=2000, hi=10000, parts=P))
