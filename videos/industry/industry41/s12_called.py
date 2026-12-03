from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403

MET = {"mau": ("monthly users", "{:.0f}m"), "subs": ("subscribers", "{:.0f}m"), "rev": ("revenue", "€{:.1f}bn"),
       "gm": ("gross margin", "{:.1f}%"), "oi": ("operating income", "€{:.0f}m")}


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "How well does a streamer forecast itself, and where is its margin going?",
             "Chapter ten. Called it? A company's own forecasts for each quarter of this year, scored against what it then "
             "reported; and our call on the share it keeps.", lit=("change",))
        self.table_()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def table_(self):
        G = R["called"]["guide"]
        rows = [["Spotify, 2026", "Q1: actual / forecast", "Q2", "Q3"]]
        for k, (name, f) in MET.items():
            rows.append([name] + [f"{f.format(G[q][k][0])} / {f.format(G[q][k][1])}" for q in (1, 2, 3)])
        cols = [None] + [[GREY_A] + [PROFIT if (G[q][k][0] >= G[q][k][1]) else LOSS for q in (1, 2, 3)] for k in MET]
        t = table(rows, col_x=[-6.0, -2.6, 0.6, 3.6], top=1.9, row_h=0.78, size=17, colors=cols)
        src = source("Spotify, shareholder decks for the first three quarters of 2026 (Forms 6-K): 'Actuals vs. Guidance'", size=12)
        beat(self,
             "Each quarter Spotify publishes a forecast for the next one, and then scores itself against it. <bookmark mark='a'/> "
             "Monthly users: within two million each time. <bookmark mark='b'/> Subscribers: within a million. "
             "<bookmark mark='c'/> Revenue: on the forecast, to the first decimal, three times. <bookmark mark='d'/> Gross "
             "margin: a little above, every quarter. <bookmark mark='e'/> Operating income: above every time, by as much as "
             "eight per cent in the first quarter, mostly because of a payroll tax that moves with its share price.",
             base=[src, t[0]], steps=[t[1], t[2], t[3], t[4], t[5]])

    def verdict(self):
        c = stat_cards([("9 of 9", "forecasts of users, subscribers and revenue within 1%", PROFIT),
                        ("6 of 6", "margin and profit forecasts beaten", PROFIT)], y=0.4, size=44, span=10)
        tag = estimate_tag("this series' scoring", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored: every forecast of users, subscribers and revenue landed within one per cent. "
             "<bookmark mark='b'/> Every forecast of margin and profit was beaten. That is what a subscription business looks "
             "like from inside: next quarter's revenue is mostly this quarter's subscribers, and "
             "a company that beats its own forecasts every time is forecasting a little low on purpose.",
             base=[tag], steps=list(c))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, SERVICE, bold=True),
                       tx(f"Spotify's gross margin for the full year 2027 will be at least {C['target']:.1f}%.", 21, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, SERVICE, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        why = bullets([f"for: {C['gm23']}% in 2023, {C['gm25']}% in 2025, about {C['gm26']:.1f}% in 2026 with Q4's forecast of {C['g4gm']}%",
                       "for: revenue growing faster than royalty costs, and marketplace programs, as its annual report says",
                       "against: Q3 2026 slipped back to 33.0%; new label deals, audiobooks and video creators cost money"],
                      size=16).move_to([0, -0.8, 0])
        rule = tx(f"scored on Spotify's Form 20-F for 2027: gross margin as reported, to one decimal; true if {C['target']:.1f}% or more", 15, GREY_B
                  ).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "And a forecast of our own, for the record. <bookmark mark='a'/> Spotify's gross margin for 2027 will be at least "
             f"{C['target']:.1f} per cent; the chance, we judge, is {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: the margin has risen from "
             f"{C['gm23']} per cent in 2023 to {C['gm25']} in 2025 and about {C['gm26']:.1f} this year, counting the company's own "
             f"forecast of {C['g4gm']} for the last quarter. Against: the third quarter slipped back, and every new deal with "
             "the labels, every audiobook and every payment to video podcasters is a cost. <bookmark mark='c'/> Spotify's "
             "report for 2027 will show whether we were right.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        gm = {y: 100 * v for y, v in R["dollar"]["gm"].items() if y >= 2019}
        gm[2026] = C["gm26"]
        ch = line_chart({"Spotify's gross margin": (gm, SERVICE)}, x=(2019, 2027), y=(20, 40), xticks=list(range(2019, 2028, 2)),
                        yticks=[20, 25, 30, 35, 40], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="gross margin by year (2026: three quarters reported and the fourth forecast)", width=8.4, height=4.2,
                        center=(-1.0, -0.45))
        tgt = DashedLine(ch.ax.c2p(2019, C["target"]), ch.ax.c2p(2027, C["target"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for 2027: {C['target']:.1f}%", 15, STOCK, bold=True).next_to(ch.ax.c2p(2027, C["target"]), UP, buff=0.1).shift(LEFT * 1.0)
        src = source("Spotify, Forms 20-F via SEC company facts and its 2026 shareholder decks; this series' call", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> Here is the path: flat for five years, then up by about eight points in three, as the "
             f"company changed how it pays and what it sells. <bookmark mark='b'/> The call needs another {C['target'] - C['gm26']:.1f} points "
             "in a year.",
             base=[ch.frame, src], steps=[VGroup(L["Spotify's gross margin"], Lb["Spotify's gross margin"]), VGroup(tgt, tl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("the pool: whether services move towards paying by each user's listening", 18, SERVICE),
                   tx("live: what the court orders for Ticketmaster", 18, LIVE),
                   tx("words and music: what AI companies pay to train on them", 18, STOCK)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> The pool: whether the services move towards paying by each user's "
             "listening. <bookmark mark='b'/> Live: what the court orders for Ticketmaster. <bookmark mark='c'/> And what the "
             "makers of artificial intelligence pay for the words and music they learn from.",
             base=[tag], steps=[g[:2], g[2], g[3]])
