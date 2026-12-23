from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych50.common import *  # noqa: F403


class Correct(VoiceoverScene):
    def construct(self):
        self.card()
        self.methods()
        self.grade()
        self.lesson()

    def card(self):
        card = chapter_card(5, r"Correcting for it", r"Can the filter be undone after the fact?", lit=(), part=PART,
                            scale=("society",), marr=("how",))
        with self.voiceover("Chapter five. Correcting for it."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def methods(self):
        with self.voiceover(
            "Five families of correction. <bookmark mark='a'/> Trim-and-fill trims the studies that make the funnel "
            "lopsided, adds their mirror images, and pools again. <bookmark mark='b'/> PET-PEESE takes the effect at "
            "zero standard error, from the last chapter's regression. <bookmark mark='c'/> Selection models model the "
            "filter itself, the chance a non-significant study is published, and estimate it along with the effect. "
            "<bookmark mark='d'/> P-curve uses only the significant results, and asks what true effect makes their "
            "p-values look the way they do. <bookmark mark='e'/> And z-curve does the same while letting studies "
            "differ in power."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("funnel"), D.wrench(2.4), h=2.6, w=3.6, buff=0.7), r"five ways to repair a biased record"),
                B.Panel(B.pair(B.pic("funnel"), B.pic("snip"), h=2.6, w=3.6, buff=0.7), r"fill in the missing side"),
                B.Panel(B.pair(B.pic("straight"), B.say_(r"0", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"follow the line to a perfect study"),
                B.Panel(B.pair(B.pic("sieve"), B.pic("barrier"), h=2.6, w=3.6, buff=0.7), r"model the filter itself"),
                B.Panel(B.pair(B.pic("hist"), B.say_(r"$p < .05$", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"ask what the winners look like"),
                B.Panel(B.pair(B.pic("hist"), B.pic("two_humps"), h=2.6, w=3.6, buff=0.7), r"and let studies differ in power"),
            ])
        self.clear_scene()

    def grade(self):
        d = load("grade")
        head = heading(r"Every method, \ every literature")
        R = np.asarray(d["rmse"])
        Mn = np.asarray(d["mean"])
        cell_w, cell_h = 1.55, 0.62
        grid = VGroup()
        for i in range(R.shape[0]):
            for j in range(R.shape[1]):
                v = float(R[i, j])
                t = min(1.0, v / 0.3)
                sq = Rectangle(width=cell_w, height=cell_h, stroke_width=1, stroke_color=BLACK, fill_opacity=1,
                               fill_color=interpolate_color(ManimColor(GOOD), ManimColor(AUTH), t))
                sq.move_to([j * cell_w, -i * cell_h, 0])
                grid.add(VGroup(sq, label(rf"{Mn[i, j]:.2f}", font_size=15, color=BLACK).move_to(sq)))
        grid.move_to([0.9, 0.0, 0])
        cols = VGroup(*[wrapped_label(m, 1.4, 13, GREY_A).next_to(grid[j], UP, buff=0.1)
                        for j, m in enumerate(d["methods"])])
        rlab = VGroup(*[wrapped_label(rf"{s} (truth {t:.1f})", 3.2, 13, WHITE).next_to(grid[i * R.shape[1]], LEFT,
                                                                                      buff=0.15)
                        for i, (s, t) in enumerate(zip(d["scenarios"], d["true"]))])
        foot = rows_of([
            (r"50 simulated literatures of 150 studies per row; \ each cell is the average estimate; \ green is close "
             r"to the truth, \ red far (by root mean squared error)", WHITE),
        ], 12.6, 17, 0.2).to_edge(DOWN, buff=0.35)
        tag = psyche_tag(r"\texttt{meta.grade}").to_corner(UR, buff=0.3)
        with self.voiceover(
            "Psyche runs all of them on literatures where the truth is known. <bookmark mark='a'/> Fifty simulated "
            "literatures per row. Each cell is a method's average estimate, green when close to the truth and red when "
            "far. <bookmark mark='b'/> With no filter, at the bottom, everything works. <bookmark mark='c'/> With a "
            "filter, the naive estimate and trim-and-fill stay well above the truth. <bookmark mark='d'/> PET-PEESE is "
            "unbiased on average, but swings widely when there's nothing there. <bookmark mark='e'/> P-curve breaks "
            "when studies really differ: in the heterogeneous row it reports more than twice the truth. "
            "<bookmark mark='f'/> The selection model does best, but only because Psyche's filter is exactly the one it "
            "assumes. Real filters aren't so tidy."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(cols), FadeIn(rlab))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c) for c in grid], lag_ratio=0.02), FadeIn(foot), run_time=2.0)
            n = R.shape[1]
            for m, i, j in (("b", 5, None), ("c", 1, (0, 1)), ("d", 0, (2,)), ("e", 3, (4,)), ("f", None, (3,))):
                vo.wait_until(m)
                if i is not None and j is None:
                    self.play(*[Indicate(grid[i * n + k], color=WHITE) for k in range(n)])
                elif i is not None:
                    self.play(*[Indicate(grid[i * n + k], color=WHITE) for k in j])
                else:
                    self.play(*[Indicate(grid[r * n + j[0]], color=WHITE) for r in range(R.shape[0])])
        self.clear_scene()

    def lesson(self):
        tag = published_tag(r"Carter et al.\ (2019)")
        with self.voiceover(
            "So no method works everywhere. <bookmark mark='a'/> In 2019 Evan Carter and colleagues ran the same "
            "exercise across many kinds of simulated literature, and every method failed somewhere. "
            "<bookmark mark='b'/> Each correction assumes a particular filter. When the real one differs, so does the "
            "answer. <bookmark mark='c'/> Report several, and treat their disagreement as the honest uncertainty. "
            "<bookmark mark='d'/> The methods detect a problem better than they fix it. The fix is to stop filtering."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("lever"), B.crossed(B.pic("shield_check")), h=2.6, w=3.6, buff=0.7), r"no method works everywhere"),
                B.Panel(B.pair(B.pic("two_docs"), B.pic("repeat"), h=2.6, w=3.6, buff=0.7), r"2019: each one tried, each one failed somewhere"),
                B.Panel(B.pair(B.pic("funnel"), B.say_(r"$\neq$", "#4CD98A"), B.pic("funnel"), h=2.2, w=3.0, buff=0.6), r"each assumes its own filter"),
                B.Panel(B.pair(B.pic("two_paths"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"report several; the gap is your uncertainty"),
                B.Panel(B.pair(B.crossed(B.pic("sieve")), h=3.2, w=6.0), r"the cure: stop filtering"),
            ], tag=tag)
        self.clear_scene()
