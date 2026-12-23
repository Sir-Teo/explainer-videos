from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych49.common import *  # noqa: F403


class Encoding(VoiceoverScene):
    def construct(self):
        self.card()
        self.idea()
        self.ceiling()
        self.maps()

    def card(self):
        card = chapter_card(7, r"Encoding models", r"Can a model predict a voxel it has never seen respond?", lit=(),
                            part=PART, scale=("brain",), marr=("what",))
        with self.voiceover("Chapter seven. Encoding models."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def idea(self):
        tag = published_tag(r"Naselaris et al.\ (2011)")
        with self.voiceover(
            "Encoding models turn the arrow around. <bookmark mark='a'/> Decoding goes from the brain to a label. "
            "Encoding goes from features of the stimulus to each voxel. <bookmark mark='b'/> The features are a "
            "theory: edges and orientations, the meanings of words, or a layer of a neural network. "
            "<bookmark mark='c'/> The weights are fitted with a penalty, ridge regression, on some stimuli, and the "
            "model is judged only on stimuli it has never seen. <bookmark mark='d'/> Thomas Naselaris and colleagues "
            "set out the framework in 2011. A model earns its keep by prediction."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.then(B.pair(D.phone(2.2)), B.pair(B.pic("brain"))), r"turn the arrow around"),
                B.Panel(B.then(B.pair(B.pic("hues"), B.pic("speech"), B.pic("robot_head"), h=1.7, w=2.2), B.pair(B.pic("brain"), h=1.7, w=2.2)), r"from features, to each voxel"),
                B.Panel(B.pair(B.pic("light_bulb"), B.say_(r"$=$", "#4CD98A"), B.pic("two_docs"), h=2.2, w=3.0, buff=0.6), r"the features are the theory"),
                B.Panel(B.pair(B.say_(r"$\hat w$", "#B79CFF"), B.pic("lever"), B.pic("snip"), h=2.2, w=3.0, buff=0.6), r"fitted with a penalty, tested on the unseen"),
                B.Panel(B.pair(B.pic("crystal"), D.trophy(2.0), h=2.6, w=3.6, buff=0.7), r"a model earns its keep by prediction"),
            ], tag=tag)
        self.clear_scene()

    def ceiling(self):
        d = load("encoding")
        head = heading(r"Prediction against the noise ceiling")
        r = np.asarray(d["r"])
        c = np.asarray(d["ceiling"])
        resp = np.asarray(d["responsive"], bool)
        A = axes([0, 1], [-0.2, 1], x_length=4.4, y_length=3.4, xticks=[0, 0.5, 1], yticks=[0, 0.5, 1],
                 xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}", xlabel=r"noise ceiling (repeat reliability)",
                 ylabel=r"prediction $r$ on new stimuli", center=[-3.7, 0.2, 0], font_size=12)
        diag = DashedLine(A.ax.c2p(0, 0), A.ax.c2p(1, 1), color=GREY_B, stroke_width=1.5)
        dots = VGroup(scatter(A.ax, c[resp], r[resp], MODEL, radius=0.035),
                      scatter(A.ax, c[~resp], r[~resp], GREY_B, radius=0.035))
        rows = rows_of([
            (r"300 voxels, \ 40 stimulus features; \ trained on 300 stimuli, \ tested on 60 new ones, \ each shown twice",
             WHITE),
            (r"each voxel's ceiling: \ how well one showing of the test stimuli predicts the other; \ no model can do "
             r"better than the data agree with themselves", GREY_B),
            (rf"for responsive voxels the model reaches a median $r$ of {d['median_r']:.2f}, \ "
             rf"{100 * d['median_fraction']:.0f}\% of their ceiling", MODEL),
            (r"the grey voxels respond to none of the features: \ low ceilings, \ and nothing to predict", YOU),
        ], 6.4, 19, 0.38).move_to([3.2, -0.1, 0])
        tag = psyche_tag(r"\texttt{neurodata.encoding}, \ ridge")
        with self.voiceover(
            "Psyche builds a case where the true features are known. <bookmark mark='a'/> Three hundred voxels, forty "
            "stimulus features, trained on three hundred stimuli and tested on sixty new ones, each shown twice. "
            "<bookmark mark='b'/> Each voxel's noise ceiling is how well one showing of the test stimuli predicts the "
            "other. No model can do better than the data agree with themselves. <bookmark mark='c'/> For responsive "
            "voxels, the model reaches a median correlation of about zero point seven eight, near their ceiling. "
            "<bookmark mark='d'/> The grey voxels respond to none of the features: low ceilings, and nothing to "
            "predict. Real models fall well below their ceilings, and the gap is what the theory is missing."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(diag))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(dots[0]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]), FadeIn(dots[1]))
        self.clear_scene()

    def maps(self):
        tag = published_tag(r"Huth et al.\ (2016)")
        with self.voiceover(
            "Encoding models made a striking map. <bookmark mark='a'/> In 2016 Alexander Huth and colleagues played "
            "hours of stories to a handful of people in the scanner. <bookmark mark='b'/> Each word was described by "
            "its meaning, as a list of numbers, and each voxel got its own weights. <bookmark mark='c'/> The weights "
            "tiled much of cortex with patches tuned to kinds of meaning: people, places, numbers and more, in both "
            "hemispheres. <bookmark mark='d'/> These are maps from a few people, each scanned for hours: precise for "
            "them, and an open question for everyone else. <bookmark mark='e'/> The same method maps Part 23's "
            "language network, and it's how today's language models are compared with brains."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("brain"), B.pic("world"), h=2.6, w=3.6, buff=0.7), r"a striking map"),
                B.Panel(B.pair(D.headset(2.0), D.book(1.8), B.pic("clock"), h=2.2, w=3.0, buff=0.6), r"2016: hours of stories in the scanner"),
                B.Panel(B.then(B.pair(B.say_("word", "#5AC8FA")), B.pair(B.say_(r"$0.3\ \ 1.2\ \ -0.7$", "#4CD98A"))), r"each word becomes a list of numbers"),
                B.Panel(B.pair(B.pic("brain"), B.pic("hues"), h=2.6, w=3.6, buff=0.7), r"patches for people, places, numbers"),
                B.Panel(B.pair(B.people(5, "#FF9F43"), B.say_("?", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"precise for a few; open for everyone else"),
                B.Panel(B.pair(B.pic("robot_head"), B.say_(r"$\sim$", "#48D6C8"), B.pic("brain"), h=2.2, w=3.0, buff=0.6), r"and how language models meet brains"),
            ], tag=tag)
        self.clear_scene()
