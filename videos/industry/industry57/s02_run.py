from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: pull a link out of the web", "Which link's loss stops the most output?",
             "Chapter one. Run it. Eight chokepoints feed the Works' web. You get to stop one of them for a season, ninety "
             "days, and count the cars, phones and solar panels that are not made. Which would you stop to do the most harm?",
             lit=("make", "change"))
        self.setup_web()
        self.pa12()
        self.ranking()
        self.zeros()
        self.lengths()
        self.stocks()
        self.lesson_()

    def setup_web(self):
        U = R["run"]
        rows = [["the Works' chokepoint", "its share of the input", "buyers' stock"],
                ["a PA12 resin plant", f"{get('wk57.pa12'):.0f}% of fuel-line resin", "10 days"],
                ["a large car-chip plant", f"{get('wk57.carchip'):.0f}% of car chips", "10 days"],
                ["leading-edge fabs in one region", f"{get('wk57.fabs'):.0f}% of leading-edge chips", "20 days"],
                ["rare-earth separation in one country", f"{get('wk57.ree'):.0f}% of magnet material", "30 days"],
                ["polysilicon plants in one country", f"{get('wk57.poly'):.0f}% of solar wafers' silicon", "15 days"],
                ["one country's neon", f"{get('wk57.neon'):.0f}% of chipmakers' neon", "60 days"],
                ["the EUV toolmaker", f"{get('wk57.euv'):.0f}% of the newest chip tools", "tools last years"],
                ["one sea lane", f"{get('wk57.lane'):.0f}% of parts shipped", "5 days"]]
        t = ctable(rows, col_x=[-6.3, -1.4, 3.0], top=2.6, row_h=0.56, size=15, colors=[WHITE, NODE, STOCK])
        tag = estimate_tag("the Works: this series' assumptions, each with a range in the Register", size=12)
        _ = U
        beat(self,
             "<bookmark mark='a'/> The candidates. Each supplies a share of one input, and each input's buyers keep some days "
             "of it in stock. <bookmark mark='b'/> A resin plant with forty per cent of the PA12 that fuel-line makers buy. "
             "<bookmark mark='c'/> A large plant making thirty per cent of the chips that go into cars. <bookmark mark='d'/> "
             "The leading-edge fabs of one region, which make nine in ten of the most advanced chips. <bookmark mark='e'/> One "
             "country's rare-earth refineries, which supply the metals for magnets. <bookmark mark='f'/> Its polysilicon, the "
             "purified silicon of solar cells. <bookmark mark='g'/> Another country's neon, a gas chipmakers need for their "
             "lasers. <bookmark mark='h'/> The only maker of the newest chip-printing machines. <bookmark mark='i'/> And a sea "
             "lane that carries nearly a third of the parts on their way to assembly. Some of these are famous; one is a plastic "
             "almost nobody has heard of. Which, stopped for ninety days, costs the world the most? Pause the film and pick "
             "one before we pull them out in turn.",
             base=[t[0], tag], steps=list(t[1:]))

    def pa12(self):
        U = R["run"]
        g = web_diagram(hot="PA12 plant", cold=("nylon fuel lines", "cars"))
        c = stat_cards([(bn(U["pa_loss"]), f"cars not made after the resin plant stops for {U['days']} days", SHOCK)], y=-3.0, size=30, span=8)
        tag = estimate_tag("the Works: a day-by-day simulation", size=12)
        beat(self,
             f"<bookmark mark='a'/> Start with the obscure one. Stop the resin plant for {U['days']} days. The fuel-line makers "
             "draw down their stock of resin, and their other suppliers go on covering the sixty per cent they always did. <bookmark mark='b'/> After about a month the "
             "stock is gone, fuel lines run short, and without fuel lines a car cannot leave the factory, whatever else is "
             f"ready. <bookmark mark='c'/> By the time the plant is back, about {U['pa_loss']:.0f} billion dollars of cars have "
             "not been made: a resin that is a sliver of a car's cost stops cars worth tens of thousands of dollars each.",
             base=[tag], steps=[VGroup(g[0], g[1], g[2]), VGroup(), c])

    def ranking(self):
        U = R["run"]
        cols = {"PA12 plant": CAR, "car-chip plant": CHIP, "leading-edge fabs": CHIP, "rare-earth separation": SHOCK,
                "polysilicon plants": STOCK, "neon supplier": GREY_B, "EUV toolmaker": GREY_B, "shipping lane": SEA}
        items = [(r["node"], r["loss"], cols[r["node"]], bn(r["loss"])) for r in U["r90"]]
        rows = hbars(items, max_value=130, x0=-0.2, top=2.2, row=0.58, length=6.0, size=16, bar_h=0.36)
        hd = tx(f"Final goods not made when each chokepoint stops for {U['days']} days", 21, WHITE, bold=True).to_edge(UP, buff=0.35)
        tag = estimate_tag("the Works", size=12)
        r = U["r90"]
        beat(self,
             f"<bookmark mark='a'/> Now stop each in turn. The plastic nobody has heard of does the most damage, about "
             f"{r[0]['loss']:.0f} billion dollars. <bookmark mark='b'/> The car-chip plant comes close behind, and the "
             "leading-edge fabs, which stop phones, are third. <bookmark mark='c'/> The rare-earth refineries cost less than "
             "half as much as the resin, because the magnet makers hold a month of stock, and the magnets go "
             "into only some of the cars. And polysilicon hardly registers, because solar panels are a small market beside cars and phones: a chokepoint's "
             "damage is set by the value of what stands downstream of it.",
             base=[rows.axis, hd, tag], steps=[rows[:1], rows[1:3], rows[3:5]])

    def zeros(self):
        lines = VGroup(tx("neon: buyers keep months of it, and other countries can make more", 19, GREY_A, bold=True),
                       tx("EUV tools: the ones installed keep working; losing the maker stops new fabs, not this year's chips", 19, CHIP, bold=True),
                       tx("a sea lane: ships go the long way round, later and dearer, but they arrive", 19, SEA, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        hd = tx("Three chokepoints that cost almost nothing in ninety days", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works; this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Three chokepoints cost almost nothing over ninety days, and the reasons matter. Neon: buyers "
             "keep months of it, and once prices rise others can make more. <bookmark mark='b'/> The toolmaker: the machines "
             "already in fabs keep running; losing their maker would stop the next fab, not this year's chips. "
             "<bookmark mark='c'/> And a sea lane: ships take the long way round. Goods arrive later and cost more, but they "
             "arrive. A chokepoint's danger depends on stock, on time and on whether anything else can do the job.",
             base=[hd, tag], steps=list(lines))

    def lengths(self):
        U = R["run"]["by_days"]
        rows = [["outage", "worst chokepoint", "second", "third"]]
        for d in (30, 60, 90, 180):
            rr = U[d]
            rows.append([f"{d} days"] + [f"{r['node']}: {bn(r['loss'])}" for r in rr[:3]])
        t = ctable(rows, col_x=[-6.2, -4.2, -0.6, 3.0], top=1.6, row_h=0.8, size=16, colors=[WHITE, SHOCK, STOCK, NODE])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> The answer also depends on how long the outage lasts. <bookmark mark='b'/> For thirty days, "
             "stocks absorb everything and nothing is lost. <bookmark mark='c'/> At sixty, the resin plant shows first. "
             "<bookmark mark='d'/> At ninety, three chokepoints bite. <bookmark mark='e'/> At half a year, the car-chip plant "
             "and the rare-earth refineries overtake the resin, because their buyers cannot easily find another source.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:]))

    def stocks(self):
        U = R["run"]
        items = [("5 days of resin in stock", U["lean"], SHOCK, bn(U["lean"])),
                 ("10 days (the Works' base)", U["pa_loss"], STOCK, bn(U["pa_loss"])),
                 ("40 days", U["full"], SAFE, bn(U["full"])),
                 ("10 days, but the plant has 20% of the market", U["dual"], SAFE, bn(U["dual"]))]
        rows = hbars(items, max_value=170, x0=1.0, top=1.6, row=0.85, length=4.8, size=17, bar_h=0.5)
        hd = tx(f"Cars not made when the resin plant stops for {R['run']['days']} days", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Change the buyers instead of the plant. With five days of resin in stock, the loss is "
             f"{U['lean']:.0f} billion dollars; <bookmark mark='b'/> with ten, {U['pa_loss']:.0f}. <bookmark mark='c'/> With "
             "forty days, nothing is lost at all. <bookmark mark='d'/> Or keep ten days but buy only a fifth of the resin from "
             "that plant: again nothing is lost. A few weeks of stock, or a second source, turns a chokepoint into an "
             "inconvenience.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def lesson_(self):
        lesson(self, "Run it: pull a link out of the web",
               [("a cheap part with no substitute can stop an expensive product", CAR),
                ("the damage depends on stock, on time and on other sources", STOCK),
                ("some famous chokepoints hurt slowly; some obscure ones fast", CHIP),
                ("a few weeks of stock or a second source changes everything", SAFE)],
               "Four things to take from the run. <bookmark mark='a'/> A cheap part with no substitute can stop an expensive "
               "product. <bookmark mark='b'/> The damage depends on the stock, on the time and on the other sources. "
               "<bookmark mark='c'/> Some famous chokepoints hurt slowly, and some obscure ones fast. <bookmark mark='d'/> And "
               "a few weeks of stock or a second source changes everything, which raises a question the rest of the film has "
               "to answer: why do so few buyers hold them?", tag="this series' reading of the Works")
