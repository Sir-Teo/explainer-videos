from __future__ import annotations

from videos.industry.industry28.common import *  # noqa: F403


class Crews(VoiceoverScene):
    def construct(self):
        card(self, 5, "The crews", "Who flies the plane, and how is their pay set?",
             "Chapter five. The crews. An airline's largest cost is its people, and in America most of them bargain "
             "together, under a law whose name still says railways.", lit=("dollar", "make"))
        self.share()
        self.unions()
        self.law()
        self.pay()
        self.scarce()
        self.deal()
        self.recap()

    def share(self):
        C = R["crews"]
        c = stat_cards([(f"{100 * C['dal_people']:.0f}%", "of Delta's operating costs: its people", SKY),
                        (f"{100 * C['aal_people']:.0f}%", "of American's: 'our largest expense'", FUEL)], y=0.9, size=46, span=9)
        crew = draw.crowd(16, h=0.45, color=ALL, cols=16).move_to([0, -1.5, 0])
        src = source("Delta Air Lines and American Airlines Group, Forms 10-K for 2025", size=12)
        beat(self,
             "Chapter three showed where Delta's dollar goes. <bookmark mark='a'/> The biggest single share, close to a "
             "third, went to its people. <bookmark mark='b'/> At American the share was larger still, and its annual report "
             "calls pay and benefits its largest expense. <bookmark mark='c'/> Pilots, cabin crew, mechanics, agents and "
             "the people who load the bags: unlike fuel, their price is not set in a market every morning. It is set in "
             "contracts that last for years.",
             base=[src], steps=[c[0], c[1], crew])

    def unions(self):
        C = R["crews"]
        pd = pictogram(C["dal_union"], total=100, cols=20, cell=0.2, color=SKY)
        pa = pictogram(C["aal_union"], total=100, cols=20, cell=0.2, color=FUEL)
        ld = VGroup(tx(f"Delta: {C['dal_union']:.0f} in 100", 20, SKY, bold=True), tx("mainly its pilots", 15, GREY_A)
                    ).arrange(DOWN, buff=0.08)
        la = VGroup(tx(f"American: {C['aal_union']:.0f} in 100", 20, FUEL, bold=True), tx("pilots, cabin crew, mechanics, agents", 15, GREY_A)
                    ).arrange(DOWN, buff=0.08)
        gd = VGroup(pd, ld).arrange(DOWN, buff=0.3).move_to([-3.4, 0.2, 0])
        ga = VGroup(pa, la).arrange(DOWN, buff=0.3).move_to([3.4, 0.2, 0])
        lab = tx("employees represented by unions, end of 2025", 17, GREY_A).to_edge(UP, buff=0.6)
        src = source("Delta Air Lines and American Airlines Group, Forms 10-K for 2025", size=12)
        beat(self,
             "Two of the big three do this very differently. <bookmark mark='a'/> At Delta, about one employee in five "
             "is represented by a union, mainly the pilots, whose union is the Air Line Pilots Association. "
             "<bookmark mark='b'/> At American it is more than four in five: pilots, flight attendants, mechanics, fleet "
             "and passenger service, each group with its own contract. One airline bargains with a few "
             "groups; the other with nearly everyone.",
             base=[lab, src], steps=[gd, ga])

    def law(self):
        steps_ = ["the contract becomes amendable", "federal mediation", "arbitration offered", "30 days' cooling off",
                  "emergency board: 60 more days", "only then: strike, or the airline's terms"]
        f = flow(steps_, colors=[SKY, SKY, SKY, FUEL, FUEL, BAD], width=13.2, h=1.0, size=13, y=0.4)
        cap = draw.capitol(1.6).move_to([0, -2.0, 0])
        cl = tx("Congress and the President can impose a settlement", 16, GREY_A).next_to(cap, RIGHT, buff=0.3)
        src = source("Delta Air Lines, Form 10-K for 2025: 'Airline Labor Regulation' (the Railway Labor Act)", size=12)
        beat(self,
             "The rules come from the Railway Labor Act, which governs airlines as well as railways. <bookmark mark='a'/> A "
             "contract never expires. It becomes amendable on a stated date, and until a new one is agreed the old terms "
             "carry on. <bookmark mark='b'/> If talks stall, a federal board sends a mediator, and may offer arbitration. "
             "<bookmark mark='c'/> Only if that is refused does a thirty-day cooling-off period begin. <bookmark mark='d'/> "
             "The President can then appoint an emergency board, which freezes everything for sixty days more. "
             "<bookmark mark='e'/> And even then Congress can step in and impose a settlement. American's report calls it a "
             "usually lengthy series of bargaining processes. A strike can come only at the end of that road, if at all; what "
             "the law produces instead is long negotiation, with each side waiting for a year in which the other needs a deal "
             "more.",
             base=[src], steps=[f[0], f[1:3], f[3], f[4], [f[5], cap, cl]])

    def pay(self):
        C = R["crews"]
        lo, med, hi = C["pilot"]
        items = [("pilots: the best-paid tenth earn more than", hi / 1e3, BIZ, f"${hi / 1e3:,.0f}k"),
                 ("pilots: the median", med / 1e3, BIZ, f"${med / 1e3:,.0f}k"),
                 ("pilots: the lowest-paid tenth earn less than", lo / 1e3, BIZ, f"${lo / 1e3:,.0f}k"),
                 ("aircraft mechanics: the median", C["mech"] / 1e3, SKY, f"${C['mech'] / 1e3:,.0f}k"),
                 ("flight attendants: the median", C["fa"] / 1e3, LEISURE, f"${C['fa'] / 1e3:,.0f}k"),
                 ("every American worker: the median", C["all"] / 1e3, ALL, f"${C['all'] / 1e3:,.0f}k")]
        rows = hbars(items, max_value=480, x0=0.8, top=1.9, row=0.66, length=5.4, size=15, bar_h=0.38)
        lab = tx("annual pay, May 2025", 17, GREY_A).to_edge(UP, buff=0.6)
        src = source("BLS, Occupational Employment and Wage Statistics, May 2025 (national)", size=12)
        beat(self,
             "What do they earn? <bookmark mark='a'/> The typical airline pilot earned about "
             f"{med / 1e3:.0f} thousand dollars a year in 2025, about {med / C['all']:.1f} times the typical American "
             "worker, and the best-paid tenth more than twice that. Even the lowest-paid tenth earned about twice the "
             "typical worker. <bookmark mark='b'/> The rest of the crew earn far less. A typical flight attendant earned a "
             "fifth more than the typical American worker; a mechanic, about half as much again.",
             base=[rows.axis, lab, src], steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def scarce(self):
        q = quote(["'A high level of pilot retirements, stringent duty time regulations, increased flight hour requirements",
                   "for commercial airline pilots, reductions in the number of military pilots entering the commercial",
                   "workforce, increased training requirements and other factors have caused a shortage of pilots'"],
                  "American Airlines Group, Form 10-K for 2025", size=16).move_to([0, 1.5, 0])
        g = bullets(["since 2013, a pilot's licence takes more time and money to earn",
                     "fewer military pilots move to the airlines",
                     "the shortage 'has been most acute for regional airlines'"], size=17).move_to([-1.2, -1.2, 0])
        plane = draw.plane(2.2).move_to([4.6, -1.2, 0])
        src = source("American Airlines Group, Form 10-K for 2025: risk factors", size=12)
        beat(self,
             "Why so much for pilots? Because they are scarce, and they cannot be trained in a hurry. <bookmark mark='a'/> "
             "American's annual report lists the reasons: retirements, stricter rules on duty hours, more flying hours "
             "required of airline pilots, fewer pilots coming from the military. <bookmark mark='b'/> Since "
             "2013, it says, becoming licensed to fly commercial aircraft has taken more time and more money, and the "
             "shortage has hit the small regional airlines hardest. A scarce skill, organised in one union, at an employer "
             "whose seats perish if the plane does not fly: that is bargaining power.",
             base=[plane, src], steps=[q, g])

    def deal(self):
        C = R["crews"]
        c = stat_cards([(f"+{C['pwa']:.0f}%", "pilots' pay rates on day one", BIZ),
                        (f"${C['lump']:,.0f}m", "paid at once, on ratification", CASH),
                        ("end of 2026", f"amendable again ({C['alpa']:,.0f} pilots)", SKY)], y=0.5, size=38, span=12)
        hd = tx("Delta's four-year pilot contract, ratified in March 2023", 19, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Delta Air Lines, Forms 10-K for 2023 and 2025", size=12)
        beat(self,
             "Here is what that power bought, at the most profitable of the big airlines. In March 2023 Delta's pilots "
             "ratified a four-year contract. <bookmark mark='a'/> Pay rates "
             f"rose {C['pwa']:.0f} per cent on the first day, <bookmark mark='b'/> and the pilots shared a one-time payment "
             "of about three-quarters of a billion dollars. <bookmark mark='c'/> That contract becomes amendable at the end "
             "of 2026, after a year of dear fuel: the next test of who needs a deal more.",
             base=[hd, src], steps=[c[0], c[1], c[2]])

    def recap(self):
        g = VGroup(tx("Why labour is the cost that only goes up", 22, WHITE, bold=True),
                   tx("contracts last for years, and old terms run on until new ones are agreed", 18, SKY),
                   tx("pay is won in good years, when an airline can least afford a strike", 18, BIZ),
                   tx("and in bad years the contract, like the aircraft, still has to be paid", 18, BAD)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([-0.4, 0.3, 0])
        crew = draw.crowd(6, h=0.5, color=ALL, cols=3).move_to([5.3, 0.3, 0])
        beat(self,
             "Put it together. <bookmark mark='a'/> An airline's labour costs are agreed years in advance, and the old terms "
             "run on while new ones are argued over. <bookmark mark='b'/> They are won in boom years, when every grounded "
             "flight costs the most. <bookmark mark='c'/> And when the boom ends they stay, like the aircraft and the airport "
             "leases: one more cost that is fixed before the first ticket is sold.",
             base=[crew], steps=[g[:2], g[2], g[3]])
