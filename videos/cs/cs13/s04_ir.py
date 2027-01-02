from __future__ import annotations

from explainer import storyboard as SB
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import tree
from videos.cs.cs13.common import (CODE, CTRL, DATA, DEMO_POS, FUNC, HEAD, NO, PART, YES, cfg_view, code, load,
                                   mono, region)


DEMO_SRC = ["fn total(a: *int, n: int) -> int {", "    var s: int = 0;", "    var i: int = 0;", "    while i < n {",
            "        if a[i] > 0 { s = s + a[i]; }", "        else { s = s - 1; }", "        i = i + 1;", "    }",
            "    return s;", "}"]


def demo_source(size=15):
    return code(DEMO_SRC, size=size, color=CODE)


class IR(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.three()
        self.control()
        self.blocks()

    def way_in(self):
        with self.voiceover(
            "You ask your grandmother for her soup recipe. She says: make the stock, and do the vegetables the "
            "usual way. <bookmark mark='a'/> She knows what that means. Somebody who has never cooked doesn't. "
            "<bookmark mark='b'/> For them you'd write: fill a pot. Light the stove. Wait until it boils. One "
            "small thing on each line. <bookmark mark='c'/> And now and then: if it's too thick, go back to step "
            "four."
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("speech > ?"), r"do it the usual way"),
                SB.Panel(SB.row(SB.people(1, color='#4CD98A'), SB.pic('bulb', 1.8), SB.people(1), SB.say_(r'?', '#FFFFFF', 130), buff=0.5), r"clear to one, not to the other"),
                SB.Panel(picture("clipboard"), r"one small thing on each line"),
                SB.Panel(SB.row(SB.say_(r'too thick?', '#FFD166', 90), SB.arrow(), SB.say_(r'back to 4', '#5AC8FA', 90), buff=0.5), r"and sometimes, go back"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Three-address code and the control-flow graph", r"What does the middle of a "
                            r"compiler see?", lit=(1970,), extra=((1970, r"Allen: \ control-flow analysis"),), part=PART, said="Chapter three. Three-address code and the control-flow graph.")

    def three(self):
        head = label(r"One operation per line", font_size=36).to_edge(UP, buff=0.3)
        expr = mono("s = s + a[i];", 22, CODE).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=1.0)
        t = tree(("=", ["s", ("+", ["s", ("[ ]", ["a", "i"])])]), dx=0.9, dy=0.85, font_size=22)
        t.next_to(expr, DOWN, buff=0.5).align_to(expr, LEFT).shift(RIGHT * 0.3)
        lines = ["%t8  = %i * 4", "%t9  = %a + %t8", "%t10 = load [%t9]", "%t11 = %s + %t10", "%s   = %t11"]
        notes = [r"scale the index: \ an \texttt{int} is 4 bytes", r"the element's address",
                 r"read memory", r"the addition", r"the assignment"]
        rows = VGroup(*[VGroup(mono(l, 20, YES), label(n, font_size=18, color=GREY_A)).arrange(RIGHT, buff=0.5)
                        for l, n in zip(lines, notes)]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        for r in rows:
            r[1].move_to([r[0].get_left()[0] + 3.0, r[0].get_y(), 0], aligned_edge=LEFT)
        rows.move_to([2.2, 0.3, 0])
        cap = label("arithmetic core: one result and at most two inputs", font_size=22, color=HEAD).to_edge(
            DOWN, buff=1.0)
        cap2 = label(r"\texttt{\%t}: \ temporaries, \ as many as we like \ --- \ registers of an imaginary machine",
                     font_size=20, color=GREY_A).next_to(cap, DOWN, buff=0.2)
        with self.voiceover(
            (
            
            "The IR is made of very small steps. <bookmark mark='a'/> Take s equals s plus a of i. As a tree, it "
            "has an assignment, an addition and a look into an array. <bookmark mark='b'/> Flattened, every step "
            "gets its own line, and every result its own name. Multiply i by four. Add the address of the array. "
            "Load. Add to s. Store the result as s. <bookmark mark='c'/> Most steps look alike: one result, and "
            "up to two inputs. That's called three-address code. Calls, branches and stores have shapes of their "
            "own. <bookmark mark='d'/> The names with a percent sign are make-believe registers. We can have as "
            "many as we like. Fitting them into the machine's real ones is a job for later."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(expr))
            vo.wait_until("a")
            self.play(FadeIn(t))
            vo.wait_until("b")
            for r in rows:
                self.play(FadeIn(r, shift=LEFT * 0.1), run_time=0.7)
            vo.wait_until("c")
            self.play(FadeIn(cap))
            vo.wait_until("d")
            self.play(FadeIn(cap2))
        self.wait(0.3)
        self.clear_scene()

    def control(self):
        d = load("ir")
        src = demo_source().to_edge(LEFT, buff=0.4).shift(UP * 0.6)
        head = label(r"Control becomes jumps", font_size=30).to_corner(UL, buff=0.35)
        cfg = cfg_view(d["func"], DEMO_POS, size=12, at=RIGHT * 3.0 + DOWN * 0.1)
        B = cfg.blocks
        rules = VGroup(
            label(r"\texttt{while c \{ body \}}: \ test at the top, \ jump back from the bottom", font_size=17,
                  color=GREY_A),
            label(r"\texttt{if c \{ \} else \{ \}}: \ two branches that meet again", font_size=17, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(src, DOWN, buff=0.45).align_to(src, LEFT)
        loop_hl = VGroup(B["while1"].box, B["body2"].box, B["then5"].box, B["else7"].box, B["endif6"].box)
        with self.voiceover(
            "Control flow is lowered the same way. Here is a small function, total, which adds up the positive "
            "entries of an array and subtracts one for each other entry. <bookmark mark='a'/> The entry block sets s "
            "and i to zero. The while loop becomes a block that tests i against n and branches either into the "
            "body or out to the exit. <bookmark mark='b'/> The body loads a of i and tests it. The if becomes two "
            "blocks, then and else, which meet again at endif. <bookmark mark='c'/> And endif increments i and "
            "jumps back to the test. Every structured statement turns into labelled blocks and branches between "
            "them. <bookmark mark='d'/> Notice that then and else both load a of i again, as the source said. A "
            "naive translation repeats work. The optimizer will remove some of it, and we will see what it misses."
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            vo.wait_until("a")
            self.play(FadeIn(B["entry"]), FadeIn(B["while1"]), GrowArrow(cfg.edges[("entry", "while1")]),
                      FadeIn(B["endwhile3"]), GrowArrow(cfg.edges[("while1", "endwhile3")]))
            self.play(FadeIn(rules[0]))
            vo.wait_until("b")
            self.play(FadeIn(B["body2"]), GrowArrow(cfg.edges[("while1", "body2")]))
            self.play(FadeIn(B["then5"]), FadeIn(B["else7"]), GrowArrow(cfg.edges[("body2", "then5")]),
                      GrowArrow(cfg.edges[("body2", "else7")]), FadeIn(rules[1]))
            vo.wait_until("c")
            self.play(FadeIn(B["endif6"]), GrowArrow(cfg.edges[("then5", "endif6")]),
                      GrowArrow(cfg.edges[("else7", "endif6")]))
            self.play(Create(cfg.edges[("endif6", "while1")]), run_time=1.5)
            vo.wait_until("d")
            self.play(Indicate(B["body2"].lines[2], color=HEAD), Indicate(B["then5"].lines[2], color=HEAD))
        self.wait(0.3)
        self.clear_scene()

    def blocks(self):
        self.ask(r"A basic block. \\ Where can control enter it?", [r"anywhere", r"only at its first instruction"], 1,
                 say="A basic block is a straight run of code. Where can control enter it?",
                 reveal="Only at the top, and it leaves only at the bottom.")
        d = load("ir")
        p = load("pipeline")
        cfg = cfg_view(d["func"], DEMO_POS, size=12, at=RIGHT * 3.0 + DOWN * 0.1)
        head = label(r"Basic blocks, \ and the graph", font_size=30).to_corner(UL, buff=0.35)
        defs = VGroup(
            label(r"a \textbf{basic block}: \ a straight run of instructions", font_size=20, color=GREY_A),
            label("normal flow: top entry, bottom transfer; traps or nonreturning calls can interrupt", font_size=20, color=GREY_A),
            label(r"a \textbf{leader} starts one: \ the first instruction,", font_size=20, color=GREY_A),
            label(r"every jump target, \ and whatever follows a jump", font_size=20, color=GREY_A),
            label(r"the \textbf{control-flow graph}: \ blocks as nodes,", font_size=20, color=HEAD),
            label(r"possible jumps as edges", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(head, DOWN, buff=0.4).align_to(head, LEFT)
        stats = VGroup(
            label(r"the whole list Job:", font_size=20, color=GREY_B),
            label(rf"{p['ir']} instructions \ in \ {p['blocks']} blocks", font_size=22, color=YES),
            label(r"a loop is a cycle in the graph", font_size=20, color=CTRL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(defs, DOWN, buff=0.5).align_to(defs, LEFT)
        back = cfg.edges[("endif6", "while1")]
        with self.voiceover(
            (
            
            "A straight run of steps is called a basic block. <bookmark mark='a'/> You come in at the top and "
            "leave at the bottom, unless a crash or a call that never returns stops you on the way. A new block "
            "starts at the first instruction, at every place a jump can land, and after every jump. <bookmark "
            "mark='b'/> Draw the blocks as boxes and the jumps as arrows, and you have the control-flow graph. "
            "Frances Allen helped to found the study of these graphs. <bookmark mark='c'/> Here are the numbers "
            "for the whole Job, from our own compiler. <bookmark mark='d'/> And a loop is simply a circle in the "
            "graph. That's where most programs spend their time, so that's where we'll look hardest."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cfg))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r) for r in defs[:4]], lag_ratio=0.4), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(defs[4:]))
            self.play(*[Indicate(e, color=HEAD) for e in cfg.edges.values()], run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(stats[:2]))
            vo.wait_until("d")
            self.play(FadeIn(stats[2]), back.animate.set_color(CTRL))
            self.play(*[B.box.animate.set_stroke(CTRL, 3) for k, B in cfg.blocks.items()
                        if k in ("while1", "body2", "then5", "else7", "endif6")])
        self.wait(0.3)
        self.clear_scene()
