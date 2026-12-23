from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych2.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.unblinded()
        self.balanced()
        self.open_questions()

    def card(self):
        card = chapter_card(14, r"Frontier: \ when the blind cannot be kept", r"What do you do when the subject can "
                            r"tell which group they are in?", lit=(), part=PART, scale=("person", "group"),
                            marr=("what",))
        with self.voiceover(
            "Chapter fourteen. The frontier: when the blind can't be kept."
        ):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def unblinded(self):
        m = archive.MITCHELL_2021.data
        head = heading(r"A double-blind trial in which most people knew")
        drug_wrong, plac_wrong = m["drug_believed_placebo_at_least"], m["placebo_believed_drug_at_least"]

        def arm(n, wrong, color, name):
            cols = [color] * (n - wrong) + [GREY_C] * wrong
            crowd = people_row(n, cols, height=0.4, buff=0.08, per_row=23)
            t = label(name, font_size=28, color=color).next_to(crowd, UP, buff=0.15).align_to(crowd, LEFT)
            w = label(rf"at least {wrong} guessed wrong", font_size=24, color=GREY_B)
            w.next_to(crowd, DOWN, buff=0.12).align_to(crowd, LEFT)
            return VGroup(crowd, t, w)

        a = arm(m["n_drug"], drug_wrong, TREAT, rf"the drug: \ {m['n_drug']} people")
        b = arm(m["n_placebo"], plac_wrong, CTRL, rf"the placebo: \ {m['n_placebo']} people")
        arms = VGroup(a, b).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([-2.3, 0.0, 0])
        key = VGroup(label(r"coloured: \ did not guess wrong", font_size=24, color=WHITE),
                     label(r"grey: \ guessed the other arm", font_size=24, color=GREY_B))
        key.arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(arms, RIGHT, buff=0.5)
        keep_in_frame(key)
        words = VGroup(*[label(t, font_size=40, color=c) for t, c in (
            (r"randomized", P.ACCENT), (r"placebo-controlled", CTRL), (r"double-blind", BLIND))])
        words.arrange(RIGHT, buff=0.9).move_to([0, 0.4, 0])
        q = wrapped_label(r"The drug group improved more. \ How much of that is the drug, and how much is knowing "
                          r"you got it?", 12.4, 30, P.ACCENT).to_edge(DOWN, buff=0.9)
        src = published_tag(archive.MITCHELL_2021.cite + r"; \ the authors' own count, which they call anecdotal")
        with self.voiceover(
            "Everything today leaned on the blind. So here's the open problem: sometimes it can't be kept. "
            "<bookmark mark='a'/> Take a real trial from 2021, of a drug with strong and unmistakable effects, "
            f"given alongside psychotherapy for post-traumatic stress. {m['n']} people, randomized, placebo "
            "controlled, double blind on paper. <bookmark mark='b'/> When the participants were told at the end "
            f"which arm they'd been in, at least {drug_wrong} of the {m['n_drug']} who had the drug had guessed "
            f"wrong. <bookmark mark='c'/> And at least {plac_wrong} of the {m['n_placebo']} on placebo. The "
            "authors reported this themselves, and call the count informal. Even so, it leaves a large majority "
            "who had worked out what they were given. <bookmark mark='d'/> The group on the drug improved more. Now you can "
            "see the difficulty. Expecting to get better is a treatment too. If people can tell what they got, "
            "the trial has randomized two things at once, the drug and the belief, and can't separate them. The "
            "same holds for any talking therapy, where no one can be blind to having had it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            self.play(LaggedStart(*[FadeIn(w_, shift=UP * 0.15) for w_ in words], lag_ratio=0.5), run_time=3.0)
            vo.wait_until("a")
            self.play(words.animate.scale(0.55).next_to(head, DOWN, buff=0.2))
            self.play(FadeIn(a[1]), FadeIn(b[1]))
            vo.wait_until("b")
            self.play(FadeIn(a[0], lag_ratio=0.02), FadeIn(a[2]), FadeIn(key))
            vo.wait_until("c")
            self.play(FadeIn(b[0], lag_ratio=0.02), FadeIn(b[2]))
            vo.wait_until("d")
            self.play(FadeIn(q, shift=UP * 0.15))
        self.clear_scene()

    def balanced(self):
        head = heading(r"One answer: \ randomize the belief as well")
        cell = 2.2
        grid = VGroup()
        labels_top = [r"given the drug", r"given a placebo"]
        labels_left = [r"told: \ drug", r"told: \ placebo"]
        text = [[r"drug + belief", r"belief alone"], [r"drug alone", r"neither"]]
        colors = [[P.ACCENT, CTRL], [TREAT, GREY_C]]
        for i in range(2):
            for j in range(2):
                sq = RoundedRectangle(width=cell * 1.5, height=cell * 0.75, corner_radius=0.12, stroke_color=colors[i][j],
                                      stroke_width=2.5, fill_color=CARD_FILL, fill_opacity=1)
                sq.move_to([(j - 0.5) * cell * 1.6, (0.5 - i) * cell * 0.85, 0])
                grid.add(VGroup(sq, label(text[i][j], font_size=30, color=colors[i][j]).move_to(sq)))
        top = VGroup(*[label(t, font_size=26, color=WHITE).next_to(grid[j], UP, buff=0.2) for j, t in
                       enumerate(labels_top)])
        left = VGroup(*[label(t, font_size=26, color=WHITE).next_to(grid[2 * i], LEFT, buff=0.3) for i, t in
                        enumerate(labels_left)])
        table = VGroup(grid, top, left).move_to([-2.4, 0.25, 0])
        note_ = wrapped_label(r"The balanced placebo design: \ a factorial, as in chapter 8. \ Its price is "
                              r"chapter 10: \ half the people are told something false.", 12.4, 28, GREY_A)
        note_.to_edge(DOWN, buff=0.85)
        others = VGroup(label(r"what trials do in practice:", font_size=26, color=GREY_A),
                        *[wrapped_label(t, 4.3, 27, WHITE) for t in (
                            r"an active placebo, with side effects of its own",
                            r"ask everyone to guess their arm, and report it",
                            r"several doses: \ does more drug do more?")])
        others.arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(table, RIGHT, buff=0.7)
        keep_in_frame(others)
        with self.voiceover(
            "What can a designer do? You have the tools already. <bookmark mark='a'/> If two things are "
            "tangled, cross them. Give the drug or a placebo, and separately, tell people they're getting the "
            "drug or a placebo. Four cells. <bookmark mark='b'/> One cell has the drug without the belief, and "
            "one has the belief without the drug, and the factorial pulls the two effects apart. It's called "
            "the balanced placebo design. <bookmark mark='c'/> And you can see its price at once. Half the "
            "participants are told something false about what's in their bodies, which is the chapter on ethics "
            "meeting the chapter on design head on. <bookmark mark='d'/> So in practice trials use weaker tools: a "
            "placebo with "
            "noticeable effects of its own, a routine question asking everyone to guess their group, a range "
            "of doses. None of them fully solves it. It's an open problem with large consequences, since "
            "several treatments now being tested are ones nobody could mistake for a sugar pill."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(top), FadeIn(left), LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.3),
                      run_time=3.0)
            vo.wait_until("b")
            self.play(Indicate(grid[2], color=TREAT, scale_factor=1.06), Indicate(grid[1], color=CTRL,
                                                                                  scale_factor=1.06))
            vo.wait_until("c")
            self.play(FadeIn(note_, shift=UP * 0.15))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(o, shift=LEFT * 0.15) for o in others], lag_ratio=0.5), run_time=4.0)
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "Three things are open. <bookmark mark='a'/> One. How large is the experimenter's footprint in an "
            "ordinary study? It can be measured now, by hinting at the hypothesis deliberately and seeing how "
            "far behaviour moves. Hardly anyone does. <bookmark mark='b'/> Two. When a blind fails, can the "
            "design still recover the effect? Participants' guesses are rarely even collected, and there's no "
            "agreed way to use them. <bookmark mark='c'/> Three. Does a finding from one kind of people hold "
            "for another? The current answer is to run the same study in many countries at once, and Part 43 "
            "does exactly that. <bookmark mark='d'/> And this part's research problem is the second of those. "
            "Participants can tell which arm they're in. Design a study that an ethics board would pass, and "
            "that separates the treatment from the knowing."
        ) as vo:
            B.storyboard(self, vo, "bcd", [
                B.Panel(B.pair(B.pic("eye"), B.pic("head_ruler"), h=2.6, w=3.6, buff=0.7), r"how big is the experimenter's footprint?"),
                B.Panel(B.pair(B.pic("mask"), B.pic("chain_break"), h=2.6, w=3.6, buff=0.7), r"when the blind fails, what's left?"),
                B.Panel(B.then(B.pair(D.person()), B.pair(B.pic("world"))), r"does it hold for other people?"),
                B.Panel(B.pair(D.tablet(), B.say_(r"$\neq$", "#B79CFF"), B.pic("light_bulb"), h=2.2, w=3.0, buff=0.6), r"your turn: the treatment, or the knowing?"),
            ])
        self.clear_scene()
