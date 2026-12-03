from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class World(VoiceoverScene):
    def construct(self):
        card(self, 12, "Four ways to run a banking system", "Why does banking look so different in China, Japan, Europe and India?",
             "Chapter twelve. Four ways to run a banking system. Everything so far has been seen from America. The same "
             "business looks very different elsewhere, because each country decided differently who lends, who owns the "
             "lenders, and what the central bank does.", lit=("moat", "change"))
        self.share()
        self.china()
        self.negative()
        self.india()
        self.people()
        self.lesson()

    def share(self):
        W = R["world"]
        order = ["America", "euro area", "Britain", "India", "Japan", "Korea", "China"]
        col = {"America": RCOL["america"], "euro area": RCOL["europe"], "Britain": RCOL["europe"], "India": RCOL["india"],
               "Japan": RCOL["japan"], "Korea": RCOL["korea"], "China": RCOL["china"]}
        items = [(k, W["bank_share"][k], col[k], f"{W['bank_share'][k]:.0f}%") for k in order if k in W["bank_share"]]
        rows = hbars(items, max_value=100, x0=-1.6, top=2.0, row=0.62, length=6.4, size=17, bar_h=0.38)
        hd = head(f"Credit to companies and households that comes from banks, {W['quarter'].replace('-', ' ')}")
        src = source("BIS total credit statistics (credit to the private non-financial sector from banks, against from all "
                     "lenders); this film's calculation", size=12)
        beat(self,
             "Start with where borrowers get their money. <bookmark mark='a'/> In America, banks provide less than a third of "
             "the credit that companies and households owe. The rest comes through markets: bonds that companies sell to "
             "investors, and mortgages packaged into securities and sold on. <bookmark mark='b'/> In Europe and Britain banks "
             "provide about half or more. <bookmark mark='c'/> In India, Japan and Korea, about two thirds. "
             f"<bookmark mark='d'/> In China, nearly all of it, {W['bank_share']['China']:.0f} per cent, by lending or by "
             "holding the borrowers' bonds. Economists call the two ends market-based and bank-based systems. In a bank-based "
             "system, the banks are the economy's credit.",
             base=[hd, rows.axis, src], steps=[rows[:1], rows[1:3], rows[3:6], rows[6:]])

    def china(self):
        W = R["world"]
        names = list(W["china_state"])
        c = stat_cards([(f"{W['china_state'][n]:.0f}%", f"of {n} held by the state", RCOL["china"]) for n in names],
                       y=1.2, size=34, span=12.4)
        nim = VGroup(tx(f"ICBC's net interest margin: {W['icbc_nim21']:.2f}% in 2021, {W['icbc_nim']:.2f}% in 2025", 18, LOAN, bold=True),
                     tx(f"new shares sold to the Ministry of Finance in 2025: RMB{W['inject']:.0f} billion "
                        f"(about ${W['inject_usd']:.0f} billion)", 18, EQUITY, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        nim.move_to([0, -1.6, 0])
        src = source("ICBC, China Construction Bank, Agricultural Bank of China and Bank of China, annual reports and results "
                     "for 2025 (Huijin, the Ministry of Finance and the Social Security Fund); H.10 average rate", size=12)
        beat(self,
             "China's big four belong to the state. <bookmark mark='a'/> Through its investment arm, Central Huijin, the "
             f"Ministry of Finance and the pension fund, the state holds about {W['china_state']['ICBC']:.0f} per cent of ICBC, "
             f"<bookmark mark='b'/> {W['china_state']['China Construction Bank']:.0f} per cent of China Construction Bank, "
             f"<bookmark mark='c'/> {W['china_state']['Agricultural Bank']:.0f} per cent of the Agricultural Bank "
             f"<bookmark mark='d'/> and {W['china_state']['Bank of China']:.0f} per cent of Bank of China. Their annual reports "
             "speak of serving the real economy, and they lend where policy points. <bookmark mark='e'/> As the benchmark loan "
             "rate was cut, ICBC's margin fell by more than a third in four years, and in 2025 the state put new "
             "capital into two of the four. With the state as owner, few depositors doubt them; the price is a thinner margin "
             "and lending that serves policy before shareholders.",
             base=[src], steps=list(c) + [nim])

    def negative(self):
        W = R["world"]
        ry = W["roa_y"]
        series = {"America's four largest": (ry["america"], RCOL["america"]), "Europe's five": (ry["europe"], RCOL["europe"]),
                  "Japan's megabanks": (ry["japan"], RCOL["japan"])}
        ch = line_chart(series, x=(2014, 2026), y=(-0.2, 1.4), xticks=[2014, 2016, 2018, 2020, 2022, 2024], yticks=[0, 0.4, 0.8, 1.2],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}%", ylabel="profit over total assets, average of each group",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        neg = VGroup(Rectangle(width=abs(ch.ax.c2p(2024.2, 0)[0] - ch.ax.c2p(2016.0, 0)[0]), height=0.22, stroke_width=0,
                               fill_color=RCOL["japan"], fill_opacity=0.35).move_to([(ch.ax.c2p(2024.2, 0)[0] + ch.ax.c2p(2016.0, 0)[0]) / 2,
                                                                                     ch.ax.c2p(2016, -0.13)[1], 0]),
                     tx("Japan's negative rate, 2016-2024", 13, RCOL["japan"]).move_to(ch.ax.c2p(2020.1, -0.13)))
        src = source("Forms 10-K and 20-F via SEC company facts (JPMorgan, Bank of America, Citigroup, Wells Fargo; HSBC, "
                     "Santander, Barclays, ING, UBS; MUFG, Mizuho, years to March); Bank of Japan; ECB via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Japan and Europe ran a different experiment: interest rates below zero. "
             "<bookmark mark='a'/> America's largest banks earned around one dollar a year on each hundred dollars of assets. "
             "<bookmark mark='b'/> Europe's earned about half that while the European Central Bank charged banks for the money "
             f"they parked with it, from 2014 to 2022, at worst {abs(W['ecb_neg']):.1f} per cent a year. "
             "<bookmark mark='c'/> Japan's megabanks earned less still, and in some years nothing. <bookmark mark='d'/> The Bank "
             f"of Japan's rate was minus {abs(W['boj_neg']):.1f} per cent from 2016 until March 2024. Chapter four explains "
             "why: a bank cannot pay its depositors less than nothing, so when rates go below zero the spread on deposits "
             f"disappears. With Japan's rate back up to {W['boj_rate']:.2f} per cent, its banks are earning more again.",
             base=[ch.frame, src], steps=[VGroup(L["America's four largest"], Lb["America's four largest"]),
                                          VGroup(L["Europe's five"], Lb["Europe's five"]),
                                          VGroup(L["Japan's megabanks"], Lb["Japan's megabanks"]), neg])

    def india(self):
        W = R["world"]
        c = stat_cards([(f"{W['sbi_gov']:.0f}%", "of State Bank of India held by the government", RCOL["india"]),
                        (f"{W['sbi_npa21']:.1f}% to {W['sbi_npa']:.1f}%", "its bad loans, share of all loans, 2021 to 2026", LOSS),
                        (f"{W['sbi_roa22']:.2f}% to {W['sbi_roa']:.2f}%", "its return on assets, 2022 to 2026", PROFIT),
                        (f"{W['sbi_branches']:,.0f}", "branches in India", DEP)], y=0.5, size=30, span=12.6)
        src = source("State Bank of India, Annual Report 2025-26 (standalone; years to 31 March)", size=12)
        beat(self,
             "India mixes the two models. <bookmark mark='a'/> Its largest bank, the State Bank of India, is majority owned by "
             "the government. <bookmark mark='b'/> Bad loans weighed on it for years: "
             f"about {W['sbi_npa21']:.0f} per cent of all loans were bad in 2021, and "
             f"barely {W['sbi_npa']:.1f} per cent this year. <bookmark mark='c'/> As the bad loans were cleared, its return on "
             f"assets rose to about {W['sbi_roa']:.1f} per cent. <bookmark mark='d'/> And it still runs more than "
             "twenty-three thousand branches. Beside it, private banks such as HDFC Bank and ICICI Bank earn even more on each "
             "dollar, as the landscape will show.",
             base=[src], steps=list(c))

    def people(self):
        W = R["world"]
        bars = vbars([("Agricultural Bank of China", W["abc_staff"] / 1e3, RCOL["china"], f"{W['abc_staff'] / 1e3:.0f}k"),
                      ("ICBC", W["icbc_staff"] / 1e3, RCOL["china"], f"{W['icbc_staff'] / 1e3:.0f}k"),
                      ("JPMorgan Chase", W["jpm_staff"] / 1e3, RCOL["america"], f"{W['jpm_staff'] / 1e3:.0f}k")],
                     base_y=-2.4, height=3.6, width=1.5, gap=0.9, x0=-4.6, max_value=480)
        br = {y: v / 1e3 for y, v in W["us_branches"].items() if y >= 1984}
        sp = sparkline(br, color=DEP, w=4.2, h=1.4, label="America's commercial bank branches, thousands, 1984-2025", size=13,
                       fmt=lambda v: f"{v:.0f}k").move_to([3.4, 0.6, 0])
        note = tx(f"peak {W['br_peak']:,.0f} in {W['br_peak_y']:.0f}; {W['br_last']:,.0f} in {W['hist_last']:.0f}", 16, GREY_A,
                  bold=True).next_to(sp, DOWN, buff=0.35)
        hd = head("People and branches")
        src = source("Agricultural Bank of China and ICBC, 2025 reports; JPMorgan Chase, Form 10-K for 2025; FDIC BankFind historical "
                     "data (commercial banks)", size=12)
        beat(self,
             "For all the software, banking still runs on people. <bookmark mark='a'/> The Agricultural Bank of China employs "
             f"about {W['abc_staff'] / 1e3:.0f} thousand people and ICBC about {W['icbc_staff'] / 1e3:.0f} thousand, from "
             f"{W['icbc_outlets']:,.0f} outlets; JPMorgan, the world's most profitable bank, about "
             f"{W['jpm_staff'] / 1e3:.0f} thousand. <bookmark mark='b'/> In America the branch is in retreat. Commercial banks "
             f"ran the most branches in {W['br_peak_y']:.0f}, and have closed about {(W['br_peak'] - W['br_last']) / 1e3:.0f} "
             "thousand since. "
             f"<bookmark mark='c'/> Yet they still employ about {W['staff_last'] / 1e6:.1f} million people. After interest, "
             "a bank's largest cost is still its staff.",
             base=[hd, src], steps=[bars, sp, note])

    def lesson(self):
        lines = [("America borrows through markets; China, Japan and Korea through banks", DEP),
                 ("where the state owns the banks, it steers their lending and absorbs their losses", RCOL["china"]),
                 ("rates below zero starved Europe's and Japan's banks of their spread", RATE),
                 ("India runs state and private banks side by side", RCOL["india"])]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "Four systems, then. <bookmark mark='a'/> America raises much of its credit in markets, while China, Japan and "
             "Korea raise it in banks. <bookmark mark='b'/> Where the state owns the banks, it steers their lending and stands "
             "behind their losses. <bookmark mark='c'/> Below-zero rates took the spread away from Europe's and Japan's banks "
             "for most of a decade. <bookmark mark='d'/> And India keeps state and private banks side by side, and is watching "
             "the private ones win.",
             base=[head("Four ways to run a banking system")], steps=list(g))
