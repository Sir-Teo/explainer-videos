from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Risk(VoiceoverScene):
    def construct(self):
        card(self, 3, "Selection and risk adjustment", "If insurers cannot pick their customers, what stops them dodging the sick?",
             "Chapter three. Selection, and the machinery that tries to undo it.", lit=("moat", "change"))
        self.rules()
        self.transfer()
        self.coding()
        self.centene()
        self.medicare()
        self.lesson()

    def rules(self):
        g = VGroup(tx("before 2014, in the individual market", 21, GREY_A, bold=True),
                   tx("an insurer could price by health, or refuse an applicant", 21, OUT),
                   tx("since 2014", 21, GREY_A, bold=True),
                   tx("it must take every applicant, at a price set by age, place and smoking, not health", 21, IN),
                   tx("so it competes for the healthy in quieter ways: networks, drug lists, advertising, which counties it sells in", 18, PLAN)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' summary of the Affordable Care Act's market rules", size=12)
        beat(self,
             "<bookmark mark='a'/> Before 2014 an American insurer selling to individuals could price each applicant by "
             "health, or turn them down. <bookmark mark='b'/> Since the Affordable Care Act it must take everyone, at a price "
             "that may vary by age, place and smoking, but not by health. <bookmark mark='c'/> That is community rating, the "
             "rule you faced in Run it. Insurers can still compete for the healthy, only in quieter ways: a network that "
             "leaves out the famous cancer centre, a drug list that puts costly medicines on its dearest tier, advertising "
             "aimed at the young, and a choice of which counties to sell in.",
             base=[tag], steps=[VGroup(g[0], g[1]), VGroup(g[2], g[3]), g[4]])

    def transfer(self):
        K = R["risk"]["ra"]
        a, b = K["Plan A"], K["Plan B"]
        pa = VGroup(draw.crowd(18, h=0.3, color=IN, cols=6), tx(f"Plan A: {a['members']:,} members, ${a['cost']:,.0f} each", 15, IN, bold=True),
                    tx(f"risk score {a['score']:.2f}", 15, IN)).arrange(DOWN, buff=0.12).move_to([-3.6, 0.6, 0])
        pb = VGroup(draw.crowd(12, h=0.3, color=OUT, cols=6), tx(f"Plan B: {b['members']:,} members, ${b['cost']:,.0f} each", 15, OUT, bold=True),
                    tx(f"risk score {b['score']:.2f}", 15, OUT)).arrange(DOWN, buff=0.12).move_to([3.6, 0.6, 0])
        arr = Arrow(pa.get_right() + DOWN * 0.3, pb.get_left() + DOWN * 0.3, buff=0.3, color=STOCK, stroke_width=5)
        lab = tx(f"A pays B ${-a['transfer'] / 1e6:,.0f}m", 20, STOCK, bold=True).next_to(arr, DOWN, buff=0.2)
        tag = estimate_tag("the Works: risk adjustment (explainer/industry/works/healthplan.py)", size=12)
        beat(self,
             "<bookmark mark='a'/> So regulators move money between plans, a system called risk adjustment. Suppose Plan A "
             f"drew healthy members, who cost {a['cost']:,.0f} dollars a year, <bookmark mark='b'/> and Plan B sicker ones, at "
             f"{b['cost']:,.0f}. Each member's diagnoses give a risk score, a number that says how costly people with those "
             "conditions usually are; Plan A's average is well below the market's, Plan B's above. <bookmark mark='c'/> Risk "
             f"adjustment makes A pay B about {-a['transfer'] / 1e6:,.0f} million dollars, so that neither gains by whom it "
             "attracted, only by how well it manages care.",
             base=[tag], steps=[pa, pb, VGroup(arr, lab)])

    def coding(self):
        K, Kc = R["risk"]["ra"], R["risk"]["ra_code"]
        moved = Kc["Plan A"]["transfer"] - K["Plan A"]["transfer"]
        items = [("A's payment to B, honest coding", -K["Plan A"]["transfer"] / 1e6, IN, f"${-K['Plan A']['transfer'] / 1e6:,.0f}m"),
                 ("A records 10% more diagnoses", -Kc["Plan A"]["transfer"] / 1e6, OUT, f"${-Kc['Plan A']['transfer'] / 1e6:,.0f}m")]
        rows = hbars(items, max_value=110, x0=0.6, top=1.0, row=1.1, length=5.0, size=18, bar_h=0.6)
        note = tx(f"${moved / 1e6:,.0f}m moves from B to A without anyone being sicker", 20, STOCK, bold=True).to_edge(DOWN, buff=1.3)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> But the scores come from diagnoses the plans themselves record. <bookmark mark='b'/> If "
             "Plan A writes down ten per cent more conditions for the same people, its score rises and it pays less: "
             f"<bookmark mark='c'/> about {moved / 1e6:,.0f} million dollars move from B to A, and nobody is any sicker. "
             "Economists call it coding intensity. Nobody need lie; it is enough to look harder for conditions to write down.",
             base=[rows.axis, tag], steps=[rows[0], rows[1], note])

    def centene(self):
        K = R["risk"]
        c = stat_cards([(f"{K['cnc_market']:.1f}m", "Centene's Marketplace members, end-2025", PATIENT),
                        (f"${K['cnc_cut']:,}m", "risk adjustment receivable cut after CMS's update", OUT),
                        (f"${K['cnc_pay']:,}m", "net risk adjustment it owes for 2025", OUT)], y=0.5, size=38, span=12.4)
        src = source("Centene, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> It matters in real accounts. Centene is the largest seller of Marketplace plans, the "
             f"policies people buy for themselves on the government's insurance exchanges, with {K['cnc_market']:.1f} million "
             "members. <bookmark mark='b'/> In 2025, data on the market as a whole showed that its members, taken together, "
             "were sicker than Centene had assumed. That made Centene's own members look healthier by comparison, so the "
             "money it expected from risk adjustment shrank: after an update that July from CMS, the federal agency that runs "
             f"Medicare and the exchanges, it cut what it expected to receive by {K['cnc_cut']} million dollars. "
             f"<bookmark mark='c'/> For the year it now owes {K['cnc_pay']} million into the pool: its members were relatively "
             "healthy, so it pays the plans whose members are not. An insurer's year can be decided by its rivals' patients.",
             base=[src], steps=list(c))

    def medicare(self):
        K = R["risk"]
        items = [("coding intensity: risk scores above similar people in traditional Medicare", K["coding"], OUT, f"{K['coding']}% (2024)"),
                 ("favourable selection: payments raised above traditional Medicare", K["fav"], PLAN, f"{K['fav']}%, ${K['fav_bn']}bn (2026)"),
                 ("all of Medicare Advantage over traditional Medicare", K["over"], STOCK, f"{K['over']}%, ${K['over_bn']}bn (2026)")]
        rows = hbars(items, max_value=20, x0=2.2, top=1.5, row=1.0, length=3.6, size=15, bar_h=0.5)
        hd = tx("Medicare Advantage, by MedPAC's estimates", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("MedPAC, Report to the Congress, March 2026, chapter 12", size=12)
        beat(self,
             "<bookmark mark='a'/> In Medicare the stakes are larger. MedPAC, the commission that advises Congress on "
             f"Medicare's payments, estimates that the insurers' plans recorded risk scores {K['coding']} per cent higher than "
             "for similar people in traditional Medicare. <bookmark mark='b'/> And they attract people who cost less than "
             f"even their scores say. <bookmark mark='c'/> Altogether Medicare expects to pay {K['over']} per cent more, about "
             f"{K['over_bn']} billion dollars in 2026, for its private plans' members than they would cost in the government's "
             "own programme.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("insurers may no longer choose their customers by health", IN),
                 ("risk adjustment pays plans for the sickness they enrol", PLAN),
                 ("so the diagnoses written down become money", OUT),
                 ("selection did not disappear: it moved into scores and networks", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Insurers may no longer choose their customers by health. <bookmark mark='b'/> Risk "
             "adjustment pays them for the sickness they enrol, <bookmark mark='c'/> so the diagnoses written down become "
             "money. <bookmark mark='d'/> Selection did not disappear. It moved into the scores and the networks.",
             base=[head("Selection and risk adjustment"), tag], steps=list(g))
