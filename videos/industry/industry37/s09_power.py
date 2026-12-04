from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Power(VoiceoverScene):
    def construct(self):
        card(self, 7, "Power: the binding constraint", "How much electricity do data centres use, and why is it now the hardest thing to buy?",
             "Chapter seven. Power. The building can be put up in a year or two; the servers can be bought. The electricity "
             "is what the industry now waits for.", lit=("unit", "change"))
        self.use()
        self.share()
        self.cheap()
        self.nuclear()
        self.wait_list()

    def use(self):
        P = R["power"]
        est = {2006: P["epa06"], 2014: P["lb14"], 2017: P["lb17"], 2024: P["lb24"]}
        fc = {2024: P["lb24"], 2028: P["lb28"], 2030: P["lb30"]}
        ch = line_chart({"estimates": (est, POWER), "LBNL's 2026 forecast": (fc, LOSS)}, x=(2005, 2031), y=(0, 900),
                        xticks=[2006, 2012, 2018, 2024, 2030], yticks=[0, 200, 400, 600, 800], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}", ylabel="US data centres' electricity use, billion kWh (TWh) a year", width=8.6,
                        height=4.3, center=(-1.0, -0.45))
        rng = Line(ch.ax.c2p(2030, P["lo30"]), ch.ax.c2p(2030, P["hi30"]), color=LOSS, stroke_width=6, stroke_opacity=0.5)
        rl = tx(f"range: {P['lo30']} to {P['hi30']}", 13, LOSS).next_to(ch.ax.c2p(2030, P["hi30"]), RIGHT, buff=0.12)
        src = source("EPA, Report to Congress (2007); LBNL, data-centre energy reports (2016; 2025 Update, published June 2026)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "How much electricity do they use? <bookmark mark='a'/> The government's estimates: "
             f"{P['epa06']} billion kilowatt-hours in 2006, {P['lb14']} in 2014, and about the same three years later: a decade in which "
             "efficiency kept pace with growth. Then the climb: Lawrence Berkeley National Laboratory's latest report puts 2024 "
             f"at {P['lb24']} billion. <bookmark mark='b'/> Its forecast more than triples that by the end of the decade, "
             f"<bookmark mark='c'/> to {P['lb30']} billion, inside a wide range, drawn here, of what could happen.",
             base=[ch.frame, src], steps=[VGroup(L["estimates"], Lb["estimates"]), VGroup(L["LBNL's 2026 forecast"], Lb["LBNL's 2026 forecast"]),
                                          VGroup(rng, rl)])

    def share(self):
        P = R["power"]
        items = [("2006 (EPA)", P["share06"], POWER, f"{P['share06']}%"), ("2014 (LBNL)", P["share14"], POWER, f"{P['share14']}%"),
                 ("2024 (LBNL)", P["share24"], POWER, f"{P['share24']}%"), ("2030, forecast", P["share30"], LOSS, f"{P['share30']}%")]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.4, gap=0.7, size=16, max_value=13)
        hd = tx("Data centres' share of all US electricity use", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("EPA (2007); LBNL (2016; 2025 Update): forecast range for 2030, 9.5% to 15.3%", size=12)
        beat(self,
             "As a share of all the electricity America uses: <bookmark mark='a'/> one and a half per cent in 2006. "
             "<bookmark mark='b'/> Not quite two per cent in 2014. <bookmark mark='c'/> Nearly five in 2024. "
             "<bookmark mark='d'/> And on the laboratory's middle forecast, nearly twelve per cent in 2030: more than one "
             "kilowatt-hour in every nine.",
             base=[hd, src], steps=list(bars))

    def cheap(self):
        P = R["power"]["price"]
        items = [(f"electricity at ${k} a MWh", 100 * v, POWER if k != 160 else LOSS, f"{100 * v:.0f}%") for k, v in P.items()]
        rows = hbars(items, max_value=45, x0=0.6, top=1.2, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("The Works region's operating margin, by the price of power", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx("power is a small cost and a hard limit: what matters is getting it", 18, GREY_B).to_edge(DOWN, buff=0.9)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "And yet power is not a large cost. <bookmark mark='a'/> In the Works' region, at forty dollars a megawatt-hour "
             f"the operating margin is {100 * P[40]:.0f} per cent. <bookmark mark='b'/> At eighty, {100 * P[80]:.0f}. "
             f"<bookmark mark='c'/> Even at a hundred and sixty, {100 * P[160]:.0f}. <bookmark mark='d'/> So a cloud will pay "
             "almost any price for electricity. What it cannot do is buy more than the grid can deliver, and a new "
             "connection for hundreds of megawatts is slow to arrange.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], rows[2], note])

    def nuclear(self):
        tower = draw.cooling_tower(2.0).move_to([-3.8, -0.5, 0])
        hall = draw.data_hall(3.4, halls=3).move_to([3.0, -1.2, 0])
        wire = DashedLine(tower.get_right() + DOWN * 0.4, hall.get_left() + UP * 0.3, color=POWER, stroke_width=3)
        q = quote(["'In September 2024, we executed a 20-year PPA with Microsoft that will support the restart",
                   "of Three Mile Island Unit 1, renamed as the Crane Clean Energy Center,",
                   "which was retired in 2019 for economic reasons'"], "Constellation Energy, Form 10-K for 2025", size=17).move_to([0, 2.4, 0])
        note = tx("and a power purchase agreement with Meta for the output of its Clinton plant", 17, GREY_B).to_edge(DOWN, buff=0.7)
        src = source("Constellation Energy, Form 10-K for 2025", size=12)
        beat(self,
             "So the clouds have gone shopping for power plants' output themselves. <bookmark mark='a'/> In 2019 a nuclear "
             "reactor at Three Mile Island in Pennsylvania was shut, as its owner put it, for economic reasons. "
             "<bookmark mark='b'/> In September 2024 Microsoft signed a twenty-year contract to buy its output, and the owner, "
             "Constellation Energy, set about restarting it. <bookmark mark='c'/> A shut reactor became worth reopening because "
             "a data centre would pay for every hour of it for two decades. <bookmark mark='d'/> Meta signed for the output of "
             "another of Constellation's plants, at Clinton in Illinois.",
             base=[src], steps=[tower, q, VGroup(hall, wire), note])

    def wait_list(self):
        lines = [("the building: one to two years", HALL), ("the servers: months, if the chips can be had", SERVER),
                 ("the power: a new grid connection can take years", POWER)]
        g = VGroup(*[tx(t, 21, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So the order of things has turned over. <bookmark mark='a'/> A data hall can be built "
             "in a year or two. <bookmark mark='b'/> Servers arrive in months, when the chips are available. "
             "<bookmark mark='c'/> A new high-voltage connection, or a new power plant, can take far longer. The cloud's "
             "capacity plan from chapter one now starts with the power company.",
             base=[head("What takes longest"), tag], steps=list(g))
