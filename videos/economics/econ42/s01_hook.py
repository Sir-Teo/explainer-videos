from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ42.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.draw()
        self.experiment()
        self.question()
        self.title()

    def draw(self):
        O = tables.OREGON_2008.data
        rng = np.random.default_rng(42)
        n, cols = 900, 45
        dots = VGroup(*[Dot(radius=0.055, color=GREY_D) for _ in range(n)])
        dots.arrange_in_grid(rows=n // cols, cols=cols, buff=0.11).move_to(LEFT * 1.7 + DOWN * 0.25)
        order = rng.permutation(n)
        drawn = order[: n * O["drawn"] // O["signups"]]
        enrolled = drawn[: n * O["places"] // O["signups"]]
        batches = np.array_split(drawn, 7)
        side = VGroup(
            flush(rf"Oregon, \ 2008: \\ about {O['signups']:,} people \\ on the list", font_size=20, color=WHITE),
            label(r"each dot: \ 100 people", font_size=17, color=GREY_A),
            flush(rf"about {O['drawn']:,} names \\ drawn by lottery, \\ March to September", font_size=20,
                  color=LOTTO),
            flush(rf"about {O['places']:,} places \\ in Medicaid", font_size=20, color=GAIN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.35)
        month = label(r"March", font_size=22, color=LOTTO).next_to(dots, UP, buff=0.2)
        tag = published_tag(r"NBER, \ the Oregon Health Insurance Experiment; \ Oregon's Medicaid Advisory "
                            r"Committee, \ March 2008", corner=DR, font_size=10)
        with self.voiceover(
            "In early 2008 the state of Oregon had money to add about ten thousand low-income adults to its "
            "Medicaid programme, which pays for health care. About ninety thousand people put their names on the "
            "list. <bookmark mark='a'/> Each dot here stands for a hundred of them. <bookmark mark='b'/> The state "
            "could not take everyone, so it held a lottery: between March and September 2008 it drew about thirty "
            "thousand names, month by month. <bookmark mark='c'/> Those drawn could apply, and about ten thousand "
            "places were filled."
        ) as vo:
            self.play(FadeIn(dots, lag_ratio=0.001), FadeIn(side[0]), FadeIn(tag), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeIn(side[1]), Indicate(dots[0], scale_factor=3))
            vo.wait_until("b")
            self.play(FadeIn(side[2]), FadeIn(month))
            for k, (bt, mo) in enumerate(zip(batches, ("March", "April", "May", "June", "July", "August",
                                                     "September"))):
                new = label(mo, font_size=22, color=LOTTO).move_to(month)
                self.play(*[dots[int(i)].animate.set_color(LOTTO).scale(1.25) for i in bt],
                          Transform(month, new), run_time=0.9)
            vo.wait_until("c")
            self.play(*[dots[int(i)].animate.set_color(GAIN) for i in enrolled], FadeIn(side[3]), FadeOut(month),
                      run_time=1.5)
        self.clear_scene()

    def experiment(self):
        cards = point_cards([
            (r"a lottery", r"winners and losers \\ alike in every way \\ but one", LOTTO, "dice"),
            (r"a first", r"the first randomized \\ study of insuring \\ the uninsured in \\ the United States",
             UNEMP, "trophy"),
            (r"three questions", r"what does insurance \\ do to health, \ to \\ money, \ to peace \\ of mind?",
             HEALTH, "options"),
            (r"chapter 7", r"what it found, \\ and what it could \\ not find", GAIN, "clipboard"),
        ], width=12.8, cols=4, font_size=19, fill=5.3).move_to(DOWN * 0.1)
        head = label(r"a natural experiment, \ by design", font_size=28, color=E.ACCENT).to_edge(UP, buff=0.6)
        tag = published_tag(tables.OREGON_2008.tag, corner=DR, font_size=10)
        with self.voiceover(
            "For economists, the lottery was something rare. <bookmark mark='a'/> Because the names were drawn at "
            "random, winners and losers were alike in every way but one: the chance to be covered. "
            "<bookmark mark='b'/> It made the first randomized study of what happens when the uninsured in the "
            "United States get insurance. <bookmark mark='c'/> Comparing winners with losers would show what "
            "insurance does to health, to money, and to peace of mind. <bookmark mark='d'/> Chapter seven gives "
            "the answers, and what the study could not tell."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(cards.cards[0], shift=UP * 0.1))
            for mk, c in zip("bcd", cards.cards[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "This part asks what the state should insure, and how generously. <bookmark mark='a'/> Why do private "
            "markets leave some risks uninsured, and what can a government pool that a company cannot? "
            "<bookmark mark='b'/> How generous should unemployment benefits be, and how can we measure both what "
            "they give and what they cost? <bookmark mark='c'/> What does health insurance do, to spending and to "
            "health? <bookmark mark='d'/> And how can programmes as different as pensions, disability insurance and "
            "help for the working poor be compared on one scale? A note before we start: this part is about how "
            "economists study insurance, not advice about anyone's own coverage."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.capitol(2.6), D.umbrella(2.6), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"what should the state insure, and how generously?", E.ACCENT),
                B.Panel(B.row(B.crossed(D.umbrella(2.0)), B.people(6, RISK, 1.2, 3), B.arrow(), D.capitol(2.4), buff=0.7), r"what can it pool that a company can't?", RISK),
                B.Panel(B.row(B.named(B.coins(4, 1.6), r"what they give", GAIN, 46), D.scales(2.4), B.named(B.pic("clock", 1.8), r"what they cost", COST, 46), buff=1.0), r"how generous should unemployment pay be?", UNEMP),
                B.Panel(B.row(D.stethoscope(2.4), B.arrow(), B.named(D.hospital(2.0), r"spending", COST, 44), B.named(D.person(1.8, color=HEALTH), r"health", HEALTH, 44), buff=0.8), r"what does health insurance do?", HEALTH),
                B.Panel(B.row(*[B.named(m, t, c, 42) for m, t, c in ((B.pic("hourglass", 1.6), r"pensions", PENSION), (D.bed(1.8), r"disability", HEALTH), (D.wrench(1.5), r"low pay", WORK))], D.scales(2.4), buff=0.9), r"how can they be put on one scale?", E.ACCENT),
            ])
        self.clear_scene()

    def title(self):
        F = load("film")
        mini = plane([1967, 2027], [0, 1], x_length=4.2, y_length=1.4)
        v = np.log(np.array(F["v"]))
        v = (v - v.min()) / (v.max() - v.min())
        logo = path(mini, F["t"], v, UNEMP, 2.6, smooth=False)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 42 \ $\cdot$ \ Social Insurance", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part forty-two: social insurance."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
