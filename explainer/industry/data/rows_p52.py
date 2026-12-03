"""Register rows for Part 52, *Education*.  Checked 2026-12-01.

NCES's *Projections of Education Statistics to 2022* (2014); the 2025 Forms 10-K of Duolingo, Chegg, Coursera and Grand
Canyon Education; New Oriental's Form 20-F for the year to May 2022; and the assumptions of the Works' college.  Series are
the Filing Room's NCES (Digest of Education Statistics), SEC, FRED and World Bank extracts.
"""

from explainer.industry.register import Row, add

C = "2026-12-01"
P = (52,)
SEC = "https://www.sec.gov/Archives/edgar/data/"
DUOL = SEC + "1562088/000162828026012494/duol-20251231.htm"
CHGG = SEC + "1364954/000136495426000021/chgg-20251231.htm"
COUR = SEC + "1651562/000165156226000015/cour-20251231.htm"
LOPE = SEC + "1434588/000110465926017047/lope-20251231x10k.htm"
EDU = SEC + "1372920/000119312522253809/d387163d20f.htm"
PROJ = "https://nces.ed.gov/pubs2014/2014051.pdf"
PROJ_S = "NCES, Projections of Education Statistics to 2022 (NCES 2014-051, February 2014), Table 20"


def r(key, value, unit, definition, source, url, fact, kind="filing", note="", **kw):
    return Row(key, value, unit, definition, source, url, fact, C, kind, note=note, parts=P, **kw)


def wk(key, value, unit, definition, lo, hi):
    return r(key, value, unit, definition, "this series' assumption", "", "", kind="assumption", lo=lo, hi=hi)


add(
    # Called it?
    r("pj52.proj22", 23888, "thousand", "projected total fall enrolment in degree-granting institutions, fall 2022", PROJ_S, PROJ,
      "2022 projection", kind="official"),
    r("pj52.proj17", 22376, "thousand", "projected total fall enrolment, fall 2017", PROJ_S, PROJ, "2017 projection", kind="official"),
    r("pj52.act11", 20994, "thousand", "actual total fall enrolment, fall 2011, as then reported (the base of the projection)", PROJ_S, PROJ,
      "2011", kind="official"),
    r("pj52.growth", 14, "percent", "projected rise in total enrolment from 2011 to 2022 ('projected to increase 14 percent, to 24 million')",
      PROJ_S, PROJ, "2011-2022 projection", kind="official"),

    # online learning
    r("du52.dau", 52.7, "million", "Duolingo's daily active users, 2025 (40.5 million in 2024)", "Duolingo, Form 10-K for 2025", DUOL, "FY2025"),
    r("du52.dau24", 40.5, "million", "Duolingo's daily active users, 2024", "Duolingo, Form 10-K for 2025", DUOL, "FY2024"),
    r("du52.subs", 12.2, "million", "Duolingo's paid subscribers at the end of 2025 (9.5 million a year earlier)", "Duolingo, Form 10-K for 2025",
      DUOL, "FY2025"),
    r("co52.learners", 197, "million", "learners Coursera served, approximately, at 31 December 2025", "Coursera, Form 10-K for 2025", COUR, "FY2025"),
    r("ch52.ai", 2025, "year", "the year Chegg's 10-K blamed Google's AI Overviews and students' use of generative AI for lower traffic and "
      "fewer subscribers", "Chegg, Form 10-K for 2025", CHGG, "FY2025"),

    # for-profit and partnership models
    r("gc52.share", 60, "percent", "share of Grand Canyon University's tuition and fee revenue paid to Grand Canyon Education for its services",
      "Grand Canyon Education, Form 10-K for 2025", LOPE, "FY2025"),

    r("law52.ninety", 10, "percent", "the minimum share of a for-profit college's revenue that must come from sources other than federal "
      "funds (the 90/10 rule)", "34 CFR 668.28 (Code of Federal Regulations, via eCFR)",
      "https://www.ecfr.gov/current/title-34/subtitle-B/chapter-VI/part-668/subpart-B/section-668.28", "current", kind="official"),

    # China's tutoring ban
    r("eo52.date", 2021, "year", "the Alleviating Burden Opinion of 24 July 2021, after which New Oriental ceased K-9 academic tutoring in "
      "China by the end of 2021", "New Oriental Education & Technology, Form 20-F for the year to 31 May 2022", EDU, "2021-07-24"),
    r("eo52.emp21", 88126, "people", "New Oriental's full-time employees, 31 May 2021", "New Oriental, Form 20-F for fiscal 2022", EDU, "2021-05-31"),
    r("eo52.emp22", 46653, "people", "New Oriental's full-time employees, 31 May 2022", "New Oriental, Form 20-F for fiscal 2022", EDU, "2022-05-31"),

    # the Works
    wk("wk52.n", 6000, "applicants", "applicants to the Works' college", 2000, 20000),
    wk("wk52.seats", 1000, "seats", "places in the class", 500, 3000),
    wk("wk52.income", 90000, "US$ a year", "applicants' families' median income", 60000, 130000),
    wk("wk52.value", 32000, "US$ a year", "what a year is worth to a median applicant of median income", 20000, 50000),
    wk("wk52.efc", 50, "percent", "expected family contribution, as a share of family income, in the Works' need-based aid", 20, 60),
    wk("wk52.cost", 38000, "US$ a year", "the college's cost of educating a student", 25000, 60000),
    wk("wk52.list", 70000, "US$ a year", "the list price in Run it", 50000, 90000),
    wk("wk52.prod", 2, "percent a year", "productivity growth in goods in the Baumol illustration", 1, 3),
)
