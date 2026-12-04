from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.assets()
        self.jobs()
        self.premiums()
        self.umbrella()

    def premiums(self):
        Pr = R["price"]
        items = [("commercial auto", Pr["com_jump"], EXP, f"+{Pr['com_jump']:.0f}%"), ("homeowners", Pr["home18"], CAT, f"+{Pr['home18']:.0f}%"),
                 ("private car", Pr["auto18"], PREM, f"+{Pr['auto18']:.0f}%"), ("all consumer prices", Pr["cpi18"], GREY_B, f"+{Pr['cpi18']:.0f}%")]
        rows = hbars(items, max_value=80, x0=0.4, top=1.6, row=0.85, length=5.2, size=17, bar_h=0.5)
        hd = tx("Insurance premiums since January 2018", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("BLS, producer price indexes for commercial auto, homeowner's and private passenger auto insurance premiums; CPI-U; via FRED",
                     size=12)
        beat(self,
             "<bookmark mark='a'/> And the prices they charge. Since the start of 2018, by the producer price indexes, premiums for "
             f"insuring business vehicles rose about {Pr['com_jump']:.0f} per cent, <bookmark mark='b'/> homes {Pr['home18']:.0f} per cent, "
             f"<bookmark mark='c'/> private cars {Pr['auto18']:.0f} per cent, <bookmark mark='d'/> against {Pr['cpi18']:.0f} per "
             "cent for prices in general. Over eight years, by these measures, insurance prices have only kept up with "
             "inflation or lagged it. As chapter three showed, claims got dearer first; the sharp price rises since 2022 came "
             "after them.",
             base=[rows.axis, hd, src], steps=list(rows))

    def assets(self):
        T = R["traffic"]
        ser = {"life insurers": ({k: v for k, v in T["life"].items()}, LIFE), "property and casualty insurers": ({k: v for k, v in T["pc"].items()}, PREM)}
        ch = line_chart(ser, x=(1980, 2027), y=(0, 12), xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 3, 6, 9, 12],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}tn", ylabel="American insurers' financial assets, $ trillion",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        hd = tx("Intermission: insurance in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Federal Reserve, Financial Accounts of the United States (Z.1), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        li, pc = T["life"], T["pc"]
        assert li[min(li)] < 0.5   # 'under half a trillion'
        beat(self,
             "An intermission, with the Federal Reserve's accounts of what American insurers own. <bookmark mark='a'/> Life "
             f"insurers held about {li[max(li)]:.1f} trillion dollars of financial assets in the latest quarter, up from "
             "under half a trillion in 1980. <bookmark mark='b'/> Property and casualty insurers held "
             f"{pc[max(pc)]:.1f} trillion. Most of it is held for policyholders: the float, added up across a country.",
             base=[ch.frame, hd, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def jobs(self):
        T = R["traffic"]
        j = T["jobs"]
        crowd = draw.crowd(30, h=0.42, color=PREM, cols=10).move_to([-3.2, -0.1, 0])
        c = stat_cards([(f"{j[min(j)] / 1000:.1f}m", "Americans working for insurers, agents and brokers, 1990", PREM),
                        (f"{j[max(j)] / 1000:.1f}m", "the latest month", PREM)], y=0.4, size=44, span=6.5)
        c.shift(RIGHT * 2.9)
        src = source("BLS, all employees: insurance carriers and related activities (CES5552400001), via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> About {j[min(j)] / 1000:.1f} million Americans worked for insurers, agents, brokers and "
             f"claims adjusters in 1990; <bookmark mark='b'/> about {j[max(j)] / 1000:.1f} million do now.",
             base=[crowd, src], steps=list(c))

    def umbrella(self):
        um = draw.umbrella(2.6, color=PREM).move_to([0, 0.4, 0])
        rain = VGroup(*[Line([x, 2.6, 0], [x - 0.15, 2.0, 0], color="#7EC8F5", stroke_width=2) for x in np.linspace(-3, 3, 11)])
        note = tx("insurance turns a large, uncertain loss for one into a small, certain cost for many", 19, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "<bookmark mark='a'/> That is what all those people sell. <bookmark mark='b'/> They turn a "
             "large, uncertain loss for one person into a small, certain cost for many, and they keep the money in between.",
             base=[tag], steps=[VGroup(um, rain), note])
