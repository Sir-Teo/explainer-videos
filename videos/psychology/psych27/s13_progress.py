from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych27.common import *  # noqa: F403


class Progress(VoiceoverScene):
    def construct(self):
        self.card()
        self.attention()
        self.meta()
        self.what_counts()

    def card(self):
        card = chapter_card(12, r"Attention, \ metacognition and progress", r"What would count as progress?",
                            lit={2007: r"Koch \& Tsuchiya", 2012: r"Fleming \& Dolan", 2022: r"Seth \& Bayne"},
                            part=PART, scale=("mind",), marr=("what",))
        with self.voiceover("Chapter twelve. Attention, metacognition and progress."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def attention(self):
        head = heading(r"Attention is not consciousness")
        grid = VGroup()
        cells = [(r"attended and conscious", r"most of ordinary seeing", SEEN),
                 (r"attended, \ not conscious", r"an invisible stimulus can still draw or use attention", UNSEEN),
                 (r"conscious, \ barely attended", r"the gist of a scene glimpsed while busy elsewhere", GNW),
                 (r"neither", r"the gorilla, \ for half the watchers", LOST)]
        for t, s, c in cells:
            b = RoundedRectangle(corner_radius=0.12, width=5.2, height=1.6, stroke_color=c, stroke_width=2,
                                 fill_color=BLACK, fill_opacity=0.5)
            grid.add(VGroup(b, VGroup(label(t, font_size=23, color=c), wrapped_label(s, 4.8, 19, WHITE)).arrange(
                DOWN, buff=0.15).move_to(b)))
        grid.arrange_in_grid(rows=2, cols=2, buff=0.3).move_to([0, 0.6, 0])
        foot = wrapped_label(r"Koch and Tsuchiya, \ 2007: \ the two can be dissociated both ways, \ so a theory of "
                             r"attention is not yet a theory of consciousness", 12.0, 23, MODEL).to_edge(DOWN,
                                                                                                         buff=0.75)
        tag = published_tag(r"Koch \& Tsuchiya (2007)")
        with self.voiceover(
            "Two neighbouring ideas are often confused with consciousness. The first is attention. "
            "<bookmark mark='a'/> Most of ordinary seeing is attended and conscious. But an invisible stimulus can "
            "still draw attention, or be used by it, as masked cues do. You can be conscious of the gist of a scene "
            "you barely attended to while busy with something else. And the gorilla was neither. "
            "<bookmark mark='b'/> Christof Koch and Naotsugu Tsuchiya argued in 2007 that the two dissociate in both "
            "directions, so a theory of attention, like Part 18's, is not yet a theory of consciousness."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.7), run_time=6)
            vo.wait_until("b")
            self.play(FadeIn(foot))
        self.clear_scene()

    def meta(self):
        tag = published_tag(r"Fleming, \ Weil, \ Nagy, \ Dolan \& Rees (2010); \ Fleming \& Dolan (2012)")
        with self.voiceover(
            "The second neighbour is metacognition. <bookmark mark='a'/> It's how well your confidence tracks your "
            "accuracy, measured by Part 12's meta d prime, and modelled in Part 25 as the balance of evidence. "
            "<bookmark mark='b'/> People differ in it at the same level of accuracy, and in 2010 Stephen Fleming and "
            "colleagues linked those differences to the anterior prefrontal cortex. <bookmark mark='c'/> For "
            "higher-order theories, metacognition is close to what makes a state conscious; for the workspace and "
            "integrated information, it's a separate, later step. <bookmark mark='d'/> Blindsight is the test case: "
            "accurate guesses, with wagers that don't follow them."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("eye"), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"the second neighbour: metacognition"),
                B.Panel(B.pair(B.pic("gauge_face"), B.pic("target"), h=2.6, w=3.6, buff=0.7), r"does confidence track being right?"),
                B.Panel(B.pair(B.pic("two_crowds"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"people differ, at the same accuracy"),
                B.Panel(B.pic("two_paths"), r"part of consciousness, or a later step?"),
                B.Panel(B.row(B.named(B.pair(B.pic("target")), r"right", size=40), B.named(B.pair(B.crossed(D.coin_stack(4, 0.3))), r"no bet", size=40), buff=0.9), r"blindsight: right answers, no confidence"),
            ], tag=tag)
        self.clear_scene()

    def what_counts(self):
        tag = published_tag(r"Seth \& Bayne (2022)")
        with self.voiceover(
            "So what would count as progress? <bookmark mark='a'/> Theories that make risky predictions, agreed in "
            "advance, some of which then fail: chapter nine was a start. <bookmark mark='b'/> Measures that don't "
            "depend on report, like no-report designs and the complexity index. <bookmark mark='c'/> Interventions, "
            "not just correlations: lesions, stimulation, anaesthetics. <bookmark mark='d'/> The same answer from "
            "different methods, laboratories and species. <bookmark mark='e'/> And in the end, a principled way to "
            "judge the hard cases: infants, unresponsive patients, other animals, and machines, the subject of "
            "Part 60."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("steps"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what would count as progress?"),
                B.Panel(B.pair(B.pic("dice"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"risky predictions, agreed in advance"),
                B.Panel(B.pair(B.crossed(B.pic("speech")), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"measures that don't need a report"),
                B.Panel(B.pair(B.pic("lever"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"interventions, not only correlations"),
                B.Panel(B.pair(D.flask(), B.pic("world"), B.pic("repeat"), h=2.2, w=3.0, buff=0.6), r"many methods, labs and species agree"),
                B.Panel(B.pair(B.pic("cradle"), D.bed(2.2), B.pic("bear"), B.pic("robot_head"), h=1.9, w=2.4), r"a fair way to judge the hard cases"),
            ], tag=tag)
        self.clear_scene()
