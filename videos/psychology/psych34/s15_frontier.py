from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych34.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.twins()
        self.amplification()
        self.open_questions()

    def card(self):
        card = chapter_card(14, r"Frontier: \ influence at scale",
                            r"Can influence be measured in networks of millions?",
                            lit={2011: r"Shalizi \& Thomas", 2017: r"Becker et al.", 2022: r"Husz\'ar et al."},
                            part=PART, scale=("society",), marr=("what", "how"))
        with self.voiceover("Chapter fourteen. Frontier: influence at scale."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def twins(self):
        d = load("twins")
        head = heading(r"Contagion, \ or birds of a feather?")
        A = axes([-0.6, 3.6], [0, 0.7], x_length=6.0, y_length=3.4, xticks=None, yticks=[0, 0.2, 0.4, 0.6],
                 yfmt=lambda v: f"{v:g}", ylabel=r"chance a friend adopts", center=[-3.0, -0.4, 0], font_size=15)
        pc, ph = d["p_contagion"], d["p_homophily"]
        b = bars(A.ax, [0, 1, 2.4, 3.4], [pc[0], pc[1], ph[0], ph[1]], [AUTH, GREY_B, AUTH, GREY_B], width=0.55)
        names = VGroup(label(r"world 1: \ influence", font_size=16, color=CROWD).next_to(A.ax.c2p(0.5, 0), DOWN,
                                                                                        buff=0.45),
                       label(r"world 2: \ a shared hidden trait", font_size=16, color=MODEL)
                       .next_to(A.ax.c2p(2.9, 0), DOWN, buff=0.45))
        sub = VGroup(*[label(t, font_size=13, color=GREY_A).next_to(A.ax.c2p(x, 0), DOWN, buff=0.12)
                       for x, t in ((0, r"you adopted"), (1, r"you did not"), (2.4, r"you adopted"),
                                    (3.4, r"you did not"))])
        rows = rows_of([
            (rf"two simulated worlds of 4{{,}}000 pairs of friends with the same correlation in what they do: \ "
             rf"{d['r_contagion']:.2f} and {d['r_homophily']:.2f}", WHITE),
            (r"in the first, \ one friend's adoption causes the other's; \ in the second, \ nobody influences anyone: "
             r"\ friends share a trait that makes both adopt", MODEL),
            (r"Shalizi and Thomas, \ 2011: \ from observational network data, \ influence and hidden homophily are "
             r"generically confounded, \ and cannot be told apart without strong assumptions", AUTH),
            (r"which is why chapter thirteen's evidence came from randomized experiments", YOU),
        ], 5.6, 19, 0.32).move_to([3.6, -0.3, 0])
        tag = psyche_tag(r"simulated; \ Shalizi \& Thomas (2011)")
        with self.voiceover(
            "The frontier is measuring influence at scale. The first problem is old. <bookmark mark='a'/> Here are "
            "two simulated worlds of four thousand pairs of friends, with the same correlation in what they do. "
            "<bookmark mark='b'/> In the first, one friend's adoption causes the other's. In the second, nobody "
            "influences anyone: friends share a trait that makes both of them adopt. <bookmark mark='c'/> In 2011 "
            "Cosma Shalizi and Andrew Thomas proved that, from observational network data, influence and hidden "
            "homophily are generically confounded. Without strong assumptions, they can't be told apart. "
            "<bookmark mark='d'/> Which is why the evidence in chapter thirteen came from randomized experiments."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(names), FadeIn(sub))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromEdge(b_, DOWN) for b_ in b], lag_ratio=0.3), FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def amplification(self):
        tag = published_tag(r"Husz\'ar et al.\ (2022)")
        with self.voiceover(
            "The second problem is new. Much of who hears whom is now chosen by a ranking algorithm. "
            "<bookmark mark='a'/> In 2022 Huszár and colleagues used a randomized control group Twitter had "
            "kept: nearly two million accounts that saw their feed in reverse chronological order. "
            "<bookmark mark='b'/> Against it, the ranking algorithm amplified the mainstream political right more "
            "than the left in six of seven countries. Germany was the exception. <bookmark mark='c'/> It did not "
            "amplify the far left or far right over moderates. <bookmark mark='d'/> It's the same randomized logic "
            "as the music market, run by a platform on its own users. <bookmark mark='e'/> Who listens to whom, the "
            "parameter that decided chapter ten's camps, is now partly set by code."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.gear(), B.pic("megaphone"), h=2.6, w=3.6, buff=0.7), r"who hears whom, chosen by code"),
                B.Panel(B.row(B.named(B.pair(D.phone(2.2)), r"ranked", size=40), B.say_(r"or", "#FF7A7A"), B.named(B.pair(B.pic("clock")), r"in order", size=40), buff=0.9), r"2022: two feeds, assigned at random"),
                B.Panel(B.row(B.pic("megaphone"), B.named(B.pair(B.say_(r"6", "#4CD98A")), r"of 7 countries", size=40), buff=0.9), r"the mainstream right was amplified more"),
                B.Panel(B.pair(B.crossed(B.pic("two_crowds")), h=3.2, w=6.0), r"but not the extremes over the middle"),
                B.Panel(B.pair(D.note_glyph(1.4), B.pic("dice"), B.people(5, "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"the music market's design, at scale"),
                B.Panel(B.pair(D.gear(), B.pic("two_crowds"), B.say_("?", "#48D6C8"), h=2.2, w=3.0, buff=0.6), r"code now sets part of what splits us"),
            ], tag=tag)
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "So, open questions. <bookmark mark='a'/> How much of the famous obedience and conformity effects "
            "survives procedures that can't be disbelieved? <bookmark mark='b'/> How can influence be separated from "
            "homophily outside experiments? <bookmark mark='c'/> Which network structures keep crowds wise, and can "
            "platforms be designed for them? <bookmark mark='d'/> When does a norm message change behaviour, and "
            "where does it backfire? <bookmark mark='e'/> And who should run experiments on millions of people, and "
            "with what consent?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.say_(r"5", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"open questions"),
                B.Panel(B.pair(B.pic("shock"), B.pic("hollow_mask"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"what survives when nobody is fooled?"),
                B.Panel(B.pair(B.pic("links"), B.say_(r"or", "#4CD98A"), D.person(1.8), D.person(1.8), B.say_("?", "#4CD98A"), h=1.9, w=2.4), r"influence, or just like finding like?"),
                B.Panel(B.pair(B.pic("crowd_dots"), B.pic("target"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"which networks keep crowds wise?"),
                B.Panel(B.pair(B.pic("megaphone"), B.pic("repeat"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"when does a norm message backfire?"),
                B.Panel(B.pair(B.people(5, "#48D6C8"), D.gavel(), B.say_("?", "#48D6C8"), h=2.2, w=3.0, buff=0.6), r"who may experiment on millions?"),
            ])
        self.clear_scene()
