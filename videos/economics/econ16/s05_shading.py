from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ16.common import *  # noqa: F403


class Shading(VoiceoverScene):
    def construct(self):
        card(self, 4, r"Shading in a first-price auction", r"When you pay your own bid, \ how far below your value "
             r"should you bid?", "Chapter four. Shading in a first-price auction.",
             lit={1961: r"Vickrey", 1982: r"Milgrom and Weber"}, scale=("person",), horizon=("a day",))
        self.derive()
        self.picture()
        self.meaning()

    def derive(self):
        with self.voiceover(
            "How much should you shade in sale A? Here is the derivation, for values spread evenly from nothing to "
            "one, in units of a hundred shells, and n bidders. Guess that each rival bids a fixed fraction c of their "
            "value. <bookmark mark='a'/> Your bid b beats one rival when that rival's value is below b over c, "
            "which happens with probability b over c. <bookmark mark='b'/> To win, you must beat all n minus one "
            "rivals. <bookmark mark='c'/> So your expected profit is your value less your bid, times the chance of "
            "winning. <bookmark mark='d'/> The two forces are on the right: bidding higher wins more often, and "
            "leaves less when you win. Set the derivative to zero. <bookmark mark='e'/> The best bid is n minus "
            "one over n of your value. <bookmark mark='f'/> Notice that c has cancelled: whatever fraction the rivals "
            "bid, your best fraction is the same. So if everyone bids that fraction, nobody wants to change. That is "
            "the equilibrium, and with four bidders it is three quarters, which made your best bid in Play it fifty-"
            "two and a half."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.4, color=YOU), B.people(3, GREY_B, 1.8), buff=1.6), r"rivals bid a fraction $c$ of their value", GREY_A),
                B.Panel(MathTex(r"\Pr(\text{beat one rival}) = \frac{b}{c}", font_size=96), r"one rival is below your bid", WHITE),
                B.Panel(MathTex(r"\Pr(\text{win}) = \Big(\frac{b}{c}\Big)^{n-1}", font_size=100), r"you must beat them all", WHITE),
                B.Panel(MathTex(r"\pi(b) = (v - b)\Big(\frac{b}{c}\Big)^{n-1}", font_size=100, color=FIRST), r"what you keep, times how often you win", FIRST),
                B.Panel(B.plot((lambda x: 0.92 * x ** 3, YOU), (lambda x: 0.92 * (1 - x), HOLD), (lambda x: 0.85 * 9.48 * x ** 3 * (1 - x), E.ACCENT)), r"win more often, keep less: the best is between", E.ACCENT),
                B.Panel(MathTex(r"b = \frac{n-1}{n}\,v", font_size=140, color=E.ACCENT), r"with four bidders, three quarters of your value", E.ACCENT),
                B.Panel(B.bars([(70, r"70", r"your value", YOU), (52.5, r"52.5", r"your best bid", FIRST)], width=1.8, buff=2.4), r"$c$ cancelled: an equilibrium", FIRST),
            ])
        self.clear_scene()

    def picture(self):
        f = load("formats")
        vs = np.array(f["vs"])
        ax = plane([0, 1], [0, 1], center=LEFT * 2.6 + DOWN * 0.3, x_length=5.6, y_length=5.2,
                   xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 0.25, 0.5, 0.75, 1.0], xlabel=r"your value",
                   ylabel=r"your bid", font_size=16, xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}")
        a = ax.ax
        diag = DashedLine(a.c2p(0, 0), a.c2p(1, 1), color=GREY_C, stroke_width=2)
        dl = label(r"bid = value", font_size=15, color=GREY_B).move_to(a.c2p(0.62, 0.8)).rotate(PI / 4)
        cols = {"2": ALLPAY, "3": FIRST, "4": PRICE, "10": SECOND}
        lines = VGroup(*[path(ax, vs, f["bids"][k], color=cols[k], width=3, smooth=False) for k in ("2", "3", "4",
                                                                                                    "10")])
        labs = VGroup(*[label(rf"n = {k}", font_size=16, color=cols[k]).next_to(a.c2p(1.0, (int(k) - 1) / int(k)),
                                                                               RIGHT, buff=0.1)
                        for k in ("2", "3", "4", "10")])
        side = VGroup(
            label(r"two bidders: \ bid half your value", font_size=22, color=ALLPAY),
            label(r"four: \ three quarters", font_size=22, color=PRICE),
            label(r"ten: \ nine tenths", font_size=22, color=SECOND),
            label(r"more rivals, \ less shading: \\ competition does the seller's work", font_size=22,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Here are the equilibrium bids against values, for different numbers of bidders, with the dashed line "
            "where a bid would equal the value. <bookmark mark='a'/> With two bidders, you bid half your value. "
            "<bookmark mark='b'/> With four, three quarters. <bookmark mark='c'/> With ten, nine tenths. "
            "<bookmark mark='d'/> The more rivals there are, the less each one shades: the competition among bidders "
            "does the seller's work. A seller's first rule is to attract bidders."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(diag), FadeIn(dl), FadeIn(tag))
            for k, (mk, i) in enumerate(zip("abc", (0, 2, 3))):
                vo.wait_until(mk)
                self.play(Create(lines[i]), FadeIn(labs[i]), FadeIn(side[k]))
                if mk == "a":
                    self.play(Create(lines[1]), FadeIn(labs[1]), run_time=0.8)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def meaning(self):
        tag = published_tag(r"Vickrey (1961); \ Krishna, \emph{Auction Theory}, ch.\ 2", corner=DR, font_size=16)
        with self.voiceover(
            "There is a neater way to say what the equilibrium bid is. <bookmark mark='a'/> Call Y the highest of "
            "the rivals' values. <bookmark mark='b'/> Your bid is what you would expect to pay in a second-price "
            "auction, if you won it. <bookmark mark='c'/> In Play it, the highest of three rivals' values, given "
            "that it falls below your seventy, averages fifty-two and a half: exactly your best bid in sale A. "
            "<bookmark mark='d'/> And this holds for any spread of private values, not just the even one. Sale A "
            "and sale B are starting to look like the same thing in different clothes."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(MathTex(r"\beta(v) = \mathbb{E}\big[\,Y \;\big|\; Y < v\,\big]", font_size=110, color=E.ACCENT), r"a neater way to say it", E.ACCENT),
                B.Panel(B.row(*[B.bars([(v, "", "", c)], height=3 * v / 70, width=1.1) for v, c in ((52.5, SECOND), (34, GREY_C), (18, GREY_C))], buff=0.7, edge=DOWN), r"$Y$: the highest of the rivals", GREY_A),
                B.Panel(B.row(B.pic("envelope", 2.4), label("=", font_size=110), B.named(B.pic("envelope", 2.4), r"second price", SECOND, 38), buff=1.0), r"bid what you'd expect to pay in sale B", FIRST),
                B.Panel(B.bars([(70, r"70", r"your value", YOU), (52.5, r"52.5", r"the top rival, on average", SECOND), (52.5, r"52.5", r"your best bid in A", FIRST)], width=1.6, buff=2.4), r"exactly your bid in Play it", YOU),
                B.Panel(B.row(*[B.curve(f, 0, 2.6, SECOND) for f in (lambda x: 1.4, lambda x: 2.4 * np.exp(-((x - 0.8) / 0.5) ** 2), lambda x: 0.4 + 0.75 * x)], buff=1.0, edge=DOWN), r"true for any spread of values", GREY_A),
            ], tag=tag)
        self.clear_scene()
