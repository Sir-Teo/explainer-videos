from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: raise the price of a data feed", "How fast can you raise a price that customers find hard to escape?",
             "Chapter one. Run it. You own a data feed, or an index, that a thousand financial firms have built into their "
             "work. Every year you raise the price. How fast?", lit=("unit", "moat", "change"))
        self.board()
        self.customers()
        self.revenue()
        self.sweep()
        self.cascade()
        self.lesson()

    def board(self):
        P_ = R["run"]["params"]
        lines = VGroup(tx(f"{P_['n']:,} customers each pay ${P_['price0']:.0f} thousand a year for your feed", 18, DATA, bold=True),
                       tx(f"a rival offers something close for ${P_['alt']:.0f} thousand", 18, ALT, bold=True),
                       tx(f"leaving costs a customer a one-off sum: about ${P_['switch']:.0f} thousand for the typical one", 18, OUT, bold=True),
                       tx(f"a customer leaves when {P_['horizon']:.0f} years of the price gap exceed its cost of leaving", 18, STOCK, bold=True),
                       tx("each departure makes leaving easier for the rest", 18, RATE, bold=True),
                       tx(f"you raise the price every year, for {P_['years']} years", 18, IN, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to([0.2, 0.0, 0])
        for l_ in lines:
            if l_.width > 12.0:
                l_.scale_to_fit_width(12.0)
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/standard.py)", size=12)
        beat(self,
             "The game runs in the Works, the small model economy built in this film's code, where every number is an "
             f"assumption you could change. <bookmark mark='a'/> A thousand firms pay you {P_['price0']:.0f} thousand dollars a "
             "year each. "
             f"<bookmark mark='b'/> A rival sells something close for {P_['alt']:.0f} thousand. <bookmark mark='c'/> But leaving you "
             "is expensive: contracts, software and models all name your feed, and rebuilding them costs a typical customer about "
             f"{P_['switch']:.0f} thousand dollars once. <bookmark mark='d'/> A customer leaves when {P_['horizon']:.0f} years of the "
             "price gap add up to more than that. <bookmark mark='e'/> And each customer who leaves makes it easier for the next: "
             "the rival gets better, and people who know it get easier to hire. <bookmark mark='f'/> You set one number: how much "
             f"to raise the price each year. Hold it where it is? Raise it {100 * R['run']['best']:.0f} per cent a year, fifteen, "
             "or twenty-five? Pause here and pick one before the customers decide.",
             base=[tag], steps=list(lines))

    def customers(self):
        U = R["run"]
        b = U["best"]
        cols = {0.0: MARKET, b: IN, 0.15: STOCK, 0.25: OUT}
        names = {0.0: "no raise", b: f"{100 * b:.0f}% a year", 0.15: "15% a year", 0.25: "25% a year"}
        ser = {names[r]: ({t: k for t, k in enumerate(U["paths"][r]["customers"])}, cols[r]) for r in (0.0, b, 0.15, 0.25)}
        ch = line_chart(ser, x=(0, 14), y=(0, 1000), xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[0, 250, 500, 750, 1000],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"{v:,.0f}", ylabel="customers who stay", width=8.4, height=4.2,
                        center=(-1.2, -0.4), nudge={names[0.0]: 0.15, names[b]: 0.0, names[0.15]: 0.18, names[0.25]: -0.12})
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        steps = [VGroup(L[names[r]], Lb[names[r]]) for r in (0.0, b, 0.15, 0.25)]
        c = U["cliff"]
        beat(self,
             "Here is what the customers do. <bookmark mark='a'/> Hold the price, and almost everyone stays for ever. "
             "<bookmark mark='b'/> Raise it "
             f"{100 * b:.0f} per cent a year, and a few leave each year; the price rises two and a half times before half are gone, in year "
             f"{c[b]}. <bookmark mark='c'/> Fifteen per cent a year, and half are gone by year {c[0.15]}. <bookmark mark='d'/> "
             f"Twenty-five per cent, and the customers who stayed for years leave in a rush, half of them gone by year {c[0.25]}.",
             base=[ch.frame, tag], steps=steps)

    def revenue(self):
        U = R["run"]
        b = U["best"]
        cols = {0.0: MARKET, b: IN, 0.25: OUT}
        names = {0.0: "no raise", b: f"{100 * b:.0f}% a year", 0.25: "25% a year"}
        ser = {names[r]: ({t: v for t, v in enumerate(U["paths"][r]["revenue"])}, cols[r]) for r in (0.0, b, 0.25)}
        ch = line_chart(ser, x=(0, 14), y=(0, 160), xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[0, 40, 80, 120, 160],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"${v:.0f}m", ylabel="revenue each year", width=8.4, height=4.2,
                        center=(-1.2, -0.4))
        L, Lb = ch.lines, ch.labels
        p25 = U["paths"][0.25]["revenue"]
        pk = max(range(len(p25)), key=lambda t: p25[t])
        m = marker(ch.ax, pk, p25[pk], f"the peak: ${p25[pk]:.0f}m in year {pk}", OUT, side=UP)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Now the money. With no raise, revenue stays flat. <bookmark mark='b'/> A steady raise grows it "
             "for a decade. <bookmark mark='c'/> Twenty-five per cent a year makes the most money early, <bookmark mark='d'/> peaking "
             f"at {p25[pk]:.0f} million dollars in year {pk}, and then the business is gone.",
             base=[ch.frame, tag], steps=[VGroup(L[names[0.0]], Lb[names[0.0]]), VGroup(L[names[b]], Lb[names[b]]),
                                          VGroup(L[names[0.25]], Lb[names[0.25]]), m])

    def sweep(self):
        U = R["run"]
        S = U["sweep"]
        b = U["best"]
        ser = {"value of 15 years' revenue": ({100 * k: v for k, v in S.items()}, IN)}
        ch = line_chart(ser, x=(0, 30), y=(0, 1300), xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 400, 800, 1200],
                        xfmt=lambda v: f"{int(v)}%", yfmt=lambda v: f"${v:,.0f}m", ylabel="present value at 8%", xlabel="the yearly raise",
                        width=8.4, height=4.0, center=(-1.2, -0.3))
        L, Lb = ch.lines, ch.labels
        mk = marker(ch.ax, 100 * b, S[b], f"best: {100 * b:.0f}% a year", STOCK, side=UP)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Add up fifteen years of revenue, discounted, for every raise from nothing to thirty per cent. "
             f"<bookmark mark='b'/> The best is about {100 * b:.0f} per cent a year: {S[b]:,.0f} million dollars, against "
             f"{S[0.0]:,.0f} million for holding the price. Raise faster and you collect more sooner, but you lose the customers "
             "who would have paid for a decade.",
             base=[ch.frame, tag], steps=[VGroup(L["value of 15 years' revenue"], Lb["value of 15 years' revenue"]), mk])

    def cascade(self):
        U = R["run"]
        items = [("each departure makes leaving easier", 100 * U["best"], RATE, f"best raise {100 * U['best']:.0f}%; 25% a year: half gone by year {U['cliff'][0.25]}"),
                 ("departures do not help the rest", 100 * U["no_spill_best"], MARKET, f"best raise {100 * U['no_spill_best']:.0f}%; 25% a year: half gone by year {U['no_spill_cliff']}")]
        rows = hbars(items, max_value=14, x0=-0.6, top=0.9, row=1.2, length=4.0, size=17, bar_h=0.6)
        hd = tx("Why the cascade matters", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("the owner's real risk is not one customer leaving, but the first few", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Why so cautious? Because of the cascade. <bookmark mark='b'/> If each customer's departure did "
             f"not make leaving easier for the others, the owner could raise the price {100 * U['no_spill_best']:.0f} per cent a "
             "year. <bookmark mark='c'/> Once a rival has a few customers, it gets cheaper to follow them. So the owner of a "
             "standard has most to fear from the first few departures, not from any single one.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def lesson(self):
        lines = [("a standard is costly to leave: contracts, software and models name it", DATA),
                 ("so its owner can raise the price every year", IN),
                 ("too fast, and the customers leave together", OUT),
                 ("the cascade, not the single customer, sets the limit", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "If you picked twenty-five per cent, you collected fastest and had almost no customers left by year ten. The game in "
             "four lines. "
             "<bookmark mark='a'/> A standard is costly to leave, because contracts, software and models name it. "
             "<bookmark mark='b'/> That lets its owner raise the price year after year. <bookmark mark='c'/> Too fast, and "
             "customers leave together. <bookmark mark='d'/> The cascade, not the single customer, sets the limit.",
             base=[head("Run it: raise the price of a data feed"), tag], steps=list(g))
