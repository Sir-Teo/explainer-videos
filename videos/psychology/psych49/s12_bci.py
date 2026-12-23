from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych49.common import *  # noqa: F403


class Bci(VoiceoverScene):
    def construct(self):
        self.card()
        self.history()
        self.bits()
        self.limits()

    def card(self):
        card = chapter_card(11, r"Reading out", r"What can a brain-computer interface decode?", lit=(), part=PART,
                            scale=("cell", "brain"), marr=("how",))
        with self.voiceover("Chapter eleven. Reading out."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def history(self):
        tag = published_tag(r"Willett et al.\ (2023)")
        with self.voiceover(
            "Decoding becomes a device when it runs live. <bookmark mark='a'/> A brain-computer interface records, "
            "decodes and acts, and the person sees the result and adapts. <bookmark mark='b'/> With scalp EEG, "
            "spellers flash letters and detect the brain's response to the one being attended: slow, but needing no "
            "surgery. <bookmark mark='c'/> With electrode arrays in motor cortex, people with paralysis have moved "
            "cursors and robotic arms by intending to move. <bookmark mark='d'/> Recent work decodes attempted "
            "speech from the cortex of a person who can no longer speak, into text, with a language model's help. "
            "<bookmark mark='e'/> Each step is the population vector's idea, grown up: many noisy channels, one "
            "intended movement."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(D.gear())), r"when decoding runs live"),
                B.Panel(B.then(B.pair(B.pic("brain"), h=1.7, w=2.2), B.pair(B.pic("robot_head"), h=1.7, w=2.2), B.pair(B.pic("hand"), B.pic("repeat"), h=1.7, w=2.2)), r"record, decode, act, adapt"),
                B.Panel(B.pair(B.row(*[B.say_(k, c) for k, c in zip("ABC", ("#5B6472", "#FFD166", "#5B6472"))], buff=0.6), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"spellers: slow, but no surgery"),
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(D.robot_arm(2.4))), r"paralysed people moved a robot arm"),
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(B.pic("speech"))), r"and now, attempted speech into text"),
                B.Panel(B.pair(B.row(*[Arrow([0, 0, 0], [1.3 * np.cos(a), 1.3 * np.sin(a), 0], buff=0, color="#5AC8FA") for a in (0.2, 0.7, 1.1, -0.3)], buff=0.15), B.say_(r"$=$", "#48D6C8"), Arrow([0, 0, 0], [2.2, 1.2, 0], buff=0, color="#FFD166", stroke_width=12), h=2.2, w=3.0, buff=0.6), r"many noisy channels, one movement"),
            ], tag=tag)
        self.clear_scene()

    def bits(self):
        d = load("itr")
        head = heading(r"Bits per minute")
        eq = MathTex(r"B = \log_2 N + P\log_2 P + (1-P)\log_2\frac{1-P}{N-1}", font_size=32, color=MODEL)
        eq.move_to([0, 2.2, 0])
        A = axes([0.25, 1.0], [0, 40], x_length=5.0, y_length=2.6, xticks=[0.25, 0.5, 0.75, 1.0], yticks=[0, 20, 40],
                 xfmt=lambda v: f"{100 * v:.0f}\\%", yfmt=lambda v: f"{v:.0f}", xlabel=r"accuracy (4 targets, 3 s each)",
                 ylabel=r"bits per minute", center=[-3.5, -0.4, 0], font_size=12)
        acc = np.asarray(d["acc"])
        c = curve(A.ax, acc, d["curve"], PERSON, stroke_width=4)
        rows = rows_of([
            (r"Wolpaw's formula: \ the information in one selection among $N$ targets, \ made correctly with "
             r"probability $P$, \ errors spread evenly", WHITE),
            (rf"{d['labels'][0].replace('%', r'\%')}: \ {d['bits_per_min'][0]:.0f} bits a minute", SYMP),
            (rf"{d['labels'][1].replace('%', r'\%')}: \ {d['bits_per_min'][1]:.0f}", MODEL),
            (rf"{d['labels'][2].replace('%', r'\%')}: \ {d['bits_per_min'][2]:.0f}; \ typing is a few hundred", PERSON),
            (r"accuracy near chance is worth almost nothing: \ the curve is steep at the top", YOU),
        ], 5.8, 18, 0.32).move_to([3.5, -0.5, 0])
        tag = psyche_tag(r"\texttt{neurodata.wolpaw\_itr}")
        with self.voiceover(
            "How good is a decoder? Engineers count bits. <bookmark mark='a'/> Jonathan Wolpaw's formula gives the "
            "information in one selection among N targets, made correctly with probability P. Divide by the time per "
            "selection. <bookmark mark='b'/> Two targets at ninety percent, four seconds each: about eight bits a "
            "minute. <bookmark mark='c'/> Four targets at eighty percent, three seconds each: about nineteen. "
            "<bookmark mark='d'/> Twenty-six letters at ninety-five percent, one and a half seconds each: about a "
            "hundred and sixty-seven. Typing is a few hundred. <bookmark mark='e'/> Accuracy near chance is worth "
            "almost nothing. The curve is steep at the top, so the last few percent matter most."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(eq), FadeIn(A))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]), Create(c))
            for m, r in zip("bcde", rows[1:]):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def limits(self):
        with self.voiceover(
            "So what can be read out? <bookmark mark='a'/> Intended movements, including the movements of speech. "
            "What a person attends to, among options the system offers. And coarse categories of what's seen or "
            "imagined, from a model trained on that person, with their cooperation. <bookmark mark='b'/> Not thoughts "
            "at large, unbidden, from a stranger. Not much from a model trained on someone else, without long "
            "calibration. And not what a person declines to give: so far, a resisting participant defeats the "
            "decoders. Claims beyond that deserve the audit of chapter fourteen."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(B.say_("?", "#5AC8FA"))), r"so what can be read out?"),
                B.Panel(B.pair(B.pic("hand"), B.pic("speech"), B.pic("eye"), B.pic("shield_check"), h=1.9, w=2.4), r"intended moves, attention: with consent and training"),
                B.Panel(B.pair(B.crossed(B.pic("brain")), B.crossed(D.person(2.4)), B.pic("lock"), h=2.2, w=3.0, buff=0.6), r"not thoughts at large, nor from a stranger"),
            ])
        self.clear_scene()
