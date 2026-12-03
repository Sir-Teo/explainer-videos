from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Visas(VoiceoverScene):
    def construct(self):
        card(self, 5, "Visas and politics", "Who decides how many engineers can work at the client's office?",
             "Chapter five. Visas and politics: the onsite quarter of the work needs people in America, and America rations them.",
             lit=("moat", "change"))
        self.cap()
        self.lottery()
        self.fee()
        self.fee_works()
        self.onsite()
        self.lesson_()

    def cap(self):
        V = R["visas"]
        step = {}
        for y, v in V["caps"].items():
            step[y - 0.5] = v / 1000
            step[y + 0.49] = v / 1000
        ser = {"H-1B cap": (step, VISA)}
        ch = line_chart(ser, x=(1991.5, 2026.5), y=(0, 220), xticks=[1992, 1999, 2004, 2010, 2018, 2026], yticks=[0, 50, 100, 150, 200],
                        xfmt=lambda v: f"FY{int(v)}", yfmt=lambda v: f"{v:.0f}k", ylabel="new H-1B visas allowed a year (the cap)",
                        width=7.8, height=4.0, center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("8 U.S.C. 1184(g)", size=12)
        beat(self,
             "<bookmark mark='a'/> The H-1B is America's visa for skilled workers, and the law caps how many new ones may be "
             "issued each year. During the dot-com boom Congress raised the cap for a few years, at most to "
             f"{get('h154.cap01'):,.0f}; since then it has been {V['cap']:,.0f}, plus {V['masters']:,.0f} for graduates of "
             "American master's programmes. The cap rose when the industry boomed, and fell back when the boom ended.",
             base=[ch.frame, src], steps=[VGroup(L["H-1B cap"], Lb["H-1B cap"])])

    def lottery(self):
        pp = draw.passport(1.3).move_to([-4.8, 0.3, 0])
        lines = VGroup(tx(f"{R['visas']['cap']:,.0f} + {R['visas']['masters']:,.0f} new visas a year, by law", 19, VISA, bold=True),
                       tx("far more applications than visas: so a lottery decides", 19, WHITE, bold=True),
                       tx("outsourcing firms, technology companies and universities all draw from it", 19, ONSITE, bold=True),
                       tx("each visa lets one person work at one employer for up to six years", 19, GREY_A, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.0, 0.1, 0])
        for m in lines:
            fit(m, 9.8)
        tag = estimate_tag("this series' summary of the rules; the lottery's numbers are not shown, as USCIS's site refuses automated "
                           "requests", size=12)
        beat(self,
             "<bookmark mark='a'/> The cap is far below demand, so a lottery decides who may apply. <bookmark mark='b'/> Each "
             "spring, many more employers register than there are visas. <bookmark mark='c'/> Outsourcing firms and "
             "technology companies draw from the same pool; universities and non-profit research institutes are exempt from "
             "the cap. <bookmark mark='d'/> A winner may work for that employer for up to six years, and it is the employer "
             "that files: a visa holder who wants to change jobs needs a new employer to file for them.",
             base=[pp, tag], steps=list(lines))

    def fee(self):
        V = R["visas"]
        q = quote(["On September 19, 2025, the President of the United States signed a presidential proclamation imposing a",
                   "$100,000 fee on new H1-B visa applications subject to certain exclusions."], who="Infosys, Form 20-F for fiscal 2026",
                  size=18, width=11.5).move_to([0, 1.0, 0])
        note = tx(f"at about $110,000 a year onsite, a $100,000 fee nearly doubles the first year's cost of sending someone", 17,
                  GREY_A).move_to([0, -1.2, 0])
        fit(note)
        tag = estimate_tag("the last line is this series' arithmetic with the Works' onsite cost", size=12)
        beat(self,
             f"<bookmark mark='a'/> In September 2025 the rules changed again. A presidential proclamation imposed a fee of "
             f"{usd(V['fee'])} on new H-1B applications, with some exceptions, as Infosys's annual report records. "
             "<bookmark mark='b'/> Against the Works' onsite cost of about a hundred and ten thousand dollars a year, that nearly "
             "doubles the first year's cost of sending a new engineer, and pushes work offshore or towards hiring locally.",
             base=[tag], steps=[q, note])

    def fee_works(self):
        V = R["visas"]
        items = [("the Works' gross margin today", 100 * V["base_margin"], MARGIN, f"{100 * V['base_margin']:.0f}%"),
                 ("if every onsite engineer carried the fee, spread over three years", 100 * V["fee_margin"], COST,
                  f"{100 * V['fee_margin']:.0f}%")]
        rows = hbars(items, max_value=32, x0=1.2, top=1.2, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx("The fee, in the Works' delivery firm", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: an extreme case, since existing visa holders and local hires do not pay it", size=12)
        beat(self,
             f"<bookmark mark='a'/> Put the fee into the Works' firm, whose gross margin is {100 * V['base_margin']:.0f} per cent. "
             "<bookmark mark='b'/> If every onsite engineer were a new visa holder carrying the fee, spread over three years, the "
             f"margin would fall to {100 * V['fee_margin']:.0f} per cent. That is an extreme case, but it shows why the firms "
             "answered by hiring more Americans locally and sending fewer people.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def onsite(self):
        V = R["visas"]
        D = R["delivery"]
        c = stat_cards([(f"{D['onsite']:.1f}%", "Infosys's onsite share of effort, fiscal 2026 (23.9% a year earlier)", ONSITE),
                        (f"{D['ct']['North America']:,.0f}", "Cognizant's people in North America", CLIENT),
                        (f"{V['ct_india']:,.0f}", "Cognizant's people in India", OFFSHORE)], y=0.6, size=36, span=12.4)
        src = source("Infosys, Form 20-F for fiscal 2026; Cognizant, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The firms' answer has been to need fewer visas: Infosys's onsite share of effort fell to "
             f"{D['onsite']:.1f} per cent. <bookmark mark='b'/> Cognizant has {D['ct']['North America']:,.0f} people in North "
             f"America <bookmark mark='c'/> against {V['ct_india']:,.0f} in India. Politics sets how much of "
             "the work can travel with the worker; the rest travels down the wire.",
             base=[src], steps=list(c))

    def lesson_(self):
        lesson(self, "Visas and politics",
               [("the onsite quarter of the work depends on visas", ONSITE),
                ("America caps new H-1Bs at 65,000 a year, plus 20,000", VISA),
                ("a $100,000 fee since 2025 makes sending people dearer", COST),
                ("so the work moves further offshore, or hires locally", OFFSHORE)],
               "So: <bookmark mark='a'/> the onsite quarter of the work depends on visas. <bookmark mark='b'/> America caps new "
               "H-1Bs at sixty-five thousand a year, plus twenty thousand for its own graduates. <bookmark mark='c'/> A hundred-"
               "thousand-dollar fee since 2025 makes sending people dearer. <bookmark mark='d'/> So more of the work moves offshore, "
               "or the firms hire locally.")
