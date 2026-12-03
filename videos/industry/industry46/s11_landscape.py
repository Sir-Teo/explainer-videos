from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the managers, how large, and how profitable?",
             "Chapter nine. The landscape, as of November 2026: the index giants, the active managers, the platforms, the "
             "private firms and the world beyond America.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.growth()
        self.private()
        self.world()

    def revenue(self):
        C = sorted(R["landscape"]["companies"], key=lambda c: -c["revenue"])
        items = [(c["name"] + (" (FY to Sept.)" if c["ticker"] == "BEN" else ""), c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"], 1))
                 for c in C]
        rows = hbars(items, max_value=26, x0=-0.4, top=2.6, row=0.3, length=6.4, size=12, bar_h=0.2)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in ("index", "active", "platform")]).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.75)
        hd = tx("Revenue, latest fiscal year (2025 unless shown)", 20, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K via SEC company facts", size=12)
        n_top = 5
        beat(self,
             f"<bookmark mark='a'/> By revenue, BlackRock leads the listed American firms, at {C[0]['revenue']:.1f} billion "
             "dollars, with the platforms close behind: Charles Schwab, Ameriprise, LPL, which serves independent advisers, and "
             "State Street, a custody bank that also runs index funds. <bookmark mark='b'/> Then the active managers: Franklin, "
             "T. Rowe Price, Invesco, AllianceBernstein, Janus Henderson, and a long tail of specialists, from Artisan to Cohen "
             "and Steers, which manages property shares, and WisdomTree, an ETF house.",
             base=[rows.axis, hd, key, src], steps=[rows[:n_top], rows[n_top:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["ticker"] != "AMG"], key=lambda c: -c["margin"])
        items = [(c["name"] + ("*" if c["op_is_pretax"] else ""), c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.0f}%") for c in C]
        rows = hbars(items, max_value=50, x0=-0.4, top=2.6, row=0.3, length=6.0, size=12, bar_h=0.2)
        hd = tx("Operating margin, median of the last five fiscal years", 20, WHITE, bold=True).to_edge(UP, buff=0.4)
        note = tx("* pre-tax margin: the company does not tag operating income. Affiliated Managers is left out: its pre-tax income includes "
                  "its share of affiliates' profits", 11, GREY_B).to_edge(DOWN, buff=0.75)
        src = source("Forms 10-K via SEC company facts; this series' medians of 2021-2025 (Franklin: fiscal years to September 2026)", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> On margins, the business is good almost everywhere. Over five years, the median year at "
             f"BlackRock kept {g['BLK']['margin']:.0f} cents of each revenue dollar as operating profit; T. Rowe Price "
             f"{g['TROW']['margin']:.0f}; Victory Capital {g['VCTR']['margin']:.0f}; Schwab, before tax, {g['SCHW']['margin']:.0f}. <bookmark mark='b'/> At the bottom are "
             f"the firms in the middle of the industry, neither giant nor boutique: Invesco, {g['IVZ']['margin']:.0f}; Franklin, "
             f"{g['BEN']['margin']:.0f}; and LPL, whose revenue mostly passes straight through to its advisers.",
             base=[rows.axis, hd, note, src], steps=[rows[:9], rows[9:]])

    def growth(self):
        rv = R["landscape"]["rev"]
        names = {"BLK": ("BlackRock", ETF), "TROW": ("T. Rowe Price", ACTIVE), "BEN": ("Franklin Resources", WEALTH), "IVZ": ("Invesco", HEDGE)}
        ser = {}
        for tk, (nm, col) in names.items():
            d = rv[tk]
            b = d[min(d)]
            ser[nm] = ({y: 100 * v / b for y, v in d.items()}, col)
        ch = line_chart(ser, x=(2019, 2025), y=(80, 180), xticks=list(range(2019, 2026)), yticks=[80, 100, 120, 140, 160, 180],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="revenue, first year = 100 (Franklin: fiscal years to September)",
                        width=8.4, height=4.3, center=(-1.2, -0.45), nudge={"Franklin Resources": 0.15, "T. Rowe Price": -0.1})
        L, Lb = ch.lines, ch.labels
        src = source("Forms 10-K via SEC company facts; Franklin Resources, Form 10-K for fiscal 2020 (Legg Mason)", size=12)
        b = {nm: ser[nm][0][max(ser[nm][0])] for nm in ser}
        beat(self,
             f"<bookmark mark='a'/> Over six years the giant pulled away. BlackRock's revenue rose {b['BlackRock'] - 100:.0f} per "
             f"cent from 2019 to 2025, helped by its acquisitions. <bookmark mark='b'/> T. Rowe Price's rose "
             f"{b['T. Rowe Price'] - 100:.0f} per cent, riding the market while losing customers. <bookmark mark='c'/> Franklin "
             f"grew by buying Legg Mason in July {get('bn46.legg')}. <bookmark mark='d'/> Invesco's revenue barely moved. In this series' reading, the "
             "middle of the industry is shrinking toward its two ends: the giants and the specialists.",
             base=[ch.frame, src], steps=[VGroup(L[nm], Lb[nm]) for nm in ("BlackRock", "T. Rowe Price", "Franklin Resources", "Invesco")])

    def private(self):
        names = [("Vanguard", "owned by its own funds, and so by their shareholders", INDEX),
                 ("Fidelity Investments", "privately owned; funds, a platform and workplace plans", ETF),
                 ("Capital Group (American Funds)", "privately owned; active funds sold through advisers", ACTIVE),
                 ("Bridgewater, Citadel, Millennium", "private hedge fund firms", HEDGE)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 15, GREY_A)).arrange(RIGHT, buff=0.35) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, 0.1, 0])
        tag = estimate_tag("this series' map; Vanguard's structure in its own words (news release, 31 August 2026); no accounts are filed", size=12)
        get("vg46.owned")
        beat(self,
             "Some of the largest names publish no accounts. <bookmark mark='a'/> Vanguard, Bogle's firm, is, in its own words, "
             "owned by its funds, which are owned by their shareholders: there are no outside owners to pay, which is one reason "
             "it could cut fees for fifty years. <bookmark mark='b'/> Fidelity and <bookmark mark='c'/> Capital Group, the maker "
             "of the American Funds, are owned privately. <bookmark mark='d'/> So are the largest hedge fund firms. This film "
             "names them but cannot show their numbers.",
             base=[tag], steps=list(g))

    def world(self):
        names = [("Amundi", "France: Europe's largest listed fund house", ETF), ("UBS", "Switzerland: wealth management for the rich of the world", WEALTH),
                 ("Schroders, St. James's Place", "Britain: an old active house; advisers who sell their own funds", ACTIVE),
                 ("Nomura Asset Management", "Japan: index funds for the new tax-free savings accounts", INDEX),
                 ("E Fund", "China: one of the largest of a young fund industry", HEDGE),
                 ("SBI Funds", "India: monthly savings plans from a state bank", FEE)]
        g = VGroup(*[VGroup(tx(n, 17, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.1, 0])
        tag = estimate_tag("this series' map: descriptions are this series' reading; these firms do not file with the SEC", size=12)
        beat(self,
             "<bookmark mark='a'/> Outside America, the map changes again. In France, Amundi. <bookmark mark='b'/> In Switzerland, "
             "UBS, which since taking over Credit Suisse manages the money of a great share of the world's rich. "
             "<bookmark mark='c'/> In Britain, Schroders and St. James's Place. <bookmark mark='d'/> In Japan, Nomura and its "
             "rivals, selling index funds into new tax-free savings accounts. <bookmark mark='e'/> In China, E Fund among a young "
             "industry's leaders, <bookmark mark='f'/> and in India, SBI Funds, where millions now save a fixed sum into funds "
             "every month. These firms file no accounts with the SEC, so this film shows their names and not their numbers.",
             base=[tag], steps=list(g))
