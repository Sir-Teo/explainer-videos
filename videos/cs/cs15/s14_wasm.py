from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import textwrap

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, grid_table,
                                   load, mono, words)


class Machines(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.wasm()
        self.validate()
        self.prolog()
        self.others()

    def way_in(self):
        with self.voiceover(
            "A courier rings with a parcel from somebody you've never met. Do you let it in? <bookmark mark='a'/> "
            "There's a name on it, but anybody can write a name. <bookmark mark='b'/> You could put it through a "
            "scanner, and open it in a room where nothing can be broken. <bookmark mark='c'/> Every web page you "
            "visit sends you a program from a stranger. What would make it safe to run?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("door > parcel"), r"a parcel from a stranger"),
                B.Panel(B.row(D.parcel(2.2), B.crossed(B.say_(r'from: Anna', '#FFD166', 80)), buff=0.7), r"a name proves nothing"),
                B.Panel(B.row(D.magnifier(2.3), B.arrow(), B.pic('shield_check', 2.2), buff=0.6), r"check it, and lock the room"),
                B.Panel(picture("web_page > code_page"), r"every page sends you a program"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"WebAssembly, \ and other machines", r"What else can a runtime be?", lit=(2017,), extra=((2017, r"WebAssembly"),), part=PART, said="Chapter thirteen. WebAssembly, and other machines.")

    def wasm(self):
        d = load("wasm")
        head = label(r"A stack machine for the web", font_size=34).to_edge(UP, buff=0.3)
        wat = code(d["wat"], size=15, color=CODE).to_edge(LEFT, buff=0.6).shift(DOWN * 0.1)
        b = d["bytes"]
        hexl = [" ".join(f"{x:02x}" for x in b[i:i + 12]) for i in range(0, len(b), 12)]
        hx = VGroup(label(rf"the whole module: \ {d['size']} bytes, \ assembled by hand", font_size=19,
                          color=GREY_B), code(hexl, size=14, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        run = VGroup(label(rf"run by node \ ({d['node']}):", font_size=19, color=GREY_B),
                     mono(f"fact(20n)  =  {d['fact20']}", 18, YES)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        right = VGroup(hx, run).arrange(DOWN, aligned_edge=LEFT, buff=0.5).to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        control=VGroup()
        block=RoundedRectangle(width=2.2,height=1.7,corner_radius=.1,color=DATA).move_to([2,.5,0])
        loop=RoundedRectangle(width=2.2,height=1.7,corner_radius=.1,color=YES).move_to([5,.5,0])
        control.add(block,loop,label('block',font_size=23,color=DATA).next_to(block,UP,buff=.12),
                    label('loop',font_size=23,color=YES).next_to(loop,UP,buff=.12))
        control.add(Arrow(block.get_center()+UP*.2,block.get_bottom()+DOWN*.4,buff=0,color=DATA,tip_length=.13),
                    Arrow(loop.get_bottom()+UP*.2,loop.get_top()-UP*.2,buff=0,color=YES,tip_length=.13))
        control.add(label('exit',font_size=19,color=DATA).next_to(block,DOWN,buff=.45),
                    label('restart at header',font_size=19,color=YES).next_to(loop,DOWN,buff=.45))
        pts = VGroup(
            label(r"a stack machine like ours, \ with types: \ \texttt{i32}, \ \texttt{i64}, \ \texttt{f32}, \ "
                  r"\texttt{f64}", font_size=20, color=GREY_A),
            label('branch to block: exit; branch to loop: restart at the header',
                  font_size=20, color=GREY_A),
            label(r"in every major browser since 2017 \ (Haas et al., \ 2017)", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            (
            
            "Every browser today has a second machine inside, called WebAssembly. <bookmark mark='a'/> It's a "
            "stack machine, much like ours. This is a factorial: push the argument, and multiply the top two. "
            "<bookmark mark='b'/> We put the whole module together by hand, byte by byte, and ran it. Factorial "
            "of twenty comes out right. <bookmark mark='c'/> It has an odd rule about jumps. You can't jump just "
            "anywhere. You can only leave a block, or go back to the start of a loop. That makes the code easy to "
            "check before it runs. When it does run, every access to memory is checked too, and it can only use "
            "what the page hands it."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(wat))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(hx), FadeIn(run))
            vo.wait_until("c")
            self.play(FadeOut(right),FadeIn(control),FadeIn(pts[1:]))
        self.wait(0.3)
        self.clear_scene()

    def validate(self):
        self.ask(r"WebAssembly that would pop an empty stack. \\ When is it caught?", [r"at run time",
                 r"before it runs, by validation"], 1,
                 say="A WebAssembly function that would multiply with only one value on the stack. When is it caught?",
                 reveal="Before it ever runs: validation type-checks the stack.")
        d = load("wasm")
        head = label(r"Validation is type checking", font_size=34).to_edge(UP, buff=0.3)
        bad = code(d["bad_wat"], size=18, color=CODE).next_to(head, DOWN, buff=0.5)
        if bad.width>7.0:bad.scale_to_fit_width(7.0)
        bad.to_edge(LEFT,buff=.65)
        err = VGroup(label(r"node, \ before running a single instruction:", font_size=19, color=GREY_B),
                     code(textwrap.wrap(d["error"], 64), size=15, color=NO)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12).next_to(bad, DOWN, buff=0.45)
        if err.width>12.7:err.scale_to_fit_width(12.7)
        err.set_x(0)
        def typed_cell(text,color):
            r=Rectangle(width=1.0,height=.42,color=color,fill_color=color,fill_opacity=.12)
            return VGroup(r,mono(text,17,color).move_to(r))
        stack=VGroup(
            label('expected before i64.mul',font_size=18,color=YES),
            VGroup(typed_cell('i64',YES),typed_cell('i64',YES)).arrange(RIGHT,buff=.12),
            label('actual operand types',font_size=18,color=NO),
            VGroup(typed_cell('i64',DATA),typed_cell('?',NO)).arrange(RIGHT,buff=.12),
        ).arrange(DOWN,buff=.12).move_to([3.8,bad.get_center()[1],0])
        pts = VGroup(
            label(r"the validator runs each function once, \ on \textit{types} instead of values: \ a stack of "
                  r"\texttt{i32}s and \texttt{i64}s", font_size=20, color=GREY_A),
            label(r"structured control flow means each block's stack shape is known: \ one pass, \ linear time",
                  font_size=20, color=GREY_A),
            label('isolation also needs runtime bounds checks and a host-import policy', font_size=21,
                  color=YES),
            label('Watt (2018): mechanized specification/checker/interpreter; not all browser engines', font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.13).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "This is the scanner at the door. <bookmark mark='a'/> We broke the factorial on purpose. When it "
            "gets to the multiplication, there's only one number on the stack. <bookmark mark='b'/> The browser's "
            "engine refuses to run it at all. This is its real message. <bookmark mark='c'/> It goes through the "
            "code once, and instead of numbers it keeps track of types. That's type checking, for machine code. "
            "<bookmark mark='d'/> In 2018 Conrad Watt wrote out the official rules in a proof assistant. He found "
            "mistakes in them, and they were mended.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(bad), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(err))
            vo.wait_until('c')
            self.play(FadeIn(stack), FadeIn(pts[:2]))
            vo.wait_until('d')
            self.play(FadeIn(pts[2:]))
        self.wait(0.3)
        self.clear_scene()

    def prolog(self):
        d = load("prolog")
        head = label(r"A machine that searches: \ Prolog", font_size=34).to_edge(UP, buff=0.3)
        prog = code(d["program"], size=20, color=CODE).next_to(head, DOWN, buff=0.5)
        q = mono("?- append(X, Y, [1, 2, 3]).", 20, WHITE).next_to(prog, DOWN, buff=0.45)
        ans = VGroup(*[mono(f"X = {a}, Y = {b}".replace("'", ""), 19, YES) for a, b in d["backwards"]]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12).next_to(q, DOWN, buff=0.3)
        st = d["stats"]
        pts = VGroup(
            label(r"a program is a set of facts and rules; \ running it is a search for proofs \ (Colmerauer and "
                  r"Kowalski, \ 1972)", font_size=20, color=GREY_A),
            label(rf"our tiny Prolog: \ depth-first resolution, \ {st['unify']} unifications, \ "
                  rf"{len(d['backwards'])} answers", font_size=20, color=GREY_A),
            label('related unification ideas; details such as occurs checks depend on the engine',
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.13).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Some machines don't follow instructions. They look for answers. <bookmark mark='a'/> These two lines "
            "of Prolog don't say how to join lists. They say what it means for one list to be two others joined "
            "together. <bookmark mark='b'/> So you can ask the question backwards: which two lists, joined "
            "together, make one, two, three? Our tiny engine finds all four answers. <bookmark mark='c'/> It "
            "tries a rule, and if that leads nowhere, it goes back and tries another. To fit a rule to a question "
            "it uses unification, the same idea that worked out the types in the last film."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(prog))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(q))
            self.play(LaggedStart(*[FadeIn(a, shift=RIGHT * 0.1) for a in ans], lag_ratio=0.4), run_time=2)
            vo.wait_until("c")
            self.play(FadeIn(pts[1:]))
        self.wait(0.3)
        self.clear_scene()

    def others(self):
        with self.voiceover("Two more models deserve a mention. <bookmark mark='a'/> Actors, proposed by Carl Hewitt in 1973 and built into Erlang at Ericsson in 1986, are processes that share nothing and only send each other messages. Erlang's runtime runs millions of them, each with its own small heap, so each collects its own garbage without stopping the others. <bookmark mark='b'/> And its philosophy, let it crash, restarts failed processes from a supervisor, an idea Part 50 brings to distributed systems. <bookmark mark='c'/> In dataflow, an operation runs as soon as its inputs exist. A spreadsheet is a dataflow program, so is a TensorFlow graph, and so, inside, is Part 8's out-of-order core. <bookmark mark='d'/> Each runtime is an answer to the same question: what does it mean for a program to take a step?") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.gear(1.0), D.gear(0.7, color=LAM), D.gear(1.3, color=YES), buff=0.5), r"other ways to run", HEAD),
                B.Panel(B.row(D.person(2.0, DATA), B.pic("envelope", 1.5), D.person(2.0, YES), B.pic("envelope", 1.5), D.person(2.0, LAM), buff=0.6), r"actors share nothing: they send messages", DATA),
                B.Panel(B.row(pix.cells(("", "", "", ""), colors=[YES, NO, YES, YES], side=1.2), B.arrow(), B.pic("repeat", 1.9), buff=0.7), r"let it crash, and start it again", GREY_A),
                B.Panel(pix.graph({"a": (-2.6, 1), "b": (-2.6, -1), "p": (0, 0), "o": (2.6, 0)}, ["ap", "bp", "po"], directed=True, names={"a": "2", "b": "3", "p": "$+$", "o": "5"}, lit=("p",), hue=LAM, r=0.55), r"dataflow: run when the inputs arrive", LAM),
                B.Panel(B.row(*[pix.box(str(k), HEAD, 70, w=1.3, h=1.3) for k in (1, 2, 3)], pix.math("?", HEAD, 170), buff=0.5), r"what is one step of a program?", HEAD),
            ])
        self.clear_scene()
