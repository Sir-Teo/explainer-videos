from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ20.common import *  # noqa: F403


class Levels(VoiceoverScene):
    def construct(self):
        card(self, 9, r"Development accounting: \ why levels differ", r"How much of the gap between rich and poor "
             r"countries is capital and schooling, \ and how much is neither?",
             "Chapter nine. Development accounting: why levels differ.",
             lit={1997: r"Klenow and Rodr\'iguez-Clare", 1999: r"Hall and Jones", 2005: r"Caselli"},
             scale=("world",), horizon=("a year",))
        self.form()
        self.hall_jones()
        self.today()
        self.countries()

    def form(self):
        rows = VGroup(
            MathTex(r"y = \frac{Y}{L} = A\,k^{\alpha}\,h^{1-\alpha}", font_size=46),
            MathTex(r"y = \Big(\frac{K}{Y}\Big)^{\frac{\alpha}{1-\alpha}}\; h \;\; A^{\frac{1}{1-\alpha}}",
                    font_size=50, color=E.ACCENT),
        ).arrange(DOWN, buff=0.7).move_to(UP * 0.9)
        b = rows[1]
        with self.voiceover(
            "Growth accounting splits growth over time. Development accounting splits levels across countries. "
            "<bookmark mark='a'/> Income per worker is productivity times capital per worker to the alpha, times "
            "human capital per worker to the one minus alpha. <bookmark mark='b'/> Robert Hall and Charles Jones "
            "rewrote it with the capital-output ratio instead of capital per worker. <bookmark mark='c'/> Then income "
            "is the product of three factors: capital intensity, schooling and productivity. "
            "<bookmark mark='d'/> Why the rewrite? In the Solow model a country with higher productivity also builds "
            "more capital, so capital per worker partly reflects productivity. The ratio of capital to output does "
            "not, so the extra capital that productivity induces is credited to productivity."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.named(B.plot((lambda x: 0.15 + 0.7 * x, OUTPUT), w=3.2, h=2.2), r"growth: over time", GREY_A, 42), B.named(B.bars([(4, "", "", OUTPUT), (0.8, "", "", OUTPUT)], height=2.2, width=0.9, buff=0.5), r"development: across countries", OUTPUT, 42), buff=1.8, edge=DOWN), r"two kinds of accounting", E.ACCENT),
                B.Panel(MathTex(r"y = A\,k^{\alpha}\,h^{1 - \alpha}", font_size=180), r"productivity, capital, schooling", OUTPUT),
                B.Panel(B.row(MathTex(r"k", font_size=170, color=GREY_B), B.arrow(), MathTex(r"\frac{K}{Y}", font_size=150, color=CAPITAL), buff=1.0), r"Hall and Jones swap in a ratio", CAPITAL),
                B.Panel(B.row(B.named(D.factory(2.2), r"capital intensity", CAPITAL, 42), label(r"$\times$", font_size=100), B.named(D.mortarboard(2.2), r"schooling", HUMAN, 42), label(r"$\times$", font_size=100), B.named(D.gear(0.85, color=TFP), r"productivity", TFP, 42), buff=0.7), r"income is three factors multiplied", OUTPUT),
                B.Panel(B.row(D.gear(0.95, color=TFP), B.arrow(), D.factory(2.8), buff=0.9), r"why? better technology brings its own capital", TFP),
            ])
        self.clear_scene()

    def hall_jones(self):
        d = load("development")
        hj = d["lit"]["hj_1988"]
        tag = published_tag(r"Hall and Jones, QJE 114(1) (1999): \ 83--116", corner=DR, font_size=16)
        with self.voiceover(
            "Hall and Jones did it for a hundred and twenty-seven countries in 1988. <bookmark mark='a'/> Output per "
            f"worker in the five richest countries was {hj['y']} times that in the five poorest. "
            f"<bookmark mark='b'/> Capital intensity accounts for a factor of {hj['ky']}. <bookmark mark='c'/> "
            f"Schooling, a factor of {hj['h']}. <bookmark mark='d'/> Productivity, a factor of {hj['A']}. "
            "<bookmark mark='e'/> With no differences in productivity, the richest countries would have been only "
            "about four times richer than the poorest, not thirty."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(label(r"127", font_size=170), D.world_map(6.2, color=GREY_C), buff=0.6), r"countries, in 1988", GREY_A),
                B.Panel(B.bars([(hj["y"], rf"{hj['y']}$\times$", r"the richest five", OUTPUT), (1, r"1", r"the poorest five", GREY_B)], width=1.8, buff=2.8), r"output per worker", OUTPUT),
                B.Panel(B.row(D.factory(3.0), B.say_(rf"$\times\ {hj['ky']}$", CAPITAL, 150), buff=0.9), r"capital intensity", CAPITAL),
                B.Panel(B.row(D.mortarboard(3.0), B.say_(rf"$\times\ {hj['h']}$", HUMAN, 150), buff=0.9), r"schooling", HUMAN),
                B.Panel(B.row(D.gear(1.2, color=TFP), B.say_(rf"$\times\ {hj['A']}$", TFP, 150), buff=0.9), r"productivity", TFP),
                B.Panel(B.bars([(30, r"30$\times$", r"as it is", OUTPUT), (4, r"4$\times$", r"with equal productivity", TFP)], width=1.8, buff=2.8), r"how much richer they'd be", TFP),
            ], tag=tag)
        self.clear_scene()

    def today(self):
        d = load("development")
        y = np.log10(np.array(d["y_rel"]))
        A = np.log10(np.array(d["A_rel"]))
        kh = np.log10(np.array(d["ky_rel"]) * np.array(d["h_rel"]))
        ax = plane([-1.8, 0.5], [-1.8, 0.5], center=LEFT * 2.6 + DOWN * 0.45, x_length=5.6, y_length=5.2,
                   xticks=[np.log10(v) for v in (0.03, 0.1, 0.3, 1.0)], yticks=[np.log10(v) for v in (0.03, 0.1,
                                                                                                      0.3, 1.0)],
                   xlabel=r"output per worker, \ US $= 1$", ylabel=r"factor, \ US $= 1$",
                   xfmt=lambda v: f"{10 ** v:g}", yfmt=lambda v: f"{10 ** v:g}", font_size=14)
        diag = DashedLine(ax.ax.c2p(-1.8, -1.8), ax.ax.c2p(0.5, 0.5), color=GREY_C, stroke_width=1.5)
        dA = VGroup(*[Dot(ax.ax.c2p(a, b), radius=0.04, color=TFP).set_opacity(0.85)
                      for a, b in zip(y, A) if -1.8 <= b <= 0.5 and -1.8 <= a <= 0.5])
        dK = VGroup(*[Dot(ax.ax.c2p(a, b), radius=0.04, color=CAPITAL).set_opacity(0.85)
                      for a, b in zip(y, kh) if -1.8 <= b <= 0.5 and -1.8 <= a <= 0.5])
        lit = d["lit"]["caselli_1996"]
        side = VGroup(
            label(rf"Penn World Table 11.0, \ {d['year']}, \ {d['n']} countries", font_size=20, color=GREY_A),
            label(r"90th $\div$ 10th percentile:", font_size=20, color=GREY_A),
            label(rf"output per worker: \ {d['ratio_y']:.1f}", font_size=22, color=OUTPUT),
            label(rf"capital intensity $\times$ schooling: \ {d['ratio_kh']:.1f}", font_size=22, color=CAPITAL),
            label(rf"productivity: \ {d['ratio_A']:.1f}", font_size=22, color=TFP),
            flush(r"share of the variance of log income \\ explained by the factors:", font_size=20, color=GREY_A),
            label(rf"Hall--Jones form {d['share_factors']:.2f}, \ Caselli's {d['success']:.2f}", font_size=22,
                  color=E.ACCENT),
            label(rf"(Caselli, 1996 data: \ {lit['hj_form']:.2f} and {lit['success1']:.2f})", font_size=18,
                  color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.35)
        leg = VGroup(VGroup(Dot(radius=0.06, color=CAPITAL), label(r"capital $\times$ schooling", font_size=15,
                                                                    color=CAPITAL)).arrange(RIGHT, buff=0.08),
                     VGroup(Dot(radius=0.06, color=TFP), label(r"productivity", font_size=15, color=TFP)).arrange(
                         RIGHT, buff=0.08)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(
            ax.ax.c2p(-1.15, 0.25))
        src = data_tag(r"Penn World Table 11.0; \ $\alpha = 1/3$; \ countries of a million people or more", corner=DR,
                       font_size=11)
        tag = published_tag(r"Caselli, \emph{Handbook of Economic Growth} 1A (2005), \ ch.\ 9, \ section 2.2",
                            corner=UR, font_size=11)
        with self.voiceover(
            f"Here is the same accounting for {d['year']}, on the newest Penn World Table. Each country is placed by "
            "its output per worker, relative to the United States. <bookmark mark='a'/> In gold, its capital "
            "intensity times schooling. They rise with income, but gently: the gold cloud is flat. "
            "<bookmark mark='b'/> In pink, productivity. It rises almost one for one with income. "
            f"<bookmark mark='c'/> Between the ninetieth and tenth percentiles, output per worker differs "
            f"{d['ratio_y']:.0f} times; capital and schooling together, about {d['ratio_kh']:.0f} times; productivity "
            f"about {d['ratio_A']:.0f} times. <bookmark mark='d'/> Francesco Caselli's summary is the share of the "
            "variance of log income that the factors alone would produce if every country had America's "
            f"productivity. In 1996 data he found between {lit['hj_form']:.2f} and {lit['success1']:.2f}, depending "
            f"on the form. In 2019 it is lower still: {d['share_factors']:.2f} and {d['success']:.2f}. Capital and "
            "schooling explain well under half of why some countries are rich."
        ) as vo:
            self.play(FadeIn(ax), Create(diag), FadeIn(src), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(p) for p in dK], lag_ratio=0.01), FadeIn(leg[0]), run_time=2)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(p) for p in dA], lag_ratio=0.01), FadeIn(leg[1]), run_time=2)
            vo.wait_until("c")
            self.play(*[FadeIn(m) for m in side[1:5]])
            vo.wait_until("d")
            self.play(*[FadeIn(m) for m in side[5:]])
        self.clear_scene()

    def countries(self):
        d = load("development")
        lab = d["labels"]
        ind = lab["IND"]
        six = [c for c in ("KOR", "CHN", "BRA", "IND", "NGA", "ETH") if c in lab]
        
        def share(v, color, name, h=2.4):
            frame = Rectangle(width=1.3, height=h, stroke_color=GREY_C, stroke_width=4)
            fill = Rectangle(width=1.3, height=max(h * min(v, 1.35), 0.04), stroke_width=0, fill_color=color, fill_opacity=0.95).align_to(frame, DOWN)
            return B.named(VGroup(fill, frame, label(f"{v:.2f}", font_size=48, color=WHITE).next_to(VGroup(fill, frame), UP, buff=0.12)), name, color, 40)
        with self.voiceover(
            "Six countries, each relative to the United States. <bookmark mark='a'/> Read across India's row. Its "
            f"output per worker is {ind['y']:.2f} of America's. Its capital intensity is {ind['ky']:.2f}: India has "
            "about as much capital per unit of output as America. <bookmark mark='b'/> Its schooling factor is "
            f"{ind['h']:.2f}. <bookmark mark='c'/> And its productivity is {ind['A']:.2f}. Multiply the three and "
            "you get its income. <bookmark mark='d'/> The pattern holds down the table: capital intensity close to "
            "one everywhere, schooling lower, and productivity lowest of all. Poor countries are not mainly short of "
            "capital. They get less out of everything they have. Why, is the subject of the next part."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.named(D.person(1.5, color=COUNTRY[c][1]), COUNTRY[c][0], COUNTRY[c][1], 34) for c in six], buff=0.7), r"six countries, against the United States", E.ACCENT),
                B.Panel(B.row(share(ind["y"], OUTPUT, r"output"), share(ind["ky"], CAPITAL, r"capital intensity"), buff=2.0), r"India: poor, but not short of capital", CAPITAL),
                B.Panel(share(ind["h"], HUMAN, r"schooling"), r"India's schooling, against America's", HUMAN),
                B.Panel(B.row(share(ind["ky"], CAPITAL, r"capital"), label(r"$\times$", font_size=80), share(ind["h"], HUMAN, r"schooling"), label(r"$\times$", font_size=80), share(ind["A"], TFP, r"productivity"), label("=", font_size=80), share(ind["y"], OUTPUT, r"output"), buff=0.4), r"multiply the three", OUTPUT),
                B.Panel(B.row(*[B.named(VGroup(*[Rectangle(width=0.5, height=max(2.2 * min(lab[k][q], 1.4), 0.05), stroke_width=0, fill_color=c, fill_opacity=0.95) for k in six]).arrange(RIGHT, buff=0.1, aligned_edge=DOWN), t, c, 42) for q, t, c in (("ky", r"capital", CAPITAL), ("h", r"schooling", HUMAN), ("A", r"productivity", TFP))], buff=0.9, edge=DOWN), r"all six: productivity is lowest", TFP),
            ])
        self.clear_scene()
