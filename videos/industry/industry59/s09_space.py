from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Space(VoiceoverScene):
    def construct(self):
        card(self, 7, "Space", "Where is launch on the life cycle?",
             "Chapter seven. Space. Launch is the clearest case of an industry in its rush, with one firm already pulling "
             "away.", lit=("make", "moat"))
        self.launches()
        self.shares()
        self.orgs()
        self.china()
        self.customers()
        self.rocketlab()
        self.lesson_()

    def launches(self):
        S = R["space"]
        last = S["last"]
        ser = {"all orbital attempts": ({float(y): S["att"][y] for y in range(2010, last)}, CORE),
               "SpaceX": ({float(y): S["spx"][y] for y in range(2010, last)}, SPX)}
        ch = line_chart(ser, x=(2010, last - 1), y=(0, 350), xticks=[2010, 2013, 2016, 2019, 2022, 2025], yticks=[0, 100, 200, 300],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="orbital launch attempts a year",
                        width=8.2, height=4.4, center=(-1.0, -0.35))
        src = source("GCAT (CC BY 4.0), orbital launch attempts by year", size=12)
        beat(self,
             f"<bookmark mark='a'/> In fifteen years the world's orbital launch attempts went from {S['att'][2010]} a year to "
             f"{S['att'][2025]}. <bookmark mark='b'/> "
             + ("Most" if S['spx'][2025] - S['spx'][2010] > (S['att'][2025] - S['att'][2010]) / 2 else "Much")
             + " of that growth is one company: SpaceX.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["all orbital attempts"], ch.labels["all orbital attempts"]),
                                          VGroup(ch.lines["SpaceX"], ch.labels["SpaceX"])])

    def shares(self):
        S = R["space"]
        last = S["last"]
        ser = {"share of launches": ({float(y): S["spx_share"][y] for y in range(2012, last + 1)}, SPX),
               "share of payload mass": ({float(y): S["spx_pay_share"][y] for y in range(2012, last + 1)}, NEW)}
        ch = line_chart(ser, x=(2012, last), y=(0, 100), xticks=[2012, 2014, 2016, 2018, 2020, 2022, 2024, 2026], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="SpaceX's share of the world's orbital launches",
                        width=8.2, height=4.4, center=(-1.0, -0.35), nudge={"share of launches": -0.12})
        src = source(f"GCAT (CC BY 4.0); {last} to 30 November; this series' shares", size=12)
        beat(self,
             "<bookmark mark='a'/> Its share of the world's launches rose from a few per cent to "
             + ("about half" if 45 <= S['spx_share'][2025] <= 55 else f"about {S['spx_share'][2025]:.0f} per cent")
             + f"; <bookmark mark='b'/> its share of the mass put into orbit, to {S['spx_pay_share'][2025]:.0f} per cent in "
             "2025, " + ("a little less so far this year. " if S['spx_pay_share'][last] < S['spx_pay_share'][2025] else
                         "and more so far this year. ") + "In the language of "
             "chapter two, one firm got cheap first and grew, and the rest face its price.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["share of launches"], ch.labels["share of launches"]),
                                          VGroup(ch.lines["share of payload mass"], ch.labels["share of payload mass"])])

    def orgs(self):
        S = R["space"]
        last = S["last"]
        items = [(str(y) if y < last else f"{y}, to 30 Nov", S["orgs"][y], NEW if y >= 2020 else OLD, str(S["orgs"][y]))
                 for y in (2000, 2005, 2010, 2015, 2020, 2023, 2025, last)]
        rows = hbars(items, max_value=40, x0=-0.4, top=1.9, row=0.55, length=5.6, size=17, bar_h=0.34)
        hd = tx("Organizations making an orbital launch attempt, by year", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("GCAT (CC BY 4.0): distinct launching organizations; joint launches counted as one", size=12)
        beat(self,
             f"<bookmark mark='a'/> Yet the number of organizations trying is still rising: in 2025 it was "
             f"{times(S['orgs'][2025] / S['orgs'][2015])} what it had been ten years before. <bookmark mark='b'/> Entry has not "
             "stopped. In the Works' terms, launch is in "
             "its rush, with the leader's cost per kilogram, chapter five showed, already far below what most newcomers can "
             "manage: the shape that comes before a shakeout.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:4]), VGroup(*rows[4:])])

    def china(self):
        S = R["space"]
        last = S["last"]
        items = [(str(y) if y < last else f"{y}, to 30 Nov", S["china"][y], OLD if y < 2020 else NEW, str(S["china"][y]))
                 for y in (2015, 2018, 2020, 2022, 2024, 2025, last)]
        rows = hbars(items, max_value=100, x0=-0.4, top=1.8, row=0.6, length=5.6, size=17, bar_h=0.36)
        hd = tx("Orbital launch attempts by Chinese organizations, state and private", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source(f"GCAT (CC BY 4.0): organizations with country code CN; {last} to 30 November", size=12)
        beat(self,
             f"<bookmark mark='a'/> The other half of the rush is in China. Chinese organizations made {S['china'][2015]} "
             f"launch attempts in 2015, <bookmark mark='b'/> and {times(S['china'][2025] / S['china'][2015])} as many in 2025, "
             "by the state's rocket academies and by a crowd of private companies, several of them on the intermission's "
             "list. Two countries, two rushes, one far further along.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def customers(self):
        S = R["space"]
        lines = [("governments: science, defence, navigation, crews to the space station", OLD),
                 ("companies: communications and imaging satellites", CORE),
                 (f"and the launchers themselves: {S['starlink'][2025]} of SpaceX's {S['spx'][2025]} launches in 2025 carried its own Starlink", SPX),
                 ("a launcher that is its own best customer is a giant in the making (Part 58)", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> Who are the customers? Governments, for science, defence and navigation, and to carry "
                   "crews. <bookmark mark='b'/> Companies, for communications and imaging satellites. <bookmark mark='c'/> And, "
                   "more and more, the launchers themselves: "
                   + ("most" if S['starlink'][2025] > S['spx'][2025] / 2 else "many")
                   + " of SpaceX's launches in 2025 carried its own Starlink satellites. <bookmark mark='d'/> A launcher that is its own biggest customer is, in "
                   "Part 58's terms, a giant in the making.",
                   lines, "GCAT (flights named Starlink); this series' reading")

    def rocketlab(self):
        c = stat_cards([(f"{get('rklb59.electron'):.0f}", "successful launches of Rocket Lab's small Electron by the end of 2025", NEW),
                        (f"{int(get('rklb59.neutron21'))}", "the year it announced Neutron, a medium rocket", CORE),
                        (f"{int(get('rklb59.neutron27'))}", "when it now expects Neutron's first launch", DEAD)], y=0.6, size=40, span=12.0)
        src = source("Rocket Lab, Form 10-K for 2025 and Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> The second American company is Rocket Lab: its small rocket, Electron, had succeeded "
             f"{get('rklb59.electron'):.0f} times by the end of 2025. <bookmark mark='b'/> To compete for larger loads it "
             f"announced a medium rocket, Neutron, in {int(get('rklb59.neutron21'))}. <bookmark mark='c'/> It now expects "
             f"Neutron's first launch in {int(get('rklb59.neutron27'))}. Chapter ten returns to that date.",
             base=[src], steps=list(c))

    def lesson_(self):
        S = R["space"]
        lesson(self, "Space",
               [(f"world launches: {S['att'][2010]} in 2010, {S['att'][2025]} in 2025", CORE),
                (f"one firm made {S['spx_share'][2025]:.0f}% of them and carried {S['spx_pay_share'][2025]:.0f}% of the mass", SPX),
                ("yet more organizations try each year: the rush before a shakeout", NEW),
                ("the leader is also its own largest customer", LIVE)],
               f"So: <bookmark mark='a'/> the world's orbital launches rose from {S['att'][2010]} in 2010 to {S['att'][2025]} in "
               f"2025. <bookmark mark='b'/> One firm made {S['spx_share'][2025]:.0f} per cent of them and carried "
               f"{S['spx_pay_share'][2025]:.0f} per cent of the mass. <bookmark mark='c'/> Yet more organizations try every "
               "year: the rush before a shakeout. <bookmark mark='d'/> And the leader is also its own largest customer.")
