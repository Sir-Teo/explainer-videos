from __future__ import annotations

import numpy as np

from explainer import storyboard as SB
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono


class Confluence(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.graph_small()
        self.diamond()

    def way_in(self):
        with self.voiceover(
            "Put on your shoes, and then your socks. Order matters. <bookmark mark='a'/> Now add up a long bill. "
            "I start at the top, and you start at the bottom. <bookmark mark='b'/> We do different sums all the "
            "way, and get the same total. <bookmark mark='c'/> When a program is worked out step by step, and "
            "there are many steps to choose from, which kind of job is it?"
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(D.sneaker(3.0), r"shoes first, then socks?"),
                SB.Panel(SB.row(SB.people(1, color='#5AC8FA'), pix.over(*[pix.cells(('',), side=0.6) for _ in range(4)]), SB.people(1, color='#FFD166'), buff=0.9), r"one from the top, one from below"),
                SB.Panel(SB.row(SB.say_(r'38', '#5AC8FA', 150), SB.say_(r'='), SB.say_(r'38', '#FFD166', 150), buff=0.6), r"the same total"),
                SB.Panel(picture("two_paths > ?"), r"does the order matter here?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Church--Rosser, \ and de Bruijn", r"Can two orders give two answers?", lit=(1936,), extra=((1936, r"Church and Rosser; \ Turing"),), part=PART, said="Chapter six. Church Rosser, and de Bruijn.")

    def graph_small(self):
        c = load("confluence")["small"]
        head = label(r"Every way to reduce one term", font_size=34).to_edge(UP, buff=0.3)
        pos = [(0, 2.3), (-3.0, 0.9), (3.0, 0.9), (-4.4, -0.6), (-1.6, -0.6), (0, -2.1)]
        nodes = []
        for (x, y), s in zip(pos, c["nodes"]):
            t = mono(s.replace("\\", "λ"), 17, YES if s == c["nodes"][c["normal"][0]] else CODE)
            r = SurroundingRectangle(t, buff=0.12, corner_radius=0.08, color=GREY_D, stroke_width=1.2)
            nodes.append(VGroup(r, t).move_to([x, y, 0]))
        edges = VGroup(*[Arrow(nodes[i][0].get_bottom(), nodes[j][0].get_top(), buff=0.05, color=GREY_B,
                               stroke_width=2, tip_length=0.13) for i, j in c["edges"]])
        cap = VGroup(
            label(rf"{len(c['nodes'])} terms, \ {len(c['edges'])} single steps, \ computed by our reducer",
                  font_size=20, color=GREY_A),
            label("this finite graph: every maximal reduction reaches the same normal form", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            (
            
            "Here's one small term, and every way there is to work it out. <bookmark mark='a'/> A doubling "
            "function is handed the identity applied to z. You can start outside or inside. Start outside, and "
            "you copy the unfinished work, so you have to do it twice. Start inside, and you do it once. "
            "<bookmark mark='b'/> Six terms, seven steps between them, and every road ends in the same place: z "
            "z. That's only one example, of course. And some terms have roads that never end."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(nodes[0]))
            vo.wait_until("a")
            shown, anims = {0}, []
            for k, (i, j) in enumerate(c["edges"]):
                grp = [GrowArrow(edges[k])]
                if j not in shown:
                    shown.add(j)
                    grp.append(FadeIn(nodes[j]))
                anims.append(AnimationGroup(*grp))
            self.play(LaggedStart(*anims, lag_ratio=0.4), run_time=5)
            vo.wait_until("b")
            self.play(FadeIn(cap), nodes[5][0].animate.set_stroke(YES, 3))
        self.wait(0.3)
        self.clear_scene()

    def diamond(self):
        self.ask(r"Two reduction orders both reach normal forms. \\ Can the normal forms differ?", [r"yes", r"no"], 1,
                 say="Two different reduction orders both reach a normal form. Can they reach different ones?",
                 reveal="No. Church and Rosser proved normal forms are unique.")
        head = label(r"The Church--Rosser theorem \ (1936)", font_size=34).to_edge(UP, buff=0.3)
        M = MathTex("M", font_size=40).move_to(UP * 1.6)
        A = MathTex("N_1", font_size=40).move_to(LEFT * 2 + UP * 0.0)
        B = MathTex("N_2", font_size=40).move_to(RIGHT * 2 + UP * 0.0)
        P = MathTex("P", font_size=40, color=YES).move_to(DOWN * 1.6)
        arr = VGroup(Arrow(M.get_bottom(), A.get_top(), buff=0.15, color=GREY_B),
                     Arrow(M.get_bottom(), B.get_top(), buff=0.15, color=GREY_B))
        da = VGroup(DashedLine(A.get_bottom(), P.get_top(), buff=0.15, color=YES),
                    DashedLine(B.get_bottom(), P.get_top(), buff=0.15, color=YES))
        stars = VGroup(MathTex("*", font_size=26).next_to(arr[0].get_center(), LEFT, buff=0.1),
                       MathTex("*", font_size=26).next_to(arr[1].get_center(), RIGHT, buff=0.1))
        thm = label(r"if $M$ reduces to $N_1$ and to $N_2$, \ some $P$ is reachable from both", font_size=23,
                    color=HEAD).next_to(head, DOWN, buff=0.3)
        side = VGroup(
            label("a full $\\beta$-normal form, if it exists, is unique up to $\\alpha$-equivalence", font_size=22, color=YES),
            label("confluence does not imply termination; weak-head stopping is a different criterion", font_size=22,
                  color=YES),
            label(r"the proof: \ one step does not form a diamond \ (a copied redex needs two steps);", font_size=19,
                  color=GREY_A),
            label(r"\textit{parallel} reduction, \ every chosen redex at once, \ does \ (Tait, \ Martin-L\"of)",
                  font_size=19, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=0.4).shift(DOWN * 1.2)
        diamond = VGroup(M, A, B, P, arr, da, stars).shift(LEFT * 3.2)
        with self.voiceover(
            (
            
            "In 1936 Alonzo Church and Barkley Rosser proved that this always works. <bookmark mark='a'/> Suppose "
            "you went one way and I went another. However far we've gone, there's a place we can both still get "
            "to. That's the diamond. Each side of it may be many steps long. <bookmark mark='b'/> So if there is "
            "a final answer, there's only one, apart from the names inside. A language with printing, or with "
            "memory that changes, can't promise that. <bookmark mark='c'/> Proving it is harder than it looks, "
            "because one step can copy work, and then the other side needs two steps to catch up. The trick is to "
            "let several steps happen at once, and count that as one."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(thm))
            vo.wait_until("a")
            self.play(FadeIn(M), GrowArrow(arr[0]), GrowArrow(arr[1]), FadeIn(A), FadeIn(B), FadeIn(stars))
            self.play(Create(da), FadeIn(P))
            vo.wait_until("b")
            self.play(FadeIn(side[:2]))
            vo.wait_until("c")
            self.play(FadeIn(side[2:]))
        self.wait(0.3)
        self.clear_scene()
