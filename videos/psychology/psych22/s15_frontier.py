from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych22.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.rsa()
        self.language()
        self.machines()
        self.open_questions()

    def card(self):
        card = chapter_card(14, r"Frontier: \ concepts in minds and machines", r"Do machines have concepts like ours, "
                            r"and how would we tell?", lit={2008: r"Kriegeskorte et al.", 2015: r"Lake et al.",
                                                            2024: r"Marjieh et al."},
                            part=PART, scale=("mind", "world"), marr=("what", "how"))
        with self.voiceover("Chapter fourteen. Frontier: concepts in minds and machines."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def rsa(self):
        d = load("ekman")
        assert d["rsa_hue"] > d["rsa_wavelength"] > d["rsa_cones"], "the narration orders the three models"
        head = heading(r"Comparing spaces: \ representational similarity")
        eq = MathTex(r"\rho = \mathrm{Spearman}\big(\{D^{\text{people}}_{ij}\}_{i<j},\ "
                     r"\{D^{\text{model}}_{ij}\}_{i<j}\big)", font_size=36, color=MODEL).move_to([-3.0, 2.2, 0])
        vals = [(r"cone excitations", d["rsa_cones"], GREY_B), (r"wavelength", d["rsa_wavelength"], CAT_B),
                (r"hue angle, \ opponent channels", d["rsa_hue"], MODEL),
                (r"\dots with a fitted blue-yellow weight", float(np.max(d["rsa_hue_weights"])), PROTO)]
        A = axes([0, 1], [0, 4.6], x_length=4.6, y_length=3.4, xticks=[0, 0.5, 1.0], yticks=[],
                 xfmt=lambda v: f"{v:.1f}", xlabel=r"match to Ekman's people, \ $\rho$", center=[-2.0, -0.5, 0],
                 font_size=17)
        bs, names, nums = VGroup(), VGroup(), VGroup()
        for k, (t, v, c) in enumerate(vals):
            y = 3.9 - 1.05 * k
            lo, hi = A.ax.c2p(0, y), A.ax.c2p(v, y)
            bs.add(Rectangle(width=max(hi[0] - lo[0], 1e-3), height=0.42, stroke_width=0, fill_color=c,
                             fill_opacity=0.85).move_to([(lo[0] + hi[0]) / 2, lo[1], 0]))
            names.add(label(t, font_size=17, color=c).next_to(lo, LEFT, buff=0.15))
            nums.add(label(f"{v:.2f}", font_size=18).next_to(hi, RIGHT, buff=0.08))
        rows = rows_of([
            (r"turn any two systems into dissimilarity tables over the same items, \ and correlate them", WHITE),
            (r"Ekman's people against three models of the eye: \ the hue angle of Part 13's opponent channels "
             r"matches best", MODEL),
            (r"wavelength cannot close the circle; \ raw cone signals miss how hue is coded after the cones", CAT_B),
            (r"the same comparison is made between brains, \ people and networks: \ one currency for all three",
             PROTO),
        ], 5.0, 20, 0.3).move_to([4.2, -0.1, 0])
        ptag = psyche_tag(r"\texttt{concepts.rsa}, \ \texttt{hue\_angle\_distances}; \ Ekman via smacof")
        with self.voiceover(
            "How would we tell whether a machine, or a brain area, has concepts like ours? The frontier's main tool "
            "is simple. <bookmark mark='a'/> Turn each system into a table of dissimilarities over the same items, "
            "and correlate the tables. It's called representational similarity analysis. <bookmark mark='b'/> Here "
            "it is on Ekman's colours, against three models of the eye. The hue angle between lights, in the "
            f"opponent channels of Part 13, matches people best, rho {d['rsa_hue']:.2f}, and "
            f"{float(np.max(d['rsa_hue_weights'])):.2f} if we let one weight be fitted. <bookmark mark='c'/> "
            f"Wavelength gets {d['rsa_wavelength']:.2f}: it can't close the circle. Raw cone signals get "
            f"{d['rsa_cones']:.2f}: they miss how hue is coded after the cones. <bookmark mark='d'/> The same "
            "comparison is made between brain areas, people and artificial networks. It gives all three one currency."
        ) as vo:
            self.play(FadeIn(head), Write(eq), FadeIn(ptag))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(A), *[GrowFromEdge(b, LEFT) for b in bs], FadeIn(names), FadeIn(nums), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def language(self):
        head = heading(r"What language knows about perception")
        doms = (("pitch", 0.92), ("colour", 0.89), ("loudness", 0.89), ("consonants", 0.57), ("taste", 0.54),
                ("timbre", 0.42))
        A = axes([0, 7], [0, 1], x_length=5.6, y_length=3.0, xticks=[], yticks=[0, 0.5, 1.0],
                 yfmt=lambda v: f"{v:.1f}", ylabel=r"correlation with people, \ $r$", center=[-3.0, -0.3, 0],
                 font_size=17)
        bs = VGroup(*[bars(A.ax, [k + 1], [v], MODEL if v > 0.8 else CAT_B, 0.7) for k, (_, v) in enumerate(doms)])
        names = VGroup(*[label(t, font_size=14, color=GREY_A).next_to(A.ax.c2p(k + 1, 0), DOWN,
                                                                    buff=0.12 + 0.2 * (k % 2))
                         for k, (t, _) in enumerate(doms)])
        nums = VGroup(*[label(f"{v:.2f}", font_size=16).next_to(A.ax.c2p(k + 1, v), UP, buff=0.05)
                        for k, (_, v) in enumerate(doms)])
        rows = rows_of([
            (r"Marjieh and colleagues, \ 2024: \ GPT models rated the similarity of pairs of stimuli given only as "
             r"text, \ such as Ekman's 14 colours as hex codes", WHITE),
            (r"their ratings tracked people's: \ $r = .89$ for the colours, \ and scaling them recovered the colour "
             r"wheel", MODEL),
            (r"weaker for taste and timbre, \ which language describes less well", CAT_B),
            (r"Firth's idea at scale: \ much of the structure of perception is written into how we talk about it",
             PROTO),
        ], 5.6, 20, 0.3).move_to([3.6, -0.1, 0])
        tag = published_tag(r"Marjieh, \ Sucholutsky, \ van Rijn, \ Jacoby \& Griffiths (2024)")
        with self.voiceover(
            "Now a surprise. <bookmark mark='a'/> In 2024 Raja Marjieh and colleagues asked large language models "
            "to rate the similarity of pairs of stimuli they could not see or hear: given only as text, like "
            "Ekman's fourteen colours written as hex codes. <bookmark mark='b'/> The ratings tracked people's. For "
            "Ekman's colours the correlation was point eight nine, and scaling the model's ratings recovered the "
            "colour wheel. Pitch did as well. <bookmark mark='c'/> It was weaker for taste and timbre, which "
            "language describes less well. <bookmark mark='d'/> That's Firth's idea at scale. Much of the structure "
            "of perception is written into how people talk about it, and a model of text can read it out, without "
            "an eye or an ear."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(A), *[GrowFromEdge(b, DOWN) for b in bs], FadeIn(names), FadeIn(nums), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def machines(self):
        tag = published_tag(r"Lake et al. (2015); \ Peterson et al. (2018); \ Lake \& Baroni (2023)")
        with self.voiceover(
            "Can machines learn concepts the way people do? <bookmark mark='a'/> Brenden Lake, Ruslan Salakhutdinov "
            "and Joshua Tenenbaum gave a program handwritten characters from fifty alphabets, one example each. "
            "Their model inferred how each character had been drawn, stroke by stroke, a structured hypothesis like "
            "the number game's. On one-shot tests it erred on 3.3 percent, people on 4.5. "
            "<bookmark mark='b'/> Joshua Peterson, Joshua Abbott and Thomas Griffiths found that the image features "
            "of deep networks predict human similarity judgements only moderately, and that reweighting the features, "
            "much as ALCOVE's attention does, brings them much closer. <bookmark mark='c'/> And Lake and Marco "
            "Baroni trained a network on many small tasks until it learned to combine new words the way people did, "
            "including the errors people typically make. <bookmark mark='d'/> The old theories of this part keep "
            "coming back as engineering."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), B.pic("cradle"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"can machines learn concepts as we do?"),
                B.Panel(B.row(B.pic("quill"), B.bars([(3.3, r"3.3\%", r"model", "#FF7A7A"), (4.5, r"4.5\%", r"people", "#4CD98A")], width=1.5, buff=1.6, size=48), buff=0.9), r"one example each: errors"),
                B.Panel(B.pair(B.pic("eye"), B.pic("weights"), B.pic("robot_head"), h=2.2, w=3.0, buff=0.6), r"reweight the features, and they match us"),
                B.Panel(B.pair(B.pic("robot_head"), B.say_(r"$\approx$", "#B79CFF"), D.person(2.4), h=2.2, w=3.0, buff=0.6), r"trained on many small tasks, even our errors"),
                B.Panel(B.then(B.pair(D.book(1.8)), B.pair(D.gear())), r"old theories, returning as engineering"),
            ], tag=tag)
        self.clear_scene()

    def open_questions(self):
        tag = published_tag(r"Huth, \ de Heer, \ Griffiths, \ Theunissen \& Gallant (2016)")
        with self.voiceover(
            "Four questions are open. <bookmark mark='a'/> Where are concepts in the brain? Alexander Huth and "
            "colleagues mapped which parts of the cortex respond to which meanings while people listened to stories "
            "for hours. The maps were broad, on both sides of the brain, and much alike from person to person. "
            "<bookmark mark='b'/> Is a concept one thing at all? Prototypes, exemplars and theories may each describe "
            "a different use of concepts: recognising, remembering, explaining. <bookmark mark='c'/> Does a model "
            "that matches our similarity tables share our concepts? Matching a table is not the same as knowing why "
            "the members belong, which was chapter nine's lesson. <bookmark mark='d'/> And grounding: how do "
            "systems trained on text, and children, come to tie their words to the world?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"four open questions"),
                B.Panel(B.pair(B.pic("brain"), B.pic("hues"), B.pic("speaker"), h=2.2, w=3.0, buff=0.6), r"where in the brain? broadly, all over"),
                B.Panel(B.row(B.named(B.pair(B.pic("eye")), r"recognise", size=40), B.named(B.pair(B.pic("clock")), r"remember", size=40), B.named(B.pair(B.pic("speech")), r"explain", size=40), buff=0.9), r"is a concept one thing at all?"),
                B.Panel(B.pair(B.pic("matrix"), B.say_(r"$=$", "#B79CFF"), B.pic("matrix"), B.say_("?", "#B79CFF"), h=1.9, w=2.4), r"same table, same concept?"),
                B.Panel(B.then(B.pair(B.pic("speech")), B.pair(B.pic("world"), B.say_("?", "#FF9F43"))), r"how do words get tied to the world?"),
            ], tag=tag)
        self.clear_scene()
