from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ21.common import *  # noqa: F403


class Rival(VoiceoverScene):
    def construct(self):
        card(self, 2, r"Ideas are not like lamps", r"What makes an idea different from a machine, \ and why does that "
             r"break perfect competition?", "Chapter two. Ideas are not like lamps.",
             lit={1962: r"Arrow on invention", 1990: r"Romer"}, scale=("firm", "world"), horizon=("decades",))
        self.grid()
        self.replication()
        self.euler()

    def grid(self):
        cells = [
            (r"rival, \ excludable", r"a fish, \ a lamp, \ a hammer", LIGHT, "fish"),
            (r"rival, \ hard to exclude", r"fish in the open sea", "#F29E8E", "sailboat"),
            (r"non-rival, \ excludable", r"a patented design, \ software, \ a recipe kept secret", IDEA, "lock"),
            (r"non-rival, \ hard to exclude", r"calculus, \ the germ theory of disease, \ a published idea", INST, "book"),
        ]
        cards = point_cards(cells, width=12.4, cols=2, font_size=23).move_to(DOWN * 0.2)
        head = VGroup(label(r"rival: \ my use leaves less for you", font_size=24, color=GREY_A),
                      label(r"excludable: \ you can be stopped from using it", font_size=24, color=GREY_A)).arrange(
            DOWN, buff=0.15).to_edge(UP, buff=0.4)
        with self.voiceover(
            "Two properties sort every good. <bookmark mark='a'/> A good is rival if my using it leaves less for you, "
            "and excludable if you can be stopped from using it. <bookmark mark='b'/> A fish is both: if I eat it you "
            "cannot, and I can keep it from you. <bookmark mark='c'/> Fish in the open sea are rival but hard to "
            "fence off, the tragedy of the commons of part fifteen. <bookmark mark='d'/> A design is different. My "
            "using it takes nothing from you: it is non-rival. Whether it is excludable depends on patents, secrecy "
            "and law. <bookmark mark='e'/> And some ideas, once published, are neither: anyone can use calculus, and "
            "no one can be stopped."
        ) as vo:
            self.play(FadeIn(head[0]))
            vo.wait_until("a")
            self.play(FadeIn(head[1]))
            for mk, c in zip("bcde", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def replication(self):
        r = load("replication")
        with self.voiceover(
            "Non-rivalry changes the arithmetic of production. <bookmark mark='a'/> Write output as a function of "
            "capital, labour and the stock of ideas, A. <bookmark mark='b'/> The replication argument: to double "
            "output, build a second factory just like the first, with the same machines and the same number of "
            "workers. Doubling the rival inputs doubles output. <bookmark mark='c'/> But the second factory uses the "
            "same blueprint. The idea does not need to be invented twice. <bookmark mark='d'/> So if you also double "
            "the stock of ideas, output more than doubles: here it quadruples. <bookmark mark='e'/> Constant returns "
            "to the things that are used up means increasing returns once ideas are counted."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.4), B.arrow(), D.factory(2.8), buff=0.9), r"non-rivalry changes the arithmetic", E.ACCENT),
                B.Panel(B.say_(r"$Y = F(K, L, A)$", WHITE, 160), r"capital, labour, and ideas", WHITE),
                B.Panel(B.row(D.factory(3.0), label(r"$+$", font_size=130), D.factory(3.0), label(r"$= 2Y$", font_size=110, color=OUTPUT), buff=0.6), r"build it twice, get twice as much", CAPITAL),
                B.Panel(B.row(D.factory(2.4), D.blueprint(2.8), D.factory(2.4), buff=0.8), r"one blueprint serves both", IDEA),
                B.Panel(B.bars([(1, r"1", r"now", GREY_B), (2, r"2", r"double $K$, $L$", CAPITAL), (r["double_KLA"], f"{r['double_KLA']:.0f}", r"and the ideas", IDEA)], width=1.6, buff=1.8), r"double the ideas too, and it quadruples", IDEA),
                B.Panel(B.plot((lambda x: 0.05 + 0.4 * x, CAPITAL), (lambda x: 0.05 + 0.88 * x * x, IDEA), names=((r"without ideas", 1.0, 0.42, CAPITAL), (r"with ideas", 1.0, 0.92, IDEA))), r"increasing returns", OUTPUT),
            ])
        self.clear_scene()

    def euler(self):
        tag = published_tag(r"Arrow, \emph{The Rate and Direction of Inventive Activity} (NBER, 1962); \ Romer (1990)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "And increasing returns break perfect competition. <bookmark mark='a'/> If output has constant returns "
            "in capital and labour, then paying each its marginal product exactly exhausts output: Euler's theorem. "
            "<bookmark mark='b'/> Nothing is left over to pay whoever invented the blueprint. "
            "<bookmark mark='c'/> So ideas have to be paid for some other way. <bookmark mark='d'/> By monopoly "
            "profits, protected by patents or secrecy; by public money, as most science is; by prizes; or as a "
            "by-product of something else. Kenneth Arrow saw the problem in 1962: a market rewards invention badly "
            "precisely because an idea, once known, is cheap to share. <bookmark mark='e'/> Growth driven by ideas "
            "cannot be a story of perfect competition alone, and Romer's model makes room for monopoly."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.crossed(D.scales(3.0)), buff=1), r"increasing returns break perfect competition", E.ACCENT),
                B.Panel(B.stack([(r"paid to labour", 2, LABOUR), (r"paid to capital", 1, CAPITAL)]), r"pay each its worth, and output is used up", GREY_A),
                B.Panel(B.row(D.person(2.4, color=IDEA), D.blueprint(2.4), label(r"\$0", font_size=130, color=HOLD), buff=0.8), r"nothing is left for the inventor", HOLD),
                B.Panel(B.row(D.person(2.6, color=IDEA), label("?", font_size=170, color=HOLD), B.coins(4, 1.8), buff=0.9), r"so ideas must be paid some other way", HOLD),
                B.Panel(B.row(*[B.named(m, t, IDEA, 38) for m, t in ((D.certificate(2.0, title="PATENT"), r"monopoly"), (D.capitol(1.9), r"public money"), (D.trophy(1.7), r"prizes"), (D.gear(0.8), r"by-product"))], buff=1.0), r"four ways to pay for them", GREY_A),
                B.Panel(B.row(B.pic("light_bulb", 2.4), B.pic("lock", 2.0), D.price_tag("$", 2.0), buff=0.9), r"Romer's model makes room for monopoly", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
