from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


def mil(d: dict) -> dict:
    return {float(y): v / 1e6 for y, v in d.items()}


class Demand(VoiceoverScene):
    def construct(self):
        card(self, 3, "Demand: the deaths", "How many customers will there be?",
             "Chapter three. Demand. How many customers will there be?", lit=("unit", "make", "money"))
        self.counted()
        self.pandemic()
        self.ahead()
        self.certain()
        self.lesson_()

    def counted(self):
        Dd = R["deaths"]
        est = {y: v for y, v in Dd["est"].items() if y <= 2019}
        ser = {"deaths a year": (mil(est), OLD)}
        ch = line_chart(ser, x=(2011, 2024), y=(2.0, 3.6), xticks=[2011, 2014, 2017, 2020, 2024], yticks=[2.0, 2.4, 2.8, 3.2, 3.6],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}", ylabel="millions, year to 30 June", width=8.6,
                        height=4.2, center=(-0.8, -0.4))
        src = source("US Census Bureau, population estimates: components of change (Vintages 2020 and 2024)", size=12)
        beat(self,
             "<bookmark mark='a'/> Every industry in this series had to ask how many customers there will be. Here the "
             "Census Bureau answers each year, from death certificates, in its estimates of the population. "
             f"<bookmark mark='b'/> In the year to June 2011, {Dd['est'][2011] / 1e6:.2f} million Americans died. By 2019 it "
             f"was {Dd['est'][2019] / 1e6:.2f} million: about {Dd['trend']:.1f} per cent more each year, steady as a clock, "
             "because the population is both larger and older.",
             base=[ch.frame, src], steps=[VGroup(), VGroup(ch.lines["deaths a year"], ch.labels["deaths a year"])])

    def pandemic(self):
        Dd = R["deaths"]
        ser = {"deaths a year": (mil(Dd["est"]), OLD)}
        ch = line_chart(ser, x=(2011, 2024), y=(2.0, 3.6), xticks=[2011, 2014, 2017, 2020, 2024], yticks=[2.0, 2.4, 2.8, 3.2, 3.6],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}", ylabel="millions, year to 30 June", width=8.6,
                        height=4.2, center=(-0.8, -0.4), label_end=False)
        mk = marker(ch.ax, 2022, Dd["est"][2022] / 1e6, f"{Dd['est'][2022] / 1e6:.2f}m", DEAD, side=UP)
        mk2 = marker(ch.ax, 2024, Dd["est"][2024] / 1e6, f"{Dd['est'][2024] / 1e6:.2f}m", OLD, side=DOWN)
        src = source("US Census Bureau, population estimates (Vintages 2020 and 2024)", size=12)
        beat(self,
             "<bookmark mark='a'/> Then the pandemic. <bookmark mark='b'/> In the year to June 2021, "
             f"{Dd['est'][2021] / 1e6:.2f} million died, {Dd['jump']:.0f} per cent more than two years before; in the year to "
             f"June 2022, {Dd['est'][2022] / 1e6:.2f} million. <bookmark mark='c'/> Since then the count has fallen back, to "
             f"{Dd['est'][2024] / 1e6:.2f} million in the year to June 2024, still well above the old path. For a funeral "
             "home, that meant two years of far more work than usual.",
             base=[ch.frame, src], steps=[VGroup(), VGroup(ch.lines["deaths a year"], mk), mk2])

    def ahead(self):
        Dd = R["deaths"]
        p = {y: v for y, v in Dd["p2023"].items() if 2023 <= y <= 2060}
        ser = {"estimates": (mil(Dd["est"]), OLD), "projection (2023)": (mil(p), NEW)}
        ch = line_chart(ser, x=(2011, 2060), y=(2.0, 4.4), xticks=[2011, 2020, 2030, 2040, 2050, 2060], yticks=[2.0, 2.8, 3.6, 4.4],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}", ylabel="deaths a year, millions", width=8.8,
                        height=4.2, center=(-0.8, -0.4), nudge={"estimates": 0.3})
        m30 = marker(ch.ax, 2030, Dd["y2030"] / 1e6, f"2030: {Dd['y2030'] / 1e6:.1f}m", NEW, side=UP)
        m40 = marker(ch.ax, 2040, Dd["y2040"] / 1e6, f"2040: {Dd['y2040'] / 1e6:.1f}m", NEW, side=UP)
        src = source("US Census Bureau, 2023 National Population Projections, main series (np2023_d3_mid)", size=12)
        beat(self,
             "<bookmark mark='a'/> And ahead? The Bureau's projections of 2023 have deaths rising again: "
             f"<bookmark mark='b'/> {Dd['y2030'] / 1e6:.1f} million a year by 2030, <bookmark mark='c'/> "
             f"{Dd['y2040'] / 1e6:.1f} million by 2040, about {Dd['growth']:.1f} per cent a year from 2024, and close to "
             "four million by 2050. The reason is age: the large generations born after the Second World War are reaching "
             "the ages at which most people die.",
             base=[ch.frame, src, ch.lines["estimates"], ch.labels["estimates"]],
             steps=[VGroup(ch.lines["projection (2023)"], ch.labels["projection (2023)"]), m30, m40])

    def certain(self):
        lines = [("for one person: impossible to forecast", OLD),
                 ("for a nation: among the best forecasts in economics", NEW),
                 ("the people who will die in 2040 are alive and counted today", CHECK),
                 ("what can fail: a pandemic, a cure, a change in who is counted", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> So the demand for death care is odd. For one person, the date cannot be "
                   "forecast. <bookmark mark='b'/> For the nation, it is among the best forecasts in economics, "
                   "<bookmark mark='c'/> because the people who will die in 2040 are alive and counted today. "
                   "<bookmark mark='d'/> What can go wrong is a pandemic, a large change in how long people live, or a "
                   "change in the population itself, through migration. Chapter ten checks how well the Bureau's last "
                   "projection but one did.",
                   lines, "this series' reading")

    def lesson_(self):
        Dd = R["deaths"]
        lesson(self, "Demand",
               [(f"deaths: {Dd['est'][2011] / 1e6:.1f}m (2011) to {Dd['est'][2024] / 1e6:.1f}m (2024)", OLD),
                (f"the pandemic: {Dd['jump']:.0f}% more in the year to mid-2021", DEAD),
                (f"projected: {Dd['y2040'] / 1e6:.1f}m by 2040, about {Dd['growth']:.1f}% a year", NEW),
                ("ageing makes the industry's volume unusually predictable", CHECK)],
               f"So: <bookmark mark='a'/> deaths rose from {Dd['est'][2011] / 1e6:.1f} million to "
               f"{Dd['est'][2024] / 1e6:.1f} million a year. <bookmark mark='b'/> The pandemic added a fifth for two years. "
               f"<bookmark mark='c'/> The Bureau projects {Dd['y2040'] / 1e6:.1f} million by 2040, about {Dd['growth']:.1f} "
               "per cent a year. <bookmark mark='d'/> Ageing makes this industry's volume unusually predictable; its "
               "price is the harder question.")
