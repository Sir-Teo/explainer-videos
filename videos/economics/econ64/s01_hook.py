from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ64.common import *  # noqa: F403


def courtroom(n=24, seed=64, released_mask=None, outcomes=None, show_outcomes=True):
    """A row of defendants before a bench: the released walk out (green, their outcome then seen: a tick for coming
    back to court, a cross for failing to); the detained stay (grey, a question mark: what they would have done is
    never seen)."""
    rng = np.random.default_rng(seed)
    rel = rng.random(n) < 0.7 if released_mask is None else np.asarray(released_mask)
    out = rng.random(n) < 0.15 if outcomes is None else np.asarray(outcomes)
    bench = VGroup(RoundedRectangle(width=2.4, height=0.6, corner_radius=0.1, stroke_color=JUDGE, stroke_width=2,
                                    fill_color=JUDGE, fill_opacity=0.15),
                   label(r"the judge", font_size=18, color=JUDGE))
    bench[1].move_to(bench[0])
    people = VGroup()
    marks = VGroup()
    for k in range(n):
        col = GAIN if rel[k] else GREY_C
        d = Circle(radius=0.17, stroke_color=col, stroke_width=2, fill_color=col, fill_opacity=0.3)
        d.move_to([(k % 12 - 5.5) * 0.62, -0.9 - (k // 12) * 0.75, 0])
        people.add(d)
        if not show_outcomes:
            continue
        if rel[k]:
            m = label(r"$\times$" if out[k] else r"$\checkmark$", font_size=20, color=COST if out[k] else GAIN)
        else:
            m = label(r"?", font_size=20, color=GREY_B)
        marks.add(m.move_to(d))
    bench.next_to(people, UP, buff=0.6)
    return VGroup(bench, people, marks), rel, out


class Hook(VoiceoverScene):
    def construct(self):
        self.story()
        self.court()
        self.question()
        self.title()

    def story(self):
        cards = VGroup(
            history_card(r"every day", r"a judge's decision", r"for each person arrested, \ a judge decides whether "
                         r"they wait for trial at home or in jail, \ guessing who would not come back to court",
                         color=JUDGE, width=11.2, font_size=21, pic="gavel"),
            history_card(r"2008--13", r"New York City, \ 758,027 cases", r"economists train boosted decision trees on "
                         r"the same records the judges saw, \ and predict who will fail to appear", color=ALGO,
                         width=11.2, font_size=21, pic="robot_head"),
            history_card(r"a quarter", r"less crime, \ or two fifths fewer jailed", r"releasing in the algorithm's "
                         r"order: \ up to 25\% less crime with the same number jailed, \ or up to 42\% fewer jailed "
                         r"with no more crime", color=GAIN, width=11.2, font_size=21, pic="scales"),
        ).arrange(DOWN, buff=0.35).move_to(UP * 0.3)
        tag = published_tag(r"Kleinberg, \ Lakkaraju, \ Leskovec, \ Ludwig and Mullainathan, \ Quarterly Journal of "
                            r"Economics 133(1) (2018)", corner=DL, font_size=12)
        with self.voiceover(
            "Every day, in courts across the United States, a judge looks at a person who has just been arrested "
            "and decides whether they will wait for their trial at home or in jail. The law asks the judge, in "
            "effect, to guess: will this person come back to court? <bookmark mark='a'/> Jon Kleinberg, Himabindu "
            "Lakkaraju, Jure Leskovec, Jens Ludwig and Sendhil Mullainathan took seven hundred and fifty-eight "
            "thousand such decisions in New York City, from 2008 to 2013, and trained an algorithm on the same "
            "records the judges had seen, to predict who would fail to appear. <bookmark mark='b'/> Releasing "
            "people in the order of its predictions, they estimated, could cut crime by up to a quarter with the "
            "same number jailed, or jail up to two fifths fewer people with no more crime."
        ) as vo:
            self.play(FadeIn(cards[0], shift=UP * 0.1), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(cards[1], shift=UP * 0.1))
            vo.wait_until("b")
            self.play(FadeIn(cards[2], shift=UP * 0.1))
        self.clear_scene()

    def court(self):
        g, rel, out = courtroom()
        bench, people, marks = g
        head = label(r"the Island's bail court", font_size=26, color=E.ACCENT).to_edge(UP, buff=0.4)
        rel_marks = VGroup(*[m for m, r in zip(marks, rel) if r])
        det_marks = VGroup(*[m for m, r in zip(marks, rel) if not r])
        note1 = label(r"released: \ we see whether they came back", font_size=21, color=GAIN)
        note2 = label(r"detained: \ we never see what they would have done", font_size=21, color=GREY_B)
        VGroup(note1, note2).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN, buff=0.5)
        tag = island_tag(r"the Island: \ an illustration", corner=DR, font_size=12)
        with self.voiceover(
            "That sounds like a triumph of prediction, and in part it is. But look at what the data contain. "
            "<bookmark mark='a'/> The Island's bail court sees a line of defendants. The judge releases most of "
            "them. <bookmark mark='b'/> For the released, we later see whether they came back to court: a tick, or "
            "a cross. <bookmark mark='c'/> For the detained, we see nothing. What they would have done is never "
            "recorded, and the judge may have detained them for reasons the records do not show. Any algorithm is "
            "trained, and judged, on the people the judges let go. The hard part is not the prediction. It is "
            "knowing what would have happened."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(bench), FadeIn(people))
            vo.wait_until("a")
            self.play(*[people[k].animate.shift(DOWN * 0.15) for k in range(len(people)) if rel[k]], run_time=1.0)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in rel_marks], lag_ratio=0.08), FadeIn(note1))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(m) for m in det_marks], lag_ratio=0.1), FadeIn(note2))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "The question: what does machine learning change in how economics is done? <bookmark mark='a'/> When "
            "is a decision a prediction problem, and when a causal one? <bookmark mark='b'/> How can an algorithm be "
            "judged on outcomes the decision itself hid? <bookmark mark='c'/> Can machine learning estimate causal "
            "effects without fooling us? <bookmark mark='d'/> Can it solve our models, play in our markets, or "
            "stand in for the people we study? <bookmark mark='e'/> And what does it owe to fairness?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.neural_net(2.6), B.arrow(), D.scales(2.4), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"what does machine learning change in economics?", E.ACCENT),
                B.Panel(B.row(B.named(D.umbrella(2.0), r"will it rain?", ALGO, 48), label(r"or", font_size=70), B.named(D.storm(2.0), r"can I stop it?", CAUSE, 48), buff=1.2), r"when is it prediction, and when is it cause?", CAUSE),
                B.Panel(B.row(D.gavel(1.9), B.pic("eye_crossed", 2.0), D.person(2.0), buff=0.9), r"how to judge it on what the decision hid?", JUDGE),
                B.Panel(B.row(D.neural_net(2.2), B.arrow(), B.named(B.pic("chain_break", 1.6), r"an effect?", CAUSE, 48), buff=1.0), r"can it estimate causes without fooling us?", CAUSE),
                B.Panel(B.row(*[B.named(m, t, NET, 42) for m, t in ((MathTex(r"V(k)", font_size=100, color=NET), r"solve?"), (D.price_tag("$", 1.7), r"trade?"), (B.pic("robot_head", 1.7), r"stand in for us?"))], buff=1.6), r"can it solve, trade, or stand in for people?", NET),
                B.Panel(B.row(B.people(3, GROUPA, 1.2), D.scales(2.6), B.people(3, GROUPB, 1.2), buff=0.8), r"and what does it owe to fairness?", GROUPB),
            ])
        self.clear_scene()

    def title(self):
        g, _, _ = courtroom(show_outcomes=False)
        g = g[:2].scale(0.5)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 64 \ $\cdot$ \ Machines that Learn", font_size=34, color=E.ACCENT)
        VGroup(g, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part sixty-four: machines that learn."):
            self.play(FadeIn(g), run_time=1.4)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
