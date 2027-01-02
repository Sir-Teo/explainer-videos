from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs14.common import CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, load, mono


class Data(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.adts()
        self.subtyping()
        self.unsound()
        self.gradual()

    def way_in(self):
        with self.voiceover(
            "A form asks: are you married? Yes, or no. And on the next line: name of your husband or wife. "
            "<bookmark mark='a'/> Somebody ticks no, and writes a name. <bookmark mark='b'/> Now a person in an "
            "office has to work out what that means. <bookmark mark='c'/> The form let somebody say a thing that "
            "can't be true. A better form would have left no room for it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("clipboard > ?"), r"married? and to whom?"),
                B.Panel(B.row(B.say_(r'no', '#FF7A7A', 120), B.say_(r'+', '#FFFFFF', 110), B.say_(r'a name', '#5AC8FA', 110), B.say_(r'?!', '#FFD166', 130), buff=0.5), r"ticked no, and wrote a name"),
                B.Panel(B.row(D.person(2.4), B.say_(r'?', '#FFFFFF', 150), buff=0.5), r"what does it mean?"),
                B.Panel(picture("blueprint > seal"), r"a form that can't say it"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Data, subtyping and gradual types", r"How do real languages bend the rules?", lit=(2006,), extra=((2006, r"EC2 and S3; \ gradual typing"),), part=PART, said="Chapter fourteen. Data, subtyping and gradual types.")

    def adts(self):
        head = label(r"Algebraic data types", font_size=36).to_edge(UP, buff=0.3)
        src = code(["type shape =", "  | Circle of float", "  | Rect of float * float", "",
                    "let area s = match s with", "  | Circle r -> 3.14159 *. r *. r", "  | Rect (w, h) -> w *. h",
                    "", "type 'a option = None | Some of 'a"], size=18, color=CODE).to_edge(LEFT, buff=0.8).shift(
            DOWN * 0.2)
        pts = VGroup(
            label(r"a \textbf{sum} of \textbf{products}: \ one of several shapes, \ each with its fields", font_size=21,
                  color=GREY_A),
            label(r"Curry--Howard again: \ sums are $\lor$, \ products are $\land$", font_size=21, color=GREY_A),
            label("exhaustiveness checking may warn; wildcard branches can hide newly added cases", font_size=19, color=YES),
            label(r"\texttt{option} instead of \texttt{null}: \ ``my billion-dollar mistake'' \ (Hoare, \ 2009)",
                  font_size=21, color=HEAD),
            label(r"make illegal states unrepresentable", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(src, RIGHT, buff=0.8)
        with self.voiceover(
            (
            
            "So let's build better forms. <bookmark mark='a'/> A shape is a circle with a radius, or it's a "
            "rectangle with a width and a height. It's one or the other, each with its own parts. Nothing in "
            "between can be written. <bookmark mark='b'/> In the dictionary of proofs, that's or, and and. "
            "<bookmark mark='c'/> To use a shape, you say what to do in each case, and the compiler can warn you "
            "if you forgot one. Add a triangle, and it can show you where you still have to think, unless you "
            "wrote: and anything else, do this. <bookmark mark='d'/> And what if there's nothing there? An option "
            "says so openly: either something, or nothing. Tony Hoare, who invented the null reference, called it "
            "his billion-dollar mistake. <bookmark mark='e'/> The motto is: make illegal states unrepresentable."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src[:3]))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(src[3:7]), FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(src[7:]), FadeIn(pts[3]))
            vo.wait_until("e")
            self.play(FadeIn(pts[4]))
        self.wait(0.3)
        self.clear_scene()

    def subtyping(self):
        with self.voiceover(
            "You asked for an animal, and I bring you a dog. Fine. When is a swap like that safe? "
            "<bookmark mark='a'/> If S is a kind of T, then an S will do wherever a T is wanted. A "
            "dog will do for an animal. <bookmark mark='b'/> Now swap functions instead. You need "
            "somebody to look after your dog. A vet who treats any animal will do. A vet who only "
            "treats poodles won't. <bookmark mark='c'/> So results may be more special, but what a "
            "function accepts must be more general. The two arrows point in opposite ways. "
            "<bookmark mark='d'/> And here's the trap. Is a list of dogs a list of animals? If you "
            "only read it, yes. But if I may write to it, I can put a cat in, and you still think "
            "they're all dogs. So a list you can change has to match exactly. Java allowed it for "
            "arrays, and has to check every write while the program runs.") as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.box(r"plug", DATA, 66), B.arrow(), pix.box(r"socket", HEAD, 66), label("?", font_size=150, color=HEAD), buff=0.6), r"what may stand in for what?", HEAD),
                B.Panel(B.row(pix.box(r"Dog", YES, 72), B.arrow(1.4), pix.box(r"Animal", DATA, 72, w=5, h=2.4), buff=0.7), r"a Dog goes wherever an Animal is expected", YES),
                B.Panel(B.row(pix.box(r"any Animal", DATA, 52), B.arrow(), pix.box(r"$f$", FUNC, 80, w=1.6, h=1.6), B.arrow(), pix.box(r"a Dog", YES, 52), buff=0.35), r"accept at least that; return at most that", FUNC),
                B.Panel(pix.rule(r"A' <: A \qquad B <: B'", r"A \to B \;<:\; A' \to B'", size=110), r"the arrows point in opposite directions", HEAD),
                B.Panel(B.row(pix.cells((r"Dog", r"Dog", r"Cat"), colors=[YES, YES, NO], side=1.9, size=54), pix.cross(1.2), buff=0.6), r"a Dog array used as Animals lets in a Cat", NO),
            ])
        self.clear_scene()

    def unsound(self):
        self.ask(r"TypeScript: put a \texttt{Dog[]} in an \texttt{Animal[]} variable, \\ then push a \texttt{Cat}. "
                 r"Type error?", [r"yes, at compile time", r"no: accepted, on purpose"], 1,
                 say="In TypeScript, store an array of dogs in an animal-array variable, then push a cat into it. Does the type "
                     "checker complain?",
                 reveal="No. TypeScript accepts it on purpose: it trades soundness for convenience.")
        g = load("gradual")
        c = g["covariant"]
        head = label(r"A deliberate hole, \ measured", font_size=34).to_edge(UP, buff=0.3)
        src = code(c["source"], size=16, color=CODE).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
        res = VGroup(
            label(rf"\texttt{{tsc --strict}}: \ {'no errors' if not c['tsc_errors'] else 'errors'}", font_size=22,
                  color=YES if not c["tsc_errors"] else NO),
            label(r"\texttt{node}:", font_size=22, color=GREY_A),
            mono(c["runtime_error"] or "", 17, NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(src, DOWN, buff=0.45).align_to(src, LEFT)
        pts = VGroup(
            label(r"TypeScript makes arrays covariant on purpose: \ convenience over soundness", font_size=21,
                  color=GREY_A),
            label(r"Java did the same in 1995, \ and checks every array store at run time \ "
                  r"(\texttt{ArrayStoreException})", font_size=21, color=GREY_A),
            label(r"a type system can be useful without being sound: \ but then it promises less", font_size=22,
                  color=HEAD),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Now watch a real language break that rule, on purpose. <bookmark mark='a'/> Here's a list of dogs. "
            "We give it a second name, as a list of animals, and through that name we add a cat. Then we ask "
            "every dog in the list to bark. <bookmark mark='b'/> TypeScript's strict checking sees nothing wrong. "
            "<bookmark mark='c'/> When it runs, it crashes, because cats don't bark. The types were taken out "
            "before the program started, so nobody was there to object. <bookmark mark='d'/> Java lets you do the "
            "same, but it checks every time something is put into such an array, and stops the cat at the door. "
            "TypeScript's designers knew what they were doing. They chose convenience. A type system can be very "
            "useful without being watertight. It just promises less.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(src), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(res[0]))
            vo.wait_until('c')
            self.play(FadeIn(res[1:]))
            vo.wait_until('d')
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()

    def gradual(self):
        g = load("gradual")
        a = g["any"]
        head = label(r"Gradual typing", font_size=34).to_edge(UP, buff=0.3)
        src = code(a["source"], size=17, color=CODE).next_to(head, DOWN, buff=0.4)
        out = label(rf"\texttt{{tsc --strict}}: \ no errors; \ \texttt{{node}} prints \texttt{{{a['stdout']}}}",
                    font_size=22, color=NO).next_to(src, DOWN, buff=0.3)
        pts = VGroup(
            label("TypeScript \\texttt{any} disables checks; sound gradual models insert dynamic checks",
                  font_size=21, color=GREY_A),
            label(r"add types to an untyped program one function at a time: \ TypeScript, \ Python's hints, \ "
                  r"Hack", font_size=21, color=GREY_A),
            label(r"\textit{unsound} gradual typing \ (TypeScript): \ the types are erased; \ \texttt{any} switches "
                  r"checking off", font_size=21, color=NO),
            label(r"\textit{sound} gradual typing \ (Typed Racket): \ checks at every boundary, \ and they cost",
                  font_size=21, color=YES),
            label("2016 Typed Racket study: some tested configurations exceeded 100$\\times$ overhead",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.2).next_to(out, DOWN, buff=0.5)
        with self.voiceover(
            (
            
            "Can you have some types and leave the rest out? That's called gradual typing. <bookmark mark='a'/> "
            "TypeScript and Python let you add types a bit at a time. Where there isn't one, they mostly look the "
            "other way. <bookmark mark='b'/> In this program, any lets the number forty-two into a function that "
            "wants text. Nobody checks, and out comes NaN: not a number. <bookmark mark='c'/> A stricter way is "
            "to check at every border between typed and untyped code. That's honest, and it can be slow. A study "
            "of Typed Racket in 2016 found some mixtures that ran more than a hundred times slower. Since then "
            "people have found better ways. How to have both, the promise and the speed, is the starred problem."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            vo.wait_until("a")
            self.play(FadeIn(pts[:2]))
            vo.wait_until("b")
            self.play(FadeIn(out), FadeIn(pts[2]))
            vo.wait_until("c")
            self.play(FadeIn(pts[3:]))
        self.wait(0.3)
        self.clear_scene()
