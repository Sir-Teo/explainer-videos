from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Contracts(VoiceoverScene):
    def construct(self):
        card(self, 4, "Contracts, and the climb", "What happens to the margin as offshore pay rises?",
             "Chapter four. Contracts, and the climb: fixed prices, rising pay, and selling more with fewer people.",
             lit=("dollar", "change"))
        self.mix()
        self.drift()
        self.drift_rupee()
        self.per_head()
        self.paths()
        self.margins()
        self.lesson_()

    def mix(self):
        D = R["delivery"]
        items = [(k, v, OFFSHORE if k != "North America" else CLIENT, f"{v:.1f}%") for k, v in D["geo"].items()]
        rows = hbars(items, max_value=65, x0=0.4, top=1.6, row=0.8, length=5.4, size=17, bar_h=0.48)
        hd = tx("Infosys's revenue by where clients are, fiscal 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"{D['fixed']}% of revenue from fixed-price, fixed-timeframe projects", 19, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        src = source("Infosys, Form 20-F for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Infosys earns {D['geo']['North America']:.0f} per cent of its revenue from North American "
             f"clients, and about a third from Europe, <bookmark mark='b'/> and only {D['geo']['India']:.0f} per cent at home. "
             "<bookmark mark='c'/> And more than half comes from fixed-price contracts: the bidding game of Run it, played "
             "across most of the business.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:], note])

    def drift(self):
        Dr = R["drift"]
        ser = {"rupee steady": ({float(a["year"]): 100 * a["margin"] for a in Dr["flat"]}, COST)}
        ch = line_chart(ser, x=(0, 10), y=(0, 30), xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 10, 20, 30], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="the Works' gross margin", width=7.8, height=4.0, center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag(f"the Works: offshore pay +{Dr['wage']:.0f}% a year in rupees, billing rates +{Dr['rates']:.0f}%", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now let offshore pay rise {Dr['wage']:.0f} per cent a year while clients accept rate rises "
             f"of only {Dr['rates']:.0f}. If the rupee held steady, the Works' gross margin would fall from "
             f"{100 * Dr['flat'][0]['margin']:.0f} per cent to almost nothing in ten years. The arbitrage would eat itself. "
             "That is the trap of any business built on a price gap: the gap is the profit, and the industry's own success, "
             "by raising pay where it hires, narrows it.",
             base=[ch.frame, tag], steps=[VGroup(L["rupee steady"], Lb["rupee steady"])])

    def drift_rupee(self):
        Dr = R["drift"]
        ser = {"rupee steady": ({float(a["year"]): 100 * a["margin"] for a in Dr["flat"]}, COST),
               "rupee falling as it has": ({float(a["year"]): 100 * a["margin"] for a in Dr["rupee"]}, MARGIN)}
        ch = line_chart(ser, x=(0, 10), y=(0, 30), xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 10, 20, 30], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="the Works' gross margin", width=7.8, height=4.0, center=(-1.6, -0.45))
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag(f"the Works: the rupee falls {R['arbitrage']['rupee_rate']:.1f}% a year, its 2006-2026 average", size=12)
        beat(self,
             "<bookmark mark='a'/> Add the rupee's fall, at its average pace since 2006, <bookmark mark='b'/> and the margin "
             f"erodes slowly instead, to about {100 * Dr['rupee'][-1]['margin']:.0f} per cent after ten years. The rest the firms "
             "must win by moving up: selling consulting and whole outcomes rather than hours, and needing fewer people for each "
             "dollar.",
             base=[ch.frame, tag], steps=[VGroup(L["rupee steady"], Lb["rupee steady"]),
                                          VGroup(L["rupee falling as it has"], Lb["rupee falling as it has"])])

    def per_head(self):
        C = R["called"]
        items = [("revenue", C["rev_growth"], CLIENT, f"+{C['rev_growth']:.1f}% a year"),
                 ("employees", C["people_growth"], OFFSHORE, f"+{C['people_growth']:.1f}% a year"),
                 ("revenue per employee", C["rpe_growth"], STOCK, f"+{C['rpe_growth']:.1f}% a year")]
        rows = hbars(items, max_value=6.5, x0=0.6, top=1.4, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("Infosys, fiscal 2022 to fiscal 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"revenue per employee: ${C['rpe22'] / 1000:,.1f}k to ${C['rpe26'] / 1000:,.1f}k", 19, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        src = source("Infosys, Form 20-F for fiscal 2026 (revenue $16,311m to $20,158m; employees 314,015 to 328,594); this "
                     "series' division", size=12)
        beat(self,
             f"<bookmark mark='a'/> And that is what Infosys's last four years show. Revenue grew {C['rev_growth']:.1f} per "
             f"cent a year, <bookmark mark='b'/> employees only {C['people_growth']:.1f}. <bookmark mark='c'/> So revenue per "
             f"employee rose {C['rpe_growth']:.1f} per cent a year: each person now brings in more. A "
             "business that once grew by hiring now grows by selling more per head.",
             base=[rows.axis, hd, src], steps=list(rows[:2]) + [VGroup(rows[2], note)])

    def paths(self):
        D = R["delivery"]
        ser = {"Infosys": ({float(y): v for y, v in D["infy_path"].items() if y >= 2016}, OFFSHORE),
               "Cognizant": ({float(y): v for y, v in D["ctsh_path"].items() if y >= 2016}, ONSITE)}
        ch = line_chart(ser, x=(2016, 2026), y=(0, 24), xticks=[2016, 2018, 2020, 2022, 2024, 2026], yticks=[0, 5, 10, 15, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, fiscal years",
                        width=7.8, height=4.0, center=(-1.6, -0.45), nudge={"Infosys": -0.15, "Cognizant": 0.15})
        L, Lb = ch.lines, ch.labels
        src = source("SEC company facts (Infosys 20-F, Cognizant 10-K); Infosys fiscal 2026 from its 20-F text", size=12)
        beat(self,
             "<bookmark mark='a'/> The two firms' revenue in dollars: Infosys more than doubled in a decade, to "
             f"{D['infy_path'][2026]:.1f} billion. <bookmark mark='b'/> Cognizant, the larger of the two ten years ago, grew "
             "by only about half. The easy growth, from moving work offshore for the first time, looks spent; what is left is "
             "winning share from rivals and moving up to dearer work.",
             base=[ch.frame, src], steps=[VGroup(L["Infosys"], Lb["Infosys"]), VGroup(L["Cognizant"], Lb["Cognizant"])])

    def margins(self):
        E = R["extra"]
        c = stat_cards([(f"{E['infy_m']:.1f}%", "Infosys: operating margin, fiscal 2026", OFFSHORE),
                        (f"{E['ctsh_m']:.1f}%", "Cognizant: operating margin, 2025", ONSITE)], y=0.6, size=46, span=9)
        src = source("Infosys, Form 20-F for fiscal 2026; SEC company facts (Cognizant, Form 10-K)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Even so, the margins remain healthy. Infosys kept {E['infy_m']:.0f} cents of operating profit "
             f"on each dollar in fiscal 2026; <bookmark mark='b'/> Cognizant {E['ctsh_m']:.0f}. Both are well above Accenture's "
             "fifteen, because so much of their cost is paid in rupees.",
             base=[src], steps=list(c))

    def lesson_(self):
        lesson(self, "Contracts, and the climb",
               [("most revenue comes from fixed prices sold to American and European clients", CLIENT),
                ("offshore pay rising faster than rates would erase the margin", COST),
                ("a falling rupee and selling more per head have held it", MARGIN),
                ("the easy growth from moving work offshore is behind them", ONSITE)],
               "So: <bookmark mark='a'/> most of the revenue is fixed-price work for American and European clients. "
               "<bookmark mark='b'/> Offshore pay rising faster than rates would erase the margin. <bookmark mark='c'/> A falling "
               "rupee and selling more per head have held it. <bookmark mark='d'/> And the easy growth from moving work offshore is "
               "behind them.")
