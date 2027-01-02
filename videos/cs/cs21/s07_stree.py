from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, big, grid_table, load, mono, words)


def layout(edges):
    kids = {}
    for p, c, lab, leaf in edges:
        kids.setdefault(p, []).append((c, lab, leaf))
    pos, leaves = {}, [0]

    def walk(v, depth):
        ch = kids.get(v, [])
        if not ch:
            pos[v] = (leaves[0] * 1.55, -depth * 1.35)
            leaves[0] += 1
            return
        for c, _, _ in ch:
            walk(c, depth + 1)
        pos[v] = (sum(pos[c][0] for c, _, _ in ch) / len(ch), -depth * 1.35)
    walk(0, 0)
    xs = [x for x, _ in pos.values()]
    mid = (min(xs) + max(xs)) / 2
    return {v: (x - mid, y + 2.0) for v, (x, y) in pos.items()}


def _tree(d):
    edges = d["edges"]
    pos = layout(edges)
    path = {0: ""}
    for p, c, lab, leaf in edges:
        path[c] = path[p] + lab
    dots = {}
    for v, (x, y) in pos.items():
        leaf = next((lf for p, c, lab, lf in edges if c == v), None)
        if leaf is not None:
            dots[v] = VGroup(Square(side_length=0.36, color=YES, stroke_width=2),
                             mono(str(leaf), 16, YES)).move_to([x, y, 0])
        else:
            dots[v] = Dot([x, y, 0], radius=0.09, color=DATA)
    lines = {}
    for p, c, lab, leaf in edges:
        a, b = np.array([*pos[p], 0]), np.array([*pos[c], 0])
        ln = Line(a, b, buff=0.18, color=GREY_B, stroke_width=2)
        t = mono(lab, 17, LAM).move_to((a + b) / 2 + LEFT * 0.32)
        lines[c] = VGroup(ln, t)
    leafs = {v for p, v, lab, lf in edges if lf is not None}
    return dots, lines, path, leafs, VGroup(*lines.values(), *dots.values())


class SuffixTree(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tree()
        self.ukkonen()
        self.uses()

    def way_in(self):
        with self.voiceover(
            "The index at the back of a book lists the words that somebody chose. <bookmark mark='a'/> Look for "
            "three words in a row, or for the middle of a name, and you won't find them. <bookmark mark='b'/> So "
            "let's put in everything: every stretch of letters, starting anywhere. <bookmark mark='c'/> In a book "
            "of a million letters, that's half a trillion of them. Could such an index ever fit?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.book(2.4), B.arrow(), B.pic('clipboard', 2.4), buff=0.8), r"the index somebody chose"),
                B.Panel(picture("magnifier > ?"), r"the middle of a name?"),
                B.Panel(B.row(B.say_(r'n', '#5AC8FA', 90), B.say_(r'na', '#FFD166', 90), B.say_(r'nan', '#4CD98A', 90), B.say_(r'ana', '#5AC8FA', 90), B.say_(r'anan', '#FFD166', 90), buff=0.6), r"every stretch, from anywhere"),
                B.Panel(B.row(B.say_(r'$10^6$', '#FFD166', 100), B.arrow(), B.say_(r'500{,}000{,}500{,}000', '#FF7A7A', 100), buff=0.7), r"could that ever fit?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Suffix trees", r"Can we index every substring at once?", lit=(1973, 1995), extra=((1973, r"Weiner's suffix tree"), (1995, r"Ukkonen's online build")), part=PART, said="Chapter six. Suffix trees.")

    def tree(self):
        d = load("stree")
        head = label(r"Every suffix of \texttt{banana\$}, \ in one tree", font_size=34).to_edge(UP, buff=0.3)
        dots, lines, path, leafs, tree = _tree(d)
        tree.scale(0.85).next_to(head, DOWN, buff=0.35)
        by = {pp: v for v, pp in path.items()}
        walk = VGroup(lines[by["a"]][0], lines[by["ana"]][0]).copy().set_color(HEAD).set_stroke(width=5)
        below = [v for v in leafs if path[v].startswith("ana")]
        lines = VGroup(*lines.values())
        side = VGroup(
            label(r"each path from the root spells a substring; \ each leaf is a suffix \ (its start in the box)",
                  font_size=20, color=WHITE),
            label(r"branch only where suffixes differ: \ at most $n$ leaves, \ $n - 1$ branching nodes", font_size=20,
                  color=DATA),
            label(r"edge labels are stored as (start, end) pointers into the text: \ $O(n)$ space", font_size=20,
                  color=GREY_A),
            label('search $O(m)$ with constant-time child lookup; \\\\ report $O(\\mathrm{occ})$ more; \\ count via stored subtree sizes',
                  font_size=20, color=YES),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "So far we prepared the word. Now prepare the text, once, and search it as often as you like. "
            "<bookmark mark='a'/> Take every ending of banana, from the whole word down to the last letter, and "
            "put them all in one tree. Each leaf says where that ending starts. <bookmark mark='b'/> The tree "
            "only branches where endings differ. So n letters give at most n leaves, and fewer than n branchings. "
            "<bookmark mark='c'/> The words on the branches aren't copied. It's enough to note where they stand "
            "in the text. <bookmark mark='d'/> To find something, just walk down from the top. It takes as many "
            "steps as your word has letters, however long the text is. Ana leads to two leaves: it starts at one "
            "and at three."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(ln) for ln in lines], lag_ratio=0.15), *[FadeIn(x) for x in dots.values()],
                      run_time=3.0)
            self.play(FadeIn(side[0]))
            for mk, s_ in zip("bc", side[1:3]):
                vo.wait_until(mk)
                self.play(FadeIn(s_))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), Create(walk), run_time=1.5)
            self.play(*[Indicate(dots[v], color=HEAD, scale_factor=1.3) for v in below])
        self.wait(0.3)
        self.clear_scene()

    def ukkonen(self):
        head = label("Ukkonen's idea \\ (our small tree uses SA + LCP)", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"inserting the $n$ suffixes one by one: \ $O(n^2)$ characters walked", font_size=22, color=NO),
            flush(r"Ukkonen (1995): \ grow the tree for $t_1 \dots t_i$ \\ into the tree for $t_1 \dots t_{i+1}$, \ online",
                  font_size=22, color=WHITE),
            flush('\\textbf{suffix links}: \\ from $c\\alpha$ to $\\alpha$ \\\\ related suffix-shortening idea; \\ a different invariant', font_size=22, color=LAM),
            flush(r"\textbf{open leaves}: \ a leaf's edge ends at ``the current end'', \\ so every leaf grows for free",
                  font_size=22, color=YES),
            flush(r"active point + edge skipping + suffix links: \\ amortized $O(n)$ for fixed alphabet", font_size=22,
                  color=HEAD),
            flush('linear-time theory assumes constant-time child lookup; \\ the diagram is a conceptual illustration', font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        lines.width = min(lines.width, 6.0)
        lines.to_edge(RIGHT, buff=0.3).shift(DOWN * 0.3)
        dots, edg, path, leafs, tree = _tree(load("stree"))
        tree.scale(0.72).to_edge(LEFT, buff=0.25).shift(DOWN * 0.3)
        by = {pp: v for v, pp in path.items()}
        links = VGroup()
        for v, pp in path.items():
            if v not in leafs and pp:
                links.add(DashedVMobject(CurvedArrow(dots[v].get_center(), dots[by[pp[1:]]].get_center(), angle=0.5,
                                                     color=LAM, stroke_width=2.4, tip_length=0.16), num_dashes=18))
        open_ = [edg[v][0] for v in leafs]
        with self.voiceover(
            
            "How do you build the tree for a whole novel? Putting in each ending by hand takes about n squared "
            "steps. <bookmark mark='a'/> Esko Ukkonen grows the tree one letter at a time, always from the tree "
            "he already has. <bookmark mark='b'/> Two tricks make that cheap. The first is a shortcut from each "
            "point to the same text with its first letter missing. So you never walk down from the top again. "
            "<bookmark mark='c'/> The second: leave the leaves open. Let each run to wherever the text ends now, "
            "and they all grow by themselves. <bookmark mark='d'/> Put the pieces together, and the work is in "
            "proportion to the length of the text. <bookmark mark='e'/> It's the same idea as in the last "
            "chapters: never read anything twice. Our small picture here was made in another way, from a sorted "
            "list that you'll see next."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tree), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(lines[1], shift=UP * 0.1))
            vo.wait_until("b")
            self.play(FadeIn(lines[2], shift=UP * 0.1), LaggedStart(*[Create(x) for x in links], lag_ratio=0.4),
                      run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(lines[3], shift=UP * 0.1), *[Indicate(x, color=YES) for x in open_])
            for mk, ln in zip("de", lines[4:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def uses(self):
        self.ask(r"A suffix tree for a text of length $n$. \\ How many leaves?", [r"$n$", r"$n^2$", r"$\log n$"], 0,
                 say="A suffix tree of a text of length n. How many leaves?",
                 reveal="n, one per suffix, and fewer than n branching nodes.")
        s = load("sa")
        head = label(r"What a suffix tree answers", font_size=34).to_edge(UP, buff=0.35)
        rows = VGroup(
            label(r"\textbf{longest repeated substring}: \ the deepest branching node", font_size=22, color=DATA),
            flush(rf"in \textit{{Moby-Dick}}: \ {s['md_repeat_len']} characters, \ a chapter title \\ that appears in the "
                  r"contents and again in the text", font_size=20, color=GREY_A),
            flush(r"\textbf{longest common substring} of two texts: \ \\ one tree for both \ (generalized), \ $O(n)$",
                  font_size=22, color=LAM),
            flush('original $n$ bytes: \\ distinct substrings \\\\ = edge-length sum minus $(n+1)$ terminal endings', font_size=22,
                  color=YES),
            label(rf"in \textit{{Moby-Dick}}: \ {big(s['md_distinct_substrings'])}", font_size=20, color=GREY_A),
            flush(r"building it: \ Weiner (1973), \ McCreight (1976), \\ Ukkonen (1995, \ online); \ Farach (1997) "
                  r"for large alphabets", font_size=20, color=WHITE),
            flush('pointer-rich trees can be large; \\\\ actual allocated bytes depend on the representation', font_size=22,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        rows.width = min(rows.width, 7.0)
        rows.to_edge(RIGHT, buff=0.3).shift(DOWN * 0.2)
        dots, edg, path, leafs, tree = _tree(load("stree"))
        tree.scale(0.6).to_edge(LEFT, buff=0.25).shift(DOWN * 0.2)
        by = {pp: v for v, pp in path.items()}
        deep = VGroup(edg[by["a"]][0], edg[by["ana"]][0]).copy().set_color(DATA).set_stroke(width=5)
        tag = mono("ana", 18, DATA).next_to(dots[by["ana"]], RIGHT, buff=0.12)
        with self.voiceover(
            
            "Once you have it, hard questions become a walk. <bookmark mark='a'/> What's the longest passage that "
            "comes twice? The deepest branching. <bookmark mark='b'/> In Moby-Dick it's a chapter title of a "
            "hundred characters, once in the contents and once at the head of the chapter. <bookmark mark='c'/> "
            "Put two books in one tree, and you find the longest passage they share. <bookmark mark='d'/> How "
            "many different stretches of letters are there? Add up the lengths of the branches, and leave out the "
            "ones with the end marker. <bookmark mark='e'/> For Moby-Dick: seven hundred and forty-one billion. "
            "<bookmark mark='f'/> Peter Weiner built the first such tree in 1973. Ukkonen's method is from 1995. "
            "<bookmark mark='g'/> The catch is memory. Every branching needs its links and its children. So next "
            "comes something much leaner."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tree))
            vo.wait_until("a")
            self.play(FadeIn(rows[0], shift=UP * 0.1), Create(deep), FadeIn(tag))
            for mk, r in zip("bcdefg", rows[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
                if mk == "d":
                    self.play(*[Indicate(x[1], color=YES) for x in edg.values()])
        self.wait(0.3)
        self.clear_scene()
