from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)

POS9 = [(-5.8, 1.4), (-4.6, 2.2), (-4.4, 0.8), (-3.2, 0.2), (-2.6, 1.6), (-1.8, 0.2), (-2.4, -1.2), (-3.8, -1.6),
        (-1.4, -2.2)]


class Approximation(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.vertex_cover()
        self.measured()
        self.set_cover()

    def way_in(self):
        with self.voiceover(
            "A town wants to put lamps at its crossings, so that every street has a light at one end at least. "
            "<bookmark mark='a'/> Finding the fewest lamps could take longer than the town will stand. <bookmark "
            "mark='b'/> But there's a simple rule, and it never needs more than twice as many. <bookmark "
            "mark='c'/> How can anyone promise that, if nobody knows the smallest number?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.graph({'a':(-2,1),'b':(0,1),'c':(2,1),'d':(-2,-1),'e':(0,-1),'f':(2,-1)},['ab','bc','ad','be','cf','de','ef']), r"a light for every street"),
                B.Panel(picture("light_bulb + ? > hourglass"), r"the fewest: too long to find"),
                B.Panel(B.bars([(1.5,'?','the fewest','#8B95A5'),(3,'at most twice','our rule','#4CD98A')],2.6,1.6,1.1), r"a rule that never does worse"),
                B.Panel(picture("seal > ?"), r"how can you promise that?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Approximation: \ covers", r"Can we be provably close when exact is hopeless?", lit=(1974, 1979), extra=((1974, r"Johnson's greedy bound"), (1979, r"Chv\'atal")), part=PART, said="Chapter eight. Approximation: covers.")

    def graph(self, d, hl=(), col=YES):
        P = [np.array([x, y, 0]) for x, y in POS9]
        E = [tuple(e) for e in d["E"]]
        lines = VGroup(*[Line(P[u], P[v], buff=0.22, color=GREY_B, stroke_width=2) for u, v in E])
        nodes = VGroup(*[Circle(radius=0.22, color=col if i in hl else DATA, fill_opacity=0.8 if i in hl else 0.0)
                         .move_to(P[i]) for i in range(len(P))])
        return lines, nodes, P, E

    def vertex_cover(self):
        self.ask(r"Cover edges by taking both endpoints of an uncovered edge. \\ The cover is...",
                 [r"at most twice the optimum", r"within $\log n$ of it", r"optimal"], 0,
                 say="Pick any uncovered edge and take both its endpoints, until every edge is covered. How good is the cover?",
                 reveal="At most twice the optimum: any cover must contain an endpoint of each picked edge.")
        a = load("approx")
        d = a["draw"]
        head = label(r"Vertex cover: \ two ways to be within 2", font_size=32).to_edge(UP, buff=0.3)
        lines, nodes, P, E = self.graph(d)
        # the maximal matching the algorithm picked: pairs inside its cover
        mt = set(d["matching"])
        chosen = []
        used = set()
        for u, v in E:
            if u in mt and v in mt and u not in used and v not in used:
                chosen.append((u, v))
                used |= {u, v}
        mlines = VGroup(*[Line(P[u], P[v], buff=0.22, color=HEAD, stroke_width=5) for u, v in chosen])
        mnodes = VGroup(*[Circle(radius=0.22, color=HEAD, fill_opacity=0.7).move_to(P[i]) for i in sorted(mt)])
        onodes = VGroup(*[Circle(radius=0.26, color=YES, stroke_width=4).move_to(P[i]) for i in d["opt_set"]])
        halves = VGroup(*[MathTex(r"\tfrac12", font_size=24, color=LAM).next_to(P[i], UP, buff=0.22)
                          for i in range(len(P))])
        side = VGroup(
            label(r"choose vertices touching every edge; \ fewest possible: \ NP-hard", font_size=21, color=WHITE),
            label(r"\textbf{matching}: \ take an uncovered edge, \ add \textbf{both} ends, \ repeat", font_size=21,
                  color=HEAD),
            flush(r"those edges share no vertex, \ and any cover needs one end of each: \\ so $|C| = 2|M| \le 2\,"
                  r"\mathrm{OPT}$", font_size=21, color=HEAD),
            label(rf"here: \ {len(mt)} vertices, \ against the optimum {d['opt']} \ (green rings)", font_size=21,
                  color=YES),
            label(r"\textbf{LP rounding}: \ $\min \sum x_v$, \ $x_u + x_v \ge 1$; \ keep every $x_v \ge \tfrac12$",
                  font_size=21, color=LAM),
            flush(rf"the LP is half-integral: \ here all $\tfrac12$, \ value {d['lp']:.1f} $\le$ OPT; \\ rounding keeps "
                  rf"all {len(d['rounded'])}: \ $\le 2 \cdot \mathrm{{LP}} \le 2\,\mathrm{{OPT}}$", font_size=21,
                  color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).to_edge(RIGHT, buff=0.35)
        if side.width > 6.8:
            side.width = 6.8
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "Here are the crossings and the streets. <bookmark mark='a'/> A set of corners that touches every "
            "street is called a vertex cover. Finding the smallest is NP-hard. <bookmark mark='b'/> Here's the "
            "simple rule. Find a street with no lamp at either end, and put a lamp at both. Repeat until every "
            "street is lit. <bookmark mark='c'/> Why is that never more than double? The streets you picked don't "
            "share a corner. And any solution at all, even the best, needs a lamp on each of them. You used two "
            "for each. So you can't be worse than twice the best, and you never had to know what the best is. "
            "<bookmark mark='d'/> Here we use eight lamps, and six would do. <bookmark mark='e'/> There's a "
            "second way, with a linear program. Allow fractions of a lamp, as long as the two ends of each street "
            "add up to one. Then keep every corner with at least a half. <bookmark mark='f'/> At the corners of "
            "this program, only zero, a half and one turn up. Here it's a half everywhere: four and a half in "
            "all. Rounding up keeps all nine, and that too is at most double."
        ) as vo:
            self.play(FadeIn(head), Create(lines), FadeIn(nodes))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), LaggedStart(*[Create(x) for x in mlines], lag_ratio=0.4), FadeIn(mnodes))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), FadeIn(onodes))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), FadeOut(mlines), FadeOut(mnodes))
            vo.wait_until("f")
            self.play(FadeIn(side[5]), FadeIn(halves))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        a = load("approx")
        vc = a["vc"]
        head = label(r"Measured on 100 random graphs", font_size=34).to_edge(UP, buff=0.35)
        mr = [r["matching"] / r["opt"] for r in vc]
        rr = [r["rounded"] / r["opt"] for r in vc]
        lr = [r["lp"] / r["opt"] for r in vc]
        rows = [[r"maximal matching", f"{np.mean(mr):.2f}", f"{max(mr):.2f}"],
                [r"LP rounding", f"{np.mean(rr):.2f}", f"{max(rr):.2f}"],
                [r"the LP itself \ (a lower bound)", f"{np.mean(lr):.2f}", f"{min(lr):.2f} \\ (min)"]]
        tab = grid_table([r"16 vertices, \ $p = 0.25$", r"mean ratio to OPT", r"worst"], rows, widths=[4.4, 3.0, 2.0],
                         row_h=0.5, font_size=22, mono_cols=(), colors=[[HEAD, HEAD, HEAD], [LAM, LAM, LAM],
                                                                         [GREY_A, GREY_A, GREY_A]])
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label('finite ratios stay within 2; \\ tightness depends on the graph and actual tie policy', font_size=22, color=WHITE),
            label(r"nothing better than $2 - \varepsilon$ is known; \ under the Unique Games Conjecture, \ nothing better "
                  r"exists \ (Khot and Regev, 2008)", font_size=22, color=NO),
            label(r"the LP's integrality gap is 2: \ on a complete graph, \ $\mathrm{LP} = n/2$ \ but \ "
                  r"$\mathrm{OPT} = n - 1$", font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.3).next_to(tab, DOWN, buff=0.5)
        with self.voiceover(
            (
            
            "How do the two do in practice? We tried a hundred graphs with sixteen corners each, and worked out "
            "the true best by trying everything. <bookmark mark='a'/> Both stay within double, as promised. Some "
            "graphs do come close to it. <bookmark mark='b'/> Can any fast method promise less than double? "
            "Subhash Khot and Oded Regev showed that, if a famous guess called the Unique Games Conjecture is "
            "right, none can. <bookmark mark='c'/> And the linear program has a limit of its own. If every corner "
            "is joined to every other, it says n over two, and the truth is n minus one. That's nearly double. So "
            "it can't be used to prove anything better."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            for mk, n_ in zip("abc", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def set_cover(self):
        a = load("approx")
        head = label(r"Set cover: \ greedy, \ and the harmonic number", font_size=32).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"cover a universe of $n$ elements with the fewest of some given sets", font_size=22, color=WHITE),
            label(r"greedy: \ take the set covering the most uncovered elements; \ repeat", font_size=22, color=LAM),
            MathTex(r"|\text{greedy}| \;\le\; H_n \cdot \mathrm{OPT}, \qquad H_n = 1 + \tfrac12 + \cdots + \tfrac1n "
                    r"\approx \ln n", font_size=32, color=YES),
            label(r"proof: \ charge each element $1/(\text{its set's new elements})$; \ the optimal sets' $k$-th "
                  r"newest element pays at most $1/k$ of OPT's share", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.28).next_to(head, DOWN, buff=0.4)
        rows = [[str(r["n"]), str(r["opt"]), str(r["greedy"])] for r in a["setcover"]]
        tab = grid_table([r"elements", r"OPT", r"greedy"], rows, widths=[2.0, 1.4, 1.6], row_h=0.4, font_size=21,
                         mono_cols=(), colors=[[WHITE, YES, NO]] * len(rows))
        cap = label(r"the trap: \ two rows cover all; \\ greedy takes columns of sizes \\ $2^{k-1}, \dots, 4, 2$ "
                    r"instead", font_size=19, color=GREY_A)
        g = VGroup(tab, cap).arrange(RIGHT, buff=0.5).next_to(lines, DOWN, buff=0.4)
        rs = a["random_setcover"]
        foot = VGroup(
            label(rf"on {len(rs)} random instances: \ greedy averaged {np.mean([r['greedy'] / r['opt'] for r in rs]):.2f} "
                  rf"$\times$ OPT, \ worst {max(r['greedy'] / r['opt'] for r in rs):.2f}", font_size=21, color=WHITE),
            label('Dinur--Steurer (2014): \\ fixed $\\varepsilon>0$, \\ $(1-\\varepsilon)\\ln n$ hardness unless $P=NP$', font_size=21, color=NO),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Now choose the fewest sets that together cover everything. <bookmark mark='a'/> The obvious way is "
            "greedy: always take the set that covers the most new things. <bookmark mark='b'/> It's never worse "
            "than H n times the best. H n is one plus a half plus a third, and so on, up to n. It grows very "
            "slowly. <bookmark mark='c'/> The proof shares out the bill. Each set costs one, and the things it "
            "newly covers split that between them. Then no set in the best solution is ever billed more than H n "
            "in all. <bookmark mark='d'/> Here's a trap. Two sets would do, and greedy is tempted by a larger one "
            "every time. On sixty random examples it does much better. <bookmark mark='e'/> Could another fast "
            "method promise clearly less? Uriel Feige, and later Irit Dinur and David Steurer, showed that none "
            "can, unless P equals NP or something nearly as surprising is true."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abc", lines[:3]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
            self.play(FadeIn(lines[3]))
            vo.wait_until("d")
            self.play(FadeIn(g))
            vo.wait_until("e")
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()
