from __future__ import annotations

from explainer import storyboard as SB
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Online(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ski()
        self.paging()
        self.lower()

    def way_in(self):
        with self.voiceover(
            "You're at the bus stop, and the bus is late. You could walk home, and that takes half an hour. "
            "<bookmark mark='a'/> If you set off, the bus may come round the corner a minute later. <bookmark "
            "mark='b'/> If you wait, it may never come. <bookmark mark='c'/> You don't know, and you can't know. "
            "Is there still a rule you won't regret too badly?"
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("clock + bus"), r"the bus is late"),
                SB.Panel(picture("bus > p1"), r"set off, and here it comes"),
                SB.Panel(picture("p1 > hourglass"), r"wait, and it never does"),
                SB.Panel(picture("coin > ?"), r"is there a rule for this?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Online: \ deciding without the future", r"How well can you do if you can't see "
                            r"ahead?", lit=(1985,), extra=((1985, r"Sleator--Tarjan competitive analysis"),), part=PART, said="Chapter eleven. Online: deciding without the future.")

    def ski(self):
        self.ask(r"Rent skis for 1 a day, or buy for 10. \\ The best strategy's worst ratio?", [r"about 1", r"about 2",
                 r"10"], 1,
                 say="Skis rent for one a day or sell for ten, and you don't know how many days you'll ski. How bad can the best "
                     "strategy be?",
                 reveal="Almost twice the optimum: rent until you've paid nearly the price, then buy.")
        o = load("online")
        B = o["B"]
        head = label(r"Ski rental", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 30, 5], y_range=[0, 22, 5], x_length=6.4, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": True, "font_size": 18}).to_edge(LEFT, buff=0.9)
        ax.shift(DOWN * 0.3)
        xl = label(r"days the season lasts", font_size=18, color=GREY_A).next_to(ax, DOWN, buff=0.1)
        yl = label(r"cost", font_size=18, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        opt = ax.plot_line_graph([r["days"] for r in o["det"]], [r["opt"] for r in o["det"]], line_color=YES,
                                 add_vertex_dots=False, stroke_width=3)
        det = ax.plot_line_graph([r["days"] for r in o["det"]], [r["cost"] for r in o["det"]], line_color=NO,
                                 add_vertex_dots=False, stroke_width=3)
        rnd = ax.plot_line_graph([r["days"] for r in o["rnd"]], [r["cost"] for r in o["rnd"]], line_color=LAM,
                                 add_vertex_dots=False, stroke_width=3)
        keys = VGroup(label(r"knowing the future: \ $\min(d, B)$", font_size=18, color=YES),
                      label(r"rent until day $B$, \ then buy", font_size=18, color=NO),
                      label(r"buy on a random day \ (expected)", font_size=18, color=LAM)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).next_to(ax, UP, buff=0.4).align_to(ax, LEFT)
        side = VGroup(
            flush(rf"renting costs 1 a day; \ buying costs $B = {B}$; \\ you don't know how long the snow lasts",
                  font_size=21, color=WHITE),
            flush(r"\textbf{competitive ratio}: \ the worst case of \\ your cost $/$ the clairvoyant's cost", font_size=21,
                  color=HEAD),
            flush(r"break-even: \ rent $B - 1$ days, \ then buy: \\ never more than $2 - 1/B$ times the best", font_size=21,
                  color=NO),
            flush('no deterministic rule improves this ratio: \\\\ end the season on its purchase day',
                  font_size=21, color=GREY_A),
            flush(rf"discrete $B=10$: \ ratio {o['discrete_ratio']:.3f}; \\ continuous/large-$B$ limit $e/(e-1)\approx{o['e_ratio']:.3f}$; \\ season fixed before the random draw",
                  font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        if side.width > 5.6:
            side.width = 5.6
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            (
            
            "The bus stop has a famous twin. You go skiing, and don't know how often. <bookmark mark='a'/> "
            "Renting skis costs one a day. Buying them costs ten. <bookmark mark='b'/> We compare you with "
            "somebody who knows the future. They pay one per day, or ten, whichever is less. And the season "
            "doesn't change to spite you. <bookmark mark='c'/> Here's a rule: rent for nine days, and then buy. "
            "At worst you pay nineteen where ten would have done. <bookmark mark='d'/> Can a fixed rule do "
            "better? No. Whenever you buy, the season can end that very day. <bookmark mark='e'/> But if you pick "
            "the day at random, in just the right way, the worst case drops to about one point five three five "
            "times, on average. And if skis cost very much more than a day's rent, it's e over e minus one, about "
            "one point five eight two."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), Create(opt), FadeIn(keys[0]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Create(det), FadeIn(keys[1]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), Create(rnd), FadeIn(keys[2]))
        self.wait(0.3)
        self.clear_scene()

    def paging(self):
        o = load("online")
        head = label(r"Paging: \ the Job's memory trace \ (Part 9)", font_size=32).to_edge(UP, buff=0.35)
        rows = [[str(r["k"]), words(r["lru"]), words(r["fifo"]), words(r["marking"]), words(r["random"]),
                 words(r["opt"]), f"{r['lru'] / r['opt']:.2f}"] for r in o["rows"]]
        tab = grid_table([r"cache $k$ lines", r"LRU", r"FIFO", r"marking", r"random", r"OPT \ (Belady)",
                          r"LRU $/$ OPT"], rows, widths=[2.2, 1.4, 1.4, 1.6, 1.5, 2.2, 1.7], row_h=0.46, font_size=21,
                         mono_cols=(), colors=[[WHITE, DATA, GREY_A, LAM, GREY_A, YES, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(rf"{words(o['requests'])} accesses to {o['distinct']} distinct 64-byte lines; \ faults when the cache "
                  r"holds $k$ of them", font_size=21, color=WHITE),
            label(r"Belady (1966): \ evict the line used \textbf{furthest in the future}: \ optimal, \ and impossible "
                  r"online", font_size=21, color=YES),
            label('finite trace outcomes for these capacities and separate seeds; \\ no universal winner',
                  font_size=21, color=DATA),
            label('marking: \\ expected $2H_k$ competitiveness for oblivious requests, \\ plus an initial additive term', font_size=21,
                  color=LAM),
        ).arrange(DOWN, buff=0.24).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            (
            
            
            "A computer's cache faces this all day. It's small. When something new has to go in, what do you "
            "throw out? <bookmark mark='a'/> Here are the hundred and fifty-five thousand two hundred and "
            "sixty-six times our Job touched its data. They fall on just ninety-two blocks of memory. <bookmark "
            "mark='b'/> If you knew the future, it would be easy. Throw out what you won't need for the longest "
            "time. That's László Bélády's rule, from 1966. <bookmark mark='c'/> Real caches don't know the "
            "future. So they throw out whatever was used longest ago, or came in first, or something at random. "
            "The table shows how each did, for several sizes. <bookmark mark='d'/> And there's one called "
            "marking. It protects what you've used lately, and throws out one of the others at random. On "
            "average, it's never far behind the one who knows the future. That doesn't make it the winner here."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25))
            for mk, n_ in zip("abcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def lower(self):
        o = load("online")
        head = label(r"Why $k$ is the best a deterministic cache can promise", font_size=30).to_edge(UP, buff=0.35)
        k = 4
        seq = list(range(k + 1)) * 3
        cells = VGroup(*[VGroup(Square(side_length=0.48, stroke_color=GREY_B, stroke_width=1.5), mono(str(p), 20, WHITE))
                         for p in seq]).arrange(RIGHT, buff=0.05)
        for c in cells:
            c[1].move_to(c[0])
        cells.next_to(head, DOWN, buff=0.5)
        cap = label(rf"$k = {k}$: \ cycle through $k + 1$ pages; \ LRU always evicts the next one needed", font_size=21,
                    color=NO).next_to(cells, DOWN, buff=0.2)
        rows = [[str(a["k"]), words(a["requests"]), words(a["lru"]), words(a["marking"]), words(a["opt"]),
                 f"{a['lru'] / a['opt']:.1f}"] for a in o["adv"]]
        tab = grid_table([r"$k$", r"requests", r"LRU faults", r"marking", r"OPT", r"LRU $/$ OPT"], rows,
                         widths=[0.9, 1.8, 2.0, 1.6, 1.4, 1.9], row_h=0.44, font_size=21, mono_cols=(),
                         colors=[[WHITE, GREY_A, NO, LAM, YES, HEAD]] * len(rows))
        tab.next_to(cap, DOWN, buff=0.4).set_x(0)
        notes = VGroup(
            label('LRU/FIFO: \\ $k$-competitive up to an additive term; \\\\ general deterministic lower bound uses a policy-adaptive request, \\ not this fixed cycle', font_size=21, color=HEAD),
            label(r"OPT evicts the page needed furthest away: \ about one fault per $k$ requests", font_size=21,
                  color=YES),
            label('model: \\ initially empty, \\ fully associative, \\ unit misses; \\ data accesses only',
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Here's how to fool a cache. <bookmark mark='a'/> It has room for four pages. Ask for five of them, "
            "round and round. The one used longest ago is always the one you need next. So it's gone, every "
            "single time. <bookmark mark='b'/> Somebody who knows the future misses only about once in four. The "
            "exact numbers are here. <bookmark mark='c'/> You can do this to any fixed rule: just ask for the "
            "page it has thrown away. So with room for k pages, no fixed rule can promise to be better than k "
            "times as bad. Two common ones keep that promise. With random choices you can promise much more, as "
            "long as nobody is watching your dice. <bookmark mark='d'/> Real programs are kinder than this. They "
            "tend to come back to the same things."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells))
            vo.wait_until("a")
            self.play(FadeIn(cap), LaggedStart(*[c[0].animate.set_fill(NO, 0.4) for c in cells], lag_ratio=0.08))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()
