from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry35.common import *  # noqa: F403

OFFSET = {"Carnival": DOWN, "Marriott": UP, "Royal Caribbean": DOWN, "MGM Resorts": RIGHT, "Flutter": DOWN, "Expedia": LEFT,
          "Las Vegas Sands": UP, "Airbnb": UP, "Hilton": DOWN, "Caesars": DOWN, "Norwegian": DOWN, "Trip.com": DOWN,
          "Hyatt": LEFT, "Wynn": RIGHT, "Host Hotels": RIGHT, "DraftKings": RIGHT, "IHG": LEFT, "Marriott Vacations": LEFT,
          "Hilton Grand Vacations": RIGHT, "H World": DOWN, "Six Flags": RIGHT, "Sabre": RIGHT, "Ryman": LEFT,
          "Park Hotels": LEFT, "Tripadvisor": LEFT, "United Parks": UP, "Choice": UP, "Wyndham": LEFT, "Atour": RIGHT,
          "Apple Hospitality": DOWN, "MakeMyTrip": LEFT, "Booking": UP}
FLOOR = -0.08


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who owns the rooms, who sells them, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: hotel brands, hotel owners, online agents, cruise lines, "
             "casinos and parks, by size and by what they keep.", lit=("moat", "change"))
        self.scatter()
        self.profits()
        self.beyond()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-0.1, 1.55], [FLOOR - 0.01, 0.3], x_length=10.0, y_length=4.9,
                           xticks=[lx(1), lx(2), lx(5), lx(10), lx(20)], yticks=[0, 0.1, 0.2, 0.3],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="net income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.02 * np.sqrt(c["rev"] / 2)
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(max(c["rev"], 0.9)), y), radius=r, color=col, fill_opacity=0.85)
            name = c["name"] if c["margin"] >= FLOOR else f"{c['name']} ({100 * c['margin']:.0f}%)"
            lab = tx(name, 11, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["brand", "owner", "agent", "cruise", "casino", "park"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Travel: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-0.1, 0), pa.ax.c2p(1.55, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and 20-F via SEC company facts (yuan at the Federal Reserve's annual average rate)", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        beat(self,
             "The whole industry in one picture: size along the bottom, and up the side the share of each dollar of "
             "revenue kept as net profit, the middle value of five years, so that one freak year does not decide a "
             "company's place. <bookmark mark='a'/> The hotel brands sit high. Choice and Wyndham "
             f"keep the most: Choice about {pc('Choice'):.0f} cents of each dollar. Marriott and Hilton look "
             "lower partly because the reimbursed payroll swells their revenue. <bookmark mark='b'/> The owners: Host sits "
             "level with Hilton on this measure, though it needs far more assets for each dollar of revenue, as chapter "
             "four showed, and Park keeps little. <bookmark mark='c'/> The online agents span the chart: Booking, Airbnb "
             "and Trip.com near the top, Expedia and Tripadvisor near the floor. <bookmark mark='d'/> The cruise lines are "
             "large, and their five years include the pandemic's losses. <bookmark mark='e'/> The casino companies run from "
             "Las Vegas Sands down to the online bookmakers, still below the line. <bookmark mark='f'/> And the parks and "
             "timeshare companies sit in between.",
             base=[pa, xl, hd, key, zero, src],
             steps=[groups["brand"], groups["owner"], groups["agent"], groups["cruise"], groups["casino"], groups["park"]])

    def profits(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Booking", "Airbnb", "Marriott", "Royal Caribbean", "Trip.com", "Las Vegas Sands", "Hilton", "Host Hotels", "Carnival"]
        items = []
        for n in names:
            c = C[n]
            v = c["rev"] * c["margin"]
            items.append((n, v, GROUP_COL[c["group"]], f"{'-' if v < 0 else ''}${abs(v):.1f}bn"))
        rows = hbars(items, max_value=7, x0=-0.2, top=2.4, row=0.56, length=6.0, size=15, bar_h=0.33)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's profit", 20, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K and 20-F via SEC company facts; this series' calculation", size=12)
        beat(self,
             "Count it in dollars. <bookmark mark='a'/> On a typical year's margin, Booking earns about "
             f"{items[0][1]:.1f} billion dollars: the biggest profit in travel belongs to the company that owns no rooms, no "
             f"ships and no planes. <bookmark mark='b'/> Airbnb about {items[1][1]:.1f} billion and Marriott "
             f"{items[2][1]:.1f}. <bookmark mark='c'/> Then Royal Caribbean, the Chinese agent Trip.com, the casinos and the "
             "rest; Carnival's median year is still a small loss. The middle of the market, where the traveller is found, earns more than the buildings.",
             base=[rows.axis, hd, src], steps=[rows[0], VGroup(rows[1], rows[2]), VGroup(*rows[3:])])

    def beyond(self):
        B = R["beyond"]
        rows = [["", "home", "what it does", "revenue", "profit per $"]]
        cols = [None]
        for b in B:
            c = GROUP_COL[b["group"]]
            rows.append([b["name"], b["home"], b["what"], f"${b['rev']:.1f}bn", f"{100 * b['margin']:.1f}c"])
            cols.append([c, GREY_A, GREY_A, c, GOOD if b["margin"] > 0 else BAD])
        t = table(rows, col_x=[-6.7, -3.0, -0.9, 3.4, 5.2], top=2.2, row_h=0.62, size=15, colors=cols)
        hd = head("Beyond America: leaders elsewhere, latest fiscal year, in dollars", 20)
        src = source("Forms 20-F via SEC company facts; Accor's 2025 results; H.I.S.'s results to October 2025; Galaxy "
                     "Entertainment's 2025 results (HKEX); converted at H.10 average rates", size=11)
        idx = {b["name"]: i + 1 for i, b in enumerate(B)}
        Rm = R["beyond_rooms"]
        beat(self,
             "Most of the companies on that chart are American, because it is built from the filings made to America's "
             "securities regulator. Here are leaders elsewhere, each one's latest year turned into dollars. "
             f"<bookmark mark='a'/> In Europe, France's Accor, with about {Rm['accor'] / 1e3:.0f} thousand rooms, half as "
             "many as Marriott, and Britain's IHG: brands, like their American rivals, though Accor keeps less of each "
             "dollar. <bookmark mark='b'/> In China, H World's hotel brands keep about a fifth of each dollar, and so does "
             "Macao's Galaxy Entertainment, a casino company. <bookmark mark='c'/> In Japan, H.I.S., a travel agency that "
             "sells package tours, flights and hotels, keeps barely a cent of each dollar. <bookmark mark='d'/> India's "
             "MakeMyTrip, an online agent, keeps several times as much. The pattern from America holds abroad: the names "
             "that find the guest keep more than the businesses that carry the costs.",
             base=[t[0], hd, src],
             steps=[VGroup(t[idx["Accor"]], t[idx["IHG"]]), VGroup(t[idx["H World"]], t[idx["Galaxy Entertainment"]]),
                    t[idx["H.I.S."]], t[idx["MakeMyTrip"]]])

    def map(self):
        cols = [("Hotel brands", BRAND, ["Marriott", "Hilton", "IHG", "Hyatt", "Accor", "Wyndham", "Choice", "Jin Jiang", "H World", "OYO"]),
                ("Owners", OWNER, ["Host Hotels", "Park Hotels", "Apple Hospitality", "Indian Hotels", "pension and property funds"]),
                ("Travel agents", AGENT, ["Booking", "Expedia", "Airbnb", "Trip.com", "MakeMyTrip", "H.I.S.", "Tripadvisor", "Google"]),
                ("Cruise", CRUISE, ["Carnival", "Royal Caribbean", "Norwegian", "MSC"]),
                ("Casinos and betting", CASINO, ["Las Vegas Sands", "MGM", "Wynn", "Caesars", "Galaxy", "Flutter", "DraftKings"]),
                ("Parks", PARK, ["Disney", "Comcast's Universal", "Oriental Land", "Six Flags", "United Parks", "Merlin"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Jin Jiang, OYO, Indian Hotels, Google, MSC, Comcast's "
                  "Universal, Oriental Land and Merlin", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Last, the names to know, measured or not. <bookmark mark='a'/> The hotel brands, from Marriott to France's "
             "Accor, China's Jin Jiang and H World, and India's OYO. <bookmark mark='b'/> The owners: listed property "
             "trusts, India's Indian Hotels, and the pension and property funds behind most buildings. "
             "<bookmark mark='c'/> The travel agents, from Japan's H.I.S. to the online giants, with Google's travel search "
             "above them all. <bookmark mark='d'/> Four cruise companies, which between them hold most of the world's "
             "cruise berths. <bookmark mark='e'/> The casino operators of Macao, Las Vegas and Singapore, and the "
             "online bookmakers. <bookmark mark='f'/> And the parks, among them Japan's Oriental Land, which owns and runs "
             "Tokyo Disney Resort.",
             base=[head("The map of the business"), note], steps=list(gr))
