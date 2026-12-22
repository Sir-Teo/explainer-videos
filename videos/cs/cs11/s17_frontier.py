from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load, region)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.capabilities()
        self.semantics()
        self.allocation()

    def card(self):
        self.chapter(16, r"Frontier: \ bounds, \ semantics, \ capabilities", r"Can memory safety be built into the machine?", lit=(2015, 2022), extra=((2015, r"CHERI"), (2022, r"Arm Morello")), part=PART, said="Chapter sixteen. The frontier.")

    def capabilities(self):
        self.ask(r"Pointers that carry their own bounds (CHERI). \\ Can the stack smash still overwrite the return address?",
                 [r"yes", r"no"], 1,
                 say="If every pointer carried its own bounds, checked by the hardware, could the stack smash still work?",
                 reveal="No. The copy stops at the end of the buffer's capability.")
        fr = load("frontier")
        head = label(r"Pointers that carry their bounds", font_size=34).to_edge(UP, buff=0.3)
        ptr = VGroup(region(2.2, 0.6, r"address", DATA, font_size=18), region(1.6, 0.6, r"base", CTRL, font_size=18),
                     region(1.6, 0.6, r"length", CTRL, font_size=18), region(2.0, 0.6, r"permissions", FUNC,
                                                                            font_size=18),
                     region(1.0, 0.6, r"tag", NO, font_size=18)).arrange(RIGHT, buff=0).next_to(head, DOWN, buff=0.5)
        pl = label("conceptual fields; Morello: 128-bit compressed capability plus a protected tag", font_size=19,
                   color=GREY_A).next_to(ptr, DOWN, buff=0.15)
        pts = VGroup(
            label("capability-based accesses check bounds and permissions; hybrid modes also allow ordinary pointers", font_size=21,
                  color=GREY_A),
            label("derivation cannot increase authority; the cursor can move under the rules", font_size=21, color=GREY_A),
            label(r"on our Pebble, \ in miniature: \ greet's buffer pointer gets bounds $[sp, sp + 64)$", font_size=21,
                  color=DATA),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(pl, DOWN, buff=0.4)
        res = VGroup(label(r"the attack, \ run again:", font_size=20, color=GREY_B),
                     Text(fr["attack"]["fault"], font="DejaVu Sans Mono", font_size=16, color=YES),
                     label(r"the 65th byte, \ before the return address is touched; \ \texttt{Ada} is greeted as "
                           r"before", font_size=19, color=YES)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(
            DOWN, buff=0.35)
        with self.voiceover("Ordinary address arithmetic does not automatically enforce object bounds. <bookmark mark='a'/> CHERI associates capabilities with address, bounds, permissions and a protected validity tag. This diagram is conceptual; encodings vary. Morello uses 128-bit capabilities plus a tag, with compressed bounds rather than these literal separate fields. <bookmark mark='b'/> Capability-based accesses check authority. Derivation cannot increase authority beyond what is held, although the cursor can move within the rules; bounds need not become strictly smaller on every operation. Hybrid systems can also retain ordinary pointers. Arm's Morello prototype arrived in 2022. <bookmark mark='c'/> Pebble's miniature model attaches exact sixty-four-byte bounds to greet's buffer pointer. <bookmark mark='d'/> It traps this attack at the sixty-fifth byte and still greets Ada. Spatial bounds alone do not generally solve use-after-free: temporal safety needs additional mechanisms.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(ptr), FadeIn(pl), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(pts[0]), FadeIn(pts[1]))
            vo.wait_until('c')
            self.play(FadeIn(pts[2]))
            vo.wait_until('d')
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()

    def semantics(self):
        with self.voiceover(
            (
            "Compiler correctness requires an explicit source semantics and a stated proof boundary. <bookmark "
            "mark='a'/> The theorem connects behaviors in source and target languages, including how undefined "
            "source behavior limits the guarantee. <bookmark mark='b'/> CompCert proves semantic preservation for "
            "its verified compilation passes and supported C subset. <bookmark mark='c'/> Cerberus explores executable models of C, including the difficult "
            "interactions of pointers, objects and real implementation practice. <bookmark mark='d'/> Pointer "
            "provenance asks which storage instance a pointer may access, even when numeric addresses coincide. "
            " <bookmark mark='e'/> Research compares formal guarantees, "
            "compatibility with existing code and optimizer behavior. We should name the particular semantics and "
            "version before claiming that all three agree."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("code_page", 2.4), pix.math(r"= \;?", HEAD, 170), buff=0.8), r"what does a C program mean?", HEAD),
                B.Panel(B.row(pix.box(r"source", DATA, 64), B.arrow(), pix.box(r"machine code", CTRL, 64), pix.math(r"\text{same meaning?}", GREY_A, 64), buff=0.5), r"a proof needs both meanings", GREY_A),
                B.Panel(B.row(B.pic("shield_check", 2.4), B.named(label(r"CompCert", font_size=84, color=YES), r"its verified passes", GREY_A, 52), buff=0.9), r"meaning preserved, by proof", YES),
                B.Panel(B.row(B.named(label(r"Cerberus", font_size=84, color=DATA), r"C, as people use it", GREY_A, 52), B.arrow(), D.laptop(2.4), buff=0.8), r"a meaning you can run", DATA),
                B.Panel(B.row(pix.mono("p", HEAD, 90), pix.math("=", WHITE, 90), pix.mono("q", CTRL, 90), pix.cells(("A", "B"), colors=[HEAD, CTRL], side=1.4, size=70), buff=0.6), r"same address: but whose memory may it touch?", HEAD),
                B.Panel(B.row(*[pix.box(t, c, 58) for t, c in ((r"the standard", DATA), (r"the compilers", CTRL), (r"the code", FUNC))], pix.math("=\\,?", NO, 130), buff=0.5), r"do all three agree?", NO),
            ])
        self.clear_scene()

    def allocation(self):
        with self.voiceover(
            (
            "Allocator research depends strongly on the model and workload. <bookmark mark='a'/> Robson's lower "
            "bounds and policy-specific upper and lower bounds require their own hypotheses; our eight-phase "
            "trace establishes only the displayed measurements for our implementations. <bookmark mark='b'/> "
            "Johnstone and Wilson's 1998 study found low fragmentation for selected policies and measured "
            "programs. Our Perl replay is one additional workload, and its peak ratio includes headers and "
            "alignment. Neither establishes that all programs stay near the average. <bookmark mark='c'/> "
            "Lifetime correlations, size distributions, locality and concurrency help explain behavior; finding "
            "useful predictive models remains a research question, rather than a claim that no model exists. "
            "<bookmark mark='d'/> Temporal safety is another challenge. Quarantines delay reuse, type segregation "
            "limits some reuse patterns, and checked smart-pointer schemes protect selected references. Each has "
            "coverage and overhead limits; a spatial capability by itself does not revoke every stale reference."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.cells([""] * 10, color=YES, lit=(0, 3, 4, 8), side=0.9), pix.math("?", HEAD, 170), buff=0.6), r"what is still open about the heap?", HEAD),
                B.Panel(B.row(B.pic("seal", 2.2), pix.math(r"\neq", NO, 130), B.pic("gauge_face", 2.2), buff=0.9), r"a bound for every program; a measurement of ours", GREY_A),
                B.Panel(B.row(pix.cells([""] * 10, color=YES, lit=range(9), side=0.8), B.named(label(r"1998", font_size=90, color=YES), r"real programs", GREY_A, 52), buff=0.9), r"little waste, on the programs they studied", YES),
                B.Panel(B.row(B.named(B.pic("hourglass", 1.8), r"lifetimes", GREY_A, 50), B.named(B.pic("hist", 1.8), r"sizes", GREY_A, 50), B.named(B.pic("threads", 1.8), r"threads", GREY_A, 50), pix.math("?", HEAD, 170), buff=0.9), r"can we predict a program's requests?", HEAD),
                B.Panel(B.row(pix.mono("free(p)", CTRL, 72), B.arrow(), B.named(B.pic("hourglass", 1.7), r"quarantine", HEAD, 50), B.arrow(), pix.box(r"reuse", YES, 60), buff=0.5), r"make a stale pointer harmless", NO),
            ])
        self.clear_scene()
