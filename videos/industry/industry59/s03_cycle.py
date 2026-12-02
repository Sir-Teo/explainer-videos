from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Cycle(VoiceoverScene):
    def construct(self):
        card(self, 2, "The life cycle, measured", "What are the stages from birth to maturity?",
             "Chapter two. The life cycle, measured. Let the Works run a whole industry: not twenty chosen entrants, but "
             "anyone who thinks they can make money.", lit=("change",))
        self.flows()
        self.stages()
        self.price()
        self.concentration()
        self.cohorts()
        self.record()
        self.lesson_()

    def flows(self):
        C = R["cycle"]
        n = len(C["firms"])
        ser = {"producers": ({float(t): v for t, v in enumerate(C["firms"])}, NEW),
               "entering": ({float(t): v for t, v in enumerate(C["entry"])}, LIVE),
               "leaving": ({float(t): v for t, v in enumerate(C["exit"])}, DEAD)}
        ch = line_chart(ser, x=(0, n - 1), y=(0, 80), xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 20, 40, 60, 80],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}", ylabel="the Works' industry: producers, entries and exits a year",
                        width=8.2, height=4.4, center=(-1.0, -0.35), nudge={"entering": 0.15, "leaving": -0.15})
        tag = estimate_tag("the Works: each year eight would-be entrants; every figure this series' assumption", size=12)
        beat(self,
             "<bookmark mark='a'/> Each year eight would-be producers look at the market and enter if they can make it for "
             f"less than the price. Over sixty years {C['entrants']} try. <bookmark mark='b'/> Entry is steady at first and "
             f"stops after year {C['last_entry']}: by then a newcomer, starting small, can no longer win enough of the market "
             "to keep dealers and buyers. <bookmark mark='c'/> Exits come later, in waves: the shakeout.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["producers"], ch.labels["producers"]),
                                          VGroup(ch.lines["entering"], ch.labels["entering"]),
                                          VGroup(ch.lines["leaving"], ch.labels["leaving"])])

    def stages(self):
        C = R["cycle"]
        lines = [("birth: a few producers, a primitive product, a high price", NEW),
                 (f"growth: entry floods in; producers peak at {C['peak']} in year {C['peak_year']}", LIVE),
                 ("shakeout: entry stops, the small and the dear leave", DEAD),
                 (f"maturity: {C['survivors']} producers, the top four with {C['top4']:.0f}% of output", CORE)]
        lines_beat(self,
                   "<bookmark mark='a'/> Four stages. Birth: a few producers and a high price. <bookmark mark='b'/> Growth: "
                   f"entry floods in, and the number of producers peaks, here at {C['peak']}. <bookmark mark='c'/> Shakeout: "
                   "entry stops, and the small and the dear leave, year after year. <bookmark mark='d'/> Maturity: a handful "
                   f"of producers, here {C['survivors']}, the four largest with {C['top4']:.0f} per cent of the output.",
                   lines, "the Works; the stages after Klepper (1996) and Utterback (1994)")

    def price(self):
        C = R["cycle"]
        n = len(C["price"])
        ser = {"price": ({float(t): v for t, v in enumerate(C["price"])}, CASH)}
        ch = line_chart(ser, x=(0, n - 1), y=(0, 1.2), xticks=[0, 10, 20, 30, 40, 50, 59], yticks=[0, 0.3, 0.6, 0.9, 1.2],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.1f}", ylabel="price, where 1 is a first entrant's cost",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Underneath is the price. For twenty years it hovers near a first entrant's cost: demand "
             "is racing ahead, and the crowd of small producers can only just keep up. <bookmark mark='b'/> Then the market's "
             "growth slows, the survivors grow and get cheaper, and the price falls to the lowest cost the technology allows. "
             "Once it is below what any newcomer can manage, nobody new would come in even if they could start big: the door "
             "closes from the inside.",
             base=[ch.frame, tag], steps=[ch.lines["price"], VGroup()])

    def concentration(self):
        C = R["cycle"]
        T = C["top4_path"]
        ser = {"top four": ({float(t): 100 * v for t, v in enumerate(T)}, CORE)}
        ch = line_chart(ser, x=(0, len(T) - 1), y=(0, 100), xticks=[0, 10, 20, 30, 40, 50, 59], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}%", ylabel="the Works' industry: the four largest producers' share of output",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        tag = estimate_tag("the Works", size=12)
        low = min(T[:25])
        beat(self,
             "<bookmark mark='a'/> Concentration follows a U. At birth a few producers make everything; in the rush the four "
             f"largest fall to about {100 * low:.0f} per cent of output; <bookmark mark='b'/> after the shakeout they climb "
             f"back to about {100 * T[-1]:.0f}. The same industry is competitive in its youth and an oligopoly in its maturity, "
             "which is why a snapshot of either says little about the other.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["top four"], ch.labels["top four"]), VGroup()])

    def cohorts(self):
        S = R["cycle"]["survival"]
        labels = {0: "entered in years 0-4", 1: "years 5-9", 2: "years 10-14", 3: "years 15-19", 4: "years 20-24", 5: "years 25-29"}
        items = [(labels[b], v, LIVE if v > 5 else DEAD, f"{v:.1f}%") for b, v in S.items()]
        rows = hbars(items, max_value=20, x0=0.8, top=1.8, row=0.72, length=5.0, size=17, bar_h=0.42)
        hd = tx("Share of entrants still producing in year 60, by when they entered (forty runs)", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        fit(hd)
        tag = estimate_tag("the Works: forty industries with different random draws", size=12)
        beat(self,
             "<bookmark mark='a'/> Run forty such industries and ask who survives. <bookmark mark='b'/> Of the producers "
             f"that entered in the first five years, about {S[0]:.0f} per cent are still there at year sixty; of those that "
             f"entered in years five to nine, {S[1]:.0f} per cent; <bookmark mark='c'/> of later entrants, almost none.",
             base=[rows.axis, hd, tag], steps=[VGroup(), VGroup(rows[0], rows[1]), VGroup(*rows[2:])])

    def record(self):
        lines = [("tyres: producers grew for 25 years, then fell sharply", NEW),
                 ("'earlier-entering and larger firms survived longer'", LIVE),
                 ("firm numbers 'first rise, then later fall' (Jovanovic and MacDonald)", CORE),
                 ("the number of firms and of product innovations 'eventually wither' (Klepper)", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> The record says the same. In tyres, producers grew for twenty-five years, then fell "
                   "sharply, <bookmark mark='b'/> and the firms that entered earlier and were larger survived longer. "
                   "<bookmark mark='c'/> Boyan Jovanovic and Glenn MacDonald modelled the rise and fall with the same data. "
                   "<bookmark mark='d'/> And Klepper summarized the regularities: over time firms spend more on improving how "
                   "they make the product, while the number of firms and of new product ideas eventually wither.",
                   lines, "Klepper and Simons (2000); Jovanovic and MacDonald (1994); Klepper (1996): abstracts via RePEc")

    def lesson_(self):
        lesson(self, "The life cycle, measured",
               [("birth, growth, shakeout, maturity", NEW),
                ("entry stops when newcomers can start neither big enough nor cheap enough", CASH),
                ("early entrants survive far more often than late ones", LIVE),
                ("the tyre industry, and others, followed the same path", CORE)],
               "So: <bookmark mark='a'/> an industry is born, grows, shakes out and matures. <bookmark mark='b'/> Entry stops "
               "when newcomers can start neither big enough to keep buyers nor cheap enough to beat the price. "
               "<bookmark mark='c'/> Early entrants survive far more "
               "often than late ones. <bookmark mark='d'/> And the tyre industry, among others, followed the same path.")
