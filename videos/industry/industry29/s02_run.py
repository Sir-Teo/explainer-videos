from __future__ import annotations

from videos.industry.industry29.common import *  # noqa: F403

CHI, ATL = np.array([-3.6, 1.4, 0]), np.array([2.8, -0.9, 0])
_D = (ATL - CHI) / np.linalg.norm(ATL - CHI)
BELOW = -0.5 * np.array([-_D[1], _D[0], 0])


def home_arrow(color):
    return Arrow(ATL + BELOW, CHI + BELOW, buff=0.3, color=color, stroke_width=4)


def cities():
    a = VGroup(Dot(CHI, radius=0.12, color=WHITE), tx("Chicago", 18, WHITE, bold=True).next_to(CHI, UP, buff=0.12))
    b = VGroup(Dot(ATL, radius=0.12, color=WHITE), tx("Atlanta", 18, WHITE, bold=True).next_to(ATL, DOWN, buff=0.12))
    return a, b


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: price a lane", "One truck, one load from Chicago to Atlanta. What should you charge?",
             "Chapter one. Run it. You own one truck in Chicago, and a shipper offers you a load to Atlanta, seven hundred "
             "and twenty miles. Do you take it?", lit=("unit", "make"))
        self.truck()
        self.offer()
        self.choose()
        self.home()
        self.backhaul()
        self.network()
        self.lesson()

    def truck(self):
        U = R["run"]
        s = draw.semi(5.0, cab_color=TRUCK).move_to([0, 1.6, 0])
        c = stat_cards([(f"${U['nonfuel']:.2f}", "a mile: driver, truck, insurance, upkeep", ALL),
                        (f"${U['fuel_mile']:.2f}", f"a mile of diesel at ${U['diesel']:.2f} a gallon", FUEL),
                        (f"${U['per_mile']:.2f}", "a mile driven, loaded or empty", TRUCK)], y=-1.0, size=38, span=12)
        tag = estimate_tag("the Works; diesel is the EIA's 2025 average retail price", size=12)
        beat(self,
             "First, what your truck costs. The figures come from the Works, the model companies these films build in "
             "code, each set against a real company's accounts; this truck is matched to Knight-Swift, which runs one of "
             "America's largest truckload fleets. <bookmark mark='a'/> The driver, the tractor and trailer, insurance, "
             f"repairs and the office come to about {U['nonfuel']:.2f} dollars for every mile driven. "
             "<bookmark mark='b'/> Diesel adds "
             f"{100 * U['fuel_mile']:.0f} cents a mile at 2025's average pump price. <bookmark mark='c'/> In all, about "
             f"{U['per_mile']:.2f} dollars a mile, and the important words are 'a mile driven': the truck costs the same "
             "whether its trailer is full or empty. The driver is paid, the lease is due and the tyres wear down on the "
             "way back as on the way out. When diesel jumped in 2026, with the Strait of Hormuz all but shut, every one "
             f"of those miles cost about {100 * (U['diesel26'] - U['diesel']) / 6.5:.0f} cents more, loaded or not.",
             base=[s, tag], steps=[c[0], c[1], c[2]])

    def offer(self):
        U = R["run"]
        a, b = cities()
        arr = Arrow(CHI, ATL, buff=0.25, color=TRUCK, stroke_width=6)
        s = draw.semi(1.4, cab_color=TRUCK).move_to(CHI + np.array([0.9, -0.2, 0]))
        c = stat_cards([(f"${U['out_rev']:,.0f}", f"{U['miles']:.0f} miles at ${U['head']:.2f} a loaded mile", GOOD),
                        (f"${U['one_way']:,.0f}", "what the trip costs", BAD),
                        (usd(U['out_rev'] - U['one_way']), "it looks like a profit", GOOD)], y=-2.5, size=32, span=12)
        tag = estimate_tag(f"the Works; ${U['head']:.2f} is J.B. Hunt's 2025 truckload revenue per loaded mile", size=12)
        beat(self,
             f"The shipper offers {U['head']:.2f} dollars a loaded mile, about what J.B. Hunt's truckload business was paid "
             "in 2025. <bookmark mark='a'/> Seven hundred and twenty miles to Atlanta <bookmark mark='b'/> pays about "
             f"{U['out_rev']:,.0f} dollars, <bookmark mark='c'/> and the trip costs {U['one_way']:,.0f}. "
             "<bookmark mark='d'/> On its own, a small profit. But your truck lives in Chicago, and it has to come home.",
             base=[a, b, tag], steps=[VGroup(arr, s), c[0], c[1], c[2]])

    def choose(self):
        U = R["run"]
        a, b = cities()
        out = Arrow(CHI, ATL, buff=0.25, color=TRUCK, stroke_width=6)
        q = tx("Atlanta takes in more freight than it sends out. What do you do?", 19, WHITE, bold=True).to_edge(UP, buff=0.55)
        c = stat_cards([("1", "take the load, and drive home empty", TRUCK),
                        ("2", "turn it down: hold out for a rate that pays the round trip", SKY),
                        ("3", f"take it, and wait a day for a broker's load home at ${U['back_rate']:.2f} a mile", GOOD)],
                       y=-2.45, size=30, span=12.6)
        tag = estimate_tag("the Works: which city sends out more is this example's assumption", size=12)
        beat(self,
             "Suppose Atlanta takes in more freight than it sends out, so loads home are scarce. You "
             "have three choices. <bookmark mark='a'/> Take the load, and drive home empty. <bookmark mark='b'/> Turn it "
             "down, and hold out for a rate that pays for the whole round trip. <bookmark mark='c'/> Or take it, and wait "
             "in Atlanta for a broker, a firm that matches loads with trucks, to find you a load home. It pays "
             f"{U['back_rate']:.2f} a mile, well below what your truck costs to run, and turns up about six times in ten, "
             "after a day's wait. Which would you choose? Pause the film here, and decide before the next picture.",
             base=[a, b, out, q, tag], steps=[c[0], c[1], c[2]])

    def home(self):
        U = R["run"]
        E = U["empty"]
        a, b = cities()
        out = Arrow(CHI, ATL, buff=0.25, color=TRUCK, stroke_width=6)
        back = DashedVMobject(home_arrow(GREY_B), num_dashes=24)
        bl = tx("home, empty", 16, GREY_B).next_to(back.get_center(), DOWN + LEFT, buff=0.3)
        c = stat_cards([(f"${E['cost']:,.0f}", "the round trip costs", BAD), (usd(E['profit']), "the trip's result", BAD),
                        (f"${U['be_empty']:.2f}", "a loaded mile needed to pay", TRUCK)], y=-2.5, size=32, span=12)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "The first choice. <bookmark mark='a'/> The truck comes back with nothing in it, but every mile still "
             f"costs what a loaded one does. <bookmark mark='b'/> The round trip costs about {E['cost']:,.0f} dollars "
             "<bookmark mark='c'/> against the same revenue as before, and the small profit becomes a loss of "
             f"{abs(E['profit']):,.0f}. <bookmark mark='d'/> The second choice asks the shipper for the rate that would "
             f"cover the whole trip, {U['be_empty']:.2f} a mile, nearly twice the market's. Some other carrier, one that "
             "already has freight booked out of Atlanta, takes the load at the going rate, and your truck sits in Chicago "
             "while its payments run. The price of a lane is set by the trip home.",
             base=[a, b, out, tag], steps=[VGroup(back, bl), c[0], c[1], c[2]])

    def backhaul(self):
        U = R["run"]
        B = U["back"]
        a, b = cities()
        out = Arrow(CHI, ATL, buff=0.25, color=TRUCK, stroke_width=6)
        back = home_arrow(GOOD)
        bl = tx(f"a load home at ${U['back_rate']:.2f} a mile, {100 * U['p_back']:.0f}% of the time", 16, GOOD).next_to(
            back.get_center(), DOWN + LEFT, buff=0.3)
        c = stat_cards([(f"${B['back_rev']:,.0f}", "expected revenue home", GOOD),
                        (f"${B['wait']:,.0f}", "a day spent waiting for it", BAD),
                        (usd(B['profit']), f"against {usd(U['empty']['profit'])} empty", ALL)], y=-2.5, size=32, span=12)
        tag = estimate_tag("the Works: the rate, the odds and the wait home are this series' assumptions", size=12)
        beat(self,
             "And the third. <bookmark mark='a'/> The broker's load pays less than a mile costs, but you are driving home "
             "anyway, so almost all of that money is extra. <bookmark mark='b'/> Found six times in ten, it brings in "
             f"about {B['back_rev']:,.0f} dollars on average, <bookmark mark='c'/> against a day's wait that costs "
             f"{B['wait']:,.0f}. <bookmark mark='d'/> The loss shrinks, to about {abs(B['profit']):,.0f}. If you chose the "
             "third, you thought like a freight company: like the last seat on an airliner in Part 28, a load home sells "
             "below its full cost and is still worth selling. But notice that every choice loses money. One truck on one "
             "lane cannot pay its way at the market's rate. So how does anyone?",
             base=[a, b, out, tag], steps=[VGroup(back, bl), c[0], c[1], c[2]])

    def network(self):
        U = R["run"]
        N = U["needed"]
        items = [(("half the miles empty: one lane" if s == 0.5 else f"{100 * s:.0f}% empty" + ("  (Knight-Swift, 2025)" if abs(s - U['knx_empty'] / 100) < 1e-9 else "")),
                  v, GOOD if v <= U["head"] * 1.08 else (TRUCK if s < 0.5 else BAD), f"${v:.2f}") for s, v in N.items()]
        rows = hbars(items, max_value=5.6, x0=0.6, top=1.9, row=0.62, length=5.6, size=16, bar_h=0.36)
        mkt = DashedLine(rows.axis.get_bottom() + RIGHT * 5.6 * U["head"] / 5.6 + DOWN * 0.1,
                         rows.axis.get_top() + RIGHT * 5.6 * U["head"] / 5.6 + UP * 0.1, stroke_color=SKY, stroke_width=2)
        ml = tx(f"the market's ${U['head']:.2f}", 14, SKY).next_to(mkt, DOWN, buff=0.1)
        lab = tx("the rate a loaded mile needed to pay the truck, by the share of miles driven empty", 17, GREY_A).to_edge(UP, buff=0.6)
        tag = estimate_tag(f"the Works; Knight-Swift's truckload segment drove {U['knx_empty']:.1f}% of its miles empty in 2025", size=12)
        beat(self,
             "The real answer is not a price at all. It is a network. <bookmark mark='a'/> With one truck on one lane, "
             f"half your miles are empty, and you need {N[0.5]:.2f} a loaded mile. <bookmark mark='b'/> Find loads for more "
             "of the trips home, through triangles of cities, a broker's app, or customers of your own, and the rate "
             "you need falls fast. <bookmark mark='c'/> Knight-Swift drove about one mile in seven empty in 2025, so it "
             f"needs about {N[U['knx_empty'] / 100]:.2f}, close to what the market pays. <bookmark mark='d'/> That is why "
             "large carriers and brokers exist: a one-truck firm can win a load out, but a big network wins the trip home. "
             f"J.B. Hunt's brokerage alone works with about {get('jb29.carriers'):,.0f} other trucking firms, selling them "
             "loads they could not have found themselves.",
             base=[rows.axis, lab, tag], steps=[VGroup(*rows[:1]), VGroup(*rows[1:4]), VGroup(*rows[4:5], mkt, ml), VGroup(*rows[5:])])

    def lesson(self):
        U = R["run"]
        g = VGroup(tx("What Run it shows", 22, WHITE, bold=True),
                   tx(f"a truck costs about ${U['per_mile']:.2f} a mile driven, loaded or empty", 18, TRUCK),
                   tx("the price of a lane is set by the trip home", 18, SKY),
                   tx("a load home below cost still beats an empty trailer", 18, GOOD),
                   tx("the firm with the most freight in the most places runs the fewest empty miles", 18, RAIL)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' summary of the Works' lane", size=12)
        beat(self,
             "Four things to carry out of Atlanta. <bookmark mark='a'/> A truck costs the same full or empty. "
             "<bookmark mark='b'/> The price of a lane is set by the trip home, which is why shippers in a city that sends "
             "out more than it takes in pay more. <bookmark mark='c'/> A load home is worth taking at almost any price "
             "above what it costs to wait for it. <bookmark mark='d'/> And the carrier with the most freight in the most "
             "places drives the fewest empty miles. Hold on to that last idea. It explains the railways, the parcel "
             "networks and the half a million trucking firms alike.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])
