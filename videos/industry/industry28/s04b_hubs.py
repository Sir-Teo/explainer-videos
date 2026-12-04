from __future__ import annotations

from videos.industry.industry28.common import *  # noqa: F403

# approximate airport positions (longitude, latitude) for the map of Delta's network
CITY = {"ATL": (-84.4, 33.6), "DTW": (-83.4, 42.2), "MSP": (-93.2, 44.9), "SLC": (-112.0, 40.8), "BOS": (-71.0, 42.4),
        "LAX": (-118.4, 33.9), "NYC": (-73.8, 40.7), "SEA": (-122.3, 47.4), "MIA": (-80.3, 25.8), "DEN": (-104.7, 39.9),
        "PHX": (-112.0, 33.4), "DFW": (-97.0, 32.9), "IAH": (-95.3, 30.0), "MSY": (-90.3, 30.0), "ORD": (-87.9, 42.0),
        "MCI": (-94.7, 39.3), "BNA": (-86.7, 36.1), "RDU": (-78.8, 35.9), "TPA": (-82.5, 28.0), "SAN": (-117.2, 32.7),
        "PDX": (-122.6, 45.6), "STL": (-90.4, 38.7), "PIT": (-80.2, 40.5), "JAX": (-81.7, 30.5)}
AIRLINE_COL = {"Delta": SKY, "American": FUEL, "United": BIZ, "Southwest": CASH}


class Hubs(VoiceoverScene):
    def construct(self):
        card(self, 4, "Hubs and spokes", "Why does your flight go through Atlanta?",
             "Chapter four. Hubs and spokes. The big airlines do not fly from everywhere to everywhere. They send almost "
             "everyone through a few cities, and that one choice shapes both what a flight costs and what a ticket costs.",
             lit=("make", "moat"))
        self.arithmetic()
        self.bank()
        self.delta()
        self.lead()
        self.premium()
        self.pairs()
        self.connect()
        self.recap()

    def arithmetic(self):
        H = R["hubs"]
        m = draw.mesh(n=H["n"], r=1.55, p=1.0, color=GREY_B, node=ALL).move_to([-3.4, 0.35, 0])
        h = draw.hub(n=H["spokes"], r=1.55, color=SKY, node=ALL, label="HUB").move_to([3.4, 0.35, 0])
        lm = VGroup(tx(f"{H['pairs']} routes", 26, BAD, bold=True), tx("every city to every other", 15, GREY_A)
                    ).arrange(DOWN, buff=0.08).next_to(m, DOWN, buff=0.35)
        lh = VGroup(tx(f"{H['spokes']} routes", 26, GOOD, bold=True), tx("every city through one hub", 15, GREY_A)
                    ).arrange(DOWN, buff=0.08).next_to(h, DOWN, buff=0.35)
        hd = tx(f"{H['n']} cities, two ways to join them", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag(f"arithmetic: n cities need n(n-1)/2 nonstop routes, or n-1 through a hub", size=12)
        beat(self,
             "Take a dozen cities. <bookmark mark='a'/> To join each one to every other with a nonstop flight takes sixty-six "
             "routes, most of them too thin to fill a plane more than a few times a week. <bookmark mark='b'/> Now put one "
             "city in the middle and fly everyone there. Eleven routes connect all twelve, with one change of plane. Every "
             "traveller from the other eleven cities shares those few flights, so each one fills a bigger aircraft, more "
             "often. That is a hub: the airline trades some of the passenger's time for full planes.",
             base=[hd, tag], steps=[[m, lm], [h, lh]])

    def bank(self):
        y_in, y_out, x0 = 1.55, -1.55, -5.6
        ax = Arrow([x0, 0, 0], [5.9, 0, 0], buff=0, stroke_color=GREY_B, stroke_width=2, max_tip_length_to_length_ratio=0.02)
        tl = VGroup(tx("arrivals", 15, LEISURE, bold=True).move_to([-5.0, y_in + 0.75, 0]),
                    tx("departures", 15, BIZ, bold=True).move_to([4.6, y_out - 0.75, 0]),
                    tx("time at the hub", 13, GREY_B).next_to(ax, DOWN, buff=0.1).align_to(ax, RIGHT))
        arr = VGroup(*[draw.plane(0.95).move_to([x0 + 0.5 + 0.85 * k, y_in, 0]) for k in range(7)])
        dep = VGroup(*[draw.plane(0.95).move_to([0.6 + 0.85 * k, y_out, 0]) for k in range(7)])
        for p_ in arr:
            p_.set_color(LEISURE)
        for p_ in dep:
            p_.set_color(BIZ)
        people = draw.crowd(21, h=0.4, color=ALL, cols=7).move_to([-0.3, 0.0, 0])
        swap = VGroup(Arrow([-2.6, y_in - 0.35, 0], [-1.6, 0.45, 0], buff=0.05, stroke_color=ALL, stroke_width=3),
                      Arrow([1.0, -0.45, 0], [2.0, y_out + 0.35, 0], buff=0.05, stroke_color=ALL, stroke_width=3))
        tag = estimate_tag("an illustration of a connecting bank, not a timetable", size=12)
        beat(self,
             "A hub works in waves, which airlines call banks. <bookmark mark='a'/> Dozens of flights land within a short "
             "window, from every direction. <bookmark mark='b'/> Their passengers walk across the terminal and change planes. "
             "<bookmark mark='c'/> Then the same aircraft leave together, each to a different city, each carrying people from "
             "all the arriving flights. A traveller from a small city can reach hundreds of places with one connection. The "
             "price is that the airline needs many gates, many crews and many aircraft standing ready at the same moment, "
             "several times a day.",
             base=[ax, tl[2], tag], steps=[[arr, tl[0]], [people, swap], [dep, tl[1]]])

    def delta(self):
        g = draw.world_map(width=10.6, lon=(-126.0, -66.0), lat=(23.0, 50.0)).move_to([0, -0.35, 0])
        core = ["ATL", "DTW", "MSP", "SLC"]
        coast = ["BOS", "NYC", "LAX", "SEA"]
        spokes = VGroup(*[Line(g.p(*CITY["ATL"]), g.p(*CITY[c]), stroke_color=SKY, stroke_width=1.6, stroke_opacity=0.75)
                          for c in CITY if c != "ATL"])
        small = VGroup(*[Dot(g.p(*CITY[c]), radius=0.05, color=ALL) for c in CITY if c not in core + coast])
        hubs = VGroup(*[VGroup(Dot(g.p(*CITY[c]), radius=0.13, color=SKY), tx(c, 13, SKY, bold=True)
                               .next_to(g.p(*CITY[c]), UP, buff=0.12)) for c in core])
        coasts = VGroup(*[VGroup(Dot(g.p(*CITY[c]), radius=0.1, color=BIZ), tx(c, 12, BIZ, bold=True)
                                 .next_to(g.p(*CITY[c]), DOWN, buff=0.1)) for c in coast])
        q = quote(["'Core hubs have strong local passenger share, a high penetration of customers loyal to Delta,",
                   "a competitive cost position and strong margins.'"], "Delta Air Lines, Form 10-K for 2025", size=15
                  ).to_edge(UP, buff=0.35)
        src = source("Delta Air Lines, Form 10-K for 2025; spokes from Atlanta drawn to a sample of cities", size=12)
        beat(self,
             "Delta is the clearest example. <bookmark mark='a'/> Its network is built around four core hubs: Atlanta, "
             "Detroit, Minneapolis and Salt Lake City, with spokes from each to cities across the country. "
             "<bookmark mark='b'/> Its own annual report says what a core hub is for: strong local passenger share, "
             "customers loyal to Delta, low costs and strong margins. <bookmark mark='c'/> To these it adds coastal "
             "positions in Boston, New York, Los Angeles and Seattle, where it competes head to head with the others.",
             base=[g, small, src], steps=[[spokes, hubs], q, coasts])

    def lead(self):
        L = R["hubs"]["lead"]
        items = [(f"{k} ({v['airline']})", v["share"], AIRLINE_COL[v["airline"]], f"{v['share']:.0f}%") for k, v in L.items()]
        rows = hbars(items, max_value=100, x0=-0.2, top=2.45, row=0.43, length=5.6, size=14, bar_h=0.28)
        lab = tx("share of a city's travellers flying routes on which its hub airline is the largest, 2025", 15,
                 GREY_A).to_edge(UP, buff=0.35)
        src = source("US DOT, Consumer Airfare Report, Table 6 (city pairs of 10+ passengers a day), via data.transportation.gov", size=12)
        a = L["Atlanta"]
        k = sum(1 for v in L.values() if v["share"] >= 70)
        beat(self,
             "What does local passenger share mean in practice? The Department of Transportation publishes every route with "
             "at least ten passengers a day, and which airline carries the most on each. <bookmark mark='a'/> In Atlanta, "
             "ninety-nine of every hundred local travellers fly routes on which Delta is the largest airline, and on those "
             f"routes it carries about {a['avg']:.0f} per cent of them. Detroit and Charlotte are much the same, for Delta and "
             "American. <bookmark mark='b'/> Compare the cities where big airlines meet. In Chicago, Denver, Las Vegas and "
             "Orlando, the leading airline is the biggest on routes carrying only about half the travellers, or fewer. Denver, "
             "for one, is both a United hub and one of Southwest's core stations.",
             base=[rows.axis, lab, src], steps=[VGroup(*rows[:k]), VGroup(*rows[k:])])

    def premium(self):
        P = R["hubs"]["premium"]
        names = {"SLC": "Salt Lake City", "ATL": "Atlanta", "CLT": "Charlotte", "DFW": "Dallas/Fort Worth",
                 "IAD": "Washington Dulles", "DTW": "Detroit", "MSP": "Minneapolis", "DEN": "Denver",
                 "BWI": "Baltimore", "LAS": "Las Vegas", "MCO": "Orlando", "FLL": "Fort Lauderdale"}
        up = ["SLC", "ATL", "CLT", "DFW", "IAD", "DTW", "MSP"]
        down = ["DEN", "BWI", "LAS", "MCO", "FLL"]
        items = [(names[k], P[k], BAD, f"+{P[k]:.0f}%") for k in up] + [(names[k], P[k], GOOD, f"{P[k]:.0f}%") for k in down]
        rows = hbars(items, max_value=17, x0=0.4, top=2.35, row=0.4, length=4.6, size=14, bar_h=0.27)
        lab = tx("fare premium (+) or discount (-) at each airport, 2025, by the DOT's measure", 15, GREY_A).to_edge(UP, buff=0.35)
        src = source("US DOT, Consumer Airfare Report, Table 7 (fare premiums), quarters weighted by passengers, via data.transportation.gov", size=12)
        beat(self,
             "And what do those travellers pay? The Department also publishes a fare premium for each large airport: how "
             "far its average fare sits above or below the national norm. <bookmark mark='a'/> The airports at the top are "
             "the fortress hubs, the ones a single airline dominates. Salt Lake City, Atlanta and Charlotte all ran about "
             "fifteen per cent above it in 2025. <bookmark mark='b'/> At the bottom are the airports where low-cost airlines "
             "serve nearly every route: Las Vegas, Orlando and Fort Lauderdale, all well below. Atlanta has low-cost airlines "
             "on most of its routes too. What it lacks is a rival of Delta's size. Same planes, same fuel, same country: what "
             "differs is how many airlines want your custom.",
             base=[rows.axis, lab, src], steps=[VGroup(*rows[:len(up)]), VGroup(*rows[len(up):])])

    def pairs(self):
        P = R["hubs"]["premium"]
        items = [("Dallas/Fort Worth: American's hub", P["DFW"], BAD, f"+{P['DFW']:.1f}%"),
                 ("Dallas Love Field: a Southwest airport", P["DAL"], GOOD, f"{P['DAL']:.1f}%"),
                 ("Chicago O'Hare: United's and American's hub", P["ORD"], BAD, f"+{P['ORD']:.1f}%"),
                 ("Chicago Midway: a Southwest airport", P["MDW"], GOOD, f"{P['MDW']:.1f}%")]
        rows = hbars(items, max_value=16, x0=1.2, top=1.5, row=0.85, length=4.2, size=16, bar_h=0.42)
        planes = VGroup(*[draw.plane(1.1) for _ in range(2)]).arrange(RIGHT, buff=4.0).to_edge(DOWN, buff=0.75)
        lab = tx("one city, two airports: fare premium or discount, 2025", 17, GREY_A).to_edge(UP, buff=0.6)
        src = source("US DOT, Consumer Airfare Report, Table 7, via data.transportation.gov; Forms 10-K for 2025 of American, United and Southwest", size=12)
        beat(self,
             "The cleanest test is a city with two airports. <bookmark mark='a'/> In Dallas, travellers from Dallas/Fort "
             "Worth, American's hub, paid a premium of about fourteen per cent; from Love Field across town, one of the "
             "downtown airports Southwest built its strategy on, they paid a little below the norm. <bookmark mark='b'/> "
             "Chicago tells the same story: O'Hare, a hub of both United and American, above; Midway, one of Southwest's core "
             "stations, below. The travellers are the same people. The airport decides who they can buy from.",
             base=[rows.axis, lab, planes, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:])])

    def connect(self):
        c, d, u = R["hubs"]["clt"]
        t1 = VGroup(draw.ticket(2.2, color=BAD, text=f"NONSTOP ${c:.0f}"), tx("US Airways, from its own hub", 14, GREY_A)
                    ).arrange(DOWN, buff=0.15)
        t2 = VGroup(draw.ticket(2.2, color=SKY, text=f"VIA DELTA ${d:.0f}"), tx("change in Delta's hub", 14, GREY_A)
                    ).arrange(DOWN, buff=0.15)
        t3 = VGroup(draw.ticket(2.2, color=BIZ, text=f"VIA UNITED ${u:.0f}"), tx("change in United's hub", 14, GREY_A)
                    ).arrange(DOWN, buff=0.15)
        VGroup(t1, t2, t3).arrange(RIGHT, buff=0.8).move_to([0, 0.9, 0])
        hd = tx("Charlotte to Syracuse and back, booked the day before, August 2013", 17, GREY_A).to_edge(UP, buff=0.6)
        q = quote(["the legacy airlines 'generally respect the pricing of the non-stop carrier [on a given route]'"],
                  "American executives, quoted in the Justice Department's complaint of 13 August 2013", size=16
                  ).move_to([0, -1.7, 0])
        src = source("United States v. US Airways Group and AMR Corp., complaint, paragraphs 6 and 52 (justice.gov)", size=12)
        beat(self,
             "So what keeps a hub's fares in check? Often, another airline's hub. In 2013 the Justice Department showed a "
             "trip from Charlotte, then US Airways' hub, to Syracuse. <bookmark mark='a'/> US Airways flew it nonstop for "
             f"{c:.0f} dollars. <bookmark mark='b'/> Delta and United sold the same trip with a change of plane in their own "
             "hubs, for little more than half. <bookmark mark='c'/> The complaint also quoted American's executives: the old "
             "network airlines, it said, usually respect the nonstop airline's price instead of undercutting it. Where they "
             "do undercut, the traveller willing to change planes is the hub's only competition.",
             base=[hd, src], steps=[t1, VGroup(t2, t3), q])

    def recap(self):
        g = VGroup(tx("What a hub does", 22, WHITE, bold=True),
                   tx("it pools travellers from many cities, so thin routes fill big planes", 18, SKY),
                   tx("it gives one airline most of a city's local travellers", 18, BIZ),
                   tx("who pay more, unless a low-cost airline or a rival's connection is there", 18, BAD)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([-0.6, 0.3, 0])
        h = draw.hub(n=8, r=1.0, color=SKY, node=ALL, label="ATL").move_to([5.0, 0.3, 0])
        beat(self,
             "A hub, then, is two things at once. <bookmark mark='a'/> It is an engineering answer to thin routes: pool "
             "the travellers and fill the planes. <bookmark mark='b'/> It is also a market position: in its hub city an "
             "airline carries most of the local travellers, and those travellers are the ones Run it showed matter most, "
             "the ones who book late and pay more. <bookmark mark='c'/> They pay a premium for the convenience, and the only "
             "thing that brings it down is a competitor at the next gate or a connection through someone else's hub.",
             base=[h], steps=[g[:2], g[2], g[3]])
