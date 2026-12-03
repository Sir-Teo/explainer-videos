from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.solar()
        self.wind()
        self.share()

    def solar(self):
        C = R["capacity"]
        cols = {"China": CN, "European Union (27)": EU, "United States": US, "India": IN, "Japan": GREY_B}
        ser = {n: ({float(y): v for y, v in C["solar"][n].items() if y >= 2005}, c) for n, c in cols.items()}
        ch = line_chart(ser, x=(2005, 2025), y=(0, 1300), xticks=[2005, 2010, 2015, 2020, 2025], yticks=[0, 400, 800, 1200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f} GW", ylabel="installed solar capacity",
                        width=8.0, height=4.2, center=(-1.4, -0.45), nudge={"United States": 0.1, "India": -0.1, "Japan": -0.25})
        hd = tx("Intermission: where the panels went", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("IRENA via Our World in Data (installed-solar-pv-capacity), CC BY 4.0", size=12)
        s = C["solar"]
        beat(self,
             "An intermission, with the world's solar panels. <bookmark mark='a'/> China had almost none in 2010; by "
             f"{C['year']} it had {s['China'][C['year']]:,.0f} gigawatts. <bookmark mark='b'/> The European Union, which led "
             f"the first boom, {s['European Union (27)'][C['year']]:,.0f}. <bookmark mark='c'/> The United States, "
             f"{s['United States'][C['year']]:,.0f}. <bookmark mark='d'/> India, {s['India'][C['year']]:,.0f}, <bookmark mark='e'/> "
             f"and Japan, {s['Japan'][C['year']]:,.0f}.",
             base=[ch.frame, hd, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in cols])

    def wind(self):
        C = R["capacity"]
        cols = {"China": CN, "European Union (27)": EU, "United States": US, "India": IN}
        ser = {n: ({float(y): v for y, v in C["wind"][n].items() if y >= 2005}, c) for n, c in cols.items()}
        ch = line_chart(ser, x=(2005, 2025), y=(0, 700), xticks=[2005, 2010, 2015, 2020, 2025], yticks=[0, 200, 400, 600],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f} GW", ylabel="installed wind capacity",
                        width=8.0, height=4.2, center=(-1.4, -0.45), nudge={"United States": -0.05})
        src = source("IRENA via Our World in Data (cumulative-installed-wind-energy-capacity-gigawatts), CC BY 4.0", size=12)
        w = C["wind"]
        beat(self,
             f"<bookmark mark='a'/> Wind followed the same path more slowly: China {w['China'][C['year']]:,.0f} gigawatts in "
             f"{C['year']}, <bookmark mark='b'/> the European Union {w['European Union (27)'][C['year']]:,.0f}, "
             f"<bookmark mark='c'/> the United States {w['United States'][C['year']]:,.0f} <bookmark mark='d'/> and India "
             f"{w['India'][C['year']]:,.0f}.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in cols])

    def share(self):
        C = R["capacity"]
        c = stat_cards([(f"{C['china_share']:.0f}%", f"China's share of the world's solar capacity, {C['year']}", CN),
                        (f"{C['china_wind']:.0f}%", "of its wind capacity", CN),
                        (f"{C['s_last'] / C['s15']:.0f}x", f"the world's solar capacity, {C['year']} over 2015", SOLAR)],
                       y=0.4, size=46, span=12.0)
        src = source("IRENA via Our World in Data; this series' shares", size=12)
        beat(self,
             f"<bookmark mark='a'/> In {C['year']} half of all the world's solar panels <bookmark mark='b'/> and half of its "
             "wind turbines stood in China. <bookmark mark='c'/> And the world's solar capacity was "
             f"{C['s_last'] / C['s15']:.0f} times what it had been ten years earlier.",
             base=[src], steps=list(c))
