from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, bar_chart, box, fmt,
                                  load, mono)


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): can a machine beat the dataflow limit by predicting values,
    and can speculation be made safe, and at what cost?"""

    def construct(self):
        self.card()
        self.way_in()
        self.values()
        self.verdict_vp()
        self.secure()
        self.now()

    def way_in(self):
        with self.voiceover(
            "You ring your gran and ask how she is. You know what she'll say. Mustn't grumble. <bookmark "
            "mark='a'/> You could have your next question ready before she's opened her mouth. <bookmark "
            "mark='b'/> It works nearly every time. Then one day she says something else, and you've just asked a "
            "very silly question. <bookmark mark='c'/> Loads from memory often give the same old answer too. "
            "Would you dare to reply before you've heard it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.1), D.desk_phone(2.2), B.pic('speech', 1.8), D.person(2.1, '#FF9F45'), buff=0.5), r"how are you, gran?"),
                B.Panel(B.row(D.person(2.2), B.pic('speech', 1.8), B.pic('clock', 1.9), buff=0.7), r"reply before she's answered"),
                B.Panel(B.row(D.person(2.1, '#FF9F45'), B.say_(r'?!', '#FF7A7A', 150), D.person(2.1), buff=0.8), r"one day, a different answer"),
                B.Panel(B.row(pix.mono('lw', '#5AC8FA', 110), B.arrow(), B.say_(r'42?', '#FFD166', 150), buff=0.8), r"guess the answer, and run on?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ past the dataflow limit, \ safely", r"Can a machine guess values, \ and can guessing be made safe?", lit=(1996, 2014, 2019), extra=((1996, r"Lipasti: \ value prediction"), (2014, r"Perais and Seznec"),
                                   (2019, r"STT, \ NDA")), part=PART, said="Chapter fifteen. Frontier: past the dataflow limit, safely.")

    # ------------------------------------------------------------------
    def values(self):
        self.ask(r"Guess a load's value before memory answers, \\ and run ahead on the guess. Allowed?", [r"no",
                 r"yes, if it's checked and undone when wrong"], 1,
                 say="Could a core guess the value a load will return, and run ahead on the guess?",
                 reveal="Yes, as long as every guess is checked, and undone when wrong. That's value prediction.")
        d = load("frontier")
        head = label(r"Value prediction: \ guess what a load will return", font_size=34).to_edge(UP, buff=0.3)
        idea = VGroup(
            label(r"the critical path runs through loads: \ \texttt{lw t1} \ $\to$ \ \texttt{bne}", font_size=24,
                  color=GREY_A),
            label(r"guess the value, \ start the users now, \ check when the load arrives", font_size=24, color=HEAD),
            label(r"(Lipasti, \ Wilkerson and Shen, \ 1996: \ many loads return the same value as last time)",
                  font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.18).next_to(head, DOWN, buff=0.35)
        th = d["thresholds"]
        base = d["vp"]["8/256"]["base"]
        oracle = d["vp"]["8/256"]["oracle"]
        keys = ["1", "2", "4", "8", "15"]
        ax = Axes(x_range=[0, 5, 1], y_range=[2.6, 4.2, 0.4], x_length=7.0, y_length=3.0, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(LEFT * 2.0 + DOWN * 1.6)
        ax.y_axis.add_numbers([2.6, 3.0, 3.4, 3.8], font_size=16, num_decimal_places=1)
        xt = VGroup(*[label(k, font_size=18, color=GREY_B).next_to(ax.c2p(i + 0.5, 2.6), DOWN, buff=0.12)
                      for i, k in enumerate(keys)])
        xl = note(r"confidence needed before guessing \ (correct in a row)", font_size=18).next_to(xt, DOWN, buff=0.1)
        bl = DashedLine(ax.c2p(0, base), ax.c2p(5, base), color=GREY_B, stroke_width=2)
        blt = label(rf"no prediction: \ {base:.2f}", font_size=18, color=GREY_B).next_to(bl, RIGHT, buff=0.1)
        ol = DashedLine(ax.c2p(0, oracle), ax.c2p(5, oracle), color=YES, stroke_width=2)
        olt = label(rf"every load guessed right: \ {oracle:.2f}", font_size=18, color=YES).next_to(ol, RIGHT, buff=0.1)
        pts = VGroup(*[Dot(ax.c2p(i + 0.5, th[k]["ipc"]), radius=0.08, color=NO) for i, k in enumerate(keys)])
        curve = VMobject(color=NO, stroke_width=3).set_points_as_corners([p.get_center() for p in pts])
        acc = VGroup(*[label(rf"{100 * th[k]['correct'] / th[k]['predicted']:.0f}\%", font_size=16, color=NO).next_to(
            pts[i], DOWN, buff=0.1) for i, k in enumerate(keys)])
        side = note("trace oracle: 8 starts/cycle; start distance 256; modeled control barriers \\\\ per-load stride predictions; red: IPC and conditional accuracy", font_size=17).next_to(ax, UP, buff=0.12).align_to(
            ax, LEFT)
        with self.voiceover(
            
            "The longest chain runs through loads. You can't beat it by waiting. So guess what the load will "
            "bring, and carry on. <bookmark mark='a'/> Later the real number arrives. If you were right, you've "
            "won time. If not, undo it. That's how you can beat the limit from chapter one: you've changed the "
            "rules. <bookmark mark='b'/> Our guesser watches each load for a pattern, such as always four more "
            "than last time, and only speaks up when it's been right often enough. This is again the ideal "
            "scheduler, not a working core. <bookmark mark='c'/> Without guessing: about three point three four "
            "instructions per cycle. If every guess were right: three point nine eight. <bookmark mark='d'/> And "
            "our real guesser? Slower than not guessing at all. It covers only some of the loads, and its "
            "mistakes cost more than it gains."
        ) as vo:
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(i) for i in idea], lag_ratio=0.4))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Create(ax), FadeIn(xt), FadeIn(xl), FadeIn(side))
            vo.wait_until("c")
            self.play(Create(bl), FadeIn(blt), Create(ol), FadeIn(olt))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(p, scale=1.5) for p in pts], lag_ratio=0.2), Create(curve), FadeIn(acc))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def verdict_vp(self):
        with self.voiceover(
            
            "Being right often isn't enough. <bookmark mark='a'/> It matters which loads you guess, how early the "
            "guess comes, how much work is waiting for it, and what a mistake costs. <bookmark mark='b'/> Arthur "
            "Perais and André Seznec looked into this in 2014. They guess only when they're very sure. Our toy is "
            "not their design. <bookmark mark='c'/> In our study, perfect guesses would make this program about "
            "nineteen percent faster, and our simple guesser makes it slower. <bookmark mark='d'/> So the open "
            "question is a practical one. Which programs have numbers worth guessing, on a core that really has "
            "to pay for its mistakes?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.box(r"load", INF, 60), B.arrow(), label(r"$42\,?$", font_size=130, color=HEAD), buff=0.8), r"guess the value itself: does it pay?", HEAD),
                B.Panel(B.row(*[B.named(B.pic(n, 1.8), t, HEAD, 46) for n, t in (("gauge_face", r"how often"), ("clock", r"how early"), ("repeat", r"cost of a miss"))], buff=1.1), r"accuracy alone does not decide it", HEAD),
                B.Panel(B.row(B.pic("clipboard", 2.4), pix.box(r"guess only when sure", GREY_A, 58), buff=0.9), r"Perais and Seznec, 2014: one design of many", GREY_A),
                B.Panel(B.bars([(1.0, r"1", r"no guess", GREY_B), (1.19, r"1.19", r"perfect guesses", YES)], 2.2, 2.0), r"our study: at best, 19\% faster", NO),
                B.Panel(B.row(D.magnifier(1.0), label("?", font_size=170, color=YES), buff=0.9), r"which programs have values worth guessing?", YES),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def secure(self):
        d = load("frontier")["secure"]
        sp = load("spectre")["mitigations"]
        head = label(r"Can speculation be made safe?", font_size=36).to_edge(UP, buff=0.35)
        rule = VGroup(
            label(r"a rule for our core \ (in the spirit of STT and NDA, \ 2019):", font_size=24, color=GREY_A),
            label(r"a load that completes in the shadow of an unresolved branch \\ keeps its value to itself until "
                  r"every older branch has executed", font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.18).next_to(head, DOWN, buff=0.4)
        res = VGroup(
            label(r"supplied Spectre gadget: \ " + (r"no fast tested nonzero line" if all(
                x == 1 for x in sp["secure"]["output"]) else r"decoder still distinguishes a value"), font_size=26, color=YES),
            label(rf"chapter 1: \ IPC {d['plain_ipc']:.3f} \ $\to$ \ {d['secure_ipc']:.3f}: \ "
                  rf"{100 * d['cost']:.1f}\% slower", font_size=26, color=COST),
            label("other data sources and channels still need analysis; \\ no general proof here", font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.3).move_to(DOWN * 0.8)
        with self.voiceover(
            
            "Can you guess, and still keep a secret? Here's one rule to try. A load that finishes while an older "
            "branch is still open must keep its number to itself. <bookmark mark='a'/> So nobody can use that "
            "number to touch another line. It's in the spirit of two published defences, but much simpler. "
            "<bookmark mark='b'/> We ran our attack again. PEBBLE doesn't come out any more. <bookmark mark='c'/> "
            "And the price? On this chapter of the Job, about three and a half percent more cycles. <bookmark "
            "mark='d'/> But it only closes one door. Secrets could already be in a register, or leak in some "
            "other way. Before you say that something's safe, you have to say against whom."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(rule))
            vo.wait_until("a")
            for mk, r in zip("bcd", res):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def now(self):
        with self.voiceover(
            
            "People are working hard on this. <bookmark mark='a'/> In 2023 a group published ProSpeCT: a model of "
            "a processor, a proof that certain programs keep their secrets on it, and a working prototype. "
            "<bookmark mark='b'/> Dolma, in 2021, covers more ways to leak, and measures what that costs. A proof "
            "says much more than our one attack that failed. <bookmark mark='c'/> But read the small print. What "
            "can the attacker see? What counts as a secret? If two papers answer differently, you can't compare "
            "their prices. <bookmark mark='d'/> The same goes for our twenty-four hundred instructions per cycle. "
            "That was an answer under certain rules. It was never a promise about a chip."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.chip(2.2), B.pic("lock", 2.2), label("?", font_size=170, color=HEAD), buff=0.8), r"can speculation be made safe?", HEAD),
                B.Panel(B.row(B.pic("seal", 2.2), D.chip(2.0, YES), buff=1.1), r"ProSpeCT, 2023: a proof, and a prototype", YES),
                B.Panel(B.row(pix.box(r"attacker", NO, 60), VGroup(a := B.arrow(1.8), pix.cross(0.7).move_to(a)), pix.box(r"secret", COST, 60), D.price_tag(r"?", 1.5, HEAD), buff=0.6), r"Dolma, 2021: hide it, at a measured price", COST),
                B.Panel(B.row(*[B.named(B.pic(n, 1.7), t, NO, 46) for n, t in (("pagetable", r"cache"), ("dice", r"predictors"), ("thermometer", r"power"))], buff=1.3), r"compare like with like: many channels leak", NO),
                B.Panel(B.row(B.named(B.say_("2400", GREY_B, 150), r"with an oracle", GREY_A, 48), label(r"$\neq$", font_size=140, color=NO), D.chip(2.0), buff=1.0), r"and the oracle was never a chip to build", HEAD),
            ])
        self.clear_scene()
