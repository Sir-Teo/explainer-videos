from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych47.common import *  # noqa: F403


class Growth(VoiceoverScene):
    def construct(self):
        self.card()
        self.trajectories()
        self.split()

    def card(self):
        card = chapter_card(6, r"Growth", r"Does a predictor that changes over time change the person?",
                            lit=(), part=PART, scale=("person",), marr=("how",))
        with self.voiceover("Chapter six. Growth."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def trajectories(self):
        with self.voiceover(
            "Growth is the same model, with time as the predictor. <bookmark mark='a'/> Part 31's growth curves and "
            "Part 44's latent slopes are this model: each person's own start and rate. <bookmark mark='b'/> Now add a "
            "predictor that changes too: sleep, stress, or practice on each occasion. <bookmark mark='c'/> Its single "
            "coefficient mixes two questions. Do people who sleep more do better? And does a person do better on the "
            "nights they sleep more? <bookmark mark='d'/> Split the predictor into the person's average and the "
            "occasion's departure from it, and give each its own coefficient. The next two chapters show why."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("growth_line"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"growth is the same model, with time"),
                B.Panel(B.pair(B.pic("steps"), D.person(2.4), h=2.6, w=3.6, buff=0.7), r"your own start, and your own rate"),
                B.Panel(B.pair(D.bed(2.6), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"now add sleep, night by night"),
                B.Panel(B.pair(D.person(2.0), B.say_(r"or", "#B79CFF"), D.moon(0.9), B.say_("?", "#B79CFF"), h=1.9, w=2.4), r"better sleepers, or better nights?"),
                B.Panel(B.pair(B.say_(r"$\bar x_i$", "#FF9F43"), B.say_(r"$+$", "#FF9F43"), B.say_(r"$(x_{ij} - \bar x_i)$", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"split it: your usual, and tonight's difference"),
            ])
        self.clear_scene()

    def split(self):
        d = load("growth")
        head = heading(r"Practice, \ week by week")
        A = axes([0.3, 3.7], [-0.6, 0.7], x_length=4.6, y_length=3.0, xticks=None, yticks=[-0.5, 0, 0.5],
                 yfmt=lambda v: f"{v:g}", ylabel=r"coefficient of practice", center=[-3.6, 0.3, 0], font_size=13)
        b = bars(A.ax, [1, 2, 3], [d["mixed"], d["within"], d["between"]], [GREY_B, GOOD, AUTH], width=0.6)
        names = VGroup(*[wrapped_label(t, 1.4, 12, c).next_to(A.ax.c2p(i + 1, -0.6), DOWN, buff=0.1) for i, (t, c) in
                         enumerate(((r"entered once", GREY_B), (r"week's departure", GOOD), (r"child's average", AUTH)))])
        rows = rows_of([
            (r"Psyche: \ 200 children, \ 5 weeks; \ children who practise more on average are those who struggle, \ "
             r"but any child does better in a week they practise more", WHITE),
            (rf"entered once, \ practice gets one coefficient, \ {d['mixed']:.2f}: \ a blend of two opposite "
             rf"effects", AUTH),
            (rf"split, \ the week's departure gets {d['within']:+.2f} (planted +0.5) and the child's average "
             rf"{d['between']:+.2f} (planted -0.4)", GOOD),
            (r"advice for a child (``practise more this week'') needs the first number; \ the blend would understate "
             r"it by more than half", YOU),
        ], 6.0, 19, 0.38).move_to([3.4, -0.1, 0])
        tag = psyche_tag(r"\texttt{within.growth\_split}; \ statkit's \texttt{lmm}")
        with self.voiceover(
            "Here's what goes wrong if you don't split. <bookmark mark='a'/> Psyche makes two hundred children, "
            "measured for five weeks. Children who practise more on average are the ones who struggle, but any child "
            "does better in a week they practise more. <bookmark mark='b'/> Entered once, practice gets a single "
            "coefficient, a blend of two opposite effects. <bookmark mark='c'/> Split, the week's departure gets about "
            "plus zero point four, a little short of the planted half, since five weeks pin down each child's average only roughly; and the child's average gets about minus zero point four, as planted. "
            "<bookmark mark='d'/> Advice for a child, practise more this week, needs the first number. The blend "
            "would understate it by more than half."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(names))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), FadeIn(b[0]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(b[1]), FadeIn(b[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()
