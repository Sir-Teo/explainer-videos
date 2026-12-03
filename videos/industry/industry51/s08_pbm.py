from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Pbm(VoiceoverScene):
    def construct(self):
        card(self, 6, "The benefit manager", "What does a pharmacy benefit manager do, and how is it paid?",
             "Chapter six. The pharmacy benefit manager, the middleman most people have never heard of.", lit=("make", "moat"))
        self.jobs()
        self.share()
        self.volume()
        self.margins()
        self.rebates()
        self.lesson()

    def jobs(self):
        hub = VGroup(draw.bank_building(1.6, color=PBM, sign="PBM"), tx("benefit manager", 15, PBM, bold=True)).arrange(DOWN, buff=0.08)
        hub.move_to([0, 0.2, 0])
        spokes = [("for the plan: the drug list, which drugs are covered and at what copay", PLAN, [-4.3, 2.0, 0]),
                  ("with the makers: rebates for a good place on the list", MAKER, [4.3, 2.0, 0]),
                  ("with the pharmacies: a network, and the prices they are paid", PHARM, [-4.3, -1.8, 0]),
                  ("its own pharmacies: mail order and specialty drugs", OUT, [4.3, -1.8, 0])]
        items = VGroup()
        for t, c, p in spokes:
            lab = fit(tx(t, 15, c, bold=True), 4.6).move_to([np.sign(p[0]) * 4.0, p[1], 0])
            arr = Arrow(hub.get_center(), lab.get_center(), buff=1.0, color=c, stroke_width=3)
            items.add(VGroup(arr, lab))
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> A pharmacy benefit manager runs the drug part of a health plan. <bookmark mark='b'/> For the "
             "plan it writes the formulary, the list of covered drugs and what each costs the patient. <bookmark mark='c'/> With the "
             "drug makers it negotiates rebates, paid for a good place on that list. <bookmark mark='d'/> With pharmacies it builds a "
             "network and sets what they are paid. <bookmark mark='e'/> And it owns pharmacies of its own, for mail order and for "
             "costly specialty drugs.",
             base=[tag], steps=[hub] + list(items))

    def share(self):
        P = R["pbm"]
        c = stat_cards([(f"{P['rx']:.1f}bn", "prescriptions dispensed in the US, 2023", PATIENT),
                        (f"nearly {P['top3']}%", "processed by the three largest benefit managers", PBM),
                        (f"{P['top6']}%", "of claims managed by the six largest", PBM)], y=0.6, size=40, span=12.4)
        note = tx(f"the three: CVS Caremark, Express Scripts (Cigna), Optum Rx (UnitedHealth), for about {P['people']} million people", 17, GREY_A
                  ).move_to([0, -1.5, 0])
        src = source("FTC, Pharmacy Benefit Managers, interim staff report (July 2024)", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2023 American pharmacies filled about {P['rx']} billion prescriptions, around twenty "
             "for every person in the country. <bookmark mark='b'/> The three largest benefit managers processed nearly "
             f"{P['top3']} per cent of them, <bookmark mark='c'/> and the six largest almost all, the Federal Trade Commission "
             "found. <bookmark mark='d'/> All three of the biggest are owned by health insurers: CVS, which owns Aetna; "
             "Cigna; and UnitedHealth.",
             base=[src], steps=list(c) + [note])

    def volume(self):
        P = R["pbm"]
        items = [(k, v, PBM, f"{v:,.0f}m") for k, v in sorted(P["claims"].items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=2600, x0=0.8, top=1.2, row=0.95, length=4.8, size=17, bar_h=0.55)
        hd = tx("Prescription claims, 2025, as each company counts them", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("Caremark counts 30-day equivalents, Express Scripts a 90-day prescription as three; Optum Rx reports 'adjusted scripts'",
                  15, GREY_A).to_edge(DOWN, buff=1.2)
        src = source("The Cigna Group, CVS Health and UnitedHealth Group, Forms 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Each of the three handles around two billion claims a year, <bookmark mark='b'/> every one "
             "of them a moment at a pharmacy counter when a computer checks, in seconds, whether the drug is covered and what "
             "the patient owes. <bookmark mark='c'/> Each company counts its claims its own way, so the bars are close "
             "cousins rather than twins.",
             base=[rows.axis, hd, src, note], steps=list(rows))

    def margins(self):
        P = R["pbm"]
        rows = [["business, 2025", "revenue", "operating profit", "margin"]]
        cols = [None]
        for k, (rev, inc) in P["margins"].items():
            rows.append([k, bn(rev), bn(inc, 2), f"{100 * inc / rev:.1f}%"])
            cols.append([PBM, WHITE, IN, STOCK])
        t = table(rows, col_x=[-6.0, -0.6, 1.8, 4.6], top=1.6, row_h=0.65, size=17, colors=cols)
        note = tx("revenue counts the drugs passing through: the margin is small on a very large base", 17, GREY_A).to_edge(DOWN, buff=1.2)
        src = source("UnitedHealth, CVS Health and Cigna, Forms 10-K for 2025 (Cigna's are adjusted revenue and pre-tax adjusted income)", size=12)
        beat(self,
             "<bookmark mark='a'/> How much do they keep? <bookmark mark='b'/> Optum Rx took in "
             f"{P['margins']['Optum Rx'][0]:.0f} billion dollars and earned {P['margins']['Optum Rx'][1]:.1f} billion, under "
             "five cents on the dollar; <bookmark mark='c'/> CVS's health services business, mostly Caremark, about the same "
             "profit on more revenue; <bookmark mark='d'/> Cigna's Evernorth a little more revenue, <bookmark mark='e'/> and "
             "its benefit services alone under three cents on the dollar. The revenue counts every drug that passes through; "
             "what the benefit manager keeps is a few per cent of it. A thin slice of a very wide river is still billions of "
             "dollars.",
             base=[t[0], src, note], steps=[VGroup()] + list(t[1:]))

    def rebates(self):
        P = R["pbm"]
        items = [("2014", P["reb14"], MAKER, f"${P['reb14']}bn"), ("2024", P["reb24"], OUT, f"${P['reb24']}bn")]
        bars = vbars(items, base_y=-2.2, height=3.8, width=1.6, gap=1.4, max_value=90, size=18).shift(LEFT * 2.4)
        txt = VGroup(tx("Rebates from drug makers in Medicare Part D", 20, WHITE, bold=True),
                     tx(f"{P['pd_enr']} million people in Part D, 2025", 16, GREY_A),
                     tx("growth of about 17% a year", 16, OUT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.0, 1.0, 0])
        src = source("MedPAC, Report to the Congress, March 2026, chapter 13", size=12)
        beat(self,
             "<bookmark mark='a'/> The rebates are the heart of it. In Medicare's drug programme alone, which covers "
             f"{P['pd_enr']} million people, makers paid about {P['reb14']} billion dollars of rebates in 2014 "
             f"<bookmark mark='b'/> and about {P['reb24']} billion ten years later, <bookmark mark='c'/> growing seventeen per "
             "cent a year, far faster than spending on the drugs. When the price of a place on the list grows faster than the "
             "drugs on it, the list has become a market of its own.",
             base=[src], steps=[bars[0], bars[1], txt])

    def lesson(self):
        lines = [("benefit managers decide which drugs a plan covers", PBM),
                 ("makers pay rebates for a place on that list", MAKER),
                 ("three of them handle about four in five prescriptions", PLAN),
                 ("and each is owned by an insurer", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> benefit managers decide which drugs a plan covers. <bookmark mark='b'/> Makers pay rebates for "
             "a place on that list. <bookmark mark='c'/> Three of them handle about four in five American prescriptions, "
             "<bookmark mark='d'/> and each is owned by an insurer.",
             base=[head("The benefit manager"), tag], steps=list(g))
