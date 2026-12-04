from __future__ import annotations

from explainer.industry.board_scene import board_beat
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
        board_beat(self, PART)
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
             "<bookmark mark='a'/> On margins, the business is good almost everywhere. In a typical year of the last five, "
             f"BlackRock kept about {g['BLK']['margin']:.0f} cents of each revenue dollar as operating profit, and smaller "
             "specialists such as Victory Capital did better still. <bookmark mark='b'/> At the bottom are the firms in the "
             "middle of the industry, neither giant nor boutique: Invesco and Franklin, at about "
             f"{(g['IVZ']['margin'] + g['BEN']['margin']) / 2:.0f} cents; and LPL, whose revenue mostly passes straight through "
             "to the independent advisers it serves.",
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
             f"grew by buying Legg Mason in July {get('bn46.legg')}. <bookmark mark='d'/> Invesco's revenue barely moved. The "
             "middle of the industry is being squeezed toward its two ends: the giants, cheap because they are huge, and the "
             "specialists, dear because they do something an index cannot.",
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
        W = R["landscape"]["world"]
        rows = [["manager", "home", "revenue", "margin", "margin measured"]]
        cols = [[None] * 5]
        for w in W:
            rows.append([w["name"], w["home"] + ("*" if w["fy"] != "2025" else ""), f"${w['revenue']:.1f}bn", f"{w['margin']:.0f}%",
                         w["basis"]])
            col = {"Switzerland": WEALTH, "France": ETF, "Britain": ACTIVE, "China": HEDGE, "Japan": INDEX, "India": FEE}[w["home"]]
            cols.append([col, GREY_A, WHITE, WHITE, GREY_B])
        t = table(rows, col_x=[-6.4, -2.2, 0.2, 2.2, 3.9], top=2.3, row_h=0.56, size=16, colors=cols)
        hd = tx("Outside America: the leaders' own accounts, latest fiscal year, in dollars", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        note = tx("* year to March 2026.  Converted at the Federal Reserve's H.10 average for 2025.  E Fund's figures are from GF "
                  "Securities, a 22.65% owner, which gives its profit after tax only", 11, GREY_B).to_edge(DOWN, buff=0.75)
        src = source("UBS, 4Q25 report; Amundi, Universal Registration Document 2025; Schroders, Annual Report 2025; GF Securities, "
                     "2025 Annual Report; Nomura, Form 20-F; HDFC AMC, results of 16 April 2026", size=11)
        g = {w["name"]: w for w in W}
        hdfc = g["HDFC Asset Management"]
        beat(self,
             "Outside America the map changes, and these figures come from each firm's own annual report, turned into dollars "
             "at the average exchange rate of 2025. <bookmark mark='a'/> In Europe, the largest money business belongs to a "
             "Swiss bank. UBS, which took over Credit Suisse in 2023, earned about "
             f"{g['UBS Global Wealth Management']['revenue']:.0f} billion dollars from looking after the wealth of rich "
             "families, more than BlackRock's whole revenue; its fund arm is far smaller. Amundi, in France, is Europe's largest "
             "listed fund house, and Schroders, in Britain, one of its oldest. <bookmark mark='b'/> In China, E Fund leads a "
             "young fund industry. It is not listed, so its figures come from the accounts of GF Securities, one of its owners. "
             "<bookmark mark='c'/> In Japan, Nomura, whose savers have been moving money into index funds through new "
             "tax-free accounts. <bookmark mark='d'/> And in India, HDFC Asset Management, one of the fund houses that "
             "millions of Indians now pay into by a fixed sum every month. Look at its margin: about "
             f"{hdfc['margin']:.0f} cents of operating profit on each rupee of revenue. India's regulator caps what a fund may "
             "charge, yet its fund houses are among the most profitable anywhere, because in a young market the money arrives "
             "by itself, every month, and the costs of handling it barely grow.",
             base=[hd, t[0], note, src], steps=[VGroup(*t[1:5]), t[5], t[6], t[7]])
