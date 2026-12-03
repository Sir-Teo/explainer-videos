from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Levers(VoiceoverScene):
    def construct(self):
        card(self, 3, "Four levers", "What can a partner pull to earn more?",
             "Chapter three. Four levers: margin, rate, utilization and leverage. Their product is profit per partner.",
             lit=("dollar", "moat"))
        self.formula()
        self.rate()
        self.prices()
        self.util()
        self.leverage()
        self.lesson()

    def formula(self):
        Lv = R["levers"]["works"]
        terms = VGroup(tx(f"{100 * Lv['margin']:.0f}%", 32, PROFIT, bold=True), tx("x", 24, GREY_B),
                       tx(f"${Lv['rate']:,.0f}", 32, CLIENT, bold=True), tx("x", 24, GREY_B),
                       tx(f"{Lv['hours_per_lawyer']:,.0f} h", 32, TRAINEE, bold=True), tx("x", 24, GREY_B),
                       tx(f"{Lv['lawyers_per_partner']:.1f}", 32, ASSOC, bold=True), tx("=", 24, GREY_B),
                       tx(km(Lv['margin'] * Lv['rate'] * Lv['hours_per_lawyer'] * Lv['lawyers_per_partner']), 32, PARTNER,
                          bold=True)).arrange(RIGHT, buff=0.45).move_to([0, 1.7, 0])
        fit(terms)
        names = VGroup(*[tx(t, 14, c).next_to(terms[i], DOWN, buff=0.3) for i, t, c in
                         ((0, "margin", PROFIT), (2, "rate per billed hour", CLIENT), (4, "billed hours per lawyer", TRAINEE),
                          (6, "lawyers per partner", ASSOC), (8, "profit per partner", PARTNER))])
        r = 0.4
        donut = VGroup(Circle(radius=r, stroke_color="#2A3140", stroke_width=9),
                       Arc(radius=r, start_angle=PI / 2, angle=-TAU * Lv["margin"], stroke_color=PROFIT, stroke_width=9))
        tag_ = draw.price_tag(f"${Lv['rate']:,.0f}", 1.1, CLIENT)
        clock = draw.billing_clock(1.1, fraction=min(0.95, Lv["hours_per_lawyer"] / 2400))
        n = round(Lv["lawyers_per_partner"])
        crowd = VGroup(draw.person(0.55, PARTNER), VGroup(*[draw.person(0.42, ASSOC) for _ in range(n)]).arrange_in_grid(
            rows=2 if n > 5 else 1, buff=0.06)).arrange(DOWN, buff=0.1)
        coins = draw.coin_stack(7, 0.18)
        pics = [donut, tag_, clock, crowd, coins]
        for p_, i, nm in zip(pics, (0, 2, 4, 6, 8), names):
            p_.scale_to_fit_height(min(p_.height, 1.5))
            if p_.width > 2.0:
                p_.scale_to_fit_width(2.0)
            p_.next_to(nm, DOWN, buff=0.35).set_x(terms[i].get_x())
        tag = estimate_tag("the Works' firm in its first year", size=12)
        beat(self,
             "<bookmark mark='a'/> Split the identity one step further and there are four levers. Margin: how much of each dollar "
             "is left. <bookmark mark='b'/> Rate: what an hour sells for. <bookmark mark='c'/> Utilization: how many hours each "
             "lawyer actually bills. <bookmark mark='d'/> Leverage: how many lawyers each partner has. <bookmark mark='e'/> In the "
             "Works' firm, they multiply to about two million dollars a partner. Pull any one and the product moves.",
             base=[tag], steps=[VGroup(terms[0], names[0], donut), VGroup(terms[1:3], names[1], tag_), VGroup(terms[3:5], names[2], clock),
                                VGroup(terms[5:7], names[3], crowd), VGroup(terms[7:], names[4], coins)])

    def rate(self):
        Lv = R["levers"]
        c = stat_cards([(f"{Lv['legal96']:.1f}x", "producer prices of legal services since December 1996", CLIENT),
                        (f"{Lv['cpi96']:.1f}x", "consumer prices, same period", MARKET)], y=0.6, size=46, span=9)
        yoy = tx(f"in the latest twelve months: legal services +{Lv['legal_yoy']:.1f}%, consumer prices +{Lv['cpi_yoy']:.1f}%", 19,
                 GREY_A).move_to([0, -1.4, 0])
        src = source("BLS producer price index for legal services (PCU54115411) and CPI for all items (CPIAUCNS), via FRED; "
                     "this series' ratios", size=12)
        beat(self,
             "<bookmark mark='a'/> Start with the rate. The government measures what lawyers charge their clients, and since "
             f"1996 that price has multiplied {Lv['legal96']:.1f} times. <bookmark mark='b'/> Consumer prices multiplied "
             f"{Lv['cpi96']:.1f} times. <bookmark mark='c'/> In the latest year, lawyers' prices rose {Lv['legal_yoy']:.0f} per "
             f"cent, about twice as fast as prices in general.",
             base=[src], steps=list(c) + [yoy])

    def prices(self):
        Lv = R["levers"]
        ser = {"legal services": (Lv["legal"], CLIENT), "accountants (CPAs)": (Lv["cpa"], TAX),
               "management consulting": (Lv["consult"], ASSOC), "consumer prices": (Lv["cpi"], MARKET)}
        ch = line_chart(ser, x=(2007, 2027), y=(80, 240), xticks=[2007, 2012, 2017, 2022, 2026], yticks=[100, 140, 180, 220],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="index, December 2006 = 100",
                        width=8.0, height=4.2, center=(-1.6, -0.45),
                        nudge={"accountants (CPAs)": 0.15, "consumer prices": 0.15, "management consulting": -0.15})
        L, Lb = ch.lines, ch.labels
        src = source("BLS producer price indexes (PCU54115411, PCU541211541211, PCU541610541610) and CPI-U, via FRED; "
                     "rebased by this series", size=12)
        beat(self,
             "<bookmark mark='a'/> Since 2006 the three trades have parted ways. Lawyers' prices have more than doubled. "
             "<bookmark mark='b'/> Accountants' have risen by less than half, <bookmark mark='c'/> and management "
             "consultants' by about a quarter, <bookmark mark='d'/> while consumer prices rose by about two-thirds. Only law "
             "has outrun inflation. A likely reason: at the top end of law, a client in a crisis does not shop around, while "
             "much accounting and consulting work is put out to tender, and the cheapest bid often wins.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def util(self):
        Lv = R["levers"]
        P = R["run"]["paths"]["as before"]
        c = stat_cards([(f"{Lv['util']:.0f}%", "Accenture's utilization, fiscal 2026", ASSOC),
                        (f"{100 * P[0]['util']:.0f}% to {100 * P[-1]['util']:.0f}%", "the Works' firm, as demand grows", TRAINEE),
                        (f"{km(P[0]['ppp'])} to {km(P[-1]['ppp'])}", "its profit per partner", PARTNER)], y=0.6, size=34, span=12.4)
        src = source("Accenture plc, Form 10-K for fiscal 2026 (92% in fiscal 2025); the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Utilization is the share of their time that people spend on work a client pays for. "
             f"Accenture reports it: {Lv['util']:.0f} per cent in fiscal 2026. <bookmark mark='b'/> In the Works' firm, as "
             f"demand fills spare hours, utilization rises from {100 * P[0]['util']:.0f} to {100 * P[-1]['util']:.0f} per cent, "
             f"<bookmark mark='c'/> and profit per partner from {km(P[0]['ppp'])} to {km(P[-1]['ppp'])}, with no new client and no "
             "price rise. Every idle hour is paid for; every billed hour above the costs goes straight to the partners.",
             base=[src], steps=list(c))

    def leverage(self):
        P = R["run"]["paths"]
        items = [(f"{k}: {P[k][-1]['leverage']:.1f} per partner", P[k][-1]["ppp"] / 1e6, col, km(P[k][-1]["ppp"]))
                 for k, col in (("hire 60 a year", TRAINEE), ("as before", WHITE), ("hire 120 a year", CLIENT))]
        rows = hbars(items, max_value=3.0, x0=0.6, top=1.4, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("Leverage and profit per partner after five years", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works' firm", size=12)
        beat(self,
             "<bookmark mark='a'/> Leverage is the most powerful lever and the most dangerous. Fewer juniors per partner, and "
             "partners do more of the work themselves. <bookmark mark='b'/> The steady firm sits in the middle. "
             "<bookmark mark='c'/> More juniors per partner pays only if clients want their hours: hire a hundred and twenty a "
             "year without the work, and profit per partner falls. Leverage multiplies utilization; it does not replace it.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def lesson(self):
        lines = [("four levers: margin, rate, utilization, leverage", PARTNER),
                 ("lawyers' prices have risen faster than prices in general", CLIENT),
                 ("idle hours are the enemy: every billed hour above cost is profit", TRAINEE),
                 ("leverage pays only when there is work for the juniors", ASSOC)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> four levers, margin, rate, utilization and leverage. <bookmark mark='b'/> Lawyers' prices "
             "have risen faster than prices in general. <bookmark mark='c'/> Idle hours are the enemy, because people are paid "
             "whether or not a client is. <bookmark mark='d'/> And leverage pays only when there is work for the juniors to do.",
             base=[head("Four levers"), tag], steps=list(g))
