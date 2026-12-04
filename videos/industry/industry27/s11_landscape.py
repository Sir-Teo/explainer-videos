from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry27.common import *  # noqa: F403

OFFSET = {"Maersk": UP, "C.H. Robinson": DOWN, "Expeditors": UP, "ZIM": UP, "Kirby": DOWN, "Matson": UP, "Frontline": DOWN,
          "Danaos": UP, "Global Ship Lease": LEFT, "Costamare": UP, "Star Bulk": DOWN, "Scorpio Tankers": UP, "TORM": DOWN,
          "International Seaways": DOWN, "Nordic American": DOWN, "Flex LNG": UP, "Genco": DOWN, "Diana": DOWN, "SFL": DOWN}
UNLABELLED = ("Navios Partners", "Teekay Tankers", "DHT", "Costamare", "Scorpio Tankers", "International Seaways")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who carries, rents and books the most, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026. The container lines, the shipowners, the tankers, the bulk "
             "carriers and the forwarders, by size and by what they keep; then the largest lines and port operators beyond "
             "America, from their own annual reports.", lit=("moat", "change"))
        self.scatter()
        self.world()
        self.swing()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v) + 1.0
        pa = viz.plot_axes([0.0, 3.0], [-0.1, 0.65], x_length=10.0, y_length=4.9, xticks=[lx(0.3), lx(1), lx(3), lx(10), lx(30)],
                           yticks=[0, 0.2, 0.4, 0.6], xfmt=lambda v: f"${10 ** (v - 1.0):.1f}bn" if v < 1 else f"${10 ** (v - 1.0):.0f}bn",
                           yfmt=lambda v: f"{100 * v:.0f}%", ylabel="net income per dollar of revenue, median of the last five years",
                           size=13).move_to([-0.3, -0.5, 0])
        zero = DashedLine(pa.ax.c2p(0, 0), pa.ax.c2p(3.0, 0), stroke_color=GREY_B, stroke_width=1.5, dash_length=0.08)
        xl = tx("revenue, 2025 (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.03 * np.sqrt(c["rev"] / 10)
            if c["name"] in UNLABELLED:
                groups.setdefault(c["group"], VGroup()).add(Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col, fill_opacity=0.55))
                continue
            d = Dot(pa.ax.c2p(lx(c["rev"]), c["margin"]), radius=r, color=col, fill_opacity=0.85)
            name = c["name"] + (" (operating)" if c.get("ebit") else "")
            lab = tx(name, 11, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["liner", "lessor", "tanker", "bulk", "gas", "forwarder", "barge"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Shipping: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and 20-F via SEC company facts; Maersk's annual reports (operating profit, EBIT)", size=12)
        un = tx("Unlabelled: " + ", ".join(UNLABELLED), 11, GREY_B).to_edge(DOWN, buff=0.08)
        g = {c["name"]: c for c in C}
        steps = [groups["liner"], groups["lessor"], VGroup(groups["tanker"], groups["bulk"], groups["gas"]),
                 VGroup(groups["forwarder"], groups["barge"])]
        beat(self,
             "Here is the industry in one picture: each company placed by its revenue in 2025, along the bottom, and by the "
             "share of each dollar it kept in its middle year of the last five, up the side. <bookmark mark='a'/> The "
             "container lines: Maersk, much the largest here, kept about twelve cents of operating profit on each dollar; ZIM "
             "about a quarter, the middle of booms and a bust; Matson, behind the Jones Act, about a seventh. "
             "<bookmark mark='b'/> The container ship lessors sit near the top: Danaos kept more than half, Global Ship Lease "
             "more than two fifths. <bookmark mark='c'/> The tanker, bulk and gas carriers lie anywhere from a twentieth to "
             "more than two fifths, depending on when their booms fell. <bookmark mark='d'/> And the forwarders, large in "
             "revenue and thin in margin: C.H. Robinson under four cents, Expeditors about eight. Most of these companies "
             "file with America's securities regulator, many of them as foreign companies. The largest lines of Asia do "
             "not, so they come next, from their own reports.",
             base=[pa, zero, xl, hd, key, src, un], steps=steps)

    def world(self):
        W = R["landscape"]["world"]

        def c(v):
            return f"{100 * v:.1f}¢" if v < 0.01 else f"{100 * v:.0f}¢"
        rows = [["Company", "Home", "Mostly", "Revenue", "Kept, boom", "Kept, latest"]]
        for w in W:
            rows.append([w["name"], w["home"], w["what"], f"${w['rev']:.1f}bn", c(w["boom"]), c(w["last"])])
        t = table(rows, [-6.6, -4.0, -2.2, 2.75, 4.25, 5.75], top=2.0, row_h=0.72, size=17)
        if t.width > 13.2:
            t.scale_to_fit_width(13.2)
        hd = tx("Beyond America: the largest lines, a shipowner and a port operator", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        foot = tx("Kept: profit for the shareholders per dollar of revenue (Hapag-Lloyd: group profit).  Boom: 2022, or the year "
                  "to March 2023 (ONE, NYK, Adani Ports).  Latest: 2025, or the year to March 2026.  Revenue in dollars at 2025 "
                  "average rates.", 12, GREY_B).move_to([0, -2.45, 0])
        if foot.width > 13:
            foot.scale_to_fit_width(13)
        src = source("Annual results of COSCO SHIPPING Holdings (HKEX), Hapag-Lloyd, NYK (with ONE's figures), Adani Ports and "
                     "SEZ; ONE Holdings' company profile; Federal Reserve H.10 via FRED", size=12)
        by = {w["name"]: i + 1 for i, w in enumerate(W)}
        steps = [[t[0], t[by["COSCO Shipping"]]], t[by["Hapag-Lloyd"]], t[by["ONE"]], t[by["NYK"]], t[by["Adani Ports"]]]
        beat(self,
             "Beyond America, from each company's own annual report. <bookmark mark='a'/> COSCO Shipping of China, which "
             "also owns the line OOCL, took in about thirty billion dollars in 2025, and kept twenty-eight cents of "
             "each dollar in the boom of 2022 but fourteen in 2025. <bookmark mark='b'/> Hapag-Lloyd of Germany, the line "
             "buying ZIM, kept almost half of each dollar in 2022, and a twentieth in 2025. <bookmark mark='c'/> Japan's "
             "shipowners NYK, Mitsui O.S.K. Lines and K Line put their container businesses into one company in 2017: "
             "Ocean Network Express, or ONE. It kept half of each dollar in its year to March 2023, and less than one cent "
             "in its year to March 2026. <bookmark mark='d'/> NYK, which owns more than a third of ONE, also runs car "
             "carriers, bulk ships and warehouses. Its boom-year margin looks enormous because four fifths of its profit that "
             "year was its share of other companies' profits, above all ONE's, which counts in its profit but not in its "
             "revenue. <bookmark mark='e'/> And India's Adani Ports, which earns most of its money from ports, kept a quarter "
             "of each dollar in the boom and a third in the last year: the bust passed it by.",
             base=[hd, foot, src], steps=steps)

    def swing(self):
        W = {w["name"]: w for w in R["landscape"]["world"]}
        Z = R["liner"]["zim_margin"]
        M = R["cycle"]["maersk"]
        G = R["liner"]["lessors"]["Global Ship Lease"]
        lines = [("ZIM (Israel)", 100 * Z[2022], 100 * Z[2025]),
                 ("Maersk (Denmark), operating", 100 * M[2022][1] / M[2022][0], 100 * M[2025][1] / M[2025][0]),
                 ("Hapag-Lloyd (Germany)", 100 * W["Hapag-Lloyd"]["boom"], 100 * W["Hapag-Lloyd"]["last"]),
                 ("COSCO Shipping (China)", 100 * W["COSCO Shipping"]["boom"], 100 * W["COSCO Shipping"]["last"]),
                 ("ONE (Japan)", 100 * W["ONE"]["boom"], 100 * W["ONE"]["last"])]
        steady = [("Global Ship Lease, a lessor", 100 * G[2022], 100 * G[2025]),
                  ("Adani Ports (India), ports", 100 * W["Adani Ports"]["boom"], 100 * W["Adani Ports"]["last"])]
        db = dumbbell(lines + steady, x=(0, 60), center=(1.6, -0.45), width=8.0, height=4.6, xticks=[0, 20, 40, 60],
                      xfmt=lambda v: f"{v:.0f}¢", size=15)
        lab = tx("what each kept of a dollar of revenue: the boom year (grey) and the latest", 17, GREY_A).to_edge(UP, buff=0.6)
        src = source("Annual reports and Forms 20-F; Maersk's figure is operating profit (EBIT)", size=12)
        beat(self,
             "Now set the boom year against the latest, and the industry sorts itself. <bookmark mark='a'/> Every container "
             "line fell, whatever its flag: from between a quarter and a half of each dollar to a seventh or less, and ONE to "
             "almost nothing. <bookmark mark='b'/> The company that owns ships and rents them to the lines for years at a fixed "
             "price, and the company that runs the ports, kept as much as before, or more. Whoever sells the voyage carries the "
             "cycle; whoever rents out the ship or the quay is paid either way.",
             base=[lab, src, db.frame], steps=[VGroup(*db.rows[:len(lines)]), VGroup(*db.rows[len(lines):])])

    def map(self):
        cols = [("Container lines", GROUP_COL["liner"], ["MSC", "Maersk", "CMA CGM", "COSCO", "Hapag-Lloyd", "ONE", "Evergreen", "ZIM"]),
                ("Ship lessors", GROUP_COL["lessor"], ["Danaos", "Global Ship Lease", "Costamare", "Seaspan", "Chinese leasing houses"]),
                ("Tankers and bulk", GROUP_COL["tanker"], ["Frontline", "Scorpio", "International Seaways", "Star Bulk", "Greek family owners"]),
                ("Shipyards", GROUP_COL["gas"], ["CSSC", "HD Hyundai", "Hanwha Ocean", "Samsung Heavy", "Imabari"]),
                ("Ports", PORT, ["PSA", "Hutchison Ports", "DP World", "APM Terminals", "Adani Ports"]),
                ("Forwarders", GROUP_COL["forwarder"], ["DSV", "Kuehne+Nagel", "Expeditors", "C.H. Robinson"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: MSC, CMA CGM, Evergreen, Seaspan, the Chinese leasing "
                  "houses and Greek family owners, the shipyards, the port operators but Adani, DSV and Kuehne+Nagel",
                  13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Last, the names that matter beyond the charts, sorted by what they do. <bookmark mark='a'/> The container "
             "lines, most of them private or listed outside America. <bookmark mark='b'/> The lessors who own the ships the "
             "lines rent. <bookmark mark='c'/> The tanker and bulk owners. <bookmark mark='d'/> The shipyards, in China, "
             "South Korea and Japan. <bookmark mark='e'/> The terminal operators, who hold the "
             "concessions of chapter eight. <bookmark mark='f'/> And the forwarders. Where this film has no figures from a company's own "
             "reports, it shows the name only.",
             base=[head("The map of the business"), note], steps=list(gr))
