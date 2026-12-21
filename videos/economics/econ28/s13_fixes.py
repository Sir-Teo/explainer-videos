from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ28.common import *  # noqa: F403


class Fixes(VoiceoverScene):
    def construct(self):
        card(self, 11, r"The fixes: \ conservative bankers, \ independence, \ targets", r"How do you make a promise "
             r"of low inflation believable?", "Chapter eleven. The fixes: conservative bankers, independence, "
             "targets.", lit={1985: r"Rogoff", 1990: r"New Zealand"}, scale=("nation", "world"),
             horizon=("decades",))
        self.rogoff()
        self.independence()

    def rogoff(self):
        B = load("bg")
        R = B["rogoff"]
        ax = plane([0, 1.5], [3, 6], center=LEFT * 2.2 + DOWN * 0.3, x_length=7.0, y_length=4.8,
                   xticks=[0, 0.5, 1.0, 1.5], yticks=[3, 4, 5, 6], xlabel=r"the banker's weight on output, $w$",
                   ylabel=r"society's expected loss", xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}", font_size=15)
        curve = path(ax, R["w"], R["loss"], color=CB, width=4, yr=(3, 6))
        society = seg(ax, B["lam"], 3, B["lam"], 6, color=GREY_B, width=2, dashed=True)
        best = dot(ax, R["best"], R["best_loss"], color=OUTPUT, r=0.1)
        side = VGroup(
            label(r"Rogoff, \ 1985: \ appoint a banker \\ who cares less about output \\ than society does",
                  font_size=19, color=CB),
            label(rf"society's own weight ($w = {B['lam']:.0f}$): \\ loss {R['loss_at_lam']:.1f}", font_size=19,
                  color=GREY_A),
            label(rf"a pure inflation hawk ($w = 0$): \\ loss {R['loss_at_zero']:.1f}", font_size=19, color=INFL),
            label(rf"best: \ $w = {R['best']:.2f}$, \ loss {R['best_loss']:.2f}", font_size=21, color=OUTPUT),
            label(r"less inflation bias, \\ at the price of steadying \\ output less after shocks", font_size=19,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.3)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "Kenneth Rogoff proposed one fix in 1985. <bookmark mark='a'/> Appoint a central banker who cares less "
            "about output than society does. Add supply shocks to the Island's game, and plot society's expected "
            "loss against the banker's weight on output. <bookmark mark='b'/> A banker who shares society's tastes "
            f"leaves the full inflation bias: a loss of {R['loss_at_lam']:.1f}. <bookmark mark='c'/> A pure "
            f"inflation hawk, who ignores output entirely, removes the bias but lets every shock hit output: "
            f"{R['loss_at_zero']:.1f}. <bookmark mark='d'/> The best appointment is in between: a banker with about "
            f"{R['best']:.1f} of society's concern for output, and a loss of {R['best_loss']:.1f}. "
            "<bookmark mark='e'/> Conservative, but not fanatical."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(curve), FadeIn(side[0]), run_time=1.5)
            vo.wait_until("b")
            self.play(Create(society), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(GrowFromCenter(best), FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def independence(self):
        tag = published_tag(r"Rogoff, \ QJE 100(4) (1985); \ Alesina and Summers, \ JMCB 25(2) (1993); \ the Reserve "
                            r"Bank of New Zealand Act 1989", corner=DR, font_size=16)
        with self.voiceover(
            "The other fix is independence. Put the central bank out of the government's reach, "
            "so that nobody facing an election can order a surprise. <bookmark mark='b'/> Alberto Alesina and "
            "Lawrence Summers found in 1993 that rich countries with more independent central banks had lower "
            "inflation, and no worse growth or unemployment. <bookmark mark='c'/> It is a correlation: countries "
            "that wanted low inflation may also have been the ones that chose independence. "
            "<bookmark mark='d'/> Then came targets. In 1990 New Zealand gave its central bank a number, a deadline "
            "and a governor accountable for both. <bookmark mark='e'/> Canada, Britain, Sweden and dozens more "
            "followed, and the Federal Reserve named two percent in 2012. <bookmark mark='f'/> A target turns a "
            "vague promise into one the public can check, year by year."
        ) as vo:
            B.storyboard(self, vo, "bcdef", [
                B.Panel(B.row(D.capitol(2.4), Line(UP * 1.5, DOWN * 1.5, stroke_width=14, color=GREY_B), D.bank_building(2.6), buff=0.9), r"put the bank out of the government's reach", CB),
                B.Panel(B.plot((lambda x: 0.85 - 0.6 * x, INFL), names=((r"more independent", 0.72, -0.13, GREY_A), (r"inflation", 0.2, 0.92, INFL))), r"1993: more independence, less inflation (schematic)", INFL),
                B.Panel(B.row(B.pic("scatter", 2.6), label("?", font_size=170, color=HOLD), buff=0.9), r"a correlation: which came first?", HOLD),
                B.Panel(B.row(*[B.named(m, t, CB, 42) for m, t in ((B.say_(r"2\%", CB, 90), r"a number"), (B.pic("clock", 1.7), r"a deadline"), (D.person(1.7, color=CB), r"a name"))], buff=1.6), r"New Zealand, 1990 (schematic)", CB),
                B.Panel(B.row(D.world_map(6.4, color=GREY_C), label(r"2\%", font_size=130, color=CB), buff=0.6), r"dozens followed; the Fed in 2012", CB),
                B.Panel(B.row(D.certificate(2.8, title="PROMISE"), B.arrow(), B.pic("clipboard", 2.4), buff=0.9), r"a promise the public can check", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
