from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Owners(VoiceoverScene):
    def construct(self):
        card(self, 8, "The owners of everything", "If a few fund firms own a slice of every company, who decides how those shares vote?",
             "Chapter eight. The owners of everything: what happens when the funds own the market.", lit=("moat", "change"))
        self.share()
        self.cross()
        self.everyone()
        self.votes()
        self.rules()
        self.pensions()
        self.lesson()

    def share(self):
        O = R["owners"]
        ser = {"mutual funds and ETFs": ({y: v for y, v in O["funds"].items()}, INDEX), "households, directly": (O["hh"], MARKET)}
        ch = line_chart(ser, x=(1980, 2025), y=(0, 70), xticks=[1980, 1990, 2000, 2010, 2020, 2025], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of all corporate shares in the Federal Reserve's accounts",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("Federal Reserve, Financial Accounts of the United States (Z.1), via FRED: corporate equities held, year-end", size=12)
        f_ = O["funds"]
        beat(self,
             "Who owns American business? <bookmark mark='a'/> In 1980 mutual funds held about three per cent of the corporate "
             "shares in the Federal Reserve's accounts. Twenty years later they held more than a fifth, and with ETFs they "
             "hold about a quarter of all the shares in the country's accounts today. <bookmark mark='b'/> Households holding "
             f"shares directly, in their own names, still own the most, about {O['hh_now']:.0f} per cent, but in 1980 they "
             "owned three fifths. The difference is the story of this film: savers handed their shares to funds, and the "
             "funds' managers became the owners on record.",
             base=[ch.frame, src], steps=[VGroup(L["mutual funds and ETFs"], Lb["mutual funds and ETFs"]),
                                          VGroup(L["households, directly"], Lb["households, directly"])])

    def cross(self):
        M = R["owners"]["mkt"]
        ser = {"index stock funds": (M["index"], INDEX), "active stock funds": (M["active"], ACTIVE)}
        ch = line_chart(ser, x=(2014, 2024), y=(0, 20), xticks=list(range(2014, 2025, 2)), yticks=[0, 5, 10, 15, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of the US stock market's value",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        mk = marker(ch.ax, 2021, M["index"][2021], "index funds ahead", INDEX, side=UP)
        src = source("ICI, 2025 Fact Book (Figure 2.6): domestic equity mutual funds and ETFs", size=12)
        beat(self,
             "<bookmark mark='a'/> Within the funds, the balance has tipped. In 2014 active American stock funds owned nearly "
             "twice as much of the American stock market as index funds did. <bookmark mark='b'/> By 2024 the positions had "
             f"reversed: index funds owned {M['index'][2024]} per cent of it, active ones {M['active'][2024]}. "
             "<bookmark mark='c'/> The lines crossed in 2021, by the funds' association's count.",
             base=[ch.frame, src], steps=[VGroup(L["active stock funds"], Lb["active stock funds"]), VGroup(L["index stock funds"], Lb["index stock funds"]), mk])

    def everyone(self):
        basket = draw.basket(3.0, color=INDEX, tickers=("AAPL", "MSFT", "NVDA", "AMZN", "GOOG", "META", "JPM", "XOM", "+492")).move_to([-3.8, 0.5, 0])
        towers = VGroup(*[draw.office_tower(0.55, floors=6 + (k % 4), cols=3, seed=k) for k in range(8)]).arrange(RIGHT, buff=0.15).move_to([3.0, 0.4, 0])
        slices = VGroup(*[Rectangle(width=0.55, height=0.18, stroke_width=0, fill_color=INDEX, fill_opacity=0.95).next_to(t, DOWN, buff=0.08)
                          for t in towers])
        note = tx("an index fund owns the same slice of every company in its index", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> And an index fund is a peculiar owner. It buys every company in its index, "
             "<bookmark mark='b'/> in proportion to its size, and never sells because it dislikes the management. "
             "<bookmark mark='c'/> So a firm with trillions of dollars in index funds owns roughly the same slice of nearly every "
             "large listed company: of rivals, suppliers and customers at once.",
             base=[tag], steps=[basket, VGroup(towers, slices), note])

    def votes(self):
        q1 = quote(["'As an asset manager that exercises voting rights on behalf", "of certain clients ...'"], "BlackRock, Form 10-K for 2025",
                   size=21).move_to([0, 1.6, 0])
        q2 = quote(["'... Vanguard's Investor Choice program, which enables everyday investors, their", "advisors, 529 plans, and retirement plan sponsors to participate easily in", "the corporate proxy voting process.'"],
                   "Vanguard, 50 years, 50 facts", size=19).move_to([0, -0.5, 0])
        note = tx("who votes the shares: the manager, or the savers who own the fund?", 18, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        src = source("BlackRock, Form 10-K for 2025; Vanguard, 50 years, 50 facts: indexing since 1976", size=12)
        get("bk46.votes")
        beat(self,
             "<bookmark mark='a'/> Shares carry votes: on directors, on pay, on mergers. A fund manager casts the votes of the "
             "shares its funds hold, as BlackRock's annual report puts it, on behalf of its clients. <bookmark mark='b'/> As "
             "index funds grew, that put a great many votes in a few hands, and the largest managers now offer to let some of "
             "their savers choose instead: Vanguard calls its version Investor Choice. <bookmark mark='c'/> Who should vote a "
             "share that a saver owns through a fund is one of the live questions of the industry.",
             base=[src], steps=[q1, q2, note])

    def rules(self):
        q = quote(["'In 2025, the SEC clarified its guidance on when a 5% shareholder's engagement", "with an issuer could lead to the shareholder being considered to hold shares",
                   "with the \"purpose or effect of changing or influencing control of the issuer\" ...'"], "BlackRock, Form 10-K for 2025 (risk factors)",
                  size=19).move_to([0, 0.9, 0])
        note = bullets(["a passive holder of 5% files a short form", "an owner seeking to influence control must file a long one",
                        "so a giant index manager must be careful how hard it pushes"], size=17).move_to([0, -1.4, 0])
        src = source("BlackRock, Form 10-K for 2025", size=12)
        get("bk46.g13")
        beat(self,
             "<bookmark mark='a'/> The rules notice too. BlackRock's risk factors mention a 2025 clarification by the SEC: a "
             "shareholder with five per cent of a company who presses its management too hard may count as trying to influence "
             "control. <bookmark mark='b'/> Then it loses the short form a passive investor files, and must file the long one "
             "an activist files. The largest index managers are now big enough owners that how loudly they speak to a "
             "company is a legal question.",
             base=[src], steps=[q, note])

    def pensions(self):
        T = R["traffic"]
        owner = VGroup(draw.bank_building(1.4, color=WEALTH, sign="PENSION"), tx("the asset owner", 15, WEALTH, bold=True)).arrange(DOWN, buff=0.1).move_to([-4.6, 0.4, 0])
        cons = VGroup(draw.person(0.9, color=GREY_A), tx("a consultant", 15, GREY_A, bold=True)).arrange(DOWN, buff=0.1).move_to([-1.4, 0.4, 0])
        mgrs = VGroup(*[draw.office_tower(0.6, floors=6 + k, cols=3, seed=k) for k in range(4)]).arrange(RIGHT, buff=0.2)
        mg = VGroup(mgrs, tx("the managers it hires", 15, ACTIVE, bold=True)).arrange(DOWN, buff=0.1).move_to([2.6, 0.4, 0])
        ar = VGroup(Arrow(owner.get_right(), cons.get_left(), buff=0.15, color=GREY_B), Arrow(cons.get_right(), mg.get_left(), buff=0.15, color=GREY_B))
        c = tx(f"America's pension funds: {tn(T['pens'], 1)}, mid-2026", 19, WEALTH, bold=True).to_edge(DOWN, buff=1.2)
        src = source("Federal Reserve, Financial Accounts of the United States (Z.1), via FRED", size=12)
        beat(self,
             "<bookmark mark='a'/> Behind many of those votes stand the asset owners: pension funds, endowments, the funds "
             "that sovereign states keep. America's pensions alone held about "
             f"{T['pens']:.0f} trillion dollars in mid-2026. <bookmark mark='b'/> Many hire consultants to choose their managers "
             "<bookmark mark='c'/> and hand the money to several of them, active and index, paying the lowest fees in the "
             f"industry, as BlackRock's three hundredths of a per cent showed. <bookmark mark='d'/> They are the industry's "
             "biggest and most demanding customers.",
             base=[src], steps=[owner, VGroup(cons, ar[0]), VGroup(mg, ar[1]), c])

    def lesson(self):
        lines = [("funds own about a quarter of the shares in America's accounts", INDEX),
                 ("index funds now own more of the market than active funds", ETF),
                 ("a few managers cast the votes of a great many shares", STOCK),
                 ("pension funds and other owners hire them, at the lowest fees", WEALTH)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Who owns, then, and who votes. <bookmark mark='a'/> Funds own about a quarter of the shares in America's "
             "accounts. <bookmark mark='b'/> Index "
             "funds now own more of the market than active ones. <bookmark mark='c'/> A few managers cast the votes of a great "
             "many shares, and are learning to share them. <bookmark mark='d'/> And behind them stand the pension funds and "
             "other owners who hire them, at the lowest fees of all.",
             base=[head("The owners of everything"), tag], steps=list(g))
