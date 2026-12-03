from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Accounts(VoiceoverScene):
    def construct(self):
        card(self, 2, "A university's accounts", "Where does a university's money come from, and where does it go?",
             "Chapter two. A university's accounts, for all of America's public and private non-profit universities together.",
             lit=("dollar", "make"))
        self.pub_in()
        self.pub_out()
        self.pnp()
        self.per_student()
        self.share()
        self.lesson()

    def pub_in(self):
        A = R["accounts"]["pub_rev"]
        items = [("state appropriations", A["state_approp"], STATE), ("tuition and fees", A["tuition"], COLLEGE),
                 ("hospitals", A["hospital"], HOSP), ("federal non-operating grants, mostly Pell", A["fed_nonop"], FED),
                 ("federal grants and contracts, mostly research", A["fed_grants"], FED),
                 ("housing, dining, sport and other sales", A["auxiliary"], MARKET), ("gifts", A["gifts"], AID),
                 ("investment return", A["investment"], OUT)]
        rows = hbars([(n, v, c, bn(v, 0)) for n, v, c in items], max_value=90, x0=1.0, top=2.2, row=0.55, length=5.0, size=15, bar_h=0.32)
        hd = tx(f"Public universities' revenue, 2021-22: {bn(A['total'], 0)}", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("NCES, Digest of Education Statistics 2023, Table 333.10", size=12)
        beat(self,
             f"<bookmark mark='a'/> America's public colleges took in {A['total']:.0f} billion dollars in 2021-22. The two "
             "largest sources were almost equal: money from state governments <bookmark mark='b'/> and tuition, about "
             f"{A['tuition']:.0f} billion each. <bookmark mark='c'/> Then came their hospitals. <bookmark mark='d'/> The "
             f"federal government added about {A['fed_nonop'] + A['fed_grants']:.0f} billion, half as grants for students and "
             "half for research, <bookmark mark='e'/> and the rest came from dormitories, dining halls and stadiums, "
             "<bookmark mark='f'/> gifts, <bookmark mark='g'/> and, that year, investment losses.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], VGroup(rows[3], rows[4]), rows[5], rows[6], rows[7]])

    def pub_out(self):
        A = R["accounts"]["pub_exp"]
        items = [("instruction", A["instruction"], STUDENT), ("hospitals", A["hospital"], HOSP), ("research", A["research"], RESEARCH),
                 ("institutional support (administration)", A["institutional"], MARKET), ("academic support", A["academic"], MARKET),
                 ("housing, dining and other enterprises", A["auxiliary"], MARKET), ("aid to students", A["aid"], AID),
                 ("student services", A["student"], MARKET), ("public service", A["public_service"], MARKET)]
        rows = hbars([(n, v, c, f"{bn(v, 0)} ({100 * v / A['total']:.0f}%)") for n, v, c in items], max_value=130, x0=1.0, top=2.2,
                     row=0.5, length=4.6, size=15, bar_h=0.3)
        hd = tx(f"Public universities' spending, 2021-22: {bn(A['total'], 0)}", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("NCES, Digest of Education Statistics 2023, Table 334.10; this series' shares", size=12)
        beat(self,
             f"<bookmark mark='a'/> Where did it go? Teaching, the thing a student pays for, was {A['instruction']:.0f} "
             f"billion dollars, about {100 * A['instruction'] / A['total']:.0f} per cent. <bookmark mark='b'/> Hospitals and "
             "research together took about as much. <bookmark mark='c'/> Administration, the libraries and computing that "
             "support teaching, housing and dining, aid, student services: each a slice. A university is several businesses "
             "under one name, and the student's tuition is only one of the ways they are paid for.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1:3], rows[3:]])

    def pnp(self):
        A = R["accounts"]
        r, e = A["pnp_rev"], A["pnp_exp"]
        c = stat_cards([(bn(r["tuition"], 0), "net tuition: private non-profits, 2021-22", COLLEGE),
                        (bn(r["gifts_grants"], 0), "private gifts and grants", AID), (bn(r["federal"], 0), "federal money", FED)],
                       y=1.2, size=36, span=12.4)
        c2 = stat_cards([(bn(e["instruction"], 0), f"instruction: {100 * e['instruction'] / e['total']:.0f}% of spending", STUDENT),
                         (bn(r["investment"], 0), "investment return that year", OUT)], y=-1.0, size=34, span=9)
        src = source("NCES, Digest of Education Statistics 2023, Tables 333.40 and 334.30", size=12)
        beat(self,
             "<bookmark mark='a'/> Private non-profit colleges get no state appropriation to speak of. They live on tuition, "
             f"{r['tuition']:.0f} billion dollars after their own discounts, <bookmark mark='b'/> on gifts and grants, "
             "<bookmark mark='c'/> and on federal money, those two together almost as much again. <bookmark mark='d'/> "
             f"Teaching was {100 * e['instruction'] / e['total']:.0f} per cent of their spending. <bookmark mark='e'/> And "
             "their endowments, the invested gifts of the past, swing the totals: in 2021-22 markets fell, and investment "
             "returns were negative.",
             base=[src], steps=list(c) + list(c2))

    def per_student(self):
        A = R["accounts"]
        pu, pn = 1000 * A["pub_rev"]["total"] / A["enrol_pub"], 1000 * A["pnp_rev"]["total"] / A["enrol_np"]
        items = [("public colleges", pu, COLLEGE, usd(pu)), ("private non-profit colleges", pn, FAMILY, usd(pn))]
        rows = hbars(items, max_value=60000, x0=0.2, top=0.9, row=1.1, length=5.0, size=18, bar_h=0.6)
        hd = tx("Revenue per student enrolled, 2021-22, hospitals and research included", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("NCES, Digest of Education Statistics 2023, Tables 333.10, 333.40 and 303.10 (fall 2021); this series' ratio", size=12)
        beat(self,
             f"<bookmark mark='a'/> Divide by students. Public colleges took in about {pu:,.0f} dollars per student enrolled, "
             f"<bookmark mark='b'/> private non-profits about {pn:,.0f}, counting their hospitals and research. Either way, "
             "well above the average list tuition: a college is not paid for by its students alone. That is the first oddity "
             "of this industry. In most businesses the customer pays more than the product costs to make; here the typical "
             "student pays less, and someone else, a state, a donor long dead, a federal agency or a hospital patient, makes "
             "up the rest.",
             base=[rows.axis, hd, src], steps=list(rows))

    def share(self):
        C = R["costs"]
        ser = {"public": ({float(y): v for y, v in C["inst"].items()}, COLLEGE), "private non-profit": ({float(y): v for y, v in C["inst_np"].items()
                                                                                                      if y >= 2010}, FAMILY)}
        ch = line_chart(ser, x=(2010, 2022), y=(0, 40), xticks=[2010, 2014, 2018, 2022], yticks=[0, 10, 20, 30, 40],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="instruction, share of all spending", width=8.0,
                        height=3.8, center=(-1.4, -0.5))
        L, Lb = ch.lines, ch.labels
        src = source("NCES, Digest of Education Statistics 2023, Tables 334.10 and 334.30; this series' shares (years ending in spring)", size=12)
        i = C["inst"]
        beat(self,
             f"<bookmark mark='a'/> And teaching's share is shrinking. At public universities it fell from {i[2010]:.0f} per "
             f"cent of spending to {i[2022]:.0f} per cent in twelve years. <bookmark mark='b'/> At private non-profits it fell "
             "too. Hospitals, research and services grew faster.",
             base=[ch.frame, src], steps=[VGroup(L["public"], Lb["public"]), VGroup(L["private non-profit"], Lb["private non-profit"])])

    def lesson(self):
        lines = [("public universities live on the state and on tuition, about equally", STATE),
                 ("private ones on tuition, gifts and their endowments", COLLEGE),
                 ("teaching is about a quarter of the spending", STUDENT),
                 ("a university is several businesses: school, lab, hospital, hotel, stadium", MARKET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Public universities live on the state and on tuition, about equally. <bookmark mark='b'/> "
             "Private ones live on tuition, gifts and their endowments. <bookmark mark='c'/> Teaching is about a quarter of "
             "what they spend, <bookmark mark='d'/> because a university is several businesses at once: a school, a "
             "laboratory, a hospital, a hotel and sometimes a stadium.",
             base=[head("A university's accounts"), tag], steps=list(g))
