from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Streamer(VoiceoverScene):
    def construct(self):
        card(self, 5, "The streamer", "Can a company that pays out two-thirds of its revenue make money?",
             "Chapter five. The streamer: the company in the middle, and whether its share is enough.", lit=("dollar", "change"))
        self.users()
        self.money()
        self.arpu()
        self.quarter()
        self.lesson()

    def users(self):
        S = R["streamer"]
        ch = line_chart({"monthly users": (S["mau"], SERVICE), "paying subscribers": (S["subs"], PROFIT)}, x=(2016, 2025), y=(0, 800),
                        xticks=list(range(2016, 2026, 3)), yticks=[0, 200, 400, 600, 800], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}m", ylabel="Spotify's users at the end of each year, millions", width=8.6, height=4.3,
                        center=(-1.0, -0.45))
        src = source("Spotify, Forms 20-F for 2018 to 2025", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> Spotify had {S['mau'][2016]} million monthly users at the end of 2016 and "
             f"{S['mau'][2025]} million at the end of 2025. <bookmark mark='b'/> Its paying subscribers grew from "
             f"{S['subs'][2016]} million to {S['subs'][2025]} million. The free users hear advertisements; the subscribers bring "
             f"in {S['premium']} per cent of the money.",
             base=[ch.frame, src], steps=[VGroup(L["monthly users"], Lb["monthly users"]), VGroup(L["paying subscribers"], Lb["paying subscribers"])])

    def money(self):
        S = R["streamer"]["spot"]
        ys = sorted(S)
        items = [(str(y), S[y]["oi"], PROFIT if S[y]["oi"] > 0 else LOSS, f"{'+' if S[y]['oi'] > 0 else '-'}€{abs(S[y]['oi']):.2f}bn") for y in ys]
        bars = vbars(items, base_y=-0.6, height=2.4, width=0.75, gap=0.35, size=13, max_value=2.4)
        bars.move_to([0, -0.4, 0])
        rev = tx(f"revenue: €{S[ys[0]]['rev']:.1f}bn in {ys[0]}, €{S[ys[-1]]['rev']:.1f}bn in {ys[-1]}", 18, SERVICE, bold=True).to_edge(UP, buff=1.2)
        hd = tx("Spotify's operating income, €bn a year", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Spotify, Forms 20-F via SEC company facts", size=12)
        neg = [y for y in ys if S[y]["oi"] < 0]
        beat(self,
             f"Growing was not the same as earning. <bookmark mark='a'/> Revenue rose from {S[ys[0]]['rev']:.1f} billion euros to "
             f"{S[ys[-1]]['rev']:.1f} billion. <bookmark mark='b'/> Yet Spotify lost money in {len(neg)} of the {len(ys)} years, "
             f"as late as {max(neg)}. Then in 2024 it earned {S[2024]['oi']:.2f} billion euros of operating income, and in 2025 "
             f"{S[2025]['oi']:.2f} billion. In this series' reading it got there by raising prices, holding down its own costs "
             "and keeping a larger share of each subscription.",
             base=[hd, src], steps=[rev, bars])

    def arpu(self):
        S = R["streamer"]
        c = stat_cards([(f"€{S['arpu']:.2f}", "average revenue per subscriber per month, 2025", SERVICE),
                        (f"€{S['arpu24']:.2f}", "in 2024", GREY_B),
                        (f"{S['premium']}%", "of revenue from subscriptions", PROFIT)], y=0.4, size=44, span=11)
        note = tx("family and student plans and cheaper countries pull the average far below a single US subscription", 17, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("Spotify, Form 20-F for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The average subscriber paid {S['arpu']:.2f} euros a month in 2025, <bookmark mark='b'/> a "
             f"little less than the {S['arpu24']:.2f} of the year before, because of exchange rates. <bookmark mark='c'/> "
             "Subscriptions are nearly nine-tenths of revenue. <bookmark mark='d'/> In this series' reading, the average is low because family and student "
             "plans split one price among several people, and because many subscribers live in countries where prices are set "
             "lower.",
             base=[src], steps=[c[0], c[1], c[2], note])

    def quarter(self):
        S = R["streamer"]
        c = stat_cards([(f"€{S['q3rev']:.2f}bn", f"revenue, July to September 2026 (€{S['q3rev25']:.2f}bn a year before)", SERVICE),
                        (f"{S['q3gm']:.1f}%", "gross margin", PROFIT), (f"€{S['q3oi']:,.0f}m", "operating income", PROFIT)],
                       y=0.4, size=40, span=12)
        src = source("Spotify, shareholder deck for the third quarter of 2026 (Form 6-K)", size=12)
        beat(self,
             f"The latest quarter: <bookmark mark='a'/> {S['q3rev']:.2f} billion euros of revenue, "
             f"{100 * (S['q3rev'] / S['q3rev25'] - 1):.0f} per cent more than a year before, <bookmark mark='b'/> a gross "
             f"margin of {S['q3gm']:.1f} per cent, <bookmark mark='c'/> and {S['q3oi']:,.0f} million euros of operating income. "
             "The company in the middle has become profitable while still paying out two-thirds of its revenue.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("a streamer pays out about two-thirds of what it takes in", LABEL),
                 ("it took Spotify until 2024 to earn a steady profit", SERVICE),
                 ("its margin is the result of a negotiation that never ends", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a music streamer pays out about two-thirds of everything it takes in. <bookmark mark='b'/> "
             "It took the largest one until 2024 to earn a steady profit. <bookmark mark='c'/> And in this series' reading, its "
             "margin is the running score of a negotiation with the labels that never ends.",
             base=[head("The streamer"), tag], steps=list(g))
