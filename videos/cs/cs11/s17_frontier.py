from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs11.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load, region)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.capabilities()
        self.semantics()
        self.allocation()

    def way_in(self):
        with self.voiceover(
            "An old metal key is just a shape. Anybody can copy it, or file it to fit the door next door. "
            "<bookmark mark='a'/> A concert ticket is different. It says which seat and which night, and it has a "
            "stamp you can't make at home. <bookmark mark='b'/> Change twelve to thirteen, and the stamp is no "
            "good. <bookmark mark='c'/> What if every address in a program were a ticket, and not a key?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("key > key"), r"a key can be copied"),
                B.Panel(picture("ticket + seal"), r"one seat, one night, one stamp"),
                B.Panel(B.row(B.crossed(B.say_(r'12', '#FFD166', 140)), B.arrow(), B.say_(r'13', '#FF7A7A', 140), buff=0.8), r"change it, and it's void"),
                B.Panel(B.row(pix.mono('p', '#FFD166', 130), B.say_(r'='), D.ticket(2.6), buff=0.7), r"an address like a ticket"),
            ])
        self.clear_scene()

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
        with self.voiceover(
            "This is how it works in a design called CHERI. <bookmark mark='a'/> A pointer carries more than an "
            "address. It also carries where its piece of memory starts, how long it is, what you may do there, "
            "and a tag that only the hardware can set. <bookmark mark='b'/> Every use is checked. You can make a "
            "narrower pointer out of a wider one, but never a wider out of a narrower. Arm built a real test chip "
            "around this in 2022, called Morello. <bookmark mark='c'/> We gave Pebble a tiny version. The pointer "
            "to the name buffer now says: sixty-four bytes, and no further. <bookmark mark='d'/> The attack is "
            "stopped at byte sixty-five, and Ada still gets her greeting. It doesn't solve everything. A pointer "
            "to something already freed can have perfectly good bounds.") as vo:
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
            
            "What does a C program mean, exactly? It sounds like a silly question, until you try to prove a "
            "compiler right. <bookmark mark='a'/> To say that the machine code does what the source said, you "
            "need to know precisely what each of them says. <bookmark mark='b'/> CompCert is a compiler with such "
            "a proof, for most of its steps and a large part of C. <bookmark mark='c'/> A project called Cerberus "
            "writes down what C means, the way people really use it, in a form you can run. <bookmark mark='d'/> "
            "One puzzle it deals with: two pointers hold the same address, but came from different objects. May "
            "both be used? <bookmark mark='e'/> The standard, the compilers and the code already out there don't "
            "fully agree, and people are still working on it."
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
            
            "And the heap still has open questions. <bookmark mark='a'/> The worst case is understood, for blocks "
            "that never move. Real programs are another matter, and our measurements are only ours. <bookmark "
            "mark='b'/> In 1998 Johnstone and Wilson studied real programs, and found that good allocators wasted "
            "very little. Our Perl run agrees, but that's one program more. <bookmark mark='c'/> Why are real "
            "programs so kind? It has to do with how long things live and how big they are, and nobody has a "
            "model that predicts it well. <bookmark mark='d'/> And how do you make a stale pointer harmless? You "
            "can wait before reusing memory, or reuse it only for the same kind of thing. Each way costs "
            "something, and none catches every case."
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
