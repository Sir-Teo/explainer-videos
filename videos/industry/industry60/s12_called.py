from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Did the forecasters see the decline coming?",
             "Chapter ten. Called it? The government's own energy forecasters, and a company that told its investors the truth.",
             lit=("change",))
        self.outlooks()
        self.miss()
        self.blockbuster()
        self.verdict()
        self.ours()
        self.watch()

    def outlooks(self):
        C = R["coal"]
        P = C["proj"]
        cols = {2006: DEAD, 2010: CASH, 2014: NEW, 2018: CORE, 2020: LIVE}
        ser = {f"outlook of {ed}": ({float(y): v for y, v in P[ed].items() if ed <= y <= 2030}, c) for ed, c in cols.items()}
        ser["what happened"] = ({float(y): v for y, v in C["production"].items() if 2005 <= y <= 2025}, WHITE)
        ch = line_chart(ser, x=(2005, 2030), y=(0, 1800), xticks=[2005, 2010, 2015, 2020, 2025, 2030], yticks=[0, 600, 1200, 1800],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f}", ylabel="US coal production, million short tons",
                        width=8.2, height=4.4, center=(-1.4, -0.35),
                        nudge={"outlook of 2010": 0.1, "outlook of 2014": -0.05, "outlook of 2018": 0.1, "outlook of 2020": -0.1,
                               "what happened": -0.25})
        src = source("EIA, Annual Energy Outlooks 2006-2020, Reference case, Table 15; Monthly Energy Review, Table 6.1", size=12)
        beat(self,
             "<bookmark mark='a'/> Every year America's Energy Information Administration, the government's own energy "
             "statisticians, publishes an outlook for the decades ahead. In 2006 it projected coal production rising to "
             f"about {C['proj'][2006][2025]:,.0f} million short tons by 2025. <bookmark mark='b'/> In 2010 and 2014 it still "
             "expected growth, more gently. <bookmark mark='c'/> By 2018 it had cut its view sharply, "
             "<bookmark mark='d'/> and in 2020 it cut it again. <bookmark mark='e'/> And this is what happened.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[f"outlook of {ed}"], ch.labels[f"outlook of {ed}"]) for ed in cols] +
                                         [VGroup(ch.lines["what happened"], ch.labels["what happened"])])

    def miss(self):
        Cl = R["called"]
        c = stat_cards([(f"{Cl['proj25'][2006]:,.0f}m", "the 2006 outlook's coal production for 2025", DEAD),
                        (f"{Cl['act25']:.0f}m", "what America mined in 2025", WHITE),
                        (f"{Cl['proj25'][2020]:.0f}m", "the 2020 outlook's figure for 2025", LIVE)], y=0.6, size=36, span=12.4)
        src = source("EIA, Annual Energy Outlooks 2006 and 2020 (Table 15); Monthly Energy Review", size=12)
        beat(self,
             f"<bookmark mark='a'/> The 2006 outlook expected {Cl['proj25'][2006]:,.0f} million tons in 2025. "
             f"<bookmark mark='b'/> America mined {Cl['act25']:.0f} million, about a third. <bookmark mark='c'/> The 2020 "
             f"outlook, made after the fall had begun, said {Cl['proj25'][2020]:.0f}, within two per cent. A model built on "
             "the past extends the past. Coal's fall came from a rival fuel that got cheap after 2008, as the coal chapter "
             "showed, and a forecast made in 2006 had no past to extend for that.",
             base=[src], steps=list(c))

    def blockbuster(self):
        q = quote(["'These factors raise substantial doubt", "about our ability to continue as a going concern.'"],
                  "Blockbuster, Form 10-K, 16 March 2010", size=22).move_to([0, 1.0, 0])
        c = stat_cards([("23 September 2010", "chapter 11", DEAD)], y=-1.5, size=30, span=5.0)
        src = source("Blockbuster Inc., Form 10-K for 2009 and Form 8-K of 23 September 2010", size=12)
        beat(self,
             "<bookmark mark='a'/> And a company's own call. In March 2010 Blockbuster's annual report raised substantial "
             "doubt about its future. <bookmark mark='b'/> It filed for bankruptcy six months later. A company in decline "
             "said so plainly, and was right.",
             base=[src], steps=[q, c])

    def verdict(self):
        g = VGroup(tx("Verdict", 26, NEW, bold=True),
                   tx("the 2006 outlook: wrong by two-thirds, on the size of the decline", 19, DEAD),
                   tx("the 2020 outlook: right, once the decline was under way", 19, LIVE),
                   tx("Blockbuster's own warning: right, six months ahead", 19, LIVE),
                   tx("forecasts extend the past; declines start where the past did not point", 19, WHITE)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> The verdict. The 2006 outlook was wrong by two-thirds, on the size of the decline. "
             "<bookmark mark='b'/> The 2020 outlook was right, once the decline was under way. <bookmark mark='c'/> "
             "Blockbuster's warning was right, six months ahead. <bookmark mark='d'/> Forecasts extend the past; declines "
             "start where the past did not point.",
             base=[tag], steps=[VGroup(g[0], g[1]), g[2], g[3], g[4]])

    def ours(self):
        Cl = R["called"]
        chg = 100 * (Cl["ytd"] / Cl["ytd_prev"] - 1)
        claim = VGroup(tx("Our call, 2 December 2026", 20, NEW, bold=True),
                       tx(f"US coal production in 2027 will be below 2025's {Cl['threshold']:.1f} million short tons.", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * Cl['prob']:.0f}%", 21, NEW, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: January-October {Cl['ytd_year']} is {abs(chg):.1f}% {'below' if chg < 0 else 'above'} the same months of {Cl['ytd_year'] - 1}",
                       "for: gas, wind and solar still undercut old coal plants",
                       "against: executive orders and the Defense Production Act aim to keep plants running",
                       "against: rising demand for electricity, and exports"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on the EIA's Monthly Energy Review, Table 6.1: total US coal production for 2027", 15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Our own call, then, made on the second of December 2026. <bookmark mark='a'/> American coal production in "
             f"2027 will be lower than 2025's {Cl['threshold']:.0f} million short tons, and we put the chance at "
             f"{100 * Cl['prob']:.0f} per cent. <bookmark mark='b'/> For it: the first ten months of {Cl['ytd_year']} ran "
             f"{abs(chg):.0f} per cent {'below' if chg < 0 else 'above'} the year before, and gas, wind and solar still "
             "undercut old coal plants. Against it: the government is using executive orders and emergency powers to keep "
             "plants open, and electricity demand is rising. <bookmark mark='c'/> The same statisticians' monthly review "
             "for 2027, out early in 2028, decides it.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("coal", "monthly production and plant retirements; the orders that delay them", COAL),
                 ("cigarettes", "Altria's volumes against its prices", TOB),
                 ("newspapers", "local papers closing; national ones' subscribers", PAPER),
                 ("department stores", "store closings and property sales", CORE)]
        g = VGroup(*[VGroup(tx(a, 18, c, bold=True), tx(b, 15, WHITE)).arrange(RIGHT, buff=0.3) for a, b, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "<bookmark mark='a'/> What to watch: coal's monthly output and plant retirements, and the orders that delay "
             "them. Altria's volumes against its prices. Local newspapers closing, and national papers' subscribers. And "
             "department stores' closings and property sales.",
             base=[head("What to watch"), tag], steps=[g])
