from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load)


class Approx(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.gap()
        self.maxsat()
        self.table()

    def way_in(self):
        with self.voiceover(
            "A van has a hundred stops to make, and the very shortest route is too hard to find. Nobody minds, "
            "though, if it's one per cent too long. <bookmark mark='a'/> So you settle for nearly right. Surely "
            "that's easy. <bookmark mark='b'/> For some jobs it is. For others, even getting close is as hard as "
            "getting it perfect. <bookmark mark='c'/> Where does close enough stop being easy?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.van(2.8),B.pic("map_dots",2.6),buff=0.8), r"a hundred stops"),
                B.Panel(B.row(B.say_(r"100","#4ADE80",130),B.say_(r"or","#9CA3AF",80),B.say_(r"101?","#FFD166",130),buff=0.8), r"nearly right will do"),
                B.Panel(picture("target + barrier"), r"sometimes you can't get near"),
                B.Panel(picture("target > ?"), r"how close is easy?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Hardness of approximation", r"Why can't some approximations be improved?", lit=(1991, 2001), extra=((1991, r"Feige--Goldwasser--Lov\'asz--Safra--Szegedy"),
                                                     (2001, r"H\aa stad")), part=PART, said="Chapter nine. Hardness of approximation.")

    def gap(self):
        head = label(r"A PCP is a gap", font_size=34).to_edge(UP, buff=0.35)
        bar = Rectangle(width=10, height=0.5, stroke_color=GREY_B).next_to(head, DOWN, buff=1.0)
        yes = Rectangle(width=0.6, height=0.5, stroke_width=0, fill_color=YES, fill_opacity=0.8).align_to(bar, RIGHT
                                                                                                          ).align_to(
            bar, UP)
        no = Rectangle(width=5.0, height=0.5, stroke_width=0, fill_color=NO, fill_opacity=0.8).align_to(bar, LEFT
                                                                                                       ).align_to(
            bar, UP)
        lab = VGroup(label(r"fraction of clauses satisfiable", font_size=19, color=GREY_A).next_to(bar, UP, buff=0.12),
                     label(r"satisfiable: \ 100\%", font_size=19, color=YES).next_to(yes, DOWN, buff=0.12),
                     label(r"unsatisfiable: \ at most $1 - \varepsilon$", font_size=19, color=NO).next_to(no, DOWN,
                                                                                                    buff=0.12))
        lines = VGroup(
            label(r"read the verifier's tests as clauses: \ a proof is an assignment", font_size=22, color=WHITE),
            label(r"true statement: \ some assignment satisfies \textbf{all} of them", font_size=22, color=YES),
            label(r"false statement: \ every assignment fails a \textbf{constant fraction}", font_size=22, color=NO),
            label(r"so telling ``all'' from ``at most $1 - \varepsilon$'' is NP-hard: \ approximating within "
                  r"$1 - \varepsilon$ is too", font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.3).next_to(lab, DOWN, buff=0.6)
        with self.voiceover(
            
            "Here's why such proofs matter for getting close. <bookmark mark='a'/> Turn each possible glance into "
            "one small rule, with the bits of the proof as unknowns. <bookmark mark='b'/> If the claim is true, "
            "some proof satisfies every rule. <bookmark mark='c'/> If it's false, every proof breaks a fixed "
            "share of them. There's nothing in between. <bookmark mark='d'/> So if you could get close enough to "
            "the best score, you'd see which side you're on, and you'd have solved an NP-hard problem. Getting "
            "close is just as hard as getting it right."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bar), FadeIn(lab[0]))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(yes), FadeIn(lab[1]), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(no), FadeIn(lab[2]), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def maxsat(self):
        self.ask(r"Each clause has three distinct variables. \\ A random assignment satisfies on average...",
                 [r"$1/2$", r"$7/8$", r"all"], 1,
                 say="Every clause has three distinct variables. What fraction does a random assignment satisfy on average?",
                 reveal="Seven eighths. And Hastad proved that beating seven eighths by any constant is NP-hard.")
        m = load("maxsat")
        head = label(r"MAX-3SAT: \ a coin is optimal", font_size=34).to_edge(UP, buff=0.35)
        rows = [[f"{r['ratio']:g}", f"{r['random'] * 100:.1f}\\%", f"{r['walksat'] * 100:.1f}\\%"] for r in m["rows"]]
        tab = grid_table([r"clauses per variable", r"random assignment", r"local search \ (WalkSAT)"], rows,
                         widths=[3.0, 3.0, 3.4], row_h=0.45, font_size=20, mono_cols=(),
                         colors=[[WHITE, HEAD, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        tl = label(r"random 3-SAT, \ $n = 100$, \ 5 formulas per row", font_size=18, color=GREY_A).next_to(
            tab, DOWN, buff=0.12)
        lines = VGroup(
            label(r"a random assignment satisfies each 3-clause with probability $\tfrac78$: \ 87.5\% on average",
                  font_size=21, color=HEAD),
            label(r"H\aa stad \ (2001): \ for every $\varepsilon > 0$, \ beating $\tfrac78 + \varepsilon$ on "
                  r"\textbf{satisfiable} formulas is NP-hard", font_size=21, color=NO),
            label('no deterministic fixed improvement in the worst case unless P = NP', font_size=21, color=WHITE),
            label(r"on random formulas local search does far better: \ worst case and typical case differ",
                  font_size=21, color=YES),
        ).arrange(DOWN, buff=0.22).next_to(tl, DOWN, buff=0.35)
        with self.voiceover(
            
            "Here's the cleanest example. Each rule names three different variables, and you want to satisfy as "
            "many rules as you can. <bookmark mark='a'/> Toss a coin for every variable. Each rule fails only one "
            "time in eight, so you get seven eighths on average. And you can reach that without luck. <bookmark "
            "mark='b'/> On random formulas, these methods do better. But those are easy days. <bookmark "
            "mark='c'/> In the worst case, Håstad proved that getting any fixed bit beyond seven eighths is "
            "NP-hard. <bookmark mark='d'/> So nobody will find a fast method that always beats the coin, unless P "
            "equals NP."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab), FadeIn(tl))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def table(self):
        head = label('Selected approximation bounds', font_size=34).to_edge(UP, buff=0.35)
        rows = [[r"MAX-3SAT", r"$\tfrac78$ \ (random)", r"$\tfrac78 + \varepsilon$", r"H\aa stad \ (2001)"],
                [r"MAX-3LIN", r"$\tfrac12$ \ (random)", r"$\tfrac12 + \varepsilon$", r"H\aa stad \ (2001)"],
                [r"set cover", r"$\ln n$ \ (greedy)", r"$(1 - \varepsilon) \ln n$", r"Feige \ (1998); \ Dinur--Steurer "
                 r"(2014)"],
                [r"clique", r"$n$ \ (trivial)", r"$n^{1 - \varepsilon}$", r"H\aa stad \ (1999); \ Zuckerman \ (2007)"],
                [r"vertex cover", r"2 \ (matching, Part 23)", r"$\sqrt 2 - \varepsilon$", r"Khot, \ Minzer, \ Safra "
                 r"\ (2018)"],
                [r"MAX-CUT", r"0.878 \ (Goemans--Williamson)", r"$\tfrac{16}{17} + \varepsilon$", r"H\aa stad; \ "
                 r"Trevisan et al."]]
        tab = grid_table([r"problem", 'illustrative algorithm / guarantee', r"NP-hard to beat", r"by"], rows,
                         widths=[2.4, 3.6, 2.6, 4.6], row_h=0.5, font_size=19, mono_cols=(),
                         colors=[[WHITE, YES, NO, GREY_A]] * 4 + [[WHITE, YES, HEAD, GREY_A]] * 2)
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        note = label(r"the last two rows have a gap between what we can do and what we can rule out: \ chapter 10",
                     font_size=22, color=HEAD).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Every problem has its own line. <bookmark mark='a'/> For three-variable rules it's seven eighths. "
            "For equations with three unknowns it's one half. That's for systems you can almost solve, since the "
            "ones you can solve completely are easy. <bookmark mark='b'/> To cover a set with as few pieces as "
            "possible, you lose a factor that grows like a logarithm. And for the largest group of mutual "
            "friends, you can hardly get anywhere. <bookmark mark='c'/> For the last two, the best method and the "
            "best proof don't meet yet. There's a gap, and one bold guess would close it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:5]], lag_ratio=0.5), run_time=4.0)
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[5])), FadeIn(VGroup(*tab.cells[6])))
            vo.wait_until("c")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does sum-check reduce at each round?", r"One variable of the claimed sum"),
             (r"What does the PCP theorem give approximation?", r"A gap: some ratios are NP-hard to beat")],
            narration="Checkpoint. What does each round of sum-check remove? And what does the PCP theorem give approximation?",
            answers_narration="One variable of the sum. And a gap: approximating beyond certain ratios is NP-hard.")
