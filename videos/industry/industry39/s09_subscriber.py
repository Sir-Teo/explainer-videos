from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Subscriber(VoiceoverScene):
    def construct(self):
        card(self, 7, "A subscriber's arithmetic", "What decides how many subscribers a streamer ends up with, and what each is worth?",
             "Chapter seven. A subscriber's arithmetic. A streamer is a bath with the tap running and the plug out: new "
             "subscribers flow in, and some leave every month.", lit=("unit", "dollar"))
        self.bath()
        self.steady()
        self.worth()
        self.netflix()
        self.bundles()

    def bath(self):
        S = R["subscriber"]
        tub = VGroup(Line([-2.0, 1.0, 0], [-2.0, -1.4, 0]), Line([-2.0, -1.4, 0], [2.0, -1.4, 0]), Line([2.0, -1.4, 0], [2.0, 1.0, 0])).set_stroke(GREY_B, 4)
        water = Rectangle(width=4.0, height=1.6, stroke_width=0, fill_color=DIS, fill_opacity=0.5).move_to([0, -0.6, 0])
        tap = VGroup(Arrow([-1.2, 2.4, 0], [-1.2, 0.9, 0], color=PROFIT, buff=0), tx(f"{S['adds'] / 1e6:.0f}m new subscribers a month", 16, PROFIT, bold=True).move_to([-1.2, 2.7, 0]))
        drain = VGroup(Arrow([1.4, -1.4, 0], [1.4, -2.6, 0], color=LOSS, buff=0), tx(f"{100 * S['churn']:.1f}% leave each month", 16, LOSS, bold=True).move_to([3.4, -2.2, 0]))
        tag = estimate_tag("the Works: this series' assumptions", size=12)
        beat(self,
             f"<bookmark mark='a'/> Say a service signs {S['adds'] / 1e6:.0f} million new subscribers a month. "
             f"<bookmark mark='b'/> And each month {100 * S['churn']:.1f} per cent of those it has cancel, a share the industry "
             "calls churn. <bookmark mark='c'/> The level settles where the outflow matches the inflow: the bath fills until "
             "the water running out of the plughole equals the water coming in from the tap.",
             base=[tub, tag], steps=[tap, drain, water])

    def steady(self):
        S = R["subscriber"]
        items = [(f"{100 * c:.1f}% leave a month", v / 1e6, DIS if c != S["churn"] else STOCK, f"{v / 1e6:.0f}m subscribers") for c, v in S["steady"].items()]
        rows = hbars(items, max_value=150, x0=0.4, top=1.6, row=0.85, length=5.0, size=16, bar_h=0.5)
        hd = tx(f"Where a service settles with {S['adds'] / 1e6:.0f}m new subscribers a month", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        eq = tx("subscribers = new subscribers a month / share who leave a month", 17, GREY_B).to_edge(DOWN, buff=0.9)
        tag = estimate_tag("the Works", size=12)
        st = S["steady"]
        beat(self,
             f"<bookmark mark='a'/> If one and a half per cent leave a month, the service settles at {st[0.015] / 1e6:.0f} "
             "million. <bookmark mark='b'/> <bookmark mark='c'/> <bookmark mark='d'/> As more leave, the level falls, "
             f"<bookmark mark='e'/> to {st[0.05] / 1e6:.0f} million when one in twenty leaves each month. Halving the leaving "
             "doubles the service, without signing a single extra person.",
             base=[rows.axis, hd, tag, eq], steps=list(rows))

    def worth(self):
        S = R["subscriber"]
        L = S["life"]
        c = stat_cards([(f"${L[0.015]:,.0f}", "a subscriber's lifetime revenue at 1.5% churn a month", PROFIT),
                        (f"${L[0.025]:,.0f}", "at 2.5%", STOCK), (f"${L[0.05]:,.0f}", "at 5%", LOSS)], y=0.4, size=42, span=11)
        note = tx(f"at ${S['price']} a month: lifetime revenue = price / monthly churn", 17, GREY_B).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"And what is a subscriber worth? At {S['price']} dollars a month, <bookmark mark='a'/> one who stays for an "
             f"average of five and a half years brings in about {L[0.015]:,.0f} dollars. <bookmark mark='b'/> One who stays "
             f"about three years, {L[0.025]:,.0f}. <bookmark mark='c'/> One who leaves inside two years, half that again. That, "
             "we think, is why streamers release some series one episode a week, raise prices slowly, and sell their services "
             "together: anything that keeps people from leaving is worth more than anything that brings new ones in.",
             base=[tag], steps=[c[0], c[1], c[2], note])

    def netflix(self):
        S = R["subscriber"]
        c = stat_cards([(f"${S['arm24']:.2f}", "Netflix's revenue per member per month, 2024", NFLX)], y=0.6, size=48, span=6)
        note = tx("its 2024 revenue over its average members that year: this series' calculation", 17, GREY_B).move_to([0, -1.2, 0])
        src = source("Netflix, Forms 10-K for 2024", size=12)
        beat(self,
             "<bookmark mark='a'/> Netflix's own number: in 2024 it took in about "
             f"{S['arm24']:.2f} dollars a month for each paying member, averaged across the world, from the cheapest plan with "
             "advertising to the dearest without. <bookmark mark='b'/> No single member pays for much of the library. A modest "
             "price, multiplied by three hundred million members, is how a library that costs billions becomes affordable.",
             base=[src], steps=[c, note])

    def bundles(self):
        q = quote(["'In the U.S., subscribers to bundled offerings (e.g. Disney+ along with Hulu,",
                   "ESPN Unlimited or ESPN Select)'"], "The Walt Disney Company, Form 10-K for fiscal 2026", size=20).move_to([0, 1.0, 0])
        tvs = VGroup(*[draw.tv(1.0, c) for c in (DIS, SPORT, VIEW)]).arrange(RIGHT, buff=0.4).move_to([0, -1.5, 0])
        src = source("The Walt Disney Company, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> And so the bundle returns. Disney now sells Disney+, Hulu and ESPN together, as one "
             "subscription, <bookmark mark='b'/> for the same reason the cable company did: a bundle evens out what different "
             "people want, and a subscriber who pays for three services is less likely to cancel all three. It is chapter "
             "three's arithmetic again, rebuilt by the companies that took the old bundle apart.",
             base=[src], steps=[q, tvs])
