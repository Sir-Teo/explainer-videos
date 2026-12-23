from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych44.common import *  # noqa: F403
from videos.psychology.psych44.diagrams import three


class Equivalent(VoiceoverScene):
    def construct(self):
        self.card()
        self.four()
        self.lesson()

    def card(self):
        card = chapter_card(9, r"Equivalent models", r"Can the data choose the direction of the arrows?",
                            lit={1993: r"MacCallum et al."}, part=PART, scale=("person",), marr=("what",))
        with self.voiceover("Chapter nine. Equivalent models."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def four(self):
        d = load("equivalent")
        head = heading(r"Four diagrams, \ one matrix")
        kinds = (("chain", r"X causes M, \ M causes Y"), ("reverse", r"Y causes M, \ M causes X"),
                 ("fork", r"M causes both"), ("collider", r"X and Y both cause M"))
        cols = (MODEL, MODEL, MODEL, AUTH)
        panels = VGroup()
        for (k, txt), c in zip(kinds, cols):
            dg = three(k, color=c).scale(0.95)
            stat = label(rf"$\chi^2 = {d[k]:.1f}$ on 1 df", font_size=22, color=c)
            panels.add(VGroup(dg, wrapped_label(txt, 5.4, 22, GREY_A), stat).arrange(DOWN, buff=0.14))
        panels.arrange_in_grid(2, 2, buff=(1.4, 0.45)).move_to([0, 0.55, 0])
        foot = rows_of([
            (r"the first three imply the same conditional independence, \ X and Y independent given M, \ so they fit "
             r"identically, \ always", MODEL),
            (r"the collider implies something else, \ X and Y independent, \ and these data reject it", AUTH),
        ], 12.4, 20, 0.25).move_to([0, -2.65, 0])
        tag = psyche_tag(rf"\texttt{{sem.markov\_equivalent}}, \ {num(d['n'])} simulated people")
        with self.voiceover(
            "Psyche makes three variables, with X causing M and M causing Y. Now fit four diagrams. "
            "<bookmark mark='a'/> The true chain. <bookmark mark='b'/> The chain reversed: Y causes M, M causes X. "
            "<bookmark mark='c'/> A fork: M causes both. <bookmark mark='d'/> The first three fit identically, "
            "to every decimal. They imply the same thing, that X and Y are independent given M. The data can't "
            "choose among them, ever. <bookmark mark='e'/> Only the collider differs. It says X and Y are independent, "
            "and the data reject it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for m, p in zip("abc", panels[:3]):
                vo.wait_until(m)
                self.play(FadeIn(p))
            vo.wait_until("d")
            self.play(FadeIn(foot[0]))
            vo.wait_until("e")
            self.play(FadeIn(panels[3]), FadeIn(foot[1]))
        self.clear_scene()

    def lesson(self):
        tag = published_tag(r"MacCallum et al. (1993)")
        with self.voiceover(
            "This is general. <bookmark mark='a'/> In 1993 Robert MacCallum and colleagues showed that most "
            "published models had equivalent models, often many, with arrows reversed or replaced by correlations. "
            "<bookmark mark='b'/> In a survey of fifty-three published applications, almost none acknowledged them. "
            "<bookmark mark='c'/> A good fit says the model belongs to a family the data can't tell apart. The arrows "
            "come from design, time order and theory, not from the fit. <bookmark mark='d'/> It's Part 2's lesson "
            "again. A direction is something an experiment tests, not something a correlation matrix announces."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("causal_graph"), B.say_(r"$=$", "#5AC8FA"), B.pic("causal_graph"), B.say_("?", "#5AC8FA"), h=1.9, w=2.4), r"this is general"),
                B.Panel(B.pair(B.say_(r"1993", "#FF7A7A"), B.pic("two_docs"), h=2.6, w=3.6, buff=0.7), r"most published models had equals"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"53", "#4CD98A")), r"papers", size=40), B.crossed(B.pic("speech")), buff=0.9), r"almost none said so"),
                B.Panel(B.pair(B.crossed(B.pic("target")), B.pic("clock"), D.flask(), h=2.2, w=3.0, buff=0.6), r"arrows come from design, not from fit"),
                B.Panel(B.then(B.pair(D.flask()), B.pair(B.pic("causal_graph"))), r"a direction is what an experiment tests"),
            ], tag=tag)
        self.clear_scene()
