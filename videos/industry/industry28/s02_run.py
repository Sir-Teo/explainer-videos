from __future__ import annotations

from videos.industry.industry28.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: sell one flight", "180 seats, two kinds of traveller, sixty days. How do you sell them?",
             "Chapter one. Run it. The Works is a set of model companies built in code for these films, with customers and "
             "costs drawn from real ones, and you are about to run one flight of the Works' airline: a hundred and eighty "
             "seats, a thousand miles, departing in sixty days. Every seat you do not sell is worth nothing the moment the "
             "doors close.", lit=("unit", "make"))
        self.flight()
        self.travellers()
        self.choose()
        self.first()
        self.high()
        self.protect()
        self.result()
        self.overbook()
        self.dearer()
        self.lesson()

    def flight(self):
        U = R["run"]
        cab = draw.cabin(rows=30, seats=(3, 3), size=0.2, gap=0.04).move_to([0, 1.2, 0])
        c = stat_cards([(f"{U['seats']}", "seats", SKY), (f"{U['miles']:,.0f}", "miles", ALL),
                        (f"${U['cost']:,.0f}", "to fly it, full or empty", BAD)], y=-1.4, size=40, span=10)
        tag = estimate_tag(f"the Works: {100 * U['casm']:.0f} cents per seat-mile; Delta's 2025 cost was 19.31 cents", size=12)
        beat(self,
             "Start with what you cannot change. <bookmark mark='a'/> A hundred and eighty seats, <bookmark mark='b'/> a "
             "thousand miles. "
             f"<bookmark mark='c'/> It costs {U['cost']:,.0f} dollars to fly: crew, fuel, the aircraft, the airport, all of "
             f"it, about {100 * U['casm']:.0f} cents for every seat carried every mile. Once the flight is on the timetable "
             "that cost hardly changes whether one passenger boards or a hundred and eighty.",
             base=[cab, tag], steps=[c[0], c[1], c[2]])

    def travellers(self):
        U = R["run"]
        left = VGroup(tx("Leisure travellers", 22, LEISURE, bold=True), tx(f"about {U['leisure']:.0f} want this flight", 16, WHITE),
                      tx("they book early", 16, WHITE), tx(f"they pay at most ${U['low']:.0f}", 16, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        right = VGroup(tx("Business travellers", 22, BIZ, bold=True), tx(f"about {U['business']:.0f} want it", 16, WHITE),
                       tx("they book in the last weeks", 16, WHITE), tx(f"they will pay ${U['high']:.0f}", 16, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        # one square per traveller, beside each description
        pl = pictogram(round(U["leisure"]), total=round(U["leisure"]), cols=20, cell=0.13, color=LEISURE)
        pr = pictogram(round(U["business"]), total=round(U["business"]), cols=20, cell=0.13, color=BIZ)
        lg = VGroup(left, pl).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        rg = VGroup(right, pr).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        VGroup(lg, rg).arrange(RIGHT, buff=1.4, aligned_edge=UP).move_to([0, 1.25, 0])
        # when they book: a line from weeks out to departure, each group's bookings where they fall
        x0, x1, y = -5.6, 5.6, -1.35
        line = Line([x0, y, 0], [x1, y, 0], stroke_color=GREY_B, stroke_width=2)
        ends = VGroup(tx("weeks before departure", 13, GREY_B).next_to(line.get_start(), DOWN, buff=0.12).align_to(line, LEFT),
                      tx("departure", 13, GREY_B).next_to(line.get_end(), DOWN, buff=0.12).align_to(line, RIGHT))
        early = Rectangle(width=(x1 - x0) * 0.66, height=0.3, stroke_width=0, fill_color=LEISURE, fill_opacity=0.75)
        early.move_to([x0, y + 0.22, 0], aligned_edge=LEFT)
        late = Rectangle(width=(x1 - x0) * 0.3, height=0.3, stroke_width=0, fill_color=BIZ, fill_opacity=0.85)
        late.move_to([x1, y + 0.22, 0], aligned_edge=RIGHT)
        early.grow = LEFT
        late.grow = LEFT
        prob = tx("the problem: the cheap demand arrives first", 20, BAD, bold=True).move_to([0, -2.35, 0])
        tag = estimate_tag("the Works: demand for each fare is random around these averages", size=12)
        beat(self,
             "Two kinds of people want the seats. <bookmark mark='a'/> Holidaymakers: about "
             f"{U['leisure']:.0f} of them, who book weeks ahead and will pay at most {U['low']:.0f} dollars. "
             f"<bookmark mark='b'/> And business travellers: about {U['business']:.0f}, who book in the last weeks and will "
             f"pay {U['high']:.0f}. <bookmark mark='c'/> The difficulty is the order they arrive in. If you sell to whoever "
             "asks first, the cheap demand takes the plane before the dear demand has even looked.",
             base=[tag, line, ends], steps=[[left, pl, early], [right, pr, late], prob])

    def choose(self):
        U = R["run"]

        def option(letter, title, lines, tickets, col):
            box = RoundedRectangle(corner_radius=0.15, width=4.0, height=3.4, stroke_color=col, stroke_width=3, fill_opacity=0)
            words = VGroup(tx(letter, 30, col, bold=True), tx(title, 18, WHITE, bold=True),
                           *[tx(t, 14, GREY_A) for t in lines]).arrange(DOWN, buff=0.1)
            tk = VGroup(*tickets).arrange(RIGHT, buff=0.2)
            inner = VGroup(words, tk).arrange(DOWN, buff=0.3).move_to(box)
            return VGroup(box, inner)
        a = option("1", "One low fare", ["every seat at the same price,", "first come, first served"],
                   [draw.ticket(1.4, color=LEISURE, text=f"${U['low']:.0f}")], LEISURE)
        b = option("2", "One high fare", ["every seat at the price", "business travellers pay"],
                   [draw.ticket(1.4, color=BIZ, text=f"${U['high']:.0f}")], BIZ)
        c = option("3", "Two fares", ["the low fare, but some seats", "held back for late bookers"],
                   [draw.ticket(1.1, color=LEISURE, text=f"${U['low']:.0f}"), draw.ticket(1.1, color=BIZ, text=f"${U['high']:.0f}")], SKY)
        VGroup(a, b, c).arrange(RIGHT, buff=0.35).move_to([0, 0.6, 0])
        ask = tx("Pause: which do you choose? And if 3, how many seats would you hold back?", 20, SKY, bold=True).move_to([0, -2.0, 0])
        tag = estimate_tag("the Works: the same flight, the same travellers, three ways to sell it", size=12)
        beat(self,
             "You have three ways to sell this flight. <bookmark mark='a'/> One: a single low fare, to whoever asks first. "
             "<bookmark mark='b'/> Two: a single high fare, the business travellers' price, for everyone. "
             "<bookmark mark='c'/> Three: both fares, with some seats kept back from the cheap fare for people who book "
             "late. Choose that, and you must also decide how many seats to keep back: ten, forty, eighty? "
             "<bookmark mark='d'/> Stop the film here and make your choice before the doors close.",
             base=[tag], steps=[a, b, c, ask])

    def first(self):
        U = R["run"]["first"]
        cab = draw.cabin(rows=30, seats=(3, 3), size=0.2, gap=0.04).move_to([0, 1.6, 0])
        fill(cab, int(round(U["sold_low"])), int(round(U["sold_high"])))
        c = stat_cards([(f"{U['turned_away']:.0f}", "business travellers turned away", BAD),
                        (f"${U['revenue']:,.0f}", "revenue", ALL), (usd(U['profit']), "profit on the flight", BAD)],
                       y=-1.3, size=38, span=11)
        tag = estimate_tag("the Works: average of many simulated flights", size=12)
        beat(self,
             "Fly the first choice: one low fare, first come, first served. <bookmark mark='a'/> The plane fills with "
             "holidaymakers weeks before departure. <bookmark mark='b'/> When the business travellers arrive, about "
             f"{U['turned_away']:.0f} of them find it full, and take their money to another airline. <bookmark mark='c'/> "
             "The fares collected do not even cover what the flight costs. <bookmark mark='d'/> A full plane, and a loss of "
             f"{abs(U['profit']):,.0f} dollars.",
             base=[tag], steps=[cab, c[0], c[1], c[2]])

    def high(self):
        U = R["run"]["high_only"]
        cab = draw.cabin(rows=30, seats=(3, 3), size=0.2, gap=0.04).move_to([0, 1.6, 0])
        fill(cab, 0, int(round(U["sold_high"])))
        c = stat_cards([(f"{U['sold']:.0f}", "seats sold", BIZ), (f"${U['revenue']:,.0f}", "revenue", ALL),
                        (usd(U['profit']), "profit on the flight", BAD)], y=-1.3, size=38, span=11)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "The second choice: one high fare for everyone. <bookmark mark='a'/> Only the business travellers pay it: "
             f"about {U['sold']:.0f} seats, the rest empty. <bookmark mark='b'/> Revenue falls further, <bookmark mark='c'/> "
             f"and the loss is more than twice as large. Any single price is too low for some customers and too high for the others.",
             base=[cab, tag], steps=[c[0], c[1], c[2]])

    def protect(self):
        U = R["run"]
        sw = U["sweep"]
        ch = line_chart({"revenue per flight": ({k: v / 1e3 for k, v in sw.items()}, CASH)}, x=(0, 80), y=(15, 40),
                        xticks=[0, 20, 40, 60, 80], yticks=[15, 20, 25, 30, 35, 40], yfmt=lambda v: f"${v:.0f}k",
                        ylabel="the Works: revenue per flight, by seats held back for business travellers", width=9.2, height=4.2,
                        center=(-0.8, -0.45), label_end=False)
        cost = DashedLine(ch.ax.c2p(0, U["cost"] / 1e3), ch.ax.c2p(80, U["cost"] / 1e3), stroke_color=BAD, stroke_width=2)
        cl = tx("the flight's cost", 14, BAD).next_to(ch.ax.c2p(80, U["cost"] / 1e3), UP, buff=0.08, aligned_edge=RIGHT)
        m = marker(ch.ax, U["lw"], sw[U["lw"]] / 1e3, f"hold back {U['lw']}: ${sw[U['lw']]:,.0f}", GOOD, side=UP)
        rule = MathTex(r"\text{hold the } y\text{th seat while } P(\text{business demand} \ge y) > \frac{%d}{%d} = %.0f\%%"
                       % (U["low"], U["high"], 100 * U["ratio"]), font_size=30).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works; after Littlewood (1972)", size=12)
        beat(self,
             "The third choice sells the same seat at two prices, and everything turns on how many you keep back. "
             "<bookmark mark='a'/> Keep back none and you get the first result; keep back too many and you fly them empty. "
             f"<bookmark mark='b'/> In between there is a best number: here, {U['lw']} seats. <bookmark mark='c'/> Ken "
             "Littlewood wrote the rule down in 1972, in a paper on forecasting and controlling airline bookings: keep a seat back as long as the chance "
             "that a business traveller will still want it is greater than the ratio of the cheap fare to the dear one, "
             f"here about {100 * U['ratio']:.0f} per cent.",
             base=[ch.frame, cost, cl, tag], steps=[ch.lines["revenue per flight"], m, rule])

    def result(self):
        U = R["run"]["protect"]
        cab = draw.cabin(rows=30, seats=(3, 3), size=0.2, gap=0.04).move_to([0, 1.6, 0])
        fill(cab, int(round(U["sold_low"])), int(round(U["sold_high"])))
        c = stat_cards([(f"{U['sold_low']:.0f} + {U['sold_high']:.0f}", "leisure and business seats sold", SKY),
                        (f"${U['fare']:.0f}", "average fare", ALL), (usd(U['profit']), "profit on the flight", GOOD)],
                       y=-1.3, size=38, span=11)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"With {R['run']['lw']} seats kept back: <bookmark mark='a'/> fewer holidaymakers fly, and nearly every business "
             "traveller who wants a seat finds one. <bookmark mark='b'/> The average fare rises by about half, "
             f"<bookmark mark='c'/> and the flight makes {U['profit']:,.0f} dollars instead of losing money. "
             "Same plane, same crew, same fuel, nearly the same number of passengers. The whole difference is which "
             "passengers got which seats, at which price.",
             base=[cab, tag], steps=[c[0], c[1], c[2]])

    def overbook(self):
        U = R["run"]
        ov = U["over"]
        ch = line_chart({"revenue less compensation": ({k: v / 1e3 for k, v in ov.items()}, CASH)}, x=(0, 24), y=(33, 37),
                        xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[33, 34, 35, 36, 37], yfmt=lambda v: f"${v:.0f}k",
                        ylabel="the Works: revenue per flight less payments to bumped travellers, by seats sold beyond 180",
                        width=9.2, height=4.2, center=(-0.8, -0.45), label_end=False)
        b = U["best_over"]
        m = marker(ch.ax, b, ov[b] / 1e3, f"sell {b} extra: ${ov[b]:,.0f}", GOOD, side=UP)
        B = U["both"]
        tag = estimate_tag(f"the Works: {100 * U['noshow']:.0f}% of booked travellers do not show; each bumped traveller is paid ${U['bump']:.0f}", size=12)
        beat(self,
             "One more lever. <bookmark mark='a'/> Some travellers with tickets never turn up, so their seats fly empty. "
             "Sell more seats than the plane has, and pay anyone who cannot board to take a later flight. "
             f"<bookmark mark='b'/> The best here is to sell {b} extra seats. Bumping is rare, it is paid for, and the "
             f"flight's profit rises to {B['profit']:,.0f} dollars.",
             base=[ch.frame, tag], steps=[ch.lines["revenue less compensation"], m])

    def dearer(self):
        U = R["run"]
        D = U["dear"]
        X = D["res"]
        cab = draw.cabin(rows=30, seats=(3, 3), size=0.2, gap=0.04).move_to([0, 1.6, 0])
        fill(cab, int(round(X["sold_low"])), int(round(X["sold_high"])))
        c = stat_cards([(f"hold back {D['lw']}", f"seats, at a ${D['high']:.0f} business fare", BIZ),
                        (f"${X['fare']:.0f}", "average fare", ALL), (usd(X['profit']), "profit on the flight", GOOD)],
                       y=-1.3, size=38, span=11)
        tag = estimate_tag("the Works: the same flight with a dearer business fare", size=12)
        beat(self,
             "Now change one thing. <bookmark mark='a'/> Suppose the business travellers will pay "
             f"{D['high']:.0f} dollars. The ratio of the fares falls, so Littlewood's rule says keep back more seats: "
             f"{D['lw']}. <bookmark mark='b'/> The average fare rises again, <bookmark mark='c'/> and the flight makes "
             f"{X['profit']:,.0f}. The plane, the crew and the fuel are the same again. What moved the profit is how "
             "much the last-minute travellers will pay, which is why airlines watch business travel more closely than any "
             "other number.",
             base=[cab, tag], steps=[c[0], c[1], c[2]])

    def lesson(self):
        U = R["run"]
        g = VGroup(tx("What Run it shows", 22, WHITE, bold=True),
                   tx(f"the cost is fixed: ${U['cost']:,.0f} a flight, full or empty", 18, BAD),
                   tx("the seat perishes at departure, so any fare above zero beats an empty seat", 18, SKY),
                   tx("and yet the profit is made in the last few seats, sold dear", 18, BIZ),
                   tx(f"from a ${abs(U['first']['profit']):,.0f} loss to a ${U['both']['profit']:,.0f} profit, with the same aircraft", 18, GOOD)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("the Works' flight, summed up", size=12)
        beat(self,
             "What did the flight teach? <bookmark mark='a'/> The cost of a flight is fixed. <bookmark mark='b'/> The seat "
             "perishes at departure, so "
             "almost any fare beats an empty seat, <bookmark mark='c'/> and yet the profit is made in the last few seats, "
             "sold dear to people who book late. <bookmark mark='d'/> Get the mix right and the flight turns from a loss to a "
             "profit with nothing else changed. Get it slightly wrong, every flight, every day, and an airline loses money "
             "with full planes.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])
