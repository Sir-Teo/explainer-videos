from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych18.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.solid()
        self.rhythm()
        self.machines()

    def card(self):
        card = chapter_card(15, r"Frontier: \ is attention one thing?", r"Is there such a thing as attention at all?",
                            lit={2012: r"Landau \& Fries", 2017: r"Vaswani et al."}, part=PART,
                            scale=("circuit", "mind"), marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: is attention one thing?"):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def solid(self):
        with self.voiceover(
            "Where does the field stand? <bookmark mark='a'/> Solid: attention selects by location, by feature and "
            "by object. The cueing effects, search slopes, the blink and Stroop are among the most reliable results "
            "in psychology, inattentional and change blindness are robust, and attending changes the gain of "
            "neurons in the way normalization predicts. <bookmark mark='b'/> Argued: whether attention is one "
            "mechanism or a family of them that share a word; whether its limits are limits of capacity or choices "
            "about what to spend effort on; what conflict-driven control really is; and how far training or habits "
            "can change any of it. Some researchers have argued that the word attention has outlived its "
            "usefulness, and that we should name the separate mechanisms instead."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.pair(B.pic("eye"), B.pic("brain")), r"where does the field stand?"),
                B.Panel(B.pair(B.pic("shield_check"), B.pic("eye")), r"solid: selection by place, feature and object"),
                B.Panel(B.pair(B.pic("two_paths"), B.pic("speech")), r"argued: one mechanism, or many under one word?"),
            ])
        self.clear_scene()

    def rhythm(self):
        head = heading(r"Does attention flicker?")
        A = axes([0, 1.0], [0, 1], x_length=7.0, y_length=2.4, xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[],
                 xlabel=r"time after a cue, \ s", ylabel=r"detection, \ schematic", center=[0, 1.1, 0], font_size=17)
        ax = A.ax
        t = np.linspace(0, 1, 400)
        c1 = curve(ax, t, 0.55 + 0.25 * np.sin(2 * np.pi * 4 * t), ATT, 4)
        c2 = curve(ax, t, 0.55 - 0.25 * np.sin(2 * np.pi * 4 * t), CUE, 3)
        lg = legend([(ATT, r"one location"), (CUE, r"the other")], font_size=18).next_to(A, RIGHT, buff=0.3)
        keep_in_frame(lg)
        rows = rows_of([
            (r"2012: \ after a flash, \ detection at two places rises and falls, \ out of phase, \ about four times "
             r"a second", WHITE),
            (r"as if attention samples locations in turn, \ rhythmically, \ even when it seems to hold still", ATT),
            (r"the evidence is contested: \ the rhythms are small, \ and the statistics of finding them are delicate",
             BAD),
        ], 12.4, 25, 0.32).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            "One frontier asks whether attention is steady at all. <bookmark mark='a'/> In 2012 Ayelet Landau and "
            "Pascal Fries flashed a cue and then measured detection at two locations at many moments afterwards. "
            "Detection rose and fell about four times a second, and the two places alternated. "
            "<bookmark mark='b'/> It looked as if attention samples locations in turn, rhythmically, even when we "
            "feel it holding still. The curves here are a schematic of that pattern. <bookmark mark='c'/> It is "
            "contested. The rhythms are small, and later analyses argued that some methods for detecting them find "
            "rhythms in noise. Rhythmic sampling is a hypothesis under test, not a result."
        ) as vo:
            self.play(FadeIn(head), FadeIn(A))
            vo.wait_until("a")
            self.play(Create(c1), Create(c2), FadeIn(lg), FadeIn(rows[0]), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
        self.clear_scene()

    def machines(self):
        with self.voiceover(
            "The word attention now has a second home. <bookmark mark='a'/> In 2017 Ashish Vaswani and colleagues "
            "built a language model, the transformer, around an operation they called attention: each word's "
            "representation is updated by a weighted sum of all the others, with weights from a softmax of how well "
            "they match. <bookmark mark='b'/> Like biased competition, the weights are normalized; they share a fixed "
            "budget. <bookmark mark='c'/> Unlike the brain's, nothing is filtered out or lost: every input is "
            "processed in parallel, with no bottleneck and no capacity cost. <bookmark mark='d'/> It is a shared "
            "word and a loose analogy. AI, Built derives the transformer, and Part 60 of this series asks what, if "
            "anything, the two kinds of attention have in common."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"the word has a second home"),
                B.Panel(B.pair(B.say_("word", "#5AC8FA"), B.say_(r"$=$", "#FF7A7A"), B.say_(r"$\sum w_i x_i$", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"2017: each word, a weighted sum of the rest"),
                B.Panel(B.pair(B.donut(0.62, "#FF9F43", says="100\\%"), D.scales(), h=2.6, w=3.6, buff=0.7), r"like ours, a fixed budget"),
                B.Panel(B.pair(B.crossed(B.pic("funnel")), B.pic("robot_head"), h=2.6, w=3.6, buff=0.7), r"unlike ours, nothing is left out"),
                B.Panel(B.pair(B.pic("eye"), B.say_(r"$\approx$", "#FF9F43"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"a shared word, a loose analogy"),
            ])
        self.clear_scene()
