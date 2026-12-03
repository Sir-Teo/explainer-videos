from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "A fund's value is a forecast: how good were the forecasts?",
             "Chapter ten. Called it? Every unsold company in a fund is valued by the firm that owns it: a forecast of what it "
             "will fetch. We score KKR's from ten years ago. Then ours.", lit=("change",))
        self.idea()
        self.marks()
        self.score()
        self.ours()
        self.path()
        self.watch()

    def idea(self):
        g = VGroup(tx("an unsold company's value in a fund", 20, LP, bold=True), tx("is the manager's estimate of what it will fetch", 20, LP, bold=True),
                   tx("so a fund's reported value is a forecast of its final result", 20, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, 1.7, 0])
        # one fund's value: the part sold is cash; the part unsold is an estimate, a forecast with a question mark on it
        sold = Rectangle(width=4.6, height=0.7, stroke_width=0, fill_color=IN, fill_opacity=0.85).move_to([-1.9, -0.35, 0])
        est = DashedVMobject(Rectangle(width=3.6, height=0.7, stroke_color=LP, stroke_width=3), num_dashes=40)
        est.next_to(sold, RIGHT, buff=0)
        estf = Rectangle(width=3.6, height=0.7, stroke_width=0, fill_color=LP, fill_opacity=0.18).move_to(est)
        q = tx("?", 30, LP, bold=True).move_to(est)
        sl = tx("sold: cash in hand", 15, IN, bold=True).next_to(sold, UP, buff=0.12)
        el = tx("unsold: the manager's estimate", 15, LP, bold=True).next_to(est, UP, buff=0.12)
        fl = tx("one fund's reported value (an illustration)", 13, GREY_B).next_to(VGroup(sold, est), DOWN, buff=0.15)
        sold.grow = LEFT
        pic = VGroup(sold, sl, VGroup(estf, est, q, el), fl)
        rule = tx("scored: KKR's funds as valued at the end of 2015, against their results ten years later", 17, GREY_A).to_edge(DOWN, buff=1.2)
        tag = estimate_tag("this series' framing", size=12)
        beat(self,
             "<bookmark mark='a'/> When a fund still holds a company, its value in the fund's accounts is the manager's estimate "
             "of what it would fetch. <bookmark mark='b'/> So a fund's reported value is a forecast of its final result, made by "
             "the people paid on that result. <bookmark mark='c'/> KKR published its funds' values at the end of 2015; ten years "
             "later, most of those funds have sold everything. We can score the forecast.",
             base=[tag], steps=[[g[:2], pic], g[2], rule])

    def marks(self):
        M = R["called"]["marks"]
        rows = [["fund", "value, end of 2015", "value, end of 2025", "multiple then / now", "net IRR then / now"]]
        cols = [[None] * 5]
        for k, v in M.items():
            d = 100 * (v["value25"] / v["value15"] - 1)
            rows.append([k, f"${v['value15']:,.0f}m", f"${v['value25']:,.0f}m", f"{v['moic15']}x / {v['moic25']}x", f"{v['net15']}% / {v['net25']}%"])
            cols.append([WHITE, GREY_A, IN if d > 2 else (STOCK if d > -2 else OUT), WHITE, WHITE])
        t = table(rows, col_x=[-6.4, -2.6, 0.0, 2.4, 4.6], top=1.8, row_h=0.65, size=16, colors=cols)
        src = source("KKR & Co., Forms 10-K for 2015 and 2025 (private equity fund performance)", size=12)
        beat(self,
             "Here are five KKR funds that were partly sold in 2015 and have now sold everything. <bookmark mark='a'/> The two "
             "older ones ended almost exactly where KKR had valued them. <bookmark mark='b'/> The three from 2006 to 2008, which "
             "in 2015 still held a third to a half of their value in unsold companies, ended worth more than KKR had said: their "
             "final multiples were higher than the ones it reported then.",
             base=[t[0], src], steps=[VGroup(t[1], t[2]), VGroup(t[3], t[4], t[5])])

    def score(self):
        Dd = R["called"]["diff"]
        items = [(k, v, IN if v > 2 else (STOCK if v > -2 else OUT), f"{v:+.0f}%") for k, v in Dd.items()]
        rows = hbars(items, max_value=25, x0=0.6, top=1.6, row=0.75, length=5.0, size=16, bar_h=0.42)
        hd = tx("Final value against KKR's value at the end of 2015", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        verdict = tx("scored: honest to conservative, for these funds", 24, IN, bold=True).to_edge(DOWN, buff=1.0)
        src = source("KKR & Co., Forms 10-K for 2015 and 2025; this series' arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> In numbers: the final value ran from {min(Dd.values()):+.0f} to {max(Dd.values()):+.0f} per "
             "cent of the 2015 valuation. None ended materially below it. <bookmark mark='b'/> Scored: for these funds, the "
             "forecasts were honest to conservative. There is a reason a manager might be careful: it must raise its next fund "
             "from the same investors, who will remember. But five funds from one firm prove little about the industry, and "
             "these were valued in a calm year, not a crash.",
             base=[rows.axis, hd, src], steps=[rows, verdict])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, STOCK, bold=True),
                       tx(f"Blackstone's Total Assets Under Management will be ${C['target'] / 1000:.1f} trillion or more on 31 December 2027.", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        why = bullets([f"for: {tn(C['bx24'] / 1000, 2)} to {tn(C['bx'] / 1000, 2)} in 2025, up 13%; {tn(C['bx26'] / 1000, 2)} by September 2026",
                       "for: insurers' money and private wealth keep arriving",
                       f"against: it needs about 10% more in fifteen months, and markets can fall",
                       "against: sales of investments return money to investors and shrink assets"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on Blackstone's Form 10-K for 2027: Total Assets Under Management at 31 December 2027", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Our turn to be scored. <bookmark mark='a'/> On the twenty-ninth of November 2026 we wrote down this forecast: "
             f"Blackstone will manage {C['target'] / 1000:.1f} trillion dollars or more at the end of 2027. The odds we put on it: "
             f"{100 * C['prob']:.0f} in a hundred. <bookmark mark='b'/> For: its assets grew thirteen per cent in 2025 and kept "
             "growing into 2026, and money from insurers and wealthy individuals keeps coming. Against: it needs about ten per "
             "cent more in fifteen months, a falling market would cut it, and every sale returns money to investors. "
             "<bookmark mark='c'/> Blackstone's own figures, in its annual report early in 2028, will show whether we were "
             "right.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        pts = {2024.0: C["bx24"], 2025.0: C["bx"], 2025.75: C["bx26"]}
        ch = line_chart({"Blackstone: Total AUM": (pts, EQUITY)}, x=(2024, 2028), y=(1000, 1700), xticks=[2024, 2025, 2026, 2027, 2028],
                        yticks=[1000, 1200, 1400, 1600], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v / 1000:.1f}tn",
                        ylabel="end of each year (and September 2026)", width=8.4, height=4.2, center=(-1.2, -0.45))
        tgt = DashedLine(ch.ax.c2p(2024, C["target"]), ch.ax.c2p(2028, C["target"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for the end of 2027: ${C['target'] / 1000:.1f}tn or more", 15, STOCK, bold=True).next_to(ch.ax.c2p(2028, C["target"]), UP, buff=0.08, aligned_edge=RIGHT)
        dot = Dot(ch.ax.c2p(2028, C["target"]), radius=0.09, color=STOCK).move_to(ch.ax.c2p(2027.99, C["target"]))
        L, Lb = ch.lines, ch.labels
        src = source("Blackstone, Form 10-K for 2025 and Form 10-Q to September 2026; this series' call", size=12)
        beat(self,
             "<bookmark mark='a'/> The path so far, from the end of 2024 to September 2026: a steady climb. "
             "<bookmark mark='b'/> The dashed line is where it must be by the end of 2027: about a tenth above where it stood "
             "in September 2026.",
             base=[ch.frame, src], steps=[VGroup(L["Blackstone: Total AUM"], Lb["Blackstone: Total AUM"]), VGroup(tgt, tl, dot)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("sales: whether funds can sell companies and return money", 18, EQUITY),
                   tx("private credit in a recession: losses on loans that never trade", 18, CREDIT),
                   tx("private funds sold to individuals: liquidity promises under stress", 18, LP),
                   tx("interest rates: they set the multiples, and the cost of the debt", 18, STOCK)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four things to watch. <bookmark mark='a'/> Sales: whether funds can sell their companies and return money. "
             "<bookmark mark='b'/> Private credit in a recession. <bookmark mark='c'/> Private funds sold to individuals, and "
             "their promises to let them out. <bookmark mark='d'/> And interest rates, which set both the multiples and the cost "
             "of the debt.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])
