from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs59.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table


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
        self.classes()
        self.decomposition()

    def way_in(self):
        with self.voiceover(
            "Some jobs a village can do in a minute. Everyone sweeps their own doorstep, and the street is clean. "
            "<bookmark mark='a'/> For others, somebody has to walk to the far end and back. The bigger the "
            "village, the longer it takes. <bookmark mark='b'/> You'd expect plenty of jobs in between. <bookmark "
            "mark='c'/> In a village built as a ring, there are almost none. Where did they go?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[D.house(1.5) for _ in range(5)], buff=0.35), r"each doorstep: one minute"),
                B.Panel(B.row(D.house(1.5), B.people(1, h=1.2), B.arrow(4.0), D.house(1.5), buff=0.35), r"there and back: a long walk"),
                B.Panel(picture("clock > ? > hourglass"), r"what lies in between?"),
                B.Panel(B.row(VGroup(*[D.house(0.9).move_to([2.2 * np.cos(k * TAU / 8), 1.25 * np.sin(k * TAU / 8), 0]) for k in range(8)]), B.say_(r'?'), buff=0.8), r"on a ring, almost nothing"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Frontier: \ the complexity of locality", r"Which local problems need how many rounds?", lit=(1995, 2020), extra=((1995, r"Naor and Stockmeyer: \ what can be computed locally?"),
                                   (2020, r"Rozho\v{n} and Ghaffari: \ network decomposition")), part=PART, said="Chapter eleven, the frontier. Which local problems need how many rounds?")

    def classes(self):
        self.ask(r"Locally checkable problems on rings. \\ Their possible round complexities:", [r"anything",
                 r"only $O(1)$, $\Theta(\log^* n)$ or $\Theta(n)$"], 1,
                 say="Problems whose solutions each node can check locally, on rings. What round complexities can they have?",
                 reveal="Only three: constant, log star n, or linear. Nothing in between.")
        head = label(r"Only three speeds on a ring", font_size=36).to_edge(UP, buff=0.3)
        rows = [[r"$O(1)$", r"trivial labellings; \ anything checkable with no symmetry to break", YES],
                [r"$\Theta(\log^* n)$", r"three-colouring, \ maximal independent set, \ maximal matching", HEAD],
                [r"$\Theta(n)$", r"two-colouring an even ring; \ anything needing global parity", NO]]
        tab = grid_table([r"rounds", r"examples"], [r[:2] for r in rows], widths=[2.6, 9.0], row_h=0.75,
                         font_size=21, mono_cols=())
        tab.next_to(head, DOWN, buff=0.6)
        for i, r in enumerate(rows, start=1):
            for cell in tab.cells[i]:
                cell.set_color(r[2])
        note_ = wrapped_label(r"locally checkable labellings \ (LCLs, \ Naor and Stockmeyer 1995): \ on paths and "
                              r"cycles, \ every LCL takes one of these three times, \ and which one is decidable; \ on "
                              r"trees and general graphs \ (Chang and Pettie 2017; \ Balliu et al.) \ the landscape is "
                              r"richer, \ with gaps proved by round elimination", 12.4, font_size=19,
                              color=GREY_A).next_to(tab, DOWN, buff=0.5)
        with self.voiceover(
            "Linial's bound has grown into a theory. <bookmark mark='a'/> A locally checkable labelling is a problem "
            "whose solution each node can verify by looking at its neighbourhood, like a colouring. Moni Naor and "
            "Larry Stockmeyer introduced them in 1995. <bookmark mark='b'/> On rings and paths, every such problem "
            "takes either constant time, or log star time, or time linear in n, and nothing in between. Three "
            "colours is log star; two colours on an even ring is linear, because a node must know the parity of its "
            "position. <bookmark mark='c'/> On trees and general graphs the landscape is richer, and charting it, "
            "with tools such as round elimination, is active research."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab.rule), FadeIn(VGroup(*tab.cells[0])))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*c)) for c in tab.cells[1:]], lag_ratio=0.4))
            vo.wait_until("c")
            self.play(FadeIn(note_))
        self.wait(0.4)
        self.clear_scene()

    def decomposition(self):
        head = label(r"Breakthroughs of the last few years", font_size=36).to_edge(UP, buff=0.3)
        tiles = VGroup(
            tile(r"deterministic decomposition", r"Rozho\v{n} and Ghaffari \ (2020): \ networks split into clusters "
                 r"of small diameter in polylog rounds, \ deterministically; \ many problems followed", YES),
            tile(r"CONGEST", r"the same questions when each message carries only $O(\log n)$ bits: \ shortest "
                 r"paths, \ cuts and matchings, \ with lower bounds from communication complexity", DATA),
            tile(r"randomness and locality", r"how much faster randomized algorithms can be: \ the gaps for colouring "
                 r"and independent sets are still being closed", HEAD),
        ).arrange(RIGHT, buff=0.3).next_to(head, DOWN, buff=0.6)
        foot = wrapped_label(r"local algorithms now also run inside centralized ones: \ the same ideas give fast "
                             r"parallel and sublinear-time algorithms", 12.4, font_size=21, color=WHITE).to_edge(
            DOWN, buff=0.6)
        with self.voiceover(
            
            "Three threads have moved fast. <bookmark mark='a'/> How do you split any network into small "
            "clusters, quickly and without tossing coins? That was open for decades, until Václav Rozhoň and "
            "Mohsen Ghaffari showed how in 2020. Many other algorithms followed from it. <bookmark mark='b'/> "
            "When messages are small, as in CONGEST, shortest paths, cuts and matchings have lower bounds, and "
            "they come from communication complexity. <bookmark mark='c'/> How much chance really helps is still "
            "being settled, problem by problem. <bookmark mark='d'/> And the same ideas now run inside ordinary "
            "algorithms, giving fast parallel and sublinear-time methods."
        ) as vo:
            self.play(FadeIn(head))
            for mk, t in zip("abc", tiles):
                vo.wait_until(mk)
                self.play(FadeIn(t, shift=UP * 0.15))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.4)
        self.clear_scene()



_ = (DATA, KERN, LAM, NO, YES)
