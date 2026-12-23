from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ12.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 15, r"In practice: \ the economics of antitrust", r"How do economists help decide whether a merger "
             r"or a cartel harms buyers?", "Chapter fifteen. In practice: the economics of antitrust.",
             lit={1997: r"Staples and Office Depot"}, scale=("firm", "market", "nation"), horizon=("a year",))
        self.market()
        self.staples()
        self.toolkit()

    def market(self):
        b = load("boats")
        P0, c = b["duo_P"], b["c"]
        M = (P0 - c) / P0
        X = 0.05
        crit = X / (X + M)
        Q0 = 100 - P0
        Q1 = 100 - P0 * (1 + X)
        loss = (Q0 - Q1) / Q0
        tag = published_tag(r"DOJ and FTC, Merger Guidelines (2023); \ Katz and Shapiro, Antitrust 17(2) (2003); \ Agora", corner=DR,
                            font_size=16)
        with self.voiceover(
            "In practice, a merger case begins with a question that sounds legal and is really economic. "
            "<bookmark mark='a'/> What is the market? Boats, or every way of crossing the water? "
            "<bookmark mark='b'/> The guidelines answer with a thought experiment: would a single owner of all the "
            "boats find it profitable to raise their price by five percent? <bookmark mark='c'/> The rise pays if "
            "the share of sales it loses is smaller than the critical loss: the price rise divided by itself plus "
            "the margin. <bookmark mark='d'/> At Cournot's forty dollars, with a margin of three quarters, the "
            "critical loss is six and a quarter percent. A five percent rise would lose three point three percent "
            "of sales. <bookmark mark='e'/> So the rise pays, and boats are a market of their own. "
            "<bookmark mark='f'/> Notice the trap. High margins make the critical loss small, and merging firms "
            "cite that to argue for a broad market. But Michael Katz and Carl Shapiro pointed out in 2003 that a "
            "firm with a high margin must face few customers ready to leave, so the actual loss is small too. Read "
            "carelessly, the test misleads, which is why economists argue over it in court."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.gavel(2.4), D.scales(2.6), buff=1.1), r"a question that sounds legal, and is economic", E.ACCENT),
                B.Panel(B.row(B.named(D.sailboat(1.9), r"boats?", LEADER, 46), label(r"or", font_size=60), VGroup(D.sailboat(1.4), D.bridge(2.6), D.plane(2.2)).arrange(RIGHT, buff=0.5), buff=0.9), r"what is the market?", LEADER),
                B.Panel(B.row(B.many(lambda j: D.sailboat(0.8), 6, 3, 0.25), D.person(2.4, color=CARTEL), B.say_(r"$+5\%$ ?", CARTEL, 110), buff=0.8), r"would one owner of all boats raise the price?", CARTEL),
                B.Panel(MathTex(r"\text{critical loss} = \frac{\text{rise}}{\text{rise} + \text{margin}}", font_size=110), r"how many sales can it afford to lose?", GREY_A),
                B.Panel(B.bars([(100 * crit, rf"{100 * crit:.2f}\%", r"it can lose", GREY_B), (100 * loss, rf"{100 * loss:.1f}\%", r"it would lose", COMPETE)], width=1.8, buff=2.8), r"on the Island", COMPETE),
                B.Panel(B.row(D.sailboat(2.2), label(r"$=$ a market", font_size=100, color=LEADER), buff=0.7), r"the rise pays: boats stand alone", LEADER),
                B.Panel(B.row(D.gavel(2.0), B.note_(r"high margin", HOLD, 52), label("=", font_size=110), B.note_(r"loyal customers", COMPETE, 52), buff=0.6), r"the trap: a high margin cuts both ways", HOLD),
            ], tag=tag)
        self.clear_scene()

    def staples(self):
        hc = history_card(1997, r"FTC v.\ Staples", r"two of the three office-supply superstore chains \ proposed to merge; \\ the "
                          r"court blocked it", color=LEADER, width=11.2, font_size=24, pic="clipboard").to_edge(UP, buff=0.5)
        rows = VGroup(
            label(r"the firms: \ the market is all office supplies, \ sold everywhere, \ and they hold a small share",
                  font_size=23),
            label(r"the economists: \ compare prices across cities", font_size=24, color=LEADER),
            label(r"Staples charged less where an Office Depot was nearby", font_size=24, color=EQ),
            label(r"so the superstores competed with each other, \ more than with anyone else: \ a market of their "
                  r"own", font_size=23, color=E.ACCENT),
        ).arrange(DOWN, buff=0.35).next_to(hc, DOWN, buff=0.55)
        tag = published_tag(r"FTC v.\ Staples, 970 F.\ Supp.\ 1066 (D.D.C.\ 1997)", corner=DR, font_size=13)
        with self.voiceover(
            "A famous case shows how the argument is won with data. In 1997 two of America's three office-supply "
            "superstore chains, Staples and Office Depot, agreed to merge. <bookmark mark='a'/> The "
            "firms said their market was all office supplies, sold by every kind of shop, in which they held a "
            "small share. <bookmark mark='b'/> The Federal Trade Commission's economists compared prices across "
            "cities instead. <bookmark mark='c'/> Staples charged less where an Office Depot was nearby. "
            "<bookmark mark='d'/> So the superstores competed with each other more than with anyone else, and the "
            "court accepted that they formed a market of their own, and blocked the merger."
        ) as vo:
            self.play(FadeIn(hc, shift=UP * 0.2), FadeIn(tag))
            for mk, r in zip("abcd", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
        self.clear_scene()

    def toolkit(self):
        rows = point_cards([
            (r"market definition", r"the hypothetical \\ monopolist test", LEADER, "magnifier"),
            (r"diversion", r"where would a firm's \\ customers go?", CRUSOE, "swap"),
            (r"merger simulation", r"solve chapters 2 to 4 \\ with estimated demand", EQ, "laptop"),
            (r"overcharges", r"damages for \\ cartel buyers", CARTEL, "invoice"),
            (r"screens", r"prices that look \\ coordinated", PUMP, "radar"),
            (r"remedies", r"sell a plant, \\ license a patent", COMPETE, "factory"),
        ], width=12.6, cols=3, font_size=22).move_to(DOWN * 0.1)
        head = label(r"the antitrust economist's kit", font_size=34, color=E.ACCENT).to_edge(UP, buff=0.5)
        foot = label(r"measured markups: \ Part 43; \ platforms and dynamic competition: \ Part 44; \ the expert "
                     r"witness: \ Part 59", font_size=22, color=GREY_A).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "This is the antitrust economist's kit. <bookmark mark='a'/> Defining the market, with the hypothetical "
            "monopolist. Diversion: if a firm raised its price, where would its customers go? Merger simulation: "
            "solving models like chapters two to four with demand estimated from data, to predict prices after a "
            "merger. Overcharges, which set the damages a cartel's buyers can claim. Screens that look in price "
            "data for signs of coordination. And remedies: selling a plant, or licensing a patent, so that a merger "
            "can go ahead without the harm. <bookmark mark='b'/> Part forty-three measures markups directly, Part "
            "forty-four takes on platforms and dynamic competition, and Part fifty-nine puts you in the witness "
            "box."
        ) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c_, shift=UP * 0.1) for c_ in rows.cards], lag_ratio=0.6), run_time=14)
            vo.wait_until("b")
            self.play(FadeIn(foot))
        self.clear_scene()
