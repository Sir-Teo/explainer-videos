from __future__ import annotations

import random

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class HighDim(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.curse()
        self.hnsw()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "In a row of houses, you have two neighbours. <bookmark mark='a'/> In a field of plots, you have "
            "eight around you. <bookmark mark='b'/> In a block of flats, count above and below too, and it's "
            "twenty-six. <bookmark mark='c'/> Every new direction multiplies it by about three. With twenty "
            "directions, there are over three billion places next door. Where would you even begin to look?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house*3"), r"two neighbours"),
                B.Panel(pix.grid([[1,1,1],[1,0,1],[1,1,1]], side=0.95), r"eight neighbours"),
                B.Panel(B.row(*[pix.grid([[1,1,1],[1,m,1],[1,1,1]], side=0.6) for m in (1,0,1)], buff=0.5), r"twenty-six"),
                B.Panel(B.row(B.say_(r'$3^{20}-1$', '#FFD166', 90), B.say_(r'=', '#FFFFFF', 90), B.say_(r'3{,}486{,}784{,}400', '#FF7A7A', 90), buff=0.4), r"next door, in twenty directions"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"High dimensions", r"Why does geometry break in a thousand dimensions?", lit=(1998, 2016), extra=((1998, r"Indyk--Motwani LSH"), (2016, r"HNSW")), part=PART, said="Chapter twelve. High dimensions.")

    def curse(self):
        self.ask(r"Random points in 1000 dimensions. \\ The nearest and farthest distances from a query are...",
                 [r"very different", r"nearly equal"], 1,
                 say="Random points in a thousand dimensions. How do the nearest and farthest distances from a query compare?",
                 reveal="Nearly equal: distances concentrate, which is the curse of dimensionality.")
        d = load("highdim")
        head = label(r"The curse of dimensionality", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["d"]), f"{r['ratio']:.2f}" if r["ratio"] < 100 else words(round(r["ratio"]))] for r in d["conc"]]
        t1 = grid_table([r"dimension $d$", r"farthest $/$ nearest"], rows, widths=[2.2, 2.6], row_h=0.38, font_size=21,
                        mono_cols=(), colors=[[WHITE, LAM]] * len(rows))
        cap1 = label(r"2,000 random points in the unit cube, \\ distances from one random query", font_size=19,
                     color=GREY_A)
        VGroup(t1, cap1.next_to(t1, DOWN, buff=0.2)).to_edge(LEFT, buff=0.7).next_to(head, DOWN, buff=0.4).to_edge(
            LEFT, buff=0.7)
        kd = d["kd"]
        bars = VGroup()
        for k, r in enumerate(kd):
            h = 4.0 * r["share"]
            b = Rectangle(width=0.55, height=max(h, 0.02), stroke_width=0, fill_color=NO if r["share"] > 0.5 else YES,
                          fill_opacity=0.85)
            b.move_to([1.0 + k * 0.95, -2.3 + b.height / 2, 0])
            bars.add(VGroup(b, mono(str(r["d"]), 18, WHITE).next_to(b, DOWN, buff=0.1).set_y(-2.55),
                            label(f"{100 * r['share']:.2f}\\%" if r["share"] < 0.01 else (f"{100 * r['share']:.1f}\\%" if r["share"] < 0.1
                                  else f"{100 * r['share']:.0f}\\%"),
                                  font_size=18, color=GREY_A).next_to(b, UP, buff=0.08)))
        base = Line([0.6, -2.3, 0], [6.6, -2.3, 0], color=GREY_B, stroke_width=1.5)
        cap2 = label(rf"share of a kd-tree's nodes visited \\ to find one nearest neighbour \ ($n = {words(d['kd_n'])}$)",
                     font_size=19, color=GREY_A).move_to([3.6, 2.3, 0])
        dl = label(r"dimension $d$", font_size=18, color=GREY_A).move_to([3.6, -3.05, 0])
        with self.voiceover(
            
            "Why would anyone need so many directions? Because a language model turns every word and picture into "
            "a list of hundreds of numbers, and then asks: what's nearby? <bookmark mark='a'/> Here are the "
            "distances from one random point to two thousand others. In few dimensions, some are near and some "
            "are far. In many, they're all nearly the same. <bookmark mark='b'/> So our clever boxes stop "
            "helping. By twenty-four dimensions, the search has to open every one. <bookmark mark='c'/> That's "
            "how it goes with random points. Real data is often kinder, and if a good answer will do in place of "
            "the best, there are ways."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*t1.cells[0])), FadeIn(t1.rule), FadeIn(cap1),
                      FadeIn(VGroup(*t1.cells[1])), run_time=1.2)
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in t1.cells[2:]], lag_ratio=0.2), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(cap2), Create(base), FadeIn(dl),
                      LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.25), run_time=3.0)
            vo.wait_until("c")
            self.play(Indicate(bars[-1], color=NO))
        self.wait(0.3)
        self.clear_scene()

    def hnsw(self):
        d = load("highdim")
        head = label(r"Navigable small worlds", font_size=34).to_edge(UP, buff=0.3)
        rng = random.Random(3)
        layers = VGroup()
        nodes = {}
        counts = [3, 7, 16]
        ys = [1.8, 0.2, -1.6]
        pts0 = [(rng.uniform(-6.2, 0.4), rng.uniform(-0.45, 0.45)) for _ in range(counts[2])]
        chosen = [pts0]
        for L in (1, 0):
            chosen.insert(0, rng.sample(chosen[0], counts[L]))
        for L, (pts, y) in enumerate(zip(chosen, ys)):
            plane = Polygon([-6.6, y - 0.6, 0], [0.8, y - 0.6, 0], [1.4, y + 0.6, 0], [-6.0, y + 0.6, 0],
                            color=GREY_D, stroke_width=1).set_fill(GREY_E, 0.25)
            ds = VGroup(*[Dot([x, y + yy, 0], radius=0.06, color=[HEAD, LAM, DATA][L]) for x, yy in pts])
            es = VGroup()
            srt = sorted(pts)
            for i in range(len(srt) - 1):
                es.add(Line([srt[i][0], y + srt[i][1], 0], [srt[i + 1][0], y + srt[i + 1][1], 0], color=GREY_B,
                            stroke_width=1.2))
            for i in range(len(srt) - 2):
                if rng.random() < 0.5:
                    es.add(Line([srt[i][0], y + srt[i][1], 0], [srt[i + 2][0], y + srt[i + 2][1], 0], color=GREY_B,
                                stroke_width=1.0))
            layers.add(VGroup(plane, es, ds))
            nodes[L] = [(x, y + yy) for x, yy in pts]
        q = (-1.2, -1.6 + 0.3)
        qd = Star(n=5, outer_radius=0.14, inner_radius=0.06, color=NO, fill_opacity=1).move_to([q[0], q[1], 0])
        path = []
        cur = nodes[0][0]
        for L in range(3):
            if L > 0:
                path.append(((cur[0], cur[1]), (cur[0], cur[1] - (ys[L - 1] - ys[L]))))
                cur = (cur[0], cur[1] - (ys[L - 1] - ys[L]))
            best = min(nodes[L], key=lambda p: (p[0] - q[0]) ** 2)
            path.append((cur, best))
            cur = best
        arrows = VGroup(*[Arrow([a[0], a[1], 0], [b[0], b[1], 0], buff=0.06, color=NO, stroke_width=3,
                                max_tip_length_to_length_ratio=0.15) for a, b in path if np.hypot(a[0] - b[0], a[1] - b[1]) > 0.05])
        side = VGroup(
            flush(r"build a graph: \ each point linked to a few \\ near neighbours, \ in diverse directions",
                  font_size=21, color=WHITE),
            flush(r"search greedily: \ step to whichever neighbour \\ is closer to the query", font_size=21,
                  color=LAM),
            flush(r"HNSW \ (Malkov and Yashunin, 2016): \\ sparser layers above, \ like a skip list \\ (Part 17)",
                  font_size=21, color=HEAD),
            flush(rf"ours: \ {words(d['nsw_n'])} points, \ 16 dimensions; \\ layers of " +
                  r", \ ".join(words(x) for x in d["levels"]), font_size=21, color=DATA),
            flush('teaching HNSW-style graph; \\\\ practical indexes use additional engineering', font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        if side.width > 5.4:
            side.width = 5.4
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "One way is to ask around, as you would in a strange town. <bookmark mark='a'/> Join every point to a "
            "few others close by, in different directions. <bookmark mark='b'/> To search, start anywhere, and "
            "keep moving to whoever is closer to what you want. Keep a short list of the best so far. <bookmark "
            "mark='c'/> Malkov and Yashunin added upper floors, with fewer points and longer jumps. You start at "
            "the top, and come down as you get near. This picture is only a sketch. <bookmark mark='d'/> Ours has "
            "sixteen dimensions, and the number of points on each floor is on the screen. <bookmark mark='e'/> "
            "Search engines use versions of this every day. It usually works very well. Nobody can promise it, "
            "and some inputs defeat it."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(l_) for l_ in layers[::-1]], lag_ratio=0.3), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeIn(side[0]), Indicate(layers[2][1], color=WHITE))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), FadeIn(qd))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.5), run_time=3.0)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("highdim")
        head = label(r"Recall of the true 10 nearest, \ against distance computations", font_size=30).to_edge(UP, buff=0.35)
        rows = []
        for a, b in zip(d["nsw"], d["hnsw"]):
            rows.append([str(a["ef"]), f"{100 * a['recall']:.1f}\\%", f"{a['evals']:.0f}", f"{100 * b['recall']:.1f}\\%",
                         f"{b['evals']:.0f}"])
        tab = grid_table([r"beam width", r"one layer, \ nearest links", r"computations", r"HNSW, \ diverse links",
                          r"computations"], rows, widths=[2.0, 3.4, 2.2, 3.2, 2.2], row_h=0.48, font_size=21,
                         mono_cols=(), colors=[[WHITE, NO, GREY_A, YES, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label(rf"brute force: \ {words(d['nsw_n'])} computations per query, \ always right", font_size=22,
                  color=WHITE),
            label(r"linking each point to its nearest neighbours only strands searches inside clusters", font_size=22,
                  color=NO),
            label('mean recall@10 over 100 queries; \\ counts include query distance evaluations only', font_size=22,
                  color=YES),
            label(r"in practice: \ FAISS, \ pgvector, \ Milvus, \ Lucene; \ the retrieval in \textit{AI, Built}",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.28).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "How good is asking around? We put a hundred questions, and compared the answers with the true ten "
            "nearest. <bookmark mark='a'/> Checking everything takes twenty thousand distances for each question. "
            "<bookmark mark='b'/> Here are two kinds of network: one where points know only their closest "
            "neighbours, and one with floors and links in many directions. <bookmark mark='c'/> The score is how "
            "many of the true ten you find, on average. The one with varied links does better, for far less work "
            "than checking everything. We count distances here, and not seconds. <bookmark mark='d'/> FAISS, "
            "pgvector, Milvus and Lucene are well-known programs of this kind. We haven't tested them."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]), *[FadeIn(VGroup(*r[:3])) for r in tab.cells[1:]])
            vo.wait_until("c")
            self.play(FadeIn(notes[2]), *[FadeIn(VGroup(*r[3:])) for r in tab.cells[1:]])
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
