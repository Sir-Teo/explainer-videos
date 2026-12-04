from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Web(VoiceoverScene):
    def construct(self):
        card(self, 2, "Chains are webs", "Why don't firms know where their parts come from?",
             "Chapter two. Chains are webs. People speak of supply chains, as if each product had one line of suppliers. In "
             "fact each firm buys from many, who each buy from many more, and the lines cross.", lit=("make",))
        self.tiers()
        self.visibility()
        self.rules()
        self.complements()
        self.prices()
        self.lesson_()

    def tiers(self):
        tiers = [("tier 1", "the firms a car maker buys from directly: a few hundred", CAR),
                 ("tier 2", "their suppliers: thousands", NODE),
                 ("tier 3 and beyond", "materials, chemicals, tools: tens of thousands, often the same few at the bottom", STOCK)]
        g = VGroup(*[VGroup(tx(a, 19, c, bold=True), tx(b, 16, GREY_A)).arrange(RIGHT, buff=0.3) for a, b, c in tiers]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        car = draw.car(1.6).move_to([0, 2.5, 0])
        tag = estimate_tag("this series' sketch; the counts are illustrative, not measured", size=12)
        beat(self,
             "<bookmark mark='a'/> A car maker buys directly from its first tier of suppliers: the makers of seats, brakes and "
             "electronics. <bookmark mark='b'/> They buy from a second tier, many more firms. <bookmark mark='c'/> And below "
             "them, chemicals, metals, chips and tools, made by tens of thousands of firms, and often, at the very bottom, by "
             "the same few plants for everyone.",
             base=[car, tag], steps=list(g))

    def visibility(self):
        lines = VGroup(tx("a firm knows its own suppliers", 19, SAFE, bold=True),
                       tx("it rarely knows its suppliers' suppliers", 19, STOCK, bold=True),
                       tx("so a chokepoint three tiers down is invisible until it fails", 19, SHOCK, bold=True),
                       tx("and two rival buyers may share it without knowing", 19, NODE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Each firm knows its own suppliers; it signed the contracts. <bookmark mark='b'/> It rarely "
             "knows its suppliers' suppliers, who are someone else's business and often someone else's secret. "
             "<bookmark mark='c'/> So a chokepoint three tiers down can be invisible until it fails. <bookmark mark='d'/> And "
             "two car makers who compete fiercely may depend, without knowing it, on the same plant.",
             base=[tag], steps=list(lines))

    def rules(self):
        lines = VGroup(tx("1. each buyer holds some days of each input in stock", 19, STOCK, bold=True),
                       tx("2. when a supplier stops, its buyers draw the stock down", 19, SHOCK, bold=True),
                       tx("3. after some weeks, other suppliers make up part of the gap", 19, SAFE, bold=True),
                       tx("4. each day, output is set by the scarcest input", 19, NODE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        hd = tx("How the Works' web runs, day by day", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works (explainer/industry/works/world.py): stocks, switching times and spare capacity are this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> The Works' web, which chapter one ran, follows four rules. Each buyer holds a few days or "
             "weeks of each input. <bookmark mark='b'/> When a supplier stops, its buyers draw that stock down. "
             "<bookmark mark='c'/> After some weeks, other suppliers can make up part of the gap: a little for chips, whose "
             "plants take months to qualify, more for a sea lane, where ships simply go round. <bookmark mark='d'/> And each "
             "day, every firm makes only as much as its scarcest input allows. Those four rules are enough to produce every "
             "number in chapter one.",
             base=[hd, tag], steps=list(lines))

    def complements(self):
        U = R["run"]
        out = U["pa_cars"]
        lines_ = U["pa_lines"]
        ser = {"fuel lines made": ({float(d): 100 * v for d, v in enumerate(lines_)}, STOCK),
               "cars made": ({float(d): 100 * v for d, v in enumerate(out)}, CAR)}
        ch = line_chart(ser, x=(0, 240), y=(0, 110), xticks=[0, 30, 60, 90, 120, 150, 180, 210, 240], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"day {v:.0f}", yfmt=lambda v: f"{v:.0f}%", ylabel="output, percent of normal",
                        width=8.6, height=4.0, center=(-0.8, -0.5), nudge={"cars made": -0.3, "fuel lines made": 0.1})
        tag = estimate_tag(f"the Works: the resin plant stops for {U['days']} days", size=12)
        beat(self,
             "<bookmark mark='a'/> Inside the web, inputs are complements. When the resin runs short, fuel-line makers produce "
             "at whatever level their remaining resin allows. <bookmark mark='b'/> But a car maker cannot build a car with "
             "most of its fuel lines, so car output falls to the level of the scarcest part, and stays there until the part "
             "comes back. A shortage of something that is a sliver of the car's cost sets the pace for the whole car.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["fuel lines made"], ch.labels["fuel lines made"]),
                                          VGroup(ch.lines["cars made"], ch.labels["cars made"])])

    def prices(self):
        from explainer.industry.works.world import Deck, pass_through
        crude = 100.0
        P = {r["item"]: r for r in pass_through(crude=crude)}
        groups = [[("ship fuel (Part 8)", "ship fuel", SHOCK), ("jet fuel (Part 8)", "jet fuel", SHOCK),
                   ("diesel at the pump (Part 8)", "diesel", SHOCK)],
                  [("a voyage, Asia to Europe (Part 26)", "Asia-Europe voyage", STOCK),
                   ("an airline seat-mile (Part 28)", "seat-mile", STOCK), ("a truck mile (Part 27)", "truck mile", STOCK)],
                  [("ethylene, world price (Part 12)", "ethylene (world price)", NODE),
                   ("an ethane cracker's cost (Part 12)", "ethylene (ethane cracker)", SAFE),
                   ("electricity (Part 13)", "electricity", GREY_B), ("steel from a minimill (Part 11)", "steel (minimill)", GREY_B),
                   ("a chip wafer (Part 15)", "wafer", GREY_B)]]
        items = [(name, P[k]["change"], col, f"{P[k]['change']:+.0f}%") for g in groups for name, k, col in g]
        rows = hbars(items, max_value=45, x0=0.4, top=2.35, row=0.43, length=5.2, size=15, bar_h=0.28)
        hd = tx(f"A price travels the web: crude from ${Deck().crude:.0f} to ${crude:.0f} a barrel", 21, WHITE,
                bold=True).to_edge(UP, buff=0.35)
        tag = estimate_tag("the Works: each price set by its own part's model company, crude alone changed",
                           size=12)
        c, sp = P["crude"]["change"], P["ship's best speed"]
        beat(self,
             "<bookmark mark='a'/> Prices travel along the web too, and the model companies of the earlier films, the "
             "Works, are linked so that one price can be followed down it. Raise crude oil from "
             f"{Deck().crude:.0f} dollars a barrel to {crude:.0f}, by about {c:.0f} per cent. Ship fuel rises by the same, "
             f"jet fuel by about {P['jet fuel']['change']:.0f} per cent, and diesel at the pump by about "
             f"{P['diesel']['change']:.0f}, because the refiner's margin and the cost of getting it to the pump do not "
             "move with crude. <bookmark mark='b'/> By the time it reaches what customers buy, the rise has thinned, "
             "because fuel is only part of each cost: a voyage from Asia to Europe costs about "
             f"{P['Asia-Europe voyage']['change']:.0f} per cent more, even after the ship slows from {sp['before']:.1f} "
             f"knots to {sp['after']:.1f} to save fuel, a seat-mile about {P['seat-mile']['change']:.0f}, a truck mile "
             f"about {P['truck mile']['change']:.0f}. <bookmark mark='c'/> And some prices do not follow at all. "
             "Electricity is set by gas, not oil, so the minimill and the chip fab feel none of it here. The world price "
             f"of ethylene rises about {P['ethylene (world price)']['change']:.0f} per cent, because it is set by the "
             "crackers that run on oil, while a cracker that runs on gas sees its cost fall, since the by-products it "
             "sells are priced off oil. A shock follows the links, not the distance.",
             base=[rows.axis, hd, tag], steps=[rows[:3], rows[3:6], rows[6:]])

    def lesson_(self):
        lesson(self, "Chains are webs",
               [("each firm buys from many, who buy from many more", NODE),
                ("firms see their suppliers, rarely their suppliers' suppliers", STOCK),
                ("inputs are complements: the scarcest part sets the pace", CAR),
                ("so the risk sits where nobody is looking", SHOCK)],
               "So: <bookmark mark='a'/> each firm buys from many, who buy from many more. <bookmark mark='b'/> Firms see their "
               "suppliers, rarely their suppliers' suppliers. <bookmark mark='c'/> Inputs are complements, so the scarcest part "
               "sets the pace. <bookmark mark='d'/> And the risk sits where nobody is looking.")
