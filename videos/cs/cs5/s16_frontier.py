from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs5.common import (COST, CTRL, DATA, HEAD, LIMIT, NO, PART, YES, fmt,
                                  load)


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): defending memory against Rowhammer, by probability (PARA) and
    by counting (Misra-Gries), against thresholds that keep falling; and the open problem of a provably safe, cheap
    defence."""

    def construct(self):
        self.card()
        self.way_in()
        self.falling()
        self.para()
        self.counting()
        self.attack()
        self.open()

    def way_in(self):
        with self.voiceover(
            "Somebody rides the train every day without a ticket. You can't check everyone. <bookmark mark='a'/> "
            "So toss a coin in your head: look at one traveller in fifty, chosen by chance. <bookmark mark='b'/> "
            "On any one day they'll almost surely get away with it. Over five hundred rides, they almost surely "
            "won't. <bookmark mark='c'/> It costs very little and there's nothing to remember. But almost surely "
            "isn't surely. What if one slip is all it takes?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.2, '#FF7A7A'), D.locomotive(3.2), B.crossed(D.ticket(2.0)), buff=0.6), r"no ticket, every day"),
                B.Panel(B.row(D.coin(0.9), B.people(10, '#5AC8FA', h=0.9, cols=5), D.magnifier(1.0), buff=0.7), r"check one in fifty, by chance"),
                B.Panel(B.row(B.named(B.say_(r'1 ride', '#FF7A7A', 90), r'gets away', GREY_A, 54), B.named(B.say_(r'500 rides', '#4CD98A', 90), r'caught', GREY_A, 54), buff=1.5), r"almost surely"),
                B.Panel(B.row(B.pic('shield_check', 2.4), B.say_(r'?', '#FFD166', 150), buff=0.8), r"almost surely isn't surely"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ defending memory", r"How do you protect memory that leaks?", lit=(1982, 2014, 2020, 2024), part=PART, extra=((1982, r"Misra and Gries: frequent items"), (2014, r"Rowhammer"),
                                   (2020, r"TRRespass; \ Graphene"), (2024, r"DDR5 adds PRAC")), said="Chapter fifteen. Frontier: defending memory.")

    # ------------------------------------------------------------------
    def falling(self):
        d = load("hammerdefence")
        head = label('Reported thresholds: 2014 and 2020 experiments', font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[2012, 2026, 2], y_range=[3, 6, 1], x_length=6.0, y_length=3.8, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(LEFT * 2.6 + DOWN * 0.3)
        ax.x_axis.add_numbers([2014, 2018, 2022], font_size=16, num_decimal_places=0, group_with_commas=False)
        yt = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(2012, v), LEFT, buff=0.1)
                      for v, t in ((3, r"1{,}000"), (4, r"10{,}000"), (5, r"100{,}000"))])
        yl = note(r"activations of one row before a neighbour flips \ (log scale)", font_size=18).next_to(
            ax, UP, buff=0.1).align_to(ax, LEFT)
        dots, tags = VGroup(), VGroup()
        for k, (yr, t, who) in enumerate(d["thresholds"]):
            p = ax.c2p(yr + 0.25 * k, np.log10(t))
            dots.add(Dot(p, radius=0.08, color=NO))
            tags.add(label(rf"{fmt(t)}: \ {who}", font_size=18, color=GREY_A).next_to(p, RIGHT if k != 1 else LEFT,
                                                                                    buff=0.12))
        side = VGroup(
            flush(r"smaller cells hold less charge, \\ and sit closer to their neighbours", font_size=22, color=GREY_A),
            flush(rf"one bank can activate a row \\ ${fmt(d['window'])}$ times \ between refreshes \\ (64 ms $\div$ "
                  r"46 ns)", font_size=22, color=COST),
            flush(r"so an attacker has a hundred times \\ more activations than it needs", font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "Rowhammer has become an arms race, and the numbers show who's winning. <bookmark mark='a'/> In 2014 "
            "it took a hundred and thirty-nine thousand activations to flip a bit. By 2020, a study of more than "
            "fifteen hundred chips, with their defences switched off, found newer ones that gave way at around "
            "ten thousand. The weakest of them flipped after nine thousand six hundred, shared between the two "
            "rows on either side. <bookmark mark='b'/> Smaller cells hold less charge, and they sit closer "
            "together. Many newer chips are weaker, though not every one. <bookmark mark='c'/> And an attacker "
            "has plenty to spend. Between two refreshes there's time for almost one point four million "
            "activations, if nothing else gets in the way. <bookmark mark='d'/> That's more than a hundred times "
            "what it takes."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(yt), FadeIn(yl), FadeIn(dots), FadeIn(tags))
            vo.wait_until("a")
            self.play(Indicate(dots, scale_factor=1.1))
            vo.wait_until("b")
            self.play(FadeIn(side[0]))
            vo.wait_until("c")
            self.play(FadeIn(side[1]))
            vo.wait_until("d")
            self.play(FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def para(self):
        self.ask(r"PARA: refresh a row's neighbours with probability $p$ \\ on each activation. It protects...",
                 [r"deterministically", r"with high probability", r"not at all"], 1,
                 say="The simplest defence flips a coin on every activation. How strong is its guarantee?",
                 reveal="Probabilistic: the chance of a flip falls exponentially with the threshold.")
        d = load("hammerdefence")
        head = label('Coin-toss model, inspired by PARA (2014)', font_size=36).to_edge(UP, buff=0.3)
        eqs = VGroup(
            label(r"toy model: refresh all victim neighbours with independent probability $p$", font_size=23, color=CTRL),
            MathTex(r"(1-p)^T\approx e^{-pT};\quad P_{\mathrm{year}}\le N(1-p)^T\le10^{-2}", font_size=32, color=GREY_A),
            MathTex(r"N=\left\lceil\frac{\mathrm{year}}{t_{RC}}\right\rceil,\quad p\ge1-(10^{-2}/N)^{1/T}", font_size=32, color=HEAD),
        ).arrange(DOWN, buff=0.3).move_to(UP*1.3)
        rows = VGroup()
        for k, r in enumerate(d["para"]):
            y = -0.9 - 0.42 * (k % 4)
            x = -4.6 if k < 4 else 1.0
            rows.add(VGroup(MathTex(rf"T = {fmt(r['t'])}", font_size=28, color=GREY_A).move_to([x, y, 0],
                                                                                            aligned_edge=LEFT),
                            MathTex(rf"p = {100 * r['p']:.2f}\%", font_size=28,
                                    color=YES if r["p"] < 0.01 else NO).move_to([x + 3.0, y, 0], aligned_edge=LEFT)))
        foot = label('no per-row counters; every activation can end a run; refresh cost grows as $T$ falls',
                     font_size=20, color=GREY_B).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "The simplest defence came with the discovery itself: toss a coin. <bookmark mark='a'/> Every time a "
            "row is opened, refresh its neighbours with some small chance, p. This is our simplified version of "
            "it. <bookmark mark='b'/> To win, the attacker needs T openings in a row with no refresh in between. "
            "The chance of that is one minus p, multiplied by itself T times, which shrinks very fast. <bookmark "
            "mark='c'/> How small must it be? Say we allow a one percent chance of trouble in a whole year, for "
            "each bank of memory. Count every moment in the year when such an unlucky run could end, and multiply "
            "by the chance of one. That's a safe overestimate, even though the runs overlap. <bookmark mark='d'/> "
            "If it takes a hundred and thirty-nine thousand openings to flip a bit, then p can be about three "
            "hundredths of a percent. At ten thousand, it's about four tenths of a percent. At a thousand, it's "
            "nearly four percent, and all that extra refreshing starts to cost you. This is a model, with its own "
            "assumptions. It doesn't certify a real chip."
        ) as vo:
            self.play(FadeIn(head), FadeIn(eqs[0]))
            vo.wait_until("a")
            self.play(Indicate(eqs[0], scale_factor=1.03))
            vo.wait_until("b")
            self.play(Write(eqs[1]))
            vo.wait_until("c")
            self.play(Write(eqs[2]))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.2), run_time=2.0)
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def counting(self):
        d = load("hammerdefence")
        with self.voiceover(
            
            "The other way is to count. A counter for every row would mean millions of them. But we only care "
            "about the rows that are opened very often, and in 1982 Jayadev Misra and David Gries found a way to "
            "catch those with a handful of counters. <bookmark mark='a'/> Keep k counters. If a row already has "
            "one, add one to it. If not, give it a free counter. And if none is free, every counter goes down by "
            "one, and any that reach zero are freed. When you've refreshed a row's neighbours, free its counter "
            "too. <bookmark mark='b'/> Each time the counters go down, k plus one openings have cancelled out. "
            "That can't happen very often, so no count can be far below the truth. <bookmark mark='c'/> So "
            "refresh the neighbours when a count reaches half the limit. With enough counters, at least two W "
            "over T for W openings, no row in this model can ever reach the limit unnoticed. <bookmark mark='d'/> "
            "At the 2014 limit, twenty counters per bank will do. At ten thousand, it takes two hundred and "
            "seventy-seven. At a thousand, nearly three thousand. A 2020 design called Graphene is built on the "
            "same idea, and it deals with real-world details that our toy leaves out."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.magnifier(), B.table_(), h=2.6, w=3.6, buff=0.7), r"don't count every row: just the frequent ones"),
                B.Panel(B.pair(B.pic("blocks_tower"), B.say_(r"$+1$", "#FF7A7A"), B.say_(r"-1", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"a few counters: add one, or all lose one"),
                B.Panel(B.pair(B.pic("snip"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"each loss is small, so no count is far out"),
                B.Panel(B.pair(B.pic("bell_ring"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"half the limit? refresh the neighbours"),
                B.Panel(B.bars([(20, r"20", r"in 2014", "#FF9F43"), (277, r"277", r"10{,}000", "#48D6C8"), (3000, r"3000", r"1{,}000", "#FF7AC6")], width=1.5, buff=1.6, size=48), r"counters each bank needs, as the limit falls"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def attack(self):
        d = load("hammerdefence")
        head = label(r"Too few counters: \ the many-sided attack", font_size=36).to_edge(UP, buff=0.3)
        sub = label(rf"simulated: \ {d['sim_aggressors']} aggressor rows in turn, \ one benign access in eight, \ "
                    rf"threshold ${fmt(d['sim_t'])}$, \ one refresh window", font_size=20,
                    color=GREY_B).next_to(head, DOWN, buff=0.15)
        bars = VGroup()
        top = max(s["max_unrefreshed"] for s in d["sim"])
        for k, s in enumerate(d["sim"]):
            y = 1.1 - 0.85 * k
            w = 7.0 * s["max_unrefreshed"] / top
            r = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=NO if s["flips"] else YES,
                          fill_opacity=0.75).move_to([-3.0 + w / 2, y, 0])
            bars.add(VGroup(label(rf"$k = {s['k']}$", font_size=22, color=GREY_A).next_to([-3.1, y, 0], LEFT, buff=0.1),
                            r, label(rf"${fmt(s['max_unrefreshed'])}$" + (r" \ above T" if s["flips"] else r" \ below T"),
                                     font_size=20, color=NO if s["flips"] else YES).next_to(r, RIGHT, buff=0.12)))
        tl = DashedLine([-3.0 + 7.0 * d["sim_t"] / top, 1.5, 0], [-3.0 + 7.0 * d["sim_t"] / top, -1.9, 0],
                        color=LIMIT, stroke_width=2)
        tll = label(r"threshold", font_size=18, color=LIMIT).next_to(tl, DOWN, buff=0.08)
        notes = VGroup(
            label(r"TRRespass (Frigo et al., 2020): many-sided patterns defeated several deployed trackers; \\ this simulation is a teaching model, not a reproduction of those implementations", font_size=19, color=GREY_A),
            label(r"64 counters passed this trace; $k=277$ is sufficient for this bounded-window model", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "What happens with too few counters? <bookmark mark='a'/> We simulated an attacker who hammers twenty "
            "rows in turn, with ordinary traffic mixed in, for one refresh window, against trackers of different "
            "sizes. <bookmark mark='b'/> With four or sixteen counters, the twenty rows keep knocking each other "
            "out of the table, nothing is ever refreshed, and each aggressor reaches sixty thousand activations, "
            "six times the threshold. <bookmark mark='c'/> This illustrates the many-sided idea investigated by "
            "TRRespass in 2020, rather than reproducing its proprietary hardware trackers: the manufacturers' "
            "trackers had only a few counters, and hammering many rows at once broke them. <bookmark mark='d'/> "
            "Sixty-four counters happened to survive this particular pattern; two hundred and seventy-seven is a "
            "sufficient choice from our conservative bound for this one-window model. Measured luck is not "
            "a guarantee; a proof is."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sub))
            vo.wait_until("a")
            self.play(Create(tl), FadeIn(tll))
            vo.wait_until("b")
            self.play(LaggedStart(*[AnimationGroup(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2]))
                                    for b in bars[:2]], lag_ratio=0.3), run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(LaggedStart(*[AnimationGroup(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2]))
                                    for b in bars[2:]], lag_ratio=0.3), run_time=1.5)
            self.play(FadeIn(notes[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def open(self):
        with self.voiceover(
            
            "So where does this stand? <bookmark mark='a'/> In 2021 and 2023, researchers found that the damage "
            "can reach rows further away, and that holding a row open for a long time makes a flip easier. "
            "<bookmark mark='b'/> In 2024 the DDR5 memory standard added a scheme called PRAC. Every row gets a "
            "counter, and the chip can ask for a pause. How safe that is still depends on the details. <bookmark "
            "mark='c'/> Another design from 2024, CoMeT, counts with a clever sketch that sometimes counts too "
            "high, but by its own rules never too low. The cost is some wasted refreshes. <bookmark mark='d'/> As "
            "of November 2026, a good research question is how to prove that a complete defence works. A preprint "
            "called AutoPRAC, from June 2026, reports that an automatic checker found a flaw in one proposed PRAC "
            "design. That's their claim, and we haven't checked it. What's wanted is a proof, at a price a chip "
            "can afford."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"where the research stands", HEAD),
                B.Panel(B.row(B.named(pix.over(*[pix.cells([""] * 7, colors=[c] * 7, lit=() if k == 1 else range(7), hue=c, side=0.55) for k, c in enumerate((HEAD, GREY_D, NO))], buff=0.05), r"farther rows", NO, 50), B.named(B.row(pix.cells([""] * 7, color=HEAD, lit=range(7), hue=HEAD, side=0.55), B.pic("hourglass", 1.6), buff=0.4), r"or one held open", NO, 50), buff=1.2), r"2021, 2023: new ways to disturb a row", NO),
                B.Panel(B.row(pix.over(*[B.row(pix.cells([""] * 6, color=GREY_B, side=0.6), pix.cells((t,), color=CTRL, lit=(0,) if t == "512" else (), side=0.9, size=40), buff=0.2) for t in ("3", "512", "7")], buff=0.12), B.arrow(), pix.box(r"back off", CTRL, 66), buff=0.8), r"PRAC: count each row, and ask for a pause", CTRL),
                B.Panel(B.row(pix.math(r"\text{count} \ge \text{truth}", DATA, 130), pix.tick(1.1), buff=0.8), r"CoMeT: a sketch that may overcount, never under", DATA),
                B.Panel(B.row(B.pic("shield_check", 2.4), D.magnifier(1.1), D.price_tag("$$$", 2.2, HEAD), buff=0.8), r"prove the whole defence, at a price we can pay", HEAD),
            ])
        self.clear_scene()
