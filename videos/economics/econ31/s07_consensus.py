from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ31.common import *  # noqa: F403


class Consensus(VoiceoverScene):
    def construct(self):
        card(self, 6, r"The consensus response", r"After a tightening, \ what happens to output and prices, \ and "
             r"when?", "Chapter six. The consensus response.",
             lit={2004: r"Romer and Romer", 2012: r"Coibion", 2016: r"Ramey"}, scale=("nation",),
             horizon=("a month", "four years"))
        self.us()
        self.sizes()

    def us(self):
        U = load("usvar")
        c = U["commod"]
        h = np.array(U["h"])
        axi = plane([0, 48], [-2.0, 0.8], center=LEFT * 3.3 + DOWN * 0.1, x_length=5.6, y_length=4.0,
                    xticks=[0, 12, 24, 36, 48], yticks=[-2, -1, 0], xlabel=r"months after the shock",
                    ylabel=r"industrial production, \ \%", xfmt=lambda v: f"{v:.0f}",
                    yfmt=lambda v: f"{v:+.0f}" if v else "0", font_size=14)
        axc = plane([0, 48], [-1.4, 0.8], center=RIGHT * 3.3 + DOWN * 0.1, x_length=5.6, y_length=4.0,
                    xticks=[0, 12, 24, 36, 48], yticks=[-1, -0.5, 0, 0.5], xlabel=r"months after the shock",
                    ylabel=r"consumer prices, \ \%", xfmt=lambda v: f"{v:.0f}",
                    yfmt=lambda v: f"{v:+.1f}" if v else "0", font_size=14)
        zeros = VGroup(seg(axi, 0, 0, 48, 0, GREY_D, 1.2), seg(axc, 0, 0, 48, 0, GREY_D, 1.2))
        bi = band(axi, h, np.clip(c["ip_lo"], -2.0, 0.8), np.clip(c["ip_hi"], -2.0, 0.8), OUTPUT, 0.16)
        li = path(axi, h, c["ip"], OUTPUT, 3.5)
        bc = band(axc, h, np.clip(c["cpi_lo"], -1.4, 0.8), np.clip(c["cpi_hi"], -1.4, 0.8), INFL, 0.16)
        lc = path(axc, h, c["cpi"], INFL, 3.5)
        head = label(r"a one-point rise in the federal funds rate, \ US, \ 1965--2007, \ with commodity prices",
                     font_size=21, color=E.ACCENT).to_edge(UP, buff=0.4)
        n1 = label(rf"trough: \ {c['ip_trough']['value']:+.1f}\%, \ month {c['ip_trough']['h']}", font_size=18,
                   color=OUTPUT).next_to(axi.ax.c2p(24, -2.0), UP, buff=0.15)
        n2 = label(rf"four years on: \ {c['cpi_48']:+.2f}\%", font_size=18, color=INFL).next_to(
            axc.ax.c2p(30, -1.4), UP, buff=0.15)
        foot = label(r"output falls after a year or more; \ prices fall later still, \ and less surely", font_size=22,
                     color=WHITE).to_edge(DOWN, buff=0.7)
        tag = data_tag(r"FRED: \ industrial production, \ CPI, \ PPI (all commodities), \ the funds rate; \ this film",
                       corner=DR, font_size=12)
        with self.voiceover(
            "What do the better methods find for America? <bookmark mark='a'/> Here is the recursive VAR with "
            "commodity prices, on monthly data from 1965 to 2007, with bands from re-running it on resampled data. "
            "<bookmark mark='b'/> Industrial production falls slowly after a one-point tightening, and bottoms out "
            f"{c['ip_trough']['value']:.1f} percent lower after {c['ip_trough']['h']} months. <bookmark mark='c'/> "
            "Consumer prices barely move for two years, then begin to fall, and the band includes zero almost "
            "throughout. <bookmark mark='d'/> That shape is the consensus, and it is what Part 30's model was "
            "given habits and indexation to match: output first, after a year or more; prices later, and less "
            "surely."
        ) as vo:
            self.play(FadeIn(axi), FadeIn(zeros[0]), FadeIn(head), FadeIn(tag), run_time=0.6)
            vo.wait_until("b")
            self.play(FadeIn(bi), Create(li), run_time=1.6)
            self.play(FadeIn(n1))
            vo.wait_until("c")
            self.play(FadeIn(axc), FadeIn(zeros[1]), FadeIn(bc), Create(lc), run_time=1.6)
            self.play(FadeIn(n2))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.clear_scene()

    def sizes(self):
        U = load("usvar")
        tag = published_tag(r"Romer and Romer, \ \emph{AER} 94(4) (2004); \ Coibion, \ \emph{AEJ: Macro} 4(2) "
                            r"(2012); \ "
                            r"Ramey, \ \emph{Handbook of Macroeconomics} 2A (2016)", corner=DR, font_size=16)
        with self.voiceover(
            "How big is the effect? <bookmark mark='a'/> A standard recursive VAR on 1969 to 1996 finds that a "
            "one-point tightening lowers industrial production by about seven tenths of a percent at the worst. "
            "<bookmark mark='b'/> The Romers' narrative shocks, on the same years, find four point three percent, "
            "with prices about six percent lower after four years. <bookmark mark='c'/> Olivier Coibion traced most "
            "of the gap to the years 1979 to 1982, when the Federal Reserve targeted reserves rather than a rate, "
            "and to the number of lags each method allows; reconciled, he put the effect at two to three percent. "
            f"<bookmark mark='d'/> This film's own VAR gives {abs(U['commod']['ip_trough']['value']):.1f}. "
            "<bookmark mark='e'/> The direction and the delays are settled. The size still varies by a factor of "
            "six across careful studies, as Valerie Ramey's survey for the Handbook of Macroeconomics documents."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.say_(r"$+1$ point", RATE, 120), B.arrow(), D.factory(2.4), label("?", font_size=170, color=E.ACCENT), buff=0.7), r"how big is the effect?", E.ACCENT),
                B.Panel(B.bars([(0.7, r"$-0.7\%$", r"a standard VAR", GREY_B)], width=1.7, buff=1.5, top=4.3), r"industrial production, at its worst", GREY_A),
                B.Panel(B.bars([(0.7, r"$-0.7\%$", r"a standard VAR", GREY_B), (4.3, r"$-4.3\%$", r"the Romers", OUTPUT)], width=1.7, buff=2.2, top=4.3), r"the same years, told by the minutes", OUTPUT),
                B.Panel(B.bars([(0.7, r"$-0.7\%$", r"a standard VAR", GREY_B), (2.5, r"$-2$ to $-3\%$", r"Coibion", RES), (4.3, r"$-4.3\%$", r"the Romers", OUTPUT)], width=1.7, buff=2.0, top=4.3), r"reconciled: 1979 to 1982 made the gap", RES),
                B.Panel(B.row(D.film_roll(1.6), label(rf"${-abs(U['commod']['ip_trough']['value']):.1f}\%$", font_size=170, color=CB), buff=1.0), r"this film's own", CB),
                B.Panel(B.row(B.named(B.pic("shield_check", 1.9), r"direction, delay", CB, 48), B.named(label(r"$\times 6$", font_size=150, color=HOLD), r"the size", HOLD, 48), buff=2.0), r"two things are settled, one isn't", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
