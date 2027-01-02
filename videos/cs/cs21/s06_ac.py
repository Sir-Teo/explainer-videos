from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, big, grid_table, load, mono, words)

POS = {0: (-5.6, 0.0), 1: (-3.8, 1.2), 2: (-2.0, 2.0), 8: (-0.2, 2.0), 9: (1.6, 2.0), 6: (-2.0, 0.6),
       7: (-0.2, 0.6), 3: (-3.8, -1.2), 4: (-2.0, -1.2), 5: (-0.2, -1.2)}


class AhoCorasick(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.trie()
        self.build()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "In a bingo hall, every number is called only once. <bookmark mark='a'/> With one card in front of "
            "you, that's easy to follow. <bookmark mark='b'/> Now you have a thousand cards. You can't ask for "
            "the numbers to be read out again for each of them. <bookmark mark='c'/> How do you listen once, and "
            "miss nothing on any card?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("megaphone > ear"), r"every number is called once"),
                B.Panel(B.row(pix.grid([[1,0,1],[0,1,0],[1,0,0]], side=0.8)), r"one card is easy"),
                B.Panel(B.row(*[pix.grid([[1,0,1],[0,1,0],[1,0,0]], side=0.3) for _ in range(6)], B.say_('1,000', '#FF7A7A', 90), buff=0.25), r"a thousand cards?"),
                B.Panel(picture("ear > ?"), r"listen once, miss nothing"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Many patterns at once", r"How do you look for a thousand words in one pass?", lit=(1975,), extra=((1975, r"Aho--Corasick"),), part=PART, said="Chapter five. Many patterns at once.")

    def trie(self):
        self.ask(r"Search for a hundred names at once. \\ Aho--Corasick needs...", [r"a hundred passes",
                 r"one pass, plus the matches"], 1,
                 say="Search for a hundred different names at once. How many passes over the text?",
                 reveal="One, plus the time to report the matches.")
        d = load("ac")["tiny_trie"]
        head = label(r"A trie of the patterns, \ with failure links", font_size=34).to_edge(UP, buff=0.35)
        pats = label(r"patterns: \ \texttt{he}, \ \texttt{she}, \ \texttt{his}, \ \texttt{hers}", font_size=22,
                     color=GREY_A).next_to(head, DOWN, buff=0.2)
        nodes, edges, fails, outs = _trie(d)
        side = VGroup(
            label(r"follow the trie while characters match", font_size=20, color=DATA),
            flush(r"on a mismatch, \ follow the \textbf{failure link}: \\ the longest proper suffix still in the "
                  r"trie", font_size=20, color=HEAD),
            flush(r"each state lists every pattern ending there: \\ at \texttt{she}, \ \texttt{he} too", font_size=20,
                  color=YES),
            flush(r"KMP's failure function, \\ generalized from a line to a tree", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        side.move_to([4.4, -1.8, 0])
        if side.get_right()[0] > 6.9:
            side.shift(LEFT * (side.get_right()[0] - 6.9))
        with self.voiceover(
            
            "Suppose you have a whole list of words to watch for: viruses, or banned names. Searching once for "
            "each would mean reading the text again and again. <bookmark mark='a'/> In 1975 Alfred Aho and "
            "Margaret Corasick put all the words into one tree, where words that start alike share a branch. "
            "<bookmark mark='b'/> Read the text, and walk down the tree while the letters fit. When one doesn't, "
            "jump to the longest ending of what you've read that's also in the tree. From s h, you jump to h. "
            "<bookmark mark='c'/> And every state knows which words end there. Reach s h e, and you've found she, "
            "and he as well. <bookmark mark='d'/> It's the same trick as before, on a tree in place of a line. "
            "The text is still read only once."
        ) as vo:
            self.play(FadeIn(head), FadeIn(pats))
            vo.wait_until("a")
            self.play(*[FadeIn(n) for n in nodes.values()], LaggedStart(*[Create(e) for e in edges], lag_ratio=0.1))
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[Create(f) for f in fails], lag_ratio=0.3), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(outs), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def build(self):
        head = label(r"Building the failure links, \ level by level", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            flush(r"breadth-first from the root: \\ each link points to a shallower state, \ already done",
                  font_size=21, color=WHITE),
            flush(r"child $t$ of $s$ by character $c$: \\ follow $s$'s links until a state has a $c$-child",
                  font_size=21, color=HEAD),
            MathTex(r"\mathrm{fail}(t) = \mathrm{goto}\big(\mathrm{fail}^{(k)}(s),\ c\big)", font_size=34, color=LAM),
            flush(r"\texttt{she}: \ \texttt{sh} links to \texttt{h}, \ and \texttt{h} has an \texttt{e}-child: \\ "
                  r"$\mathrm{fail}(\texttt{she}) = \texttt{he}$", font_size=21, color=YES),
            flush(r"outputs are inherited along the link: \\ $\mathrm{out}(t) \mathrel{{+}{=}} \mathrm{out}(\mathrm{fail}(t))$",
                  font_size=21, color=WHITE),
            flush('teaching implementation: \\ sparse fallback walks \\\\ and copied output lists; \\ account for both', font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        lines.width = min(lines.width, 6.4)
        lines.to_edge(RIGHT, buff=0.35).shift(DOWN * 0.2)
        d = load("ac")["tiny_trie"]
        nodes, edges, fails, outs = _trie(d)
        tree = VGroup(*nodes.values(), edges)
        allf = VGroup(fails, outs)
        VGroup(tree, allf).scale(0.62).move_to(LEFT * 4.1 + DOWN * 0.3)
        depth = {0: 0, 1: 1, 3: 1, 2: 2, 6: 2, 4: 2, 8: 3, 7: 3, 5: 3, 9: 4}
        arcs = {}
        k = 0
        for s_, f in enumerate(d["fail"]):
            if s_ and f:
                arcs[s_] = fails[k]
                k += 1
        e12 = next(e for e, (s_, ch, t) in zip(edges, d["edges"]) if (s_, t) == (1, 2))
        with self.voiceover(
            
            "How do you find those jumps? <bookmark mark='a'/> Work down the tree, one level at a time. A jump "
            "always goes to a shorter word, so it's ready by the time you need it. <bookmark mark='b'/> Say you "
            "step from s to t with the letter c. Follow the jumps from s, until you come to a state that also has "
            "a step with c. <bookmark mark='c'/> Where that step leads is where t should jump. <bookmark "
            "mark='d'/> For s h e: s h jumps to h, and h has a step with e, so s h e jumps to h e. <bookmark "
            "mark='e'/> It also takes over the words found there. That's how she reports he. <bookmark mark='f'/> "
            "Is that fast? It depends on how you store the steps and the lists. Ours are simple, and copying the "
            "lists costs something."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tree))
            vo.wait_until("a")
            self.play(FadeIn(lines[0], shift=UP * 0.1))
            for lv in (1, 2, 3, 4):
                ss = [s_ for s_, dp in depth.items() if dp == lv]
                anims = [Indicate(nodes[s_][0], color=HEAD, scale_factor=1.25) for s_ in ss]
                anims += [Create(arcs[s_]) for s_ in ss if s_ in arcs and s_ != 5]
                self.play(*anims, run_time=0.8)
            vo.wait_until("b")
            self.play(FadeIn(lines[1], shift=UP * 0.1))
            vo.wait_until("c")
            self.play(FadeIn(lines[2], shift=UP * 0.1))
            vo.wait_until("d")
            self.play(FadeIn(lines[3], shift=UP * 0.1), Indicate(nodes[4][0], color=YES), Indicate(arcs[4], color=YES))
            self.play(Indicate(nodes[1][0], color=YES), Indicate(e12, color=YES))
            self.play(Create(arcs[5]), Indicate(nodes[2][0], color=YES))
            vo.wait_until("e")
            self.play(FadeIn(lines[4], shift=UP * 0.1), FadeIn(outs))
            vo.wait_until("f")
            self.play(FadeIn(lines[5], shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("ac")
        head = label(rf"{d['patterns']} character names, \ one pass over the corpus", font_size=32).to_edge(UP,
                                                                                                    buff=0.35)
        stats = VGroup(
            label(rf"trie: \ {d['states']} states", font_size=22, color=DATA),
            label(rf"one pass: \ {big(d['steps'])} transitions/fallbacks \ ({d['seconds']:.1f} s)", font_size=22, color=YES),
            label(rf"one search per name: \ {big(d['separate_reads'])} characters read", font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(LEFT, buff=0.8).shift(UP * 0.6)
        top = d["top"][:10]
        vmax = top[0][1]
        bars = VGroup()
        for k, (w, c) in enumerate(top):
            b = Rectangle(width=3.8 * c / vmax, height=0.3, stroke_width=0, fill_color=LAM, fill_opacity=0.85)
            b.move_to([1.6 + b.width / 2, 2.0 - k * 0.42, 0])
            bars.add(VGroup(b, mono(w, 16, WHITE).next_to(b, LEFT, buff=0.15).align_to([1.5, 0, 0], RIGHT),
                            mono(words(c), 14, GREY_A).next_to(b, RIGHT, buff=0.1)))
        note_ = label(r"substrings, \ not words: \ \texttt{Jo} also counts \texttt{John} and \texttt{Joe}", font_size=19,
                      color=GREY_B).next_to(bars, DOWN, buff=0.3).align_to(bars, LEFT)
        uses = label(r"in practice: \ \texttt{fgrep} with many patterns, \ antivirus signatures, \ intrusion detection "
                     r"(Snort), \ tokenizers' vocabularies", font_size=20, color=GREY_A).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            f"We built the automaton for {d['patterns']} character names from the novels: Elizabeth, Ahab, Queequeg, Holmes, Raskolnikov and the rest. <bookmark mark='a'/> The trie has {d['states']} states. The step count includes trie transitions and fallback traversals. Reporting all matched outputs adds work; the host time includes construction and search. <bookmark mark='b'/> Searching for each name separately would read the text forty-five times, more than a billion characters. <bookmark mark='c'/> These are substring counts, so Jo also counts John and Joe; a real tool would add word boundaries. <bookmark mark='d'/> The same automaton runs inside grep with many patterns, antivirus scanners and network intrusion detectors."
        ) as vo:
            self.play(FadeIn(head), FadeIn(stats[0]))
            vo.wait_until("a")
            self.play(FadeIn(stats[1]), LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.1))
            vo.wait_until("b")
            self.play(FadeIn(stats[2]))
            vo.wait_until("c")
            self.play(FadeIn(note_))
            vo.wait_until("d")
            self.play(FadeIn(uses))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does KMP's failure table store?", r"The longest border of each matched prefix"),
             (r"Why can Rabin--Karp report a false match?", r"Different windows can share a fingerprint")],
            narration="Checkpoint. What does the failure table of Knuth, Morris and Pratt store? And why must Rabin-Karp "
                      "check its matches?",
            answers_narration="For each prefix, its longest border: the longest proper prefix that is also a suffix. And "
                              "different windows can share a fingerprint.")


def _trie(d):
    nodes = {}
    for s, (x, y) in POS.items():
        out = d["out"][s]
        col = YES if out else DATA
        c = Circle(radius=0.28, color=col, stroke_width=2.5 if out else 2).move_to([x, y - 0.5, 0])
        nodes[s] = VGroup(c, mono(str(s), 16, WHITE).move_to(c))
    edges = VGroup()
    for s, ch, t in d["edges"]:
        a = Arrow(nodes[s].get_center(), nodes[t].get_center(), buff=0.3, stroke_width=2.2, color=DATA,
                  max_tip_length_to_length_ratio=0.12)
        edges.add(VGroup(a, mono(ch, 16, DATA).move_to(a.get_center() + UP * 0.18)))
    fails = VGroup()
    for s, f in enumerate(d["fail"]):
        if s and f:
            arc = CurvedArrow(nodes[s].get_center() + DOWN * 0.28, nodes[f].get_center() + DOWN * 0.28,
                              angle=-0.6, color=HEAD, stroke_width=1.8, tip_length=0.14)
            fails.add(arc)
    outs = VGroup()
    for s, o in enumerate(d["out"]):
        if o:
            outs.add(label(r", ".join(rf"\texttt{{{w}}}" for w in o), font_size=17, color=YES).next_to(
                nodes[s], UP, buff=0.08))
    return nodes, edges, fails, outs
