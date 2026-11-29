from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


def _demand(n: int, hours: int = 96, seed: int = 11) -> np.ndarray:
    """``n`` customers' hourly demand, each with mean 1: a daily cycle at a random hour plus noise (illustration)."""
    rng = np.random.default_rng(seed)
    t = np.arange(hours)
    phase = rng.uniform(0, 24, n)
    amp = rng.uniform(0.3, 0.7, n)
    d = 1 + amp[:, None] * np.sin(2 * np.pi * (t[None, :] - phase[:, None]) / 24) + 0.25 * rng.standard_normal((n, hours))
    return np.clip(d, 0.05, None)


class Pooling(VoiceoverScene):
    def construct(self):
        card(self, 4, "Pooling: why the big get cheaper", "Why does a cloud with more customers need fewer computers for each?",
             "Chapter four. Pooling. The deepest reason the cloud exists: many customers' peaks, added together, are "
             "smoother than any one of them.", lit=("unit", "moat"))
        self.one()
        self.many()
        self.curve()
        self.menu()
        self.lesson()

    def _chart(self, y, col, label, center, cap=None):
        hrs = len(y)
        ax = Axes(x_range=[0, hrs, 24], y_range=[0, float(cap or y.max()) * 1.1, float(cap or y.max()) * 1.1 / 2], x_length=5.4, y_length=2.6,
                  axis_config=dict(color=GREY_B, stroke_width=1.5, include_ticks=False)).move_to(center)
        line = ax.plot_line_graph(list(range(hrs)), list(y), line_color=col, add_vertex_dots=False, stroke_width=2.5)
        lab = tx(label, 15, col, bold=True).next_to(ax, UP, buff=0.1)
        return ax, line, lab

    def one(self):
        d = _demand(1)[0]
        ax, line, lab = self._chart(d, AWS, "one company's demand, four days", [-3.3, 0.3, 0])
        peak = DashedLine(ax.c2p(0, d.max()), ax.c2p(len(d), d.max()), color=LOSS, stroke_width=2)
        pl = tx(f"what it must own: its peak, {d.max():.1f}x its average", 14, LOSS, bold=True).next_to(peak, UP, buff=0.05).shift(RIGHT * 0.4)
        use = tx(f"its computers are busy {100 * d.mean() / d.max():.0f}% of the time", 18, WHITE, bold=True).move_to([3.3, 0.3, 0])
        tag = estimate_tag("this series' illustration: a daily cycle plus noise", size=12)
        beat(self,
             "Picture one company running its own computers. <bookmark mark='a'/> Its demand rises and falls with the day, "
             "and jumps about on top of that. <bookmark mark='b'/> It must own enough for its busiest hour, or its website "
             f"falls over. <bookmark mark='c'/> So most of the time most of its computers sit idle: on this illustration they "
             f"do useful work {100 * d.mean() / d.max():.0f} per cent of the time.",
             base=[ax, tag], steps=[VGroup(line, lab), VGroup(peak, pl), use])

    def many(self):
        D = _demand(200)
        tot = D.sum(axis=0) / 200
        ax, line, lab = self._chart(tot, GCP, "two hundred companies' demand, per company", [-3.3, 0.3, 0], cap=_demand(1)[0].max())
        peak = DashedLine(ax.c2p(0, tot.max()), ax.c2p(len(tot), tot.max()), color=PROFIT, stroke_width=2)
        pl = tx(f"the pool's peak: {tot.max():.2f}x the average", 14, PROFIT, bold=True).next_to(peak, UP, buff=0.05).shift(RIGHT * 0.4)
        use = tx(f"shared computers are busy {100 * tot.mean() / tot.max():.0f}% of the time", 18, WHITE, bold=True).move_to([3.3, 0.3, 0])
        tag = estimate_tag("this series' illustration: two hundred such companies, peaking at different hours", size=12)
        beat(self,
             "Now put two hundred such companies on the same computers. <bookmark mark='a'/> They peak at different hours and "
             "their surprises are independent, so the bumps cancel: per company, the total is nearly flat. "
             f"<bookmark mark='b'/> The pool's peak is only {100 * (tot.max() - 1):.0f} per cent above its average. "
             f"<bookmark mark='c'/> So shared computers can be busy {100 * tot.mean() / tot.max():.0f} per cent of the time. The "
             "same work needs far fewer machines.",
             base=[ax, tag], steps=[VGroup(line, lab), VGroup(peak, pl), use])

    def curve(self):
        P = R["pooling"]
        xs = sorted(P)
        u = {np.log10(n): 100 * P[n]["util_pooled"] for n in xs}
        ch = line_chart({"capacity in use": (u, PROFIT)}, x=(0, 4), y=(40, 100), xticks=[0, 1, 2, 3, 4], yticks=[40, 60, 80, 100],
                        xfmt=lambda v: f"{10 ** v:,.0f}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="share of capacity in use, peaks covered 99% of the time", width=8.4, height=4.2, center=(-1.0, -0.4))
        xl = tx("customers sharing the computers (log scale)", 14, GREY_B).next_to(ch.ax, DOWN, buff=0.45)
        m1 = marker(ch.ax, 0, 100 * P[1]["util_pooled"], f"alone: {100 * P[1]['util_pooled']:.0f}%", LOSS, side=UR)
        m2 = marker(ch.ax, 2, 100 * P[100]["util_pooled"], f"100: {100 * P[100]['util_pooled']:.0f}%", STOCK, side=DR)
        m3 = marker(ch.ax, 4, 100 * P[10000]["util_pooled"], f"10,000: {100 * P[10000]['util_pooled']:.0f}%", PROFIT, side=DL)
        tag = estimate_tag("the Works: independent customers, demand varying by half its average (works/cloud.py, pooling)", size=12)
        beat(self,
             "The arithmetic is the square-root law of insurance. A customer's swings grow with their size, but the swings "
             "of many independent customers grow only with the square root of their number. <bookmark mark='a'/> One "
             f"customer alone keeps {100 * P[1]['util_pooled']:.0f} per cent of its capacity busy. <bookmark mark='b'/> A hundred "
             f"sharing, {100 * P[100]['util_pooled']:.0f} per cent. <bookmark mark='c'/> Ten thousand, "
             f"{100 * P[10000]['util_pooled']:.0f}. <bookmark mark='d'/> That is the cloud's advantage over a company's own "
             "server room, and it favours the biggest pool. In this series' reading, it is the main reason the business has "
             "so few giants.",
             base=[ch.frame, xl, tag], steps=[VGroup(*ch.lines.values(), *ch.labels.values()), m1, m2, VGroup(m3)])

    def menu(self):
        rows = [["how you rent", "what you promise", "what you get"],
                ["on demand", "nothing: pay by the second", "the full price"],
                ["reserved or committed", "a year or three of spending", "a discount"],
                ["spot", "to be thrown off at short notice", "the deepest discount: idle capacity"],
                ["taking data out", "", "a charge per gigabyte to leave"]]
        cols = [None, [AWS, GREY_A, LOSS], [STOCK, GREY_A, PROFIT], [GCP, GREY_A, PROFIT], [NET, GREY_A, LOSS]]
        t = table(rows, col_x=[-5.8, -2.4, 1.6], top=1.6, row_h=0.8, size=18, colors=cols)
        hd = tx("The price menu: how a cloud sells its idle fifth", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("this series' summary of the clouds' published price structures", size=12)
        beat(self,
             "The price list is built around the same problem. <bookmark mark='a'/> Rent on demand and you promise nothing "
             "and pay the most. <bookmark mark='b'/> Promise a year or three of spending and you get a discount, and the "
             "cloud gets the forecast it needs to build. <bookmark mark='c'/> Accept being thrown off at short notice and you "
             "get the spare capacity that is idle anyway, at the deepest discount of all. <bookmark mark='d'/> And moving your "
             "data out to another provider is charged by the gigabyte, while moving it in is usually free: a small fee that "
             "makes leaving expensive.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def lesson(self):
        lines = [("one company must own its peak; a pool owns the peak of the sum", GCP),
                 ("swings grow with the square root of the customers, not their number", PROFIT),
                 ("so the biggest pool keeps its computers busiest", STOCK),
                 ("the price menu sells forecasts, idle hours and staying", AWS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "So: <bookmark mark='a'/> one company must own its own peak, while a pool owns only the peak of the sum. "
             "<bookmark mark='b'/> Swings grow with the square root of the number of customers. <bookmark mark='c'/> So the "
             "biggest pool keeps its computers busiest, and is cheapest. <bookmark mark='d'/> And the price menu sells "
             "three things: a forecast, the idle hours, and staying put.",
             base=[head("Pooling: what the arithmetic says")], steps=list(g))
