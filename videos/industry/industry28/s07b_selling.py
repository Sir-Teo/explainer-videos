from __future__ import annotations

from videos.industry.industry28.common import *  # noqa: F403


class Selling(VoiceoverScene):
    def construct(self):
        card(self, 8, "Selling the seat", "Who stands between you and the seat, and what do they charge?",
             "Chapter eight. Selling the seat. Between a traveller and an airline's seats there is often a travel agent, and "
             "behind the agent a booking system that takes a fee on every ticket.", lit=("dollar", "moat"))
        self.paths()
        self.scale()
        self.money()
        self.delta()
        self.fight()
        self.recap()

    def paths(self):
        top = flow(["traveller", "travel agency", "booking system (GDS)", "the airline's seats"],
                   colors=[ALL, LEISURE, FUEL, SKY], width=12.4, h=0.85, size=15, y=1.4)
        bot = flow(["traveller", "the airline's website or app", "the airline's seats"], colors=[ALL, SKY, SKY],
                   width=9.0, h=0.85, size=15, y=-1.2)
        lt = tx("indirect", 16, FUEL, bold=True).next_to(top, UP, buff=0.25).align_to(top, LEFT)
        lb = tx("direct", 16, SKY, bold=True).next_to(bot, UP, buff=0.25).align_to(bot, LEFT)
        icons = VGroup(draw.headset(0.9), draw.server_rack(1.1), draw.phone(1.0)).arrange(RIGHT, buff=1.2).move_to([3.6, -2.35, 0])
        src = source("Sabre Corporation, Form 10-K for 2025; Delta Air Lines, Form 10-K for 2025", size=12)
        beat(self,
             "A ticket can reach you two ways. <bookmark mark='a'/> The old way runs through an agent: a travel agency on the "
             "high street or online, a firm that manages companies' business travel, or a company's own travel department. "
             "The agent does not look at each airline's own system. It looks at a global distribution system, a GDS: a shared electronic "
             "marketplace that shows every airline's flights and fares on one screen. <bookmark mark='b'/> The other way is "
             "direct: the traveller books on the airline's own website or app, and no one else touches the sale.",
             base=[src], steps=[[top, lt], [bot, lb, icons]])

    def scale(self):
        S = R["selling"]
        c = stat_cards([(f"{S['sabre_air']:.0f}m", "air bookings through Sabre, 2025", FUEL),
                        (f"{S['amadeus_air']:.0f}m", "agency air bookings through Amadeus, 2025", FUEL),
                        (f"${S['sabre_per']:.2f}", "Sabre's distribution revenue per booking", CASH)], y=0.6, size=38, span=12.4)
        rack = VGroup(*[draw.server_rack(1.2, lit=0.6 + 0.1 * k) for k in range(4)]).arrange(RIGHT, buff=0.35).move_to([0, -1.9, 0])
        src = source("Sabre Corporation, Form 10-K for 2025; Amadeus IT Group, Global Report 2025", size=12)
        beat(self,
             "Two companies run much of this plumbing. <bookmark mark='a'/> Sabre, an American company, handled about "
             "three hundred million air bookings in 2025. <bookmark mark='b'/> Amadeus, based in Madrid, handled close to "
             "half a billion for travel agencies. <bookmark mark='c'/> Divide Sabre's distribution "
             "revenue by its bookings and it comes to about six dollars each; at Amadeus a little more. A few dollars on a "
             "ticket sounds small, until you remember from chapter two that an airline's margin on a flight is a few hundred "
             "dollars, if it is lucky.",
             base=[rack, src], steps=[c[0], c[1], c[2]])

    def money(self):
        a = VGroup(draw.plane(1.8), tx("airline", 17, SKY, bold=True)).arrange(DOWN, buff=0.15).move_to([-4.6, 0.6, 0])
        g = VGroup(draw.server_rack(1.4), tx("booking system", 17, FUEL, bold=True)).arrange(DOWN, buff=0.15).move_to([0, 0.6, 0])
        t = VGroup(draw.headset(1.2), tx("travel agency", 17, LEISURE, bold=True)).arrange(DOWN, buff=0.15).move_to([4.6, 0.6, 0])
        f1 = Arrow(a.get_right() + RIGHT * 0.1, g.get_left() + LEFT * 0.1, buff=0.05, stroke_color=CASH, stroke_width=5)
        l1 = tx("a fee on every booking", 15, CASH).next_to(f1, UP, buff=0.1)
        f2 = Arrow(g.get_right() + RIGHT * 0.1, t.get_left() + LEFT * 0.1, buff=0.05, stroke_color=CASH, stroke_width=5)
        l2 = tx("incentive payments", 15, CASH).next_to(f2, UP, buff=0.1)
        q = quote(["'our contracts with larger travel agencies often increase the incentive consideration when the travel",
                   "agency processes a certain volume or percentage of its bookings through our GDS'"],
                  "Sabre Corporation, Form 10-K for 2025", size=15).move_to([0, -1.9, 0])
        src = source("Sabre Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "Follow the money and it runs in an odd direction. <bookmark mark='a'/> The airline pays the booking system a fee "
             "for each booking, as Sabre's annual report puts it, for selling its inventory. <bookmark mark='b'/> And the "
             "booking system pays the travel agency, in what it calls incentive consideration, <bookmark mark='c'/> paying "
             "more as an agency sends more of its bookings through it. The agency is paid by the system for bringing the "
             "travellers, and the airline pays for both. It pays because the agents on these screens include the firms and "
             "travel departments that book business trips: the late, expensive bookings that Run it showed decide whether a "
             "flight makes money.",
             base=[a, g, t, src], steps=[[f1, l1], [f2, l2], q])

    def delta(self):
        S = R["selling"]
        items = [("Delta's selling costs, 2025", S["dal_selling"], FUEL, f"${S['dal_selling']:.1f}bn"),
                 ("Delta's net income, 2025", S["dal_ni"], GOOD, f"${S['dal_ni']:.1f}bn")]
        rows = hbars(items, max_value=6, x0=0.4, top=1.6, row=1.1, length=5.6, size=18, bar_h=0.55)
        q = quote(["'Many of our tickets are sold by travel agents, and fares are subject to commissions, overrides and",
                   "discounts paid to travel agents, brokers and wholesalers.'"], "Delta Air Lines, Form 10-K for 2025",
                  size=15).move_to([0, -1.6, 0])
        src = source("Delta Air Lines, Form 10-K for 2025: passenger commissions and other selling expenses; SEC company facts", size=12)
        beat(self,
             "What does selling cost an airline? <bookmark mark='a'/> Delta spent about two and a half billion dollars on "
             f"commissions and other selling expenses in 2025, about {100 * S['dal_selling'] / S['dal_rev']:.0f} cents of each "
             "dollar of revenue. <bookmark mark='b'/> Its whole net income was about twice that. <bookmark mark='c'/> Its "
             "annual report is plain about where the money goes: commissions, overrides and discounts to the agents, brokers "
             "and wholesalers who sell many of its tickets. Half the profit again, spent on getting the seat sold.",
             base=[rows.axis, src], steps=[rows[0], rows[1], q])

    def fight(self):
        g = VGroup(tx("How airlines push back", 22, WHITE, bold=True),
                   tx("surcharges on bookings made through the booking systems", 18, BAD),
                   tx("NDC: the airline builds its own offers and sends them to agents, whatever the channel", 18, SKY),
                   tx("and keeping their extra fees out of the systems' data", 18, FUEL)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.6, 0])
        q = quote(["'Travel suppliers continue to look for ways to decrease their costs and to increase their control",
                   "over distribution.'"], "Sabre Corporation, Form 10-K for 2025, risk factors", size=15).move_to([0, -2.0, 0])
        src = source("Sabre Corporation, Form 10-K for 2025; IATA, New Distribution Capability programme page", size=12)
        beat(self,
             "The airlines want to cut the cost and take back control, and Sabre's own report lists how. "
             "<bookmark mark='a'/> Some charge travel agencies a surcharge on bookings made through a booking system. "
             "<bookmark mark='b'/> Airlines and agencies are adopting NDC, the New Distribution Capability, a data standard "
             "launched by IATA, the International Air Transport Association. It lets an airline build its own offers, priced "
             "its own way, and send them to agents whatever channel they use. <bookmark mark='c'/> And some airlines keep "
             "their extra fees, for bags and seats, out of the systems' data altogether. "
             "<bookmark mark='d'/> In Sabre's words, travel suppliers want to decrease their costs and increase their "
             "control over distribution.",
             base=[src], steps=[g[:2], g[2], g[3], q])

    def recap(self):
        g = VGroup(tx("Who sells the seat", 22, WHITE, bold=True),
                   tx("agencies bring the business travellers, through a few booking systems", 18, LEISURE),
                   tx("the airline pays a few dollars a ticket, and the systems pay the agencies to stay", 18, FUEL),
                   tx("so the airline pushes travellers to its own website and app", 18, SKY)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([-0.8, 0.3, 0])
        ph = draw.phone(1.6).move_to([5.3, 0.3, 0])
        beat(self,
             "Selling a seat, then, is a contest over who owns the customer. <bookmark mark='a'/> The agencies own the "
             "business travellers, and the booking systems sit between them and every airline. <bookmark mark='b'/> The "
             "systems charge the airline a few dollars a ticket and pay the agencies to stay loyal. <bookmark mark='c'/> "
             "Every booking an airline moves to its own website or app keeps those dollars, and the traveller, for itself. "
             "The fight is about a few dollars a ticket, on a business whose margin is a few cents a dollar.",
             base=[ph], steps=[g[:2], g[2], g[3]])
