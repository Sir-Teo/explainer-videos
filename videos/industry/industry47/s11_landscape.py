from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry47.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the firms, how large, and how profitable?",
             "Chapter nine. The landscape, as of November 2026: the listed American firms, their rivals in Europe and Japan, "
             "what the regulators of China and India count, and the investors behind them all.", lit=("moat", "change"))
        self.aum()
        self.margins()
        self.europe()
        self.softbank()
        self.regulators()
        board_beat(self, PART)
        self.names()

    def aum(self):
        A = R["landscape"]["aum"]
        items = [(k, v, EQUITY if k in ("Blackstone", "KKR", "Carlyle", "TPG") else CREDIT, bn(v, 0)) for k, v in sorted(A.items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=1350, x0=-1.6, top=2.0, row=0.7, length=6.4, size=17, bar_h=0.42)
        hd = tx("Assets under management, 31 December 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=c), tx(t, 13, c)).arrange(RIGHT, buff=0.06) for t, c in
                       (("buyouts first", EQUITY), ("credit first", CREDIT))]).arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=0.85)
        src = source("Forms 10-K of Blackstone, Apollo, KKR, Ares, Carlyle and TPG for 2025 (each firm's own definition of AUM)", size=12)
        beat(self,
             f"<bookmark mark='a'/> By assets under management, Blackstone leads at {A['Blackstone'] / 1000:.2f} trillion dollars, "
             "then Apollo and KKR, both swollen by the insurers they own. <bookmark mark='b'/> Then Ares, the credit "
             "specialist, then Carlyle and TPG. Each firm counts its assets its own way, so the "
             "order matters more than the gaps.",
             base=[rows.axis, hd, key, src], steps=[rows[:3], rows[3:]])

    def margins(self):
        C = sorted(R["landscape"]["companies"], key=lambda c: -c["margin"])
        items = [(c["name"] + (" (FY to March)" if c["ticker"] in ("HLNE", "STEP") else ""), c["margin"], EQUITY if c["ticker"] in ("BX", "KKR", "CG", "TPG") else
                  (CREDIT if c["ticker"] in ("APO", "ARES") else LP), f"{c['margin']:.0f}%") for c in C]
        rows = hbars(items, max_value=60, x0=-0.4, top=2.0, row=0.55, length=6.0, size=15, bar_h=0.34)
        hd = tx("Pre-tax income over revenue, median of the last five fiscal years", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("KKR's and Apollo's revenue includes their insurers' premiums and investment income", 13, GREY_B).to_edge(DOWN, buff=0.8)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> On margins, Blackstone kept a median {g['BX']['margin']:.0f} cents of each revenue dollar as "
             f"pre-tax profit over five years; Hamilton Lane, which advises investors on choosing funds, "
             f"{g['HLNE']['margin']:.0f}. <bookmark mark='b'/> KKR and Apollo look lower because their revenue includes their "
             "insurers' premiums and investment income, which carry large costs of their own, and TPG's profits swung widely "
             "in recent years.",
             base=[rows.axis, hd, note, src], steps=[rows[:4], rows[4:]])

    def europe(self):
        W = R["landscape"]["world"]
        bx = {c["ticker"]: c for c in R["landscape"]["companies"]}["BX"]
        rows = [["firm", "home", "assets managed", "revenue, 2025", "margin", "margin measured"],
                ["Blackstone", "America", f"${R['landscape']['aum']['Blackstone']:,.0f}bn", f"${bx['revenue']:.1f}bn", f"{bx['margin']:.0f}%",
                 "pre-tax, five-year median"]]
        cols = [[None] * 6, [EQUITY, GREY_A, WHITE, WHITE, WHITE, GREY_B]]
        for w in W:
            rows.append([w["name"], w["home"], f"${w['aum']:,.0f}bn", f"${w['revenue']:.1f}bn", f"{w['margin']:.0f}%", "adjusted EBITDA, 2025"])
            cols.append([LP, GREY_A, WHITE, WHITE, WHITE, GREY_B])
        t = table(rows, col_x=[-6.5, -4.4, -1.2, 0.9, 2.9, 4.1], top=1.9, row_h=0.66, size=16, colors=cols)
        hd = tx("Europe's listed private-markets firms, beside the American leader", 21, WHITE, bold=True).to_edge(UP, buff=0.45)
        note = tx("euros converted at the Federal Reserve's H.10 average for 2025; EBITDA: before interest, tax, depreciation and "
                  "amortization, with one-off items removed", 11, GREY_B).to_edge(DOWN, buff=0.75)
        src = source("Blackstone, Form 10-K for 2025; EQT AB, Year-end Report 2025; CVC Capital Partners, Annual Report & Accounts 2025",
                     size=11)
        g = {w["name"]: w for w in W}
        beat(self,
             "Across the Atlantic, some of the firms are listed too, so their accounts are public. "
             "<bookmark mark='a'/> Blackstone, for scale. <bookmark mark='b'/> EQT, from Stockholm, manages about "
             f"{g['EQT']['aum']:.0f} billion dollars of investors' money, about a quarter as much as Blackstone, "
             "<bookmark mark='c'/> and CVC, whose shares trade in Amsterdam, about a fifth. Their margins look higher, but they measure profit "
             "before interest, tax and depreciation, with one-off items taken out, and Blackstone's is after all of them. The "
             "business is the same one: fees on commitments, and carry when the funds sell.",
             base=[hd, t[0], note, src], steps=[t[1], t[2], t[3]])

    def softbank(self):
        S = R["landscape"]["svf"]
        items = []
        for k in ("Vision Fund 1", "Vision Fund 2"):
            cost, ret = S[k]
            items.append((f"{k}: put in", cost, MARKET, bn(cost, 1)))
            items.append((f"{k}: returned or still held", ret, VC, f"{bn(ret, 1)}, {ret / cost:.2f}x"))
        rows = hbars(items, max_value=130, x0=0.6, top=1.7, row=0.78, length=5.0, size=16, bar_h=0.42)
        hd = tx("SoftBank's Vision Funds since they began, to 31 March 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.55)
        note = tx(f"Vision Fund 2's gain in the year to March 2026: {bn(S['svf2_fy'], 1)}, of which {bn(S['openai'], 1)} from OpenAI", 17,
                  STOCK, bold=True).to_edge(DOWN, buff=1.0)
        src = source("SoftBank Group, Consolidated Financial Report for the year ended 31 March 2026 (before third-party interests, "
                     "taxes and expenses)", size=11)
        beat(self,
             "From Japan comes SoftBank, whose two Vision Funds, run by its subsidiaries in Britain, have put about "
             f"{S['Vision Fund 1'][0] + S['Vision Fund 2'][0]:.0f} billion dollars into young companies. <bookmark mark='a'/> The "
             "first, raised with outside investors, <bookmark mark='b'/> has turned its money into more than a quarter more. "
             "<bookmark mark='c'/> The second is almost entirely SoftBank's own money, <bookmark mark='d'/> and until recently it was "
             "under water. <bookmark mark='e'/> Then, in the twelve months to March 2026, one company, OpenAI, added "
             f"{S['openai']:.0f} billion dollars of gains, still on paper, and the whole fund moved into a gain. It is chapter "
             "seven's power law at the scale of a conglomerate: one winner paid for all the rest.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def regulators(self):
        G = R["landscape"]["regs"]
        rows = [["", "counted by", "as of", "private equity funds", "venture funds", "what is counted"]]
        cols = [[None] * 6]
        for g_ in G:
            rows.append([g_["region"], g_["regulator"], g_["asof"], bn(g_["pe"], 0) if g_["pe"] < 1000 else tn(g_["pe"] / 1000, 2),
                         bn(g_["vc"], 0), g_["measure"]])
            cols.append([{"America": EQUITY, "China": OUT, "India": STOCK}[g_["region"]], GREY_A, GREY_A, EQUITY, VC, GREY_B])
        t = table(rows, col_x=[-6.5, -4.6, -2.5, -0.6, 1.9, 3.9], top=1.8, row_h=0.7, size=16, colors=cols)
        hd = tx("Private funds as each regulator counts them", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("India: Category II funds (private equity and debt) and Category I venture and angel funds.  Yuan and rupees "
                  "at the H.10 average for 2025", 11, GREY_B).to_edge(DOWN, buff=0.75)
        src = source("SEC, Private Funds Statistics (Form PF), 2025 Q3; Asset Management Association of China, monthly report, "
                     "October 2026; SEBI, data on Alternative Investment Funds", size=11)
        gg = {g_["region"]: g_ for g_ in G}
        beat(self,
             "Each big market's regulator also counts its private funds, though no two count alike. <bookmark mark='a'/> "
             "America's, the SEC, measures what the funds are worth: private equity far ahead, venture a small fraction of it. "
             "<bookmark mark='b'/> China's fund association counts about "
             f"{gg['China']['pe'] / 1000:.1f} trillion dollars in private equity funds, and in venture funds more than a third as "
             "much as that. In America venture is about a seventeenth of private equity; in China it is a far bigger part of the "
             "business. <bookmark mark='c'/> India's regulator counts what its registered funds have invested so far, a much "
             "smaller sum, and only funds registered in India; funds based abroad that invest there directly are outside it.",
             base=[hd, t[0], note, src], steps=[t[1], t[2], t[3]])

    def names(self):
        names = [("Sequoia Capital, Andreessen Horowitz, Accel", "America's best-known venture firms: private partnerships", VC),
                 ("HSG (formerly Sequoia China), Peak XV (India)", "Sequoia's Asian arms, independent since the split of 2023", OUT),
                 ("Temasek, GIC, Abu Dhabi's funds", "sovereign wealth funds investing directly and through funds", LP),
                 ("CalPERS, CalSTRS, university endowments", "the investors: public pension funds and endowments", STOCK)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map: names only, as these publish no accounts this film can check", size=12)
        beat(self,
             "Some of the most famous names publish nothing at all. <bookmark mark='a'/> America's best-known venture firms, "
             "Sequoia, Andreessen Horowitz and Accel, are private partnerships. <bookmark mark='b'/> So are HSG in China and "
             "Peak XV in India, which were Sequoia's arms there until it broke itself up into independent firms in 2023. "
             "<bookmark mark='c'/> Singapore's and the Gulf's sovereign funds, such as "
             "Temasek and GIC, invest both through funds and directly. <bookmark mark='d'/> And behind them all stand the "
             "investors: public pension funds such as California's, and university endowments.",
             base=[tag], steps=list(g))
