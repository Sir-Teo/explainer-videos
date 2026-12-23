from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ13.common import *  # noqa: F403


class Lemons(VoiceoverScene):
    def construct(self):
        card(self, 2, r"Akerlof's market", r"When many buyers bid for boats they cannot inspect, \ where does the price "
             r"settle, \ and which boats trade?", "Chapter two. Akerlof's market.", lit={1970: r"Akerlof's lemons"},
             scale=("person", "market"), horizon=("a season",))
        self.crossing()
        self.vanish()
        self.gresham()
        self.called()

    def crossing(self):
        L = load("lemons")
        ps = np.array(L["prices"])
        ax = plane([0, 100], [0, 100], center=LEFT * 3.0 + DOWN * 0.3, x_length=5.4, y_length=5.0,
                   xticks=[0, 30, 60, 100], yticks=[0, 30, 60, 80, 100], xlabel=r"the market price, \ \$",
                   ylabel=r"\$", font_size=16, xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}")
        a = ax.ax
        diag = seg(ax, 0, 0, 100, 100, color=GREY_B, width=2.5)
        dl = label(r"the price", font_size=15, color=GREY_B).next_to(a.c2p(88, 88), RIGHT, buff=0.08)
        val = path(ax, ps, L["add_value"], color=GOOD, width=3.5, smooth=False)
        vl = label(r"what the average boat for sale \\ is worth to a buyer", font_size=15, color=GOOD).next_to(
            a.c2p(76, 62), DOWN, buff=0.2)
        eq = Dot(a.c2p(L["add_p"], L["add_p"]), radius=0.1, color=EQ)
        side = VGroup(
            flush(r"many buyers, \ each valuing a boat \\ at its worth to Bo plus \$30", font_size=21),
            flush(r"at a price of $p$, \ every boat worth less than $p$ \\ is offered: \ on average worth $p/2$ to its "
                  r"owner, \\ $p/2 + 30$ to a buyer", font_size=21, color=GOOD),
            flush(r"competition among buyers bids the price \\ up to that value: \ $p = p/2 + 30$", font_size=21),
            flush(rf"so \${L['add_p']:.0f}: \ only boats worth less than \${L['add_p']:.0f} \\ trade, \ "
                  rf"{100 * L['add_share']:.0f}\% of them", font_size=22, color=EQ),
            flush(rf"the best {100 * (1 - L['add_share']):.0f}\% never come to market: \\ \${L['add_lost']:.0f} "
                  r"of gains lost per boat on the island", font_size=21, color=LOSS),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.35)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Now let many buyers bid for many boats, each buyer valuing a boat at its worth to its owner plus thirty "
            "dollars. <bookmark mark='a'/> At a market price of p, every owner whose boat is worth less than p puts it "
            "up for sale. The average boat for sale is then worth p over two to its owner, and p over two plus "
            "thirty to a buyer. <bookmark mark='b'/> Buyers compete, so the price rises until it equals what the "
            "average boat on sale is worth to them: p equals p over two plus thirty. <bookmark mark='c'/> The price "
            "settles at sixty dollars. Only boats worth less than sixty are sold, sixty percent of them. "
            "<bookmark mark='d'/> The best forty percent never come to market, though every one of them is worth "
            "thirty dollars more to a buyer than to its owner: twelve dollars of gains lost for every boat on the "
            "island."
        ) as vo:
            self.play(FadeIn(ax), Create(diag), FadeIn(dl), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(Create(val), FadeIn(vl), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(eq, scale=1.5), FadeIn(side[3]))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def vanish(self):
        L = load("lemons")
        ps = np.array(L["prices"])
        ax = plane([0, 100], [0, 100], center=LEFT * 3.0 + DOWN * 0.3, x_length=5.4, y_length=5.0,
                   xticks=[0, 50, 100], yticks=[0, 50, 75, 100], xlabel=r"the market price, \ \$", ylabel=r"\$",
                   font_size=16, xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}")
        a = ax.ax
        diag = seg(ax, 0, 0, 100, 100, color=GREY_B, width=2.5)
        val = path(ax, ps, L["mult_value"], color=LEMON, width=3.5, smooth=False)
        vl = label(r"$\tfrac32 \times p/2$", font_size=20, color=LEMON).next_to(a.c2p(80, 60), DOWN, buff=0.1)
        side = VGroup(
            flush(r"Akerlof's own example: \ buyers value a car \\ at one and a half times its worth to the seller",
                  font_size=21),
            flush(r"the average car offered at price $p$ \\ is worth $\tfrac32 \cdot \tfrac p2 = \tfrac34 p$ to a buyer: "
                  r"\\ less than $p$, \ whatever $p$ is", font_size=21, color=LEMON),
            flush(r"so no price works: \ the market vanishes, \\ though every car is worth more to a buyer", font_size=22,
                  color=LOSS),
            flush(r"unravelling: \ the best leave first, \\ then the next best, \ down to nothing", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        tag = published_tag(r"Akerlof, QJE 84(3) (1970), section II; \ the curve: \ Agora", corner=DR, font_size=13)
        with self.voiceover(
            "Akerlof's own example is starker. <bookmark mark='a'/> Suppose buyers value a car at one and a half times "
            "its worth to the seller, rather than a fixed amount more. <bookmark mark='b'/> At any price p, the cars "
            "offered are worth p over two to their owners on average, and three quarters of p to a buyer: less than "
            "the price, whatever the price is. <bookmark mark='c'/> So no price works. The market vanishes, even "
            "though every car is worth more to a buyer than to its owner. <bookmark mark='d'/> Economists call it "
            "unravelling: at any price the best cars are withdrawn first, which lowers what buyers will pay, which "
            "withdraws the next best, and so on, down to nothing."
        ) as vo:
            self.play(FadeIn(ax), Create(diag), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(val), FadeIn(vl), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def gresham(self):
        tag = published_tag(r"Akerlof, QJE 84(3) (1970)", corner=DR, font_size=16)
        with self.voiceover(
            "Akerlof saw an old idea in a new form. <bookmark mark='a'/> Gresham's law says that bad money drives out "
            "good: people spend their clipped and worn coins and hoard the full-weight ones. "
            "<bookmark mark='b'/> In the used-car market, bad cars drive out good ones, because the good ones are "
            "worth more kept than sold at a price that must allow for lemons. <bookmark mark='c'/> It explains a "
            "familiar puzzle: a new car loses much of its value the moment it is driven away, partly because a nearly "
            "new car offered for sale is suspect. <bookmark mark='d'/> Akerlof applied the idea to health insurance "
            "for people over sixty-five, to employers' treatment of minorities, to credit in India's villages, and to "
            "the cost of dishonesty. <bookmark mark='e'/> And he described the market's own remedies: guarantees, "
            "brand names, chains and licences, the subject of the next chapter."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.6, color=LEMON), B.pic("light_bulb", 2.4), buff=0.8), r"an old idea in a new form", E.ACCENT),
                B.Panel(B.row(B.named(Circle(0.9, stroke_width=0, fill_color=GOLD_C, fill_opacity=1), r"full weight: hoarded", GOOD, 44), B.named(Circle(0.72, stroke_width=0, fill_color=GREY_C, fill_opacity=1), r"clipped: spent", LEMON, 44), buff=2.2), r"Gresham: bad money drives out good", GREY_A),
                B.Panel(B.row(B.named(D.car(3.0, color=GOOD), r"kept", GOOD, 44), B.named(VGroup(D.car(3.0, color=LEMON), D.price_tag("SALE", 1.6)).arrange(UP, buff=0.2), r"sold", LEMON, 44), buff=1.8, edge=DOWN), r"bad cars drive out good ones", LEMON),
                B.Panel(B.bars([(10, "", r"in the showroom", NEW), (7, "", r"driven away", USED)], width=1.8, buff=2.8), r"why is a nearly new car suspect? (schematic)", USED),
                B.Panel(B.row(*[B.named(m, t, GREY_A, 40) for m, t in ((D.hospital(2.4), r"health cover at 65"), (D.briefcase(2.0), r"hiring"), (B.coins(4, 1.6), r"village credit"))], buff=1.2), r"the same idea, elsewhere", GREY_A),
                B.Panel(B.row(*[B.named(m, t, SIGNAL, 40) for m, t in ((B.pic("shield_check", 1.8), r"guarantees"), (D.price_tag("BRAND", 2.2), r"brands"), (D.restaurant(2.2), r"chains"), (D.certificate(2.0, title="LICENCE"), r"licences"))], buff=0.9), r"and the market's own remedies", SIGNAL),
            ], tag=tag)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["lemons_referees"]
        cc = call_card(r"the journals that turned Akerlof down", c.when,
                       r"trivial; \ or wrong, \ since if it were right \ no goods could be traded",
                       r"published in 1970; \ one of the most cited papers in economics; \ the 2001 Nobel prize with "
                       r"Spence and Stiglitz; \ used goods trade through the guarantees, \ brands and dealers \ the "
                       r"paper itself described", c.verdict, width=12.4, font_size=23, tall=4.4).move_to(UP * 0.6)
        q = label(r"lemons markets don't vanish: \ they grow institutions, \ and those cost money", font_size=24,
                  color=E.ACCENT).to_edge(DOWN, buff=0.6)
        tag = published_tag(r"Akerlof, QJE 84(3) (1970); \ the Nobel Foundation (2001)", corner=DR, font_size=13)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> The referees said the paper was trivial, or else wrong, since if it were "
            "right no goods could be traded. <bookmark mark='b'/> It became one of the most cited papers in economics, "
            "and won a share of the Nobel prize. Used goods do trade, every day, but through exactly the institutions "
            "the paper described as growing up to counter the problem. <bookmark mark='c'/> Wrong. Lemons markets "
            "don't vanish: they grow guarantees, brands and dealers, and those cost money, which is part of the price "
            "of not knowing."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1]), FadeIn(tag))
            vo.wait_until("b")
            self.play(Indicate(cc.right, color=WHITE, scale_factor=1.01))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3), FadeIn(q))
        self.clear_scene()
