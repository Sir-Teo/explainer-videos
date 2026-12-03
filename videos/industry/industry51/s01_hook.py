from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.pen()
        self.prices()
        self.chain()
        self.lilly()
        self.title()

    def pen(self):
        H = R["hook"]
        p = draw.insulin_pen(5.0).move_to([0, 1.2, 0])
        c = stat_cards([(usd(H["pen15"]), "2015: what Lilly kept for a Humalog KwikPen", MAKER),
                        (usd(H["pen18"]), "2018: what it kept, after rebates, discounts and fees", OUT)], y=-1.2, size=46, span=9.5)
        src = source("Senate Finance Committee, 'Insulin: Examining the Factors Driving the Rising Cost of a Century Old Drug' (2021)",
                     size=12)
        beat(self,
             "<bookmark mark='a'/> In March 2019 Eli Lilly told the Senate Finance Committee what it actually received for "
             "one Humalog KwikPen, an insulin pen of the kind millions of people with diabetes carry every day. "
             f"<bookmark mark='b'/> In 2015, about {H['pen15']} dollars. <bookmark mark='c'/> Three years later, about "
             f"{H['pen18']}. Over the same years, Lilly said, the pen's list price nearly doubled.",
             base=[src], steps=[p, c[0], c[1]])

    def prices(self):
        H = R["hook"]
        items = [("Humalog Mix pens, box of five", H["wac13"], H["wac17"]),
                 ("Lantus SoloStar pens", H["lantus14"], H["lantus19"])]
        rows = recolor(dumbbell(items, x=(0, 600), center=(1.2, 0.2), width=7.6, height=2.6, xticks=[0, 200, 400, 600],
                                xfmt=lambda v: f"${v:.0f}"), [PLAN, PLAN])
        lab = VGroup(tx(f"2013: ${H['wac13']:.2f} to 2017: ${H['wac17']:.2f}", 15, PLAN),
                     tx(f"January 2014: ${H['lantus14']} to January 2019: about ${H['lantus19']}", 15, PLAN)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(DOWN, buff=1.0)
        hd = tx("List prices rose; what the makers kept did not", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        for row in rows.rows:
            pen = draw.insulin_pen(1.2)
            pen.move_to([-5.9, row.get_y(), 0])
            row.add(pen)
        src = source("Senate Finance Committee staff report (2021), from the makers' own data", size=12)
        beat(self,
             "<bookmark mark='a'/> The Committee collected the list prices, the prices the makers publish, from which "
             f"pharmacies and insurers start. They rose fast: a box of five Humalog mix pens listed at about {H['wac13']:.0f} "
             f"dollars in 2013 and {H['wac17']:.0f} four years later, and Sanofi's Lantus pens climbed the same way. "
             "<bookmark mark='b'/> Yet the makers' net prices, what they kept after paying everyone back, were flat or "
             "falling. So a gap of hundreds of dollars a box opened between the list price and the net price. Someone "
             "collects it, and the person at the pharmacy counter cannot see who.",
             base=[rows.frame, hd, src], steps=[rows.rows, lab])

    def chain(self):
        maker = VGroup(draw.factory(1.6), tx("maker", 14, MAKER, bold=True)).arrange(DOWN, buff=0.1)
        whole = VGroup(draw.truck(1.4), tx("wholesaler", 14, WHOLESALE, bold=True)).arrange(DOWN, buff=0.1)
        pharm = VGroup(draw.pharmacy(1.6), tx("pharmacy", 14, PHARM, bold=True)).arrange(DOWN, buff=0.1)
        pat = VGroup(draw.person(0.9, color=PATIENT), tx("patient", 14, PATIENT, bold=True)).arrange(DOWN, buff=0.1)
        row = VGroup(maker, whole, pharm, pat).arrange(RIGHT, buff=1.2).move_to([0, 1.3, 0])
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.15, color=GREY_B, stroke_width=3) for a, b in zip(row[:-1], row[1:])])
        plan = VGroup(draw.member_card(1.6, color="#C79A2B", plan="INSURER"), tx("insurer or employer", 14, PLAN, bold=True)
                      ).arrange(DOWN, buff=0.1).move_to([2.2, -1.7, 0])
        pbm = VGroup(draw.bank_building(1.3, color=PBM, sign="PBM"), tx("benefit manager", 14, PBM, bold=True)
                     ).arrange(DOWN, buff=0.1).move_to([-1.8, -1.7, 0])
        reb = CurvedArrow(maker.get_bottom() + DOWN * 0.1, pbm.get_left() + LEFT * 0.1, angle=0.8, color=OUT, stroke_width=3)
        rl = tx("rebates", 14, OUT, bold=True).next_to(reb, LEFT, buff=0.1)
        pass_ = Arrow(pbm.get_right(), plan.get_left(), buff=0.2, color=OUT, stroke_width=3)
        pl = tx("part of them", 13, OUT).next_to(pass_, DOWN, buff=0.06)
        pays = Arrow(plan.get_top(), pharm.get_bottom(), buff=0.2, color=PLAN, stroke_width=3)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> The pen travels from the maker to a wholesaler, to a pharmacy, to the patient. "
             "<bookmark mark='b'/> The pharmacy is paid by an insurer or an employer, through a middleman most people have "
             "never heard of: the pharmacy benefit manager, a company that runs the drug side of a health plan. "
             "<bookmark mark='c'/> And then money flows backwards. The maker pays rebates, discounts paid after the sale, to "
             "the benefit manager, which keeps part and passes part to the insurer. The patient at the counter sees none of "
             "it.",
             base=[tag], steps=[VGroup(row, arrows), VGroup(plan, pbm, pays), VGroup(reb, rl, pass_, pl)])

    def lilly(self):
        H = R["hook"]
        c = stat_cards([(bn(H["lly_gross"]), "Lilly's sales at list, 2025, roughly", PLAN),
                        (bn(H["lly_reb"]), "rebates, discounts and returns taken off", OUT),
                        (bn(H["lly_rev"]), "revenue: what it kept", MAKER)], y=0.5, size=40, span=12.4)
        note = tx(f"about {H['lly_share']:.0f} cents of each list-price dollar went back down the channel", 20, STOCK, bold=True
                  ).move_to([0, -1.4, 0])
        src = source("Eli Lilly, Form 10-K for 2025: revenue and reductions of net sales; this series' sum", size=12)
        beat(self,
             f"<bookmark mark='a'/> And it is not small. In 2025 Lilly reported {H['lly_rev']:.0f} billion dollars of revenue "
             f"<bookmark mark='b'/> after taking off {H['lly_reb']:.0f} billion of rebates, discounts and returns. "
             "<bookmark mark='c'/> Add them back and you have its sales at list prices. <bookmark mark='d'/> About "
             f"{H['lly_share']:.0f} cents of every list-price dollar went back down the channel, to insurers, benefit "
             "managers, governments and others.",
             base=[src], steps=[c[2], c[1], c[0], note])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-one: health insurance and the drug channel. Where does the money go "
                            "between the premium and the pill?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
