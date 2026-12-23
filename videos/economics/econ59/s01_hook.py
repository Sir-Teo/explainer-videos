from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ59.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.story()
        self.price_map()
        self.question()
        self.title()

    def story(self):
        deal = history_card(1996, r"Staples agrees to buy Office Depot", r"about \$4 billion: \ the two biggest of "
                            r"America's three office-supply superstore chains", color=GOV, width=11.0,
                            font_size=24, pic="shop").to_edge(UP, buff=0.6)
        sides = VGroup(
            VGroup(label(r"the companies", font_size=26, color=DEF),
                   wrapped_label(r"office supplies are sold by supermarkets, drugstores, warehouse clubs and mail "
                                 r"order: our share of all of it is small", 5.0, 21, WHITE)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.2),
            VGroup(label(r"the Federal Trade Commission", font_size=26, color=GOV),
                   wrapped_label(r"look at your own prices: where you face no other superstore, you charge more",
                                 5.0, 21, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
        ).arrange(RIGHT, buff=1.0, aligned_edge=UP).next_to(deal, DOWN, buff=0.7)
        verdict = history_card(1997, r"Judge Thomas Hogan, \ 30 June", r"the merger is enjoined; \ the companies "
                               r"abandon it", color=E.ACCENT, width=8.0, font_size=22, pic="gavel").next_to(sides, DOWN,
                                                                                               buff=0.6)
        tag = published_tag(r"FTC v. Staples, 970 F. Supp. 1066 (D.D.C. 1997); \ FTC case summary", corner=DL,
                            font_size=12)
        with self.voiceover(
            "In 1996 Staples agreed to buy Office Depot, for about four billion dollars. They were two of "
            "the three office-supply superstore chains in America. <bookmark mark='a'/> The companies said they "
            "competed with everyone who sells a pen: supermarkets, drugstores, warehouse clubs, mail order. Measured "
            "that way, their share was small. <bookmark mark='b'/> The Federal Trade Commission answered with the "
            "companies' own prices. Where Staples faced no other superstore, it charged more, by about thirteen "
            "percent against towns with both rivals, in the comparison as it is usually reported. <bookmark "
            "mark='c'/> In June 1997 Judge Thomas Hogan stopped the merger, and the companies abandoned it. It was "
            "a case in which the econometrics sat at the centre, and both sides brought economists to argue about "
            "it."
        ) as vo:
            self.play(FadeIn(deal, shift=UP * 0.1), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(sides[0], shift=RIGHT * 0.1))
            vo.wait_until("b")
            self.play(FadeIn(sides[1], shift=LEFT * 0.1))
            vo.wait_until("c")
            self.play(FadeIn(verdict, shift=UP * 0.1))
        self.wait(0.5)
        self.clear_scene()

    def price_map(self):
        T = load("towns")
        G = T["groups"]
        mp = island_map(T, width=6.6, height=4.2).to_edge(LEFT, buff=0.4).shift(DOWN * 0.2)
        key = legend_rows([(ALDER, r"Alder alone"), (BIRCH, r"Alder and Birch"), (CEDAR, r"Alder and Cedar"),
                           (WHITE, r"all three")], font_size=17).next_to(mp, DOWN, buff=0.25).align_to(mp, LEFT)
        head = label(r"the Island: \ sixty towns, \ three superstore chains, \ and the corner shops", font_size=24,
                     color=E.ACCENT).to_edge(UP, buff=0.45)
        rows = VGroup()
        for i, (name, col) in enumerate((("Alder alone", ALDER), ("Alder and Birch", BIRCH),
                                         ("Alder and Cedar", CEDAR), ("all three", WHITE))):
            g = G[name]
            y = -0.5 * i
            rows.add(VGroup(label(rf"{name}", font_size=20, color=col).next_to([0, y, 0], RIGHT, buff=0),
                            label(rf"{g['n']} towns", font_size=18, color=GREY_B).next_to([2.6, y, 0], RIGHT, buff=0),
                            label(rf"\${g['price']:.2f}", font_size=22, color=col).next_to([5.0, y, 0], LEFT,
                                                                                           buff=0)))
        rh = label(r"Alder's price for a basket of supplies, \ average", font_size=18, color=GREY_A)
        side = VGroup(rh, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5).shift(UP * 0.4)
        prem = label(rf"alone: \ {T['lone_premium']:.0f}\% above towns with all three", font_size=21,
                     color=GOV).next_to(side, DOWN, buff=0.45).align_to(side, LEFT)
        catch = label(r"but towns with more stores are bigger, \\ with dearer rents", font_size=19,
                      color=HOLD).next_to(prem, DOWN, buff=0.25).align_to(side, LEFT)
        tag = island_tag(r"the Island: \ agora.merger, \ a nested logit with Bertrand pricing", corner=DR,
                         font_size=12)
        with self.voiceover(
            "The Island has its own version of the case. <bookmark mark='a'/> It has sixty towns. Alder, a chain of "
            "office superstores, is in every one; Birch is in some, Cedar in others, and the corner shops are "
            "everywhere. Bigger towns, drawn larger, tend to have more chains. <bookmark mark='b'/> Here is Alder's "
            f"price for a basket of supplies. Where it is alone, it averages {G['Alder alone']['price']:.2f} "
            f"dollars; where all three chains meet, {G['all three']['price']:.2f}. <bookmark mark='c'/> Alder "
            f"charges about {T['lone_premium']:.0f} percent more where it has no superstore rival. <bookmark "
            "mark='d'/> But look again: towns with Birch alone are cheaper than towns with all three. The towns "
            "differ in more than their shops: the big ones have dearer rents. Untangling that is the expert "
            "witness's job, and this part follows a merger of Alder and Birch from the first filing to the "
            "retrospective, with the truth known."
        ) as vo:
            self.play(FadeIn(head), FadeIn(mp.coast), FadeIn(tag))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromCenter(d) for d in mp.dots], lag_ratio=0.03), FadeIn(key), run_time=2.4)
            vo.wait_until("b")
            self.play(FadeIn(rh), LaggedStart(*[FadeIn(r_, shift=LEFT * 0.1) for r_ in rows], lag_ratio=0.3),
                      run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(prem), Indicate(rows[0], color=WHITE, scale_factor=1.05))
            vo.wait_until("d")
            self.play(Indicate(rows[1][2], color=WHITE), Indicate(rows[3][2], color=WHITE), FadeIn(catch))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "The question: how is economics used to decide a merger, and what survives cross-examination? "
            "<bookmark mark='a'/> What does the law ask, and who has to prove what? <bookmark mark='b'/> Where does "
            "a market end? <bookmark mark='c'/> How do economists predict what a merger will do to prices, and to "
            "wages? <bookmark mark='d'/> What does a regression look like when the other side's lawyer has it? "
            "<bookmark mark='e'/> And, years later, were the predictions right?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.shop(2.0), label("+", font_size=120), D.shop(2.0), B.arrow(), D.gavel(1.9), label("?", font_size=160, color=E.ACCENT), buff=0.6), r"how does economics decide a merger?", E.ACCENT),
                B.Panel(B.row(D.book(2.2), D.scales(2.6), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"what does the law ask, and who must prove it?", GOV),
                B.Panel(B.row(D.shop(1.7), D.shop(1.7), DashedLine(UP * 1.4, DOWN * 1.4, color=E.ACCENT, stroke_width=6), D.warehouse(1.8), label("?", font_size=170, color=E.ACCENT), buff=0.7), r"where does a market end?", CEDAR),
                B.Panel(B.row(D.price_tag("$ ?", 2.0), D.note_bill(1.9), D.calculator(1.8), buff=0.9), r"what will it do to prices, and to wages?", SIM),
                B.Panel(B.row(B.pic("scatter", 2.2), D.briefcase(1.9), D.magnifier(1.0), buff=0.9), r"and what's left of a regression, once their lawyer has it?", DEF),
                B.Panel(B.row(B.pic("hourglass", 2.0), B.pic("shield_check", 1.8), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"years later: were they right?", WORK),
            ])
        self.clear_scene()

    def title(self):
        T = load("towns")
        logo = island_map(T, width=4.2, height=2.3, radius=0.045)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 59 \ $\cdot$ \ The Expert Witness", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part fifty-nine: the expert witness."):
            self.play(FadeIn(logo.coast), LaggedStart(*[FadeIn(d) for d in logo.dots], lag_ratio=0.02),
                      run_time=1.8)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
