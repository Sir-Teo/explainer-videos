from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs58.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES


def tile(title, body, col, w=4.2, h=3.0):
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.15, stroke_color=col, stroke_width=2, fill_color=BG,
                             fill_opacity=1)
    t = label(title, font_size=22, color=col)
    b = wrapped_label(body, w - 0.4, font_size=18, color=GREY_A)
    VGroup(t, b).arrange(DOWN, buff=0.3).move_to(frame)
    return VGroup(frame, t, b)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.real()
        self.hott()

    def way_in(self):
        with self.voiceover(
            "Halfway through a board game, two friends start to argue. Something has happened that the rule book "
            "doesn't mention. <bookmark mark='a'/> They read the page aloud, twice, and each hears something "
            "different. <bookmark mark='b'/> Most programming languages have a rule book like that, written in "
            "ordinary sentences. <bookmark mark='c'/> What would it take to write one that a machine can check, "
            "with nothing left to argue about?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('dice', 2.4), D.book(2.2), buff=1.0), r"the rules don't say"),
                B.Panel(B.row(B.people(1, h=2.0, color='#5AC8FA'), B.bubble(r'yes!', '#5AC8FA', 56), B.bubble(r'no!', '#FFD166', 56), B.people(1, h=2.0, color='#FFD166'), buff=0.4), r"one page, two readings"),
                B.Panel(picture("bookshelf > code_page"), r"a language has a rule book too"),
                B.Panel(picture("robot_head > seal"), r"could a machine check it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Frontier: \ semantics of real languages", r"Can a whole real language be given a meaning a machine can check?", lit=(2009, 2017), extra=((2009, r"Leroy: \ CompCert"), (2017, r"WebAssembly's formal semantics")), part=PART, said="Chapter eleven, the frontier. Can a whole real language be given a meaning that a "
                            "machine can check?")

    def real(self):
        head = label(r"Mechanized semantics, \ at full size", font_size=36).to_edge(UP, buff=0.3)
        tiles = VGroup(
            tile(r"C, \ for a compiler", r"CompCert's Coq semantics of a large subset of C, \ and a proof that "
                 r"compilation preserves it \ (Leroy, \ 2009)", HEAD),
            tile(r"ML, \ end to end", r"CakeML: \ a verified compiler for a dialect of ML that compiles itself \ "
                 r"(Kumar et al., \ 2014)", YES),
            tile(r"WebAssembly", r"specified by small-step rules from its first version; \ its type system proved sound in "
                 r"Isabelle \ (Haas et al. \ 2017; \ Watt \ 2018)", DATA),
        ).arrange(RIGHT, buff=0.3).next_to(head, DOWN, buff=0.6)
        foot = wrapped_label(r"still missing: \ C's full concurrency model \ (Part 33's out-of-thin-air problem), \ "
                             r"and most of the languages people actually write", 12.4, font_size=21,
                             color=WHITE).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "For decades semantics was done on paper, for small languages. <bookmark mark='a'/> Then Xavier Leroy's "
            "CompCert gave a large subset of C a semantics in the Coq proof assistant, and proved that its compiler "
            "preserves it. <bookmark mark='b'/> CakeML did the same for a dialect of ML, with a verified compiler "
            "that compiles itself. <bookmark mark='c'/> And WebAssembly was specified by small-step rules like "
            "chapter one's from its first version, with its type system later proved sound in Isabelle. "
            "<bookmark mark='d'/> Still missing are a full semantics of C's concurrency, the out-of-thin-air problem "
            "of Part 33, and almost every language people actually write."
        ) as vo:
            self.play(FadeIn(head))
            for mk, t in zip("abc", tiles):
                vo.wait_until(mk)
                self.play(FadeIn(t, shift=UP * 0.15))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()

    def hott(self):
        self.ask(r"In homotopy type theory, \\ a proof that $a = b$ is...", [r"just true or false",
                 r"a path, with structure of its own"], 1,
                 say="In homotopy type theory, what is a proof that a equals b?",
                 reveal="A path from a to b, and paths between paths: equality with structure.")
        head = label(r"Equality, \ rethought", font_size=36).to_edge(UP, buff=0.3)
        left = VGroup(MathTex(r"a =_A b", font_size=48, color=WHITE),
                      label(r"in Martin-L\"of type theory, \ a proof of equality is a value of a type", font_size=19,
                            color=GREY_A)).arrange(DOWN, buff=0.3)
        right = VGroup(MathTex(r"(A \simeq B) \simeq (A = B)", font_size=44, color=LAM),
                       label(r"univalence \ (Voevodsky): \ equivalent types are equal", font_size=19,
                             color=GREY_A)).arrange(DOWN, buff=0.3)
        VGroup(left, right).arrange(RIGHT, buff=1.2).next_to(head, DOWN, buff=0.9)
        p1 = Dot(LEFT * 2.0 + DOWN * 1.4, color=DATA)
        p2 = Dot(RIGHT * 2.0 + DOWN * 1.4, color=DATA)
        path = ArcBetweenPoints(p1.get_center(), p2.get_center(), angle=-PI / 3, color=HEAD)
        path2 = ArcBetweenPoints(p1.get_center(), p2.get_center(), angle=PI / 3, color=YES)
        cap = label(r"equalities as paths; \ two paths between the same points need not be the same", font_size=19,
                    color=WHITE).next_to(VGroup(p1, p2), DOWN, buff=0.8)
        foot = note(r"homotopy type theory \ (the HoTT book, \ 2013); \ cubical type theory makes univalence compute",
                    font_size=16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "The deepest frontier is about equality itself. <bookmark mark='a'/> In Martin-Löf's type theory, the "
            "basis of chapter nine's dependent types, a proof that a equals b is itself a value, of a type. "
            "<bookmark mark='b'/> Vladimir Voevodsky's univalence axiom says that equivalent types are equal, which "
            "is how mathematicians already reason. <bookmark mark='c'/> The model that makes sense of it reads "
            "equalities as paths in a space, and two paths between the same points need not be the same path. This "
            "is homotopy type theory, and cubical type theory, a few years later, made univalence compute."
        ) as vo:
            self.play(FadeIn(head), FadeIn(foot))
            vo.wait_until("a")
            self.play(FadeIn(left))
            vo.wait_until("b")
            self.play(FadeIn(right))
            vo.wait_until("c")
            self.play(FadeIn(p1), FadeIn(p2), Create(path), Create(path2), FadeIn(cap))
        self.wait(0.4)
        self.clear_scene()



_ = (DATA, KERN, LAM, NO, YES)
