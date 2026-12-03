from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Platforms(VoiceoverScene):
    def construct(self):
        card(self, 8, "Platforms, cleaners and the machines", "What happens to a business priced by the head when heads are not needed?",
             "Chapter eight. Labour platforms, the facilities firms that clean and feed, and what software does to work sold by "
             "the hour.", lit=("change", "moat"))
        self.upwork()
        self.spreads()
        self.uber()
        self.facilities()
        self.machines()
        self.lesson_()

    def upwork(self):
        P = R["platforms"]
        c = stat_cards([(f"${P['gsv'] / 1000:.2f}bn", "paid through Upwork by clients in 2025", PLATFORM),
                        (f"{P['take']:.1f}%", "of it kept by Upwork's marketplace (the take rate)", STOCK)], y=0.6, size=44, span=9.6)
        src = source("Upwork, Form 10-K for 2025 (gross services volume $4.01bn and a take rate of 18.0% in 2024)", size=12)
        beat(self,
             "<bookmark mark='a'/> A labour platform is a staffing agency without the office. Clients paid freelancers "
             f"{P['gsv'] / 1000:.1f} billion dollars through Upwork in 2025. <bookmark mark='b'/> Upwork kept {P['take']:.1f} "
             "per cent: less than an agency's spread, for matching, payment and a guarantee, with no recruiter in between. "
             "The freelancer, not the platform, finds the next job, pays for the laptop and carries the gap between contracts.",
             base=[src], steps=list(c))

    def spreads(self):
        S = R["staffing"]
        P = R["platforms"]
        items = [("Robert Half: gross margin on contract talent", S["rh_gm"], TEMP, f"{S['rh_gm']:.1f}%"),
                 ("Upwork: marketplace take rate", P["take"], PLATFORM, f"{P['take']:.1f}%"),
                 ("ManpowerGroup: gross profit margin", S["mp_gm"], TEMP, f"{S['mp_gm']:.1f}%")]
        rows = hbars(items, max_value=45, x0=0.6, top=1.4, row=1.0, length=5.0, size=16, bar_h=0.55)
        hd = tx("What the middleman keeps, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Robert Half, ManpowerGroup and Upwork, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Set the middlemen side by side. A specialist agency keeps {S['rh_gm']:.0f} per cent of the "
             f"bill; <bookmark mark='b'/> a freelance marketplace {P['take']:.0f} per cent; <bookmark mark='c'/> a general "
             f"agency {S['mp_gm']:.0f}. The pattern: the more the middleman vouches for the worker, the more of the bill it "
             "keeps.",
             base=[rows.axis, hd, src], steps=list(rows))

    def uber(self):
        P = R["platforms"]
        ser = {"Uber": ({float(y): v for y, v in P["uber"].items()}, PLATFORM), "DoorDash": ({float(y): v for y, v in P["dash"].items()}, CLIENT)}
        ch = line_chart(ser, x=(2017, 2025), y=(0, 60), xticks=[2017, 2019, 2021, 2023, 2025], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue", width=7.8, height=4.0,
                        center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("SEC company facts (Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> The largest labour platforms move people and dinners. Uber's revenue reached "
             f"{P['uber'][2025]:.0f} billion dollars in 2025, <bookmark mark='b'/> DoorDash's {P['dash'][2025]:.0f} billion. "
             "They treat their drivers as independent contractors, not employees, and their annual reports list the lawsuits "
             "and laws that challenge it. That question decides who carries the costs of those hours, the insurance, the idle "
             "time, the car: the platform, or the worker.",
             base=[ch.frame, src], steps=[VGroup(L["Uber"], Lb["Uber"]), VGroup(L["DoorDash"], Lb["DoorDash"])])

    def facilities(self):
        P = R["platforms"]
        mop = draw.mop_bucket(1.6).move_to([-4.8, 0.2, 0])
        c = stat_cards([(bn(P["armk"]), f"Aramark: revenue; median pre-tax margin {P['armk_m']:.1f}%", FACIL),
                        (bn(P["abm"]), f"ABM: revenue; median pre-tax margin {P['abm_m']:.1f}%", FACIL),
                        (f"{P['buildings']:.2f}m", "Americans cleaning and maintaining buildings, 2026", TEMP)], y=0.6, size=34,
                       span=9.6).shift(RIGHT * 1.2)
        src = source("SEC company facts (Forms 10-K; medians of the last five fiscal years); BLS CES via FRED (CES6056170001)", size=12)
        beat(self,
             "<bookmark mark='a'/> Some outsourced work cannot travel at all. Aramark feeds hospitals, stadiums and "
             "universities: about twenty billion dollars of revenue, at a pre-tax margin of only about two per cent. "
             "<bookmark mark='b'/> ABM cleans offices and airports, on a margin of under three per cent. <bookmark mark='c'/> "
             f"{P['buildings']:.1f} million Americans clean and maintain buildings. Contracts like these are put out to tender "
             "every few years, so margins stay thin.",
             base=[mop, src], steps=list(c))

    def machines(self):
        C = R["called"]
        lines = VGroup(tx("the industry prices by the head: hours, seats, person-months", 19, OFFSHORE, bold=True),
                       tx("software that writes code or answers calls removes heads", 19, PLATFORM, bold=True),
                       tx(f"Infosys: revenue per employee up {C['rpe_growth']:.1f}% a year since fiscal 2022", 19, STOCK, bold=True),
                       tx("the firms are moving to prices for outcomes, not hours", 19, MARGIN, bold=True)).arrange(DOWN, aligned_edge=LEFT,
                                                                                                                 buff=0.38).move_to([0, 0, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("this series' reading; the third line is from Infosys's 20-F", size=12)
        beat(self,
             "<bookmark mark='a'/> Which brings us to the machines. This whole industry prices by the head: hours, seats, "
             "person-months. <bookmark mark='b'/> Software that writes code, tests it or answers a customer removes heads. "
             f"<bookmark mark='c'/> Infosys's revenue per employee has risen {C['rpe_growth']:.1f} per cent a year since 2022. "
             "<bookmark mark='d'/> Our guess is that the firms that survive will sell outcomes at fixed prices, which brings "
             "back the bidding problem of Run it: whoever estimates the machines' help best wins, and whoever overestimates "
             "it loses.",
             base=[tag], steps=list(lines))

    def lesson_(self):
        lesson(self, "Platforms, cleaners and the machines",
               [("platforms take a slice for matching, without the office", PLATFORM),
                ("work that cannot travel is re-tendered, so margins stay thin", FACIL),
                ("a business priced by the head shrinks when heads are not needed", COST),
                ("unless it learns to price the outcome instead", MARGIN)],
               "So: <bookmark mark='a'/> platforms take a slice for matching, without the office. <bookmark mark='b'/> Work that "
               "cannot travel is re-tendered, so its margins stay thin. <bookmark mark='c'/> A business priced by the head shrinks "
               "when heads are not needed, <bookmark mark='d'/> unless it learns to price the outcome instead.")
