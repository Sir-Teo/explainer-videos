from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.furnace()
        self.china()
        self.others()
        self.now()
        self.units()
        self.question()
        self.title()

    def furnace(self):
        bf = draw.blast_furnace(3.0).move_to([-3.2, 0.0, 0])
        lines = VGroup(*[tx(t, 19, c, bold=True) for t, c in (("iron ore, coke and limestone go in at the top", OLD),
                                                              ("hot air blows in at the bottom", CASH),
                                                              ("molten iron comes out, then becomes steel", NEW),
                                                              ("the same chemistry in every country", WHITE))]
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([2.4, 0.1, 0])
        tag = estimate_tag("Part 11 on how steel is made", size=12)
        beat(self,
             "<bookmark mark='a'/> A blast furnace works the same way everywhere. Iron ore, coke and limestone go in at the "
             "top, hot air blows in at the bottom, and molten iron runs out to be made into steel. <bookmark mark='b'/> The "
             "chemistry is the same in Pennsylvania, the Ruhr, Japan, Korea, China and India. The industries built around "
             "it are not.",
             base=[tag], steps=[bf, lines])

    def china(self):
        S = R["steel"]
        ys = sorted(S["series"]["china"])
        ser = {"China": ({float(y): S["series"]["china"][y] for y in ys}, CN),
               "the rest of the world": ({float(y): S["world"][y] - S["series"]["china"][y] for y in ys if y in S["world"]}, OLD)}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 1200), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 300, 600, 900, 1200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f}", ylabel="crude steel, million tonnes a year",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        H = R["hook"]
        beat(self,
             f"<bookmark mark='a'/> In 1992 China made {H['china92']:.0f} million tonnes of steel. <bookmark mark='b'/> By "
             f"{H['china_peak_year']} it made {H['china_peak']:,.0f} million, more than the rest of the world together, and "
             f"in 2025 {H['china25']:.0f} million, {H['share25']:.0f} per cent of the world's steel.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["the rest of the world"], ch.labels["the rest of the world"]),
                                          VGroup(ch.lines["China"], ch.labels["China"])])

    def others(self):
        S = R["steel"]["series"]
        ks = ("india", "japan", "us", "korea", "germany")
        ser = {NAME[k]: ({float(y): v for y, v in S[k].items()}, COL[k]) for k in ks}
        ch = line_chart(ser, x=(1992, 2025), y=(0, 180), xticks=[1992, 2000, 2010, 2020, 2025], yticks=[0, 60, 120, 180],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="crude steel, million tonnes a year",
                        width=8.2, height=4.2, center=(-1.0, -0.4),
                        nudge={"America": 0.15, "Japan": -0.12, "South Korea": 0.0, "Germany": 0.0, "India": 0.0})
        src = source("World Steel Association, Steel Statistical Yearbooks and World Steel in Figures", size=12)
        beat(self,
             "<bookmark mark='a'/> The others, on a scale six times larger. Japan and America each made about a hundred "
             "million tonnes in the 1990s and about eighty in 2025. Korea grew, then levelled off; Germany drifted down. "
             f"<bookmark mark='b'/> And India rose from {R['hook']['india92']:.0f} million tonnes in 1992 to "
             f"{R['hook']['india25']:.0f} million in 2025, the world's second-largest maker.",
             base=[ch.frame, src], steps=[VGroup(*[VGroup(ch.lines[NAME[k]], ch.labels[NAME[k]]) for k in ks[1:]]),
                                          VGroup(ch.lines["India"], ch.labels["India"])])

    def now(self):
        H = R["hook"]
        c = stat_cards([(f"{H['china25']:.0f}", "China", CN), (f"{H['india25']:.0f}", "India", IN),
                        (f"{H['us25']:.0f}", "America", US), (f"{H['japan25']:.0f}", "Japan", JP),
                        (f"{H['korea25']:.0f}", "South Korea", KR), (f"{H['germany25']:.0f}", "Germany", DE)],
                       y=0.6, size=34, span=12.6)
        hd = tx("Crude steel, 2025, million tonnes", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("World Steel Association, World Steel in Figures 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2025: China {H['china25']:.0f} million tonnes, India {H['india25']:.0f}, America "
             f"{H['us25']:.0f}, Japan {H['japan25']:.0f}, South Korea {H['korea25']:.0f} and Germany {H['germany25']:.0f}. "
             "Same furnace; very different industries, built by different owners, banks, workers and governments.",
             base=[hd, src], steps=[c])

    def units(self):
        lines = [("the unit: the same firm under different sets of rules", NEW),
                 ("the dollar: the same ton's dollar in different countries", CASH),
                 ("split among labour, capital, energy and raw materials", OLD),
                 ("and the state: subsidies, licences, tariffs and taxes", LIVE)]
        lines_beat(self,
                   "<bookmark mark='a'/> This part's unit is unusual: the same firm under different sets of rules. "
                   "<bookmark mark='b'/> And its dollar is the same ton of steel's dollar in different countries, "
                   "<bookmark mark='c'/> split among labour, capital, energy and raw materials in different proportions, "
                   "<bookmark mark='d'/> with the state taking or giving its share through subsidies, licences, tariffs and "
                   "taxes.",
                   lines, "this series' units for the part")

    def question(self):
        lines = VGroup(tx("why does the same industry look so different across countries?", 20, NEW, bold=True),
                       tx("is it the market, the money, the workers or the state?", 19, CORE, bold=True),
                       tx("and when a state builds an industry on purpose, does it work?", 19, LIVE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("the questions of this part", size=12)
        beat(self,
             "<bookmark mark='a'/> So this part asks why the same industry looks so different from one country to the "
             "next. <bookmark mark='b'/> Is it the size of the market, where the money comes from, how workers are hired "
             "and kept, or what the state does? <bookmark mark='c'/> And when a state sets out to build an industry, as "
             "Korea and China did with steel, does it work?",
             base=[tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part sixty-one: one industry, five countries. Why does the same industry look "
                            "so different from one country to the next?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
