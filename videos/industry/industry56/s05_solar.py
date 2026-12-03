from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Solar(VoiceoverScene):
    def construct(self):
        card(self, 4, "Solar's chain", "Who makes a solar panel, and does anyone make money doing it?",
             "Chapter four. Solar's chain. A solar farm's equipment passes through five stages: polysilicon, wafers, cells, "
             "modules, and the farm with its inverters and trackers. Most makers of the first four, as First Solar's annual "
             "report puts it, are linked to China, and lately they have made losses.", lit=("make", "dollar"))
        self.chain()
        self.poly()
        self.jinko()
        self.first()
        self.credit()
        self.balance()
        self.lesson_()

    def chain(self):
        steps = [("polysilicon", "#C9D3E0"), ("wafers", "#9AA3B2"), ("cells", WIND), ("modules", SOLAR), ("farms", GOOD)]
        boxes = VGroup()
        for i, (n, c) in enumerate(steps):
            b = RoundedRectangle(width=2.0, height=0.8, corner_radius=0.12, stroke_color=c, stroke_width=2.5, fill_color=c,
                                 fill_opacity=0.15).move_to([-5.0 + i * 2.5, 0.8, 0])
            boxes.add(VGroup(b, tx(n, 17, c, bold=True).move_to(b)))
        arrows = VGroup(*[Arrow(boxes[i][0].get_right(), boxes[i + 1][0].get_left(), buff=0.06, stroke_width=3, color=GREY_B,
                                max_tip_length_to_length_ratio=0.3) for i in range(4)])
        icons = VGroup(draw.wafer(0.5).move_to([-2.5, -0.6, 0]), draw.solar_panel(0.9).move_to([2.5, -0.6, 0]),
                       draw.solar_farm(2, 0.6).move_to([5.0, -0.6, 0]))
        note = tx("inverters turn the panels' direct current into the grid's alternating current; trackers turn the panels to the sun",
                  15, GREY_A).move_to([0, -2.0, 0])
        fit(note)
        tag = estimate_tag("this series' sketch", size=12)
        beat(self,
             "<bookmark mark='a'/> Sand is refined into polysilicon, almost pure silicon. <bookmark mark='b'/> It is grown into "
             "ingots and sliced into wafers thinner than a fingernail. <bookmark mark='c'/> Wafers become cells, "
             "<bookmark mark='d'/> cells are laid behind glass as modules, <bookmark mark='e'/> and modules go to farms and "
             "roofs, with inverters and trackers.",
             base=[arrows, note, tag], steps=[boxes[0], boxes[1], VGroup(boxes[2], icons[0]), VGroup(boxes[3], icons[1]),
                                              VGroup(boxes[4], icons[2])])

    def poly(self):
        S = R["solar"]
        rows = [["Daqo New Energy (polysilicon, China)", "2023", "2024", "2025"],
                ["average selling price, US$ per kg", f"{S['asp'][2023]:.2f}", f"{S['asp'][2024]:.2f}", f"{S['asp'][2025]:.2f}"],
                ["tonnes sold", f"{S['vol'][2023]:,.0f}", f"{S['vol'][2024]:,.0f}", f"{S['vol'][2025]:,.0f}"],
                ["revenue, US$ billion", f"{S['dq'][2023]:.2f}", f"{S['dq'][2024]:.2f}", f"{S['dq'][2025]:.2f}"],
                ["profit before tax, US$ billion", f"{S['dq_pre'][2023]:+.2f}", f"{S['dq_pre'][2024]:+.2f}", f"{S['dq_pre'][2025]:+.2f}"]]
        t = ctable(rows, col_x=[-6.2, 0.6, 2.6, 4.6], top=1.8, row_h=0.72, size=18, colors=[WHITE, SOLAR, SOLAR, COST])
        src = source("Daqo New Energy Corp., Form 20-F for 2025; SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> Start at the top of the chain. Daqo, a polysilicon maker listed in New York with its plants in "
             f"Xinjiang and Inner Mongolia, sold a kilogram of polysilicon for about {S['asp'][2023]:.0f} dollars in 2023 "
             "<bookmark mark='b'/> and for less than half that two years later. <bookmark mark='c'/> It sold fewer tonnes too, "
             "<bookmark mark='d'/> so its revenue fell to about a seventh of its peak, <bookmark mark='e'/> and a profit of about "
             f"{S['dq_pre'][2022]:.0f} billion dollars in 2022 became a loss. When a whole industry builds for a boom at the same "
             "time, the price falls until enough plants close, and the plants that close first are the ones with the highest "
             "costs.",
             base=[t[0], src], steps=list(t[1:]))

    def jinko(self):
        S = R["solar"]
        items = [(str(y), v, SOLAR, f"RMB {v:.1f}bn") for y, v in S["jk"].items()]
        rows = hbars(items, max_value=130, x0=-0.6, top=1.4, row=0.9, length=5.6, size=18, bar_h=0.5)
        hd = tx(f"JinkoSolar's revenue (it shipped about {S['jk_ship']:.0f} GW of modules in 2025)", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        loss = tx(f"2025: a loss before tax of RMB {-S['jk_pre25']:.1f}bn", 19, COST, bold=True).to_edge(DOWN, buff=1.0)
        src = source("JinkoSolar Holding, Form 20-F for 2025; SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> The module makers fared the same. JinkoSolar, one of the largest, shipped about "
             f"{S['jk_ship']:.0f} gigawatts of modules in 2025, yet its revenue was little more than half of what it had been two "
             f"years before, <bookmark mark='b'/> and it lost {-S['jk_pre25']:.1f} billion yuan before tax. Factories built for "
             "a boom kept producing, because a factory that stops still has to pay for its machines and its loans; so the price "
             "of a module fell faster than the cost of making one.",
             base=[rows.axis, hd, src], steps=[rows, loss])

    def first(self):
        S = R["solar"]
        c = stat_cards([(f"{S['fs_sold']:.1f} GW", "First Solar's module sales, 2025", SOLAR),
                        (f"${S['fs_per_w']:.2f}", "its revenue per watt sold", WIND),
                        (f"${S['module_2025']:.2f}", "the world's average module price, 2025", GREY_A)], y=0.4, size=40, span=12.0)
        src = source("First Solar, Form 10-K for 2025; IRENA via Our World in Data; this series' division", size=12)
        beat(self,
             "<bookmark mark='a'/> In America the picture is different. First Solar makes a different kind of panel, a thin "
             f"film on glass, with no Chinese silicon in it. It sold {S['fs_sold']:.1f} gigawatts in 2025 <bookmark mark='b'/> "
             f"and took in about {100 * S['fs_per_w']:.0f} cents a watt, <bookmark mark='c'/> more than twice the world's average "
             "module price. Why would anyone pay double? Because American tariffs on imported panels raise the price of the "
             "alternative, and because buyers who use American-made parts earn larger tax credits of their own.",
             base=[src], steps=list(c))

    def credit(self):
        S = R["solar"]
        rows = [["Section 45X, the advanced manufacturing production credit", "per watt"],
                ["a solar cell made in America", f"{S['cell']:.0f} cents"],
                ["a solar module made in America", f"{S['module']:.0f} cents"]]
        t = ctable(rows, col_x=[-5.6, 2.4], top=1.8, row_h=0.8, size=19, colors=[WHITE, GOOD])
        c = stat_cards([(mn(S["credits"], 0), "45X credits First Solar generated in 2025 and sold for cash", GOOD),
                        (mn(1000 * S["fs_pre"], 0), "its profit before tax, 2025", SOLAR)], y=-1.4, size=34, span=10.0)
        src = source("First Solar, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> And America pays its makers directly. The Inflation Reduction Act of 2022 created a credit, "
             "known by its section of the tax code as 45X, for each part made in the country: <bookmark mark='b'/> "
             f"{S['cell']:.0f} cents a watt for a cell, <bookmark mark='c'/> {S['module']:.0f} cents for a module, more than half "
             "the world price of a finished module. <bookmark mark='d'/> In 2025 First Solar sold the credits it had earned to "
             f"other companies, for cash, for about {S['credits'] / 1000:.1f} billion dollars, and its whole profit before tax was "
             "only a little more. For America's largest solar maker, the subsidy was worth nearly as much as the profit.",
             base=[t[0], src], steps=list(t[1:]) + [c])

    def balance(self):
        S = R["solar"]
        ser = {"Enphase": ({float(y): v for y, v in S["enph"].items()}, WIND),
               "SolarEdge": ({float(y): v for y, v in S["sedg"].items()}, COST),
               "Nextpower (trackers)": ({float(y): v for y, v in S["nxt"].items()}, GOOD)}
        ch = line_chart(ser, x=(2018, 2026), y=(0, 4), xticks=[2018, 2020, 2022, 2024, 2026], yticks=[0, 1, 2, 3, 4],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, US$ billion (fiscal years)",
                        width=7.8, height=4.0, center=(-1.4, -0.45), nudge={"Enphase": 0.1, "SolarEdge": -0.1})
        src = source("SEC company facts (Forms 10-K); Nextpower's fiscal years end in March", size=12)
        beat(self,
             "<bookmark mark='a'/> Further down the chain, the makers of inverters for rooftops rose and fell with the boom in "
             "home solar. Enphase's revenue grew about sevenfold from 2018 to 2022, then fell by almost half in two years; "
             "<bookmark mark='b'/> SolarEdge's fell by more than two-thirds. <bookmark mark='c'/> Nextpower, formerly "
             "Nextracker, which makes trackers for large farms, grew every year. The difference is the customer. A family can "
             "put off a new roof of panels when loans get dearer; a utility's farm, planned for years and sold under contract, "
             "goes ahead.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def lesson_(self):
        lesson(self, "Solar's chain",
               [("five stages, the first four mostly in China", SOLAR),
                ("overcapacity took prices below cost: makers lost money", COST),
                ("America pays its own makers per watt, and fences out imports", GOOD),
                ("some of the cheapest power ever, from an industry that loses money", WIND)],
               "<bookmark mark='a'/> Follow the chain and the paradox of solar is plain. Four of its five stages are mostly in "
               "China, <bookmark mark='b'/> where too many factories took prices below cost. <bookmark mark='c'/> America pays "
               "its own makers by the watt and fences out imports. <bookmark mark='d'/> The result is some of the cheapest power "
               "ever made, from an industry that mostly loses money making it. Wind, the next chapter, has the same paradox, "
               "except that there the makers losing money are American and European.")
