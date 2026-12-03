from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Young(VoiceoverScene):
    def construct(self):
        card(self, 4, "Where entrants come from, and how long they last", "Who starts the new firms, and how many last?",
             "Chapter four. Where entrants come from, and how long they last. New industries are founded by people who "
             "learned somewhere else, and most of their firms do not last long.", lit=("make", "change"))
        self.spinoffs()
        self.clusters()
        self.births()
        self.path()
        self.europe()
        self.deaths()
        self.over_time()
        self.lesson_()

    def spinoffs(self):
        lines = [("the best-prepared entrants come from related industries", NEW),
                 ("and from the industry's own leaders: spin-offs by their employees", CORE),
                 ("a spin-off of a leader tends to outlast other entrants", LIVE),
                 ("so new firms gather where the first leaders were", CASH)]
        lines_beat(self,
                   "<bookmark mark='a'/> Who founds the new firms? Klepper's answer, from cars, tyres, chips and lasers: the "
                   "entrants most likely to survive come from related industries, carriage and engine makers into cars, "
                   "<bookmark mark='b'/> or are spin-offs, founded by people who left the industry's own leaders. "
                   "<bookmark mark='c'/> A spin-off of a leader tends to outlast other entrants; it was trained in a winner. "
                   "<bookmark mark='d'/> And spin-offs start near their parents, so a new industry gathers where its first "
                   "leaders were.",
                   lines, "this series' summary of Klepper, Experimental Capitalism (2016), and his papers on spin-offs")

    def clusters(self):
        rows = [["industry", "where it gathered", "the study"],
                ["cars", "Detroit", "Klepper (2007, 2010)"],
                ["tyres", "Akron, Ohio", "Buenstorf and Klepper (2009)"],
                ["chips", "Silicon Valley", "Klepper (2010)"]]
        t = ctable(rows, col_x=[-5.4, -2.6, 1.6], top=1.4, row_h=0.85, size=19, colors=[NEW, WHITE, GREY_A])
        src = source("the three studies' abstracts via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> The record bears it out. Klepper traced every American car maker from 1895 to 1966 and "
             f"put Detroit's dominance down to {int(get('kd59.four'))} early successful firms and the many successful "
             "spin-offs they spawned nearby, not to any advantage of the place itself. <bookmark mark='b'/> Tyres gathered in "
             "Akron, Ohio, a small city with, in Guido Buenstorf and Klepper's words, no compelling advantages for making "
             "tyres, by the same process. <bookmark mark='c'/> And chips gathered in Silicon Valley, Part 15's subject, the "
             "same way: firms begetting firms.",
             base=[t[0], src], steps=[t[1], t[2], t[3]])

    def births(self):
        Y = R["young"]
        c = stat_cards([(f"{Y['births']:,}", f"new American employer firms, {Y['last_year']}", NEW),
                        (f"{Y['mean5']:.0f}%", "of each year's new firms, 1980-2018, still in business five years on (average)", LIVE)],
                       y=0.6, size=40, span=11.0)
        src = source("US Census Bureau, Business Dynamics Statistics (firm age), 2023 release; this series' cohort ratios", size=12)
        beat(self,
             "<bookmark mark='a'/> Most new firms are not in new industries at all. But "
             f"they show how hard birth is. In {Y['last_year']} about {Y['births'] / 1000:.0f} thousand new American employer "
             f"firms were born. <bookmark mark='b'/> Of each year's new firms since 1980, on average a little under half were "
             "still in business five years later.",
             base=[src], steps=list(c))

    def path(self):
        Y = R["young"]
        items = [(f"age {k}", v, LIVE if k == 0 else (CORE if v > 60 else NEW), f"{v:.0f}%") for k, v in Y["path"].items()]
        rows = hbars(items, max_value=110, x0=-0.4, top=1.8, row=0.72, length=5.6, size=18, bar_h=0.45)
        hd = tx(f"American firms born in {Y['path_year']}: how many were still in business, by age", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        fit(hd)
        src = source("US Census Bureau, Business Dynamics Statistics: firms of each age, year by year; this series' ratios", size=12)
        beat(self,
             f"<bookmark mark='a'/> Follow the {Y['births_path'] / 1000:.0f} thousand firms born in {Y['path_year']}. "
             f"<bookmark mark='b'/> After one year about {Y['path'][1]:.0f} per cent remained; after three, "
             f"{Y['path'][3]:.0f}; after five, {Y['path'][5]:.0f}. The unit of this part is a firm-year of survival, and they "
             "are scarce: the first years are the deadliest.",
             base=[rows.axis, hd, src], steps=[rows[0], VGroup(*rows[1:])])

    def europe(self):
        Y = R["young"]
        US, EU, E14 = Y["path"], Y["eu"], Y["eu14"]
        items = [("America, after 1 year", US[1], CORE, f"{US[1]:.0f}%"), ("America, after 3 years", US[3], CORE, f"{US[3]:.0f}%"),
                 ("EU, after 1 year", EU[1], NEW, f"{EU[1]:.0f}%"), ("EU, after 3 years", EU[3], NEW, f"{EU[3]:.0f}%"),
                 ("EU, 1-4 staff, after 1 year", E14[1], CASH, f"{E14[1]:.0f}%"),
                 ("EU, 1-4 staff, after 3 years", E14[3], CASH, f"{E14[3]:.0f}%")]
        rows = hbars(items, max_value=110, x0=0.6, top=1.9, row=0.66, length=5.2, size=18, bar_h=0.42)
        hd = tx("New firms still in business after one and three years", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"America: employer firms born in {Y['path_year']}.  EU: every firm, including those with no employees, "
                  "reaching each age in 2024.", 15, GREY_B).move_to([0, -2.35, 0])
        fit(hd)
        fit(note)
        src = source("US Census Bureau, Business Dynamics Statistics; Eurostat, business demography (bd_size), EU27, "
                     "industry, construction and market services", size=12)
        beat(self,
             "Is that just America? <bookmark mark='a'/> Here are America's firms born in "
             f"{Y['path_year']} again, after one year and after three. <bookmark mark='b'/> Europe's statistics office, "
             "Eurostat, counts every firm, including the many with no employees, which the American figures leave out. Of the "
             "European Union's new firms, about four in five reach their first birthday, much as in America, and a little "
             "more than half reach their third, a few points fewer. <bookmark mark='c'/> Count only European firms with one "
             "to four employees, closer to America's employer firms, and more survive, about two in three after three years. "
             "The levels differ with what is counted; the shape does not. Birth is hard on both sides of the Atlantic.",
             base=[rows.axis, hd, note, src], steps=[VGroup(*rows[0:2]), VGroup(*rows[2:4]), VGroup(*rows[4:6])])

    def deaths(self):
        Y = R["young"]
        D = Y["death"]
        items = [(f"age {k}", v, DEAD, f"{v:.0f}%") for k, v in sorted(D.items()) if k >= 1]
        items.append(("21 and over", Y["death_old"], OLD, f"{Y['death_old']:.0f}%"))
        rows = hbars(items, max_value=30, x0=-0.2, top=1.8, row=0.72, length=5.6, size=18, bar_h=0.45)
        hd = tx(f"Share of American firms of each age that died in {Y['last_year']}", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("US Census Bureau, Business Dynamics Statistics: firm deaths and firms by age; this series' ratios", size=12)
        beat(self,
             f"<bookmark mark='a'/> Back to America, and one year, {Y['last_year']}. About {D[1]:.0f} per cent of one-year-old "
             f"firms died that year, and fewer at each age after: {D[5]:.0f} per cent of five-year-olds. "
             f"<bookmark mark='b'/> Among firms twenty-one and older, about {Y['death_old']:.0f} per cent. Each year survived "
             "makes the next more likely; youth itself is the risk.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:-1]), rows[-1]])

    def over_time(self):
        Y = R["young"]
        ser = {"still in business five years on": ({float(y): v for y, v in Y["surv5"].items()}, LIVE)}
        ch = line_chart(ser, x=(1980, 2018), y=(0, 70), xticks=[1980, 1990, 2000, 2010, 2018], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of each year's new American firms still in business five years on",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("US Census Bureau, Business Dynamics Statistics; this series' ratios of firms aged five to firms aged zero five years before", size=12)
        beat(self,
             "<bookmark mark='a'/> And it has hardly changed in forty years: whichever year you start, roughly half of "
             "America's new firms are gone within five. A new industry's first companies face those odds, and then a "
             "shakeout on top.",
             base=[ch.frame, src], steps=[ch.lines["still in business five years on"]])

    def lesson_(self):
        lesson(self, "Where entrants come from, and how long they last",
               [("the best-prepared entrants come from related firms and leaders' spin-offs", NEW),
                ("so new industries cluster around their first leaders", CASH),
                ("about half of new American firms are gone within five years; much the same in Europe", DEAD),
                ("a new industry adds a shakeout to that", CORE)],
               "<bookmark mark='a'/> The best-prepared entrants come from related industries and from the leaders' own "
               "employees, <bookmark mark='b'/> so new industries cluster around their first leaders. <bookmark mark='c'/> "
               "About half of new American firms are gone within five years, and Europe's thin out at much the same pace, "
               "<bookmark mark='d'/> and a new industry adds a shakeout to that.")
