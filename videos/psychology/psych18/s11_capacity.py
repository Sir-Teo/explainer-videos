from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych18.common import *  # noqa: F403


class Capacity(VoiceoverScene):
    def construct(self):
        self.card()
        self.race()
        self.report()

    def card(self):
        card = chapter_card(10, r"Capacity as a race", r"How much can one glance take in?",
                            lit={1960: r"Sperling", 1990: r"Bundesen"}, part=PART, scale=("mind",),
                            marr=("what", "how"))
        with self.voiceover("Chapter ten. Capacity as a race."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def race(self):
        tag = historical_tag(archive.BUNDESEN_1990.cite)
        with self.voiceover(
            "If attention selects, how much can it select at once, and how fast? <bookmark mark='a'/> Claus "
            "Bundesen's theory of visual attention, from 1990, answers with a race. Every item in a display races to "
            "be encoded into short-term memory, and the rate for item x as an instance of category i is written as one "
            "product. <bookmark mark='b'/> The sensory evidence that x looks like an i, times a bias toward the "
            "categories you care about, red things or letters. <bookmark mark='c'/> Times x's share of attention: "
            "each item gets a weight, and the shares are normalized to add to one, so attending to more items gives "
            "each one less. <bookmark mark='d'/> Encoding times are random, the fastest finish first, and the "
            "winners fill a short-term store of about four slots. <bookmark mark='e'/> The theory turns a person's "
            "attention into two numbers to measure: C, how many items per second they can process in total, and K, "
            "how many they can hold. It has been used to measure attention in patients with brain damage and in "
            "children with reading difficulties."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("eye"), B.pic("options"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"how much at once, and how fast?"),
                B.Panel(B.pair(D.race_car(), D.race_car(), D.race_car(), h=2.2, w=3.0, buff=0.6), r"everything in view races for memory"),
                B.Panel(B.pair(D.magnifier(), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"how clear it is, times what you want"),
                B.Panel(B.pic("pie"), r"times its share of your attention"),
                B.Panel(B.pair(B.pic("dice"), D.trophy(), B.say_(r"4", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"the first few home fill the store"),
                B.Panel(B.pair(B.pic("clock"), B.say_(r"$C$", "#48D6C8"), B.pic("mosaic_cells"), B.say_(r"$K$", "#48D6C8"), h=1.9, w=2.4), r"two numbers: how fast, and how many"),
            ], tag=tag)
        self.clear_scene()

    def report(self):
        d = load("tva")
        head = heading(r"Whole report: \ how many letters from a brief flash")
        A = axes([0, 300], [0, 4.4], x_length=6.0, y_length=3.4, xticks=[0, 100, 200, 300], yticks=[0, 2, 4],
                 xlabel=r"exposure, \ ms, \ then a mask", ylabel=r"letters reported", center=[-2.5, 0.5, 0],
                 font_size=17)
        ax = A.ax
        c6 = curve(ax, d["e"], d["six"], ATT, 4)
        c2 = curve(ax, d["e"], d["two"], CUE, 4)
        kline = DashedLine(ax.c2p(0, 4), ax.c2p(300, 4), color=GREY_C, stroke_width=1.5)
        kl = label(r"$K = 4$", font_size=18, color=GREY_B).next_to(ax.c2p(300, 4), UP, buff=0.05).align_to(
            ax.c2p(300, 4), RIGHT)
        t0 = DashedLine(ax.c2p(20, 0), ax.c2p(20, 4.4), color=GREY_D, stroke_width=1.5)
        t0l = label(r"$t_0$", font_size=18, color=GREY_B).next_to(ax.c2p(20, 4.4), UP, buff=0.05)
        lg = legend([(ATT, r"six letters shown"), (CUE, r"two letters shown")], font_size=19)
        lg.next_to(ax.c2p(150, 1.2), RIGHT, buff=0.2)
        rows = rows_of([
            (r"below a threshold time $t_0$, \ nothing is encoded", GREY_A),
            (r"the curve's initial slope is the capacity $C$, \ in items a second", ATT),
            (r"its ceiling is the storage $K$, \ when there are more items than slots", CUE),
            (r"fitted to a person's curve, \ the two numbers separate speed from storage", MODEL),
        ], 5.6, 24, 0.4).move_to([3.9, 0.2, 0])
        ptag = psyche_tag(r"\texttt{attention.tva\_whole\_report}: \ $C$ = 30 items/s, \ $t_0$ = 20 ms, \ $K$ = 4")
        tag = historical_tag(archive.BUNDESEN_1990.cite)
        with self.voiceover(
            "The measurement is old and simple. Flash some letters, then a mask, and ask for as many as you can "
            "report. George Sperling's work in 1960 showed that far more is briefly available than can be reported. "
            "<bookmark mark='a'/> In the race model, below a minimum exposure, t-zero, nothing gets encoded. "
            "<bookmark mark='b'/> After that, the number reported climbs, at first in proportion to the capacity C. "
            "<bookmark mark='c'/> Then it levels off at K, if there are more letters than slots; with only two "
            "letters, the curve tops out at two. <bookmark mark='d'/> Fit the curve for one person and you get their "
            "speed and their storage separately, two things that a single accuracy score mixes together."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(ptag))
            vo.wait_until("a")
            self.play(Create(t0), FadeIn(t0l), FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(Create(c6), Create(c2), FadeIn(lg), FadeIn(rows[1]), run_time=2.0)
            vo.wait_until("c")
            self.play(Create(kline), FadeIn(kl), FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()
