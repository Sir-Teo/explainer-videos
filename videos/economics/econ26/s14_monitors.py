from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ26.common import *  # noqa: F403


class Monitors(VoiceoverScene):
    def construct(self):
        card(self, 12, r"Banks as monitors", r"Why have banks at all, \ and what is lost when they fail?",
             "Chapter twelve. Banks as monitors.", lit={1983: r"Bernanke", 1984: r"Diamond"},
             scale=("firm", "nation"), horizon=("years",))
        self.delegate()
        self.diversify()
        self.lost()

    def delegate(self):
        M = load("monitor")
        tag = published_tag(r"Diamond, \ Review of Economic Studies 51(3) (1984): \ 393--414", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Douglas Diamond asked a more basic question in 1984. <bookmark mark='a'/> Why lend through a bank at "
            "all? <bookmark mark='b'/> Suppose a firm needs money from a thousand savers, and checking on what the "
            "firm does with it costs each of them a little. <bookmark mark='c'/> If every saver checks, the checking "
            "is done a thousand times. If nobody checks, nobody is watching, and the firm can claim it did badly and "
            "pay little. <bookmark mark='d'/> Delegate the checking to a bank, and it is done once. "
            "<bookmark mark='e'/> But then the savers have a new problem: who watches the bank?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(person(2.8, color=E.ACCENT), B.bubble(r"why banks at all?", E.ACCENT, 48), buff=0.4), r"a more basic question, 1984", E.ACCENT),
                B.Panel(B.row(person(2.4, color=DEPOSIT), Arrow(LEFT * 1.2, RIGHT * 1.2, stroke_width=9, color=WHITE), D.factory(3.2)), r"why not lend to the firm directly?", E.ACCENT),
                B.Panel(B.row(B.many(lambda k: Dot(radius=0.05, color=DEPOSIT), M["depositors"], 50, 0.035), D.factory(2.6), buff=0.9), r"a thousand savers, one firm", DEPOSIT),
                B.Panel(B.bars([(M["direct_cost"], f"{M['direct_cost']:.0f}", r"everyone checks", RUN), (0.001, r"0", r"nobody checks", GREY_B)], width=1.8, buff=2.6), r"waste, or nobody watching", RUN),
                B.Panel(B.then(B.many(lambda k: Dot(radius=0.05, color=DEPOSIT), 300, 20, 0.06), D.bank_building(2.8), D.factory(2.6)), rf"the bank checks once: {M['bank_cost']}", LOAN),
                B.Panel(B.row(D.magnifier(1.4), D.bank_building(3.2), buff=0.6), r"but who watches the bank?", HOLD),
            ], tag=tag)
        self.clear_scene()

    def diversify(self):
        M = load("monitor")
        n = np.array(M["n"], float)
        ax = plane([0, 3], [0, 0.12], center=LEFT * 2.2 + DOWN * 0.3, x_length=7.0, y_length=4.8,
                   xticks=[0, 1, 2, 3], yticks=[0, 0.04, 0.08, 0.12], xlabel=r"loans the bank makes \ (log scale)",
                   ylabel=r"chance it cannot repay its depositors", xfmt=lambda v: f"{10 ** v:,.0f}",
                   yfmt=lambda v: f"{100 * v:.0f}\\%", font_size=16)
        curve = path(ax, np.log10(n), M["fail"], color=LOAN, width=4, smooth=False, yr=(0, 0.12))
        P = M["points"]
        dots = VGroup(*[dot(ax, np.log10(int(k)), v, color=STAY, r=0.08) for k, v in P.items()])
        side = VGroup(
            label(rf"each loan repays {M['R']} \\ with probability {M['p']}, \ else nothing; \\ depositors are "
                  rf"promised {M['D']:.0f} a loan", font_size=19, color=GREY_A),
            label(rf"1 loan: \ {100 * P['1']:.0f}\%", font_size=20, color=STAY),
            label(rf"10 loans: \ {100 * P['10']:.0f}\%", font_size=20, color=STAY),
            label(rf"100 loans: \ {100 * P['100']:.3f}\%", font_size=20, color=STAY),
            label(r"diversification makes the bank's \\ promise nearly safe: \\ the depositors need hardly watch",
                  font_size=19, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.3)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "Diamond's answer is diversification. <bookmark mark='a'/> On the Island, each loan repays "
            f"{M['R']} with probability {M['p']} and nothing otherwise, and the bank promises its depositors one "
            f"for every loan. <bookmark mark='b'/> With a single loan, the bank fails to pay them one time in ten. "
            f"<bookmark mark='c'/> With ten loans, about {100 * P['10']:.0f} percent of the time. "
            f"<bookmark mark='d'/> With a hundred, about four times in a hundred thousand. <bookmark mark='e'/> A bank "
            "with many independent loans can promise a fixed payment and nearly always keep it, so its depositors "
            "hardly need to watch it. That is why a bank's liabilities are simple debts. The catch is the word "
            "independent: in a crisis, loans go bad together."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(curve), FadeIn(side[0]), run_time=1.5)
            for k, (mk, r_) in enumerate(zip("bcd", side[1:4])):
                vo.wait_until(mk)
                self.play(FadeIn(r_), FadeIn(dots[k]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def lost(self):
        tag = published_tag(r"Bernanke, \ AER 73(3) (1983): \ 257--276", corner=DR, font_size=16)
        with self.voiceover(
            "If banks exist to know their borrowers, a bank failure destroys something. <bookmark mark='a'/> That "
            "was Ben Bernanke's argument in 1983. <bookmark mark='b'/> What a bank knows about its borrowers is a "
            "kind of capital, built up over years of lending, and it dies with the bank. "
            "<bookmark mark='c'/> When thousands of banks failed from 1930 to 1933, farmers, households and small "
            "firms lost credit that no other lender knew them well enough to give. <bookmark mark='d'/> In his "
            "regressions, the failures help explain the collapse of output, beyond what the fall in the money "
            "supply explains. <bookmark mark='e'/> In 2022, Bernanke, Diamond and Dybvig shared the Nobel prize "
            "for their research on banks and financial crises."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.bank_building(3.2, color=RUN).rotate(-0.1), D.rating_stamp("FAILED", 3.0, RUN), buff=0.7), r"what is lost when a bank fails?", E.ACCENT),
                B.Panel(B.row(person(2.8, color=E.ACCENT), label(r"1983", font_size=120, color=E.ACCENT), buff=1.0), r"Ben Bernanke's answer", E.ACCENT),
                B.Panel(B.row(D.bank_building(2.8), D.bookshelf(3.6), buff=1.0), r"knowledge of its borrowers", LOAN),
                B.Panel(B.row(*[B.named(m, t, RUN, 38) for m, t in ((D.tractor(2.2), r"farmers"), (D.house(1.9), r"households"), (D.shop(2.0), r"small firms"))], buff=1.5), r"nobody else knew them well enough to lend", RUN),
                B.Panel(VGroup(B.frame_(6.4, 3.4), B.curve(lambda x: 3.0 - 2.1 / (1 + np.exp(-2 * (x - 3))), 0.2, 6.2, RUN, 10)), r"failures deepened the slump (schematic)", GREY_A),
                B.Panel(B.row(*[VGroup(D.trophy(1.5), label(t, font_size=40, color=STAY)).arrange(DOWN, buff=0.25) for t in (r"Bernanke", r"Diamond", r"Dybvig")], buff=1.4), r"the Nobel prize, 2022", STAY),
            ], tag=tag)
        self.clear_scene()
