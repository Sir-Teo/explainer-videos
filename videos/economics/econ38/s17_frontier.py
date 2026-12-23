from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ38.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ concentration, \ non-competes, \ high minimums", r"What is still unsettled?",
             "Chapter fifteen. Frontier: concentration, non-competes, high minimums.",
             lit={2003: r"Manning", 2024: r"California's \$20"}, scale=("firm", "nation"), horizon=("a decade",))
        self.real_minimum()
        self.questions()

    def real_minimum(self):
        F = load("film")
        t, v = np.array(F["t"]), np.array(F["v"])
        ax = plane([1938, 2026], [0, 22], center=LEFT * 1.6 + DOWN * 0.4, x_length=8.6, y_length=4.6,
                   xticks=[1940, 1960, 1980, 2000, 2020], yticks=[0, 5, 10, 15, 20],
                   ylabel=r"dollars an hour, \ 2025 prices", xfmt=lambda x: f"{x:.0f}", yfmt=lambda y: f"{y:.0f}",
                   font_size=14)
        ln = path(ax, t, v, WAGE, 3.2, smooth=False)
        ca = dot(ax, 2024.5, 20, LOSS, 0.1)
        cal = label(r"California's fast food, \ 2024: \ \$20", font_size=16, color=LOSS).next_to(
            ax.ax.c2p(2024.5, 20), LEFT, buff=0.15)
        fed = label(rf"the federal minimum: \ \${F['last_nominal']:.2f} since 2009", font_size=17, color=WAGE).next_to(
            ax.ax.c2p(2010, v[-1]), DOWN, buff=0.35)
        side = VGroup(
            label(rf"its real peak: \ \${F['peak']:.2f}, \ {F['peak_y']}", font_size=18, color=WAGE),
            flush(r"many states and cities \\ now set their own, \\ far above it", font_size=18, color=WHITE),
            flush(r"Seattle's lesson: \\ the effects grow \\ with the level", font_size=18, color=LOSS),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.4)
        tag = data_tag(r"Department of Labor and BLS, \ via FRED; \ California AB 1228", corner=DR, font_size=12)
        with self.voiceover(
            "The frontier begins with the level. <bookmark mark='a'/> America's federal minimum has been "
            f"{F['last_nominal']:.2f} dollars an hour since 2009; in today's prices it peaked at "
            f"{F['peak']:.2f} in {F['peak_y']}. <bookmark mark='b'/> States and cities now set their own, and some are "
            "far above anything studied in the 1990s: in 2024 California set twenty dollars for large fast-food "
            "chains. <bookmark mark='c'/> The evidence of this part was gathered mostly at moderate levels, and "
            "Seattle suggests the effects grow with the level. Where the line lies is the question for the next "
            "decade."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(ln), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeIn(fed), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(ca, scale=1.5), FadeIn(cal), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
        self.clear_scene()

    def questions(self):
        tag = published_tag(r"Manning (2003); \ Sokolova and Sorensen (2021)", corner=DR, font_size=16)
        with self.voiceover(
            "The open questions. <bookmark mark='a'/> Employer concentration: where a few firms do most of a town's "
            "hiring, are wages lower, and should antitrust care about labour markets as well as product markets? "
            "<bookmark mark='b'/> Non-compete agreements, which stop workers from joining a rival: in 2024 America's "
            "Federal Trade Commission adopted a rule banning most of them, but a federal court set it aside, and it "
            "never took effect. <bookmark mark='c'/> High minimums: where do the losses begin? "
            "<bookmark mark='d'/> The "
            "return to college: is it falling for the marginal student? <bookmark mark='e'/> And platform work, where "
            "hours are free and the platform sets the pay."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.3), label("?", font_size=190, color=E.ACCENT), buff=1.0), r"the open questions", E.ACCENT),
                B.Panel(B.row(D.factory(2.6), B.people(10, EMP, 1.0, 5), D.note_bill(1.6), label("?", font_size=160, color=E.ACCENT), buff=0.7), r"where few firms hire, are wages lower?", MCL),
                B.Panel(B.row(D.certificate(2.6, title="NON-COMPETE"), D.gavel(1.8), label(r"2024", font_size=120), buff=0.8), r"a ban was adopted, then set aside in court", LOSS),
                B.Panel(B.row(*[D.note_bill(0.9 + 0.35 * k) for k in range(4)], label("?", font_size=160, color=LOSS), buff=0.5), r"high minimums: where do the losses begin?", WAGE),
                B.Panel(B.row(D.mortarboard(2.2), B.coins(4, 1.4), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"is college worth less to the marginal student?", SCHOOL),
                B.Panel(B.row(D.phone(2.4), D.car(2.6, color=PA), B.pic("clock", 1.7), buff=0.9), r"and platform work: free hours, set pay", PA),
            ], tag=tag)
        self.clear_scene()
