from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "India's central bank forecast UPI's growth in 2022: how close was it?",
             "Chapter ten. Called it? In 2022 India's central bank put a number on how fast UPI would grow. We score it, and "
             "then make our own call.", lit=("change",))
        self.forecast()
        self.score()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def forecast(self):
        C = R["called"]
        get("up48.target")
        q = VGroup(tx("Payments Vision 2025, Reserve Bank of India, June 2022", 18, GREY_A),
                   tx(f"UPI expected to grow at an average of {C['target']:.0f}% a year", 26, STOCK, bold=True),
                   tx("as reported in the press; the RBI's document could not be retrieved for this film", 14, GREY_B)
                   ).arrange(DOWN, buff=0.2).move_to([0, 0.6, 0])
        rule = tx("scored: UPI's payments in each fiscal year against the year before", 17, GREY_A).to_edge(DOWN, buff=1.3)
        tag = source("Reserve Bank of India, Payments Vision 2025, as reported", size=12)
        beat(self,
             "<bookmark mark='a'/> In June 2022 the Reserve Bank of India published its plan for payments to 2025, and, as "
             f"reported at the time, expected UPI to grow by an average of {C['target']:.0f} per cent a year. "
             "<bookmark mark='b'/> A forecast of a public system's growth, by the body that oversees it. <bookmark mark='c'/> We "
             "score it on the number of UPI payments in each of India's fiscal years.",
             base=[tag], steps=[q[:2], q[2], rule])

    def score(self):
        C = R["called"]
        G = C["growth"]
        lab = {2024: "2023-24", 2025: "2024-25", 2026: "2025-26"}
        bars = vbars([(lab[y], v, IN if v >= C["target"] else (STOCK if v >= 0.8 * C["target"] else OUT), f"{v:.0f}%") for y, v in G.items()],
                     base_y=-2.3, height=3.8, width=1.6, gap=1.2, max_value=70, size=18)
        x0 = bars[0][0].get_left()[0] - 0.4
        x1 = bars[-1][0].get_right()[0] + 0.4
        y = -2.3 + 3.8 * C["target"] / 70
        tl = DashedLine([x0, y, 0], [x1, y, 0], color=STOCK, stroke_width=2)
        tt = tx(f"the forecast: {C['target']:.0f}% a year", 15, STOCK, bold=True).next_to([x1, y, 0], RIGHT, buff=0.1)
        hd = tx("Growth in UPI payments, India's fiscal years", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("NPCI, the RBI and India's Ministry of Finance, as reported; this series' arithmetic", size=12)
        fy = C["fy"]
        beat(self,
             f"<bookmark mark='a'/> The forecast is the dashed line. <bookmark mark='b'/> In the year to March 2024 UPI grew "
             f"{G[2024]:.0f} per cent, from {fy[2023]:.0f} to {fy[2024]:.0f} billion payments. <bookmark mark='c'/> The next year, "
             f"{G[2025]:.0f} per cent. <bookmark mark='d'/> And in the year to March 2026, {G[2026]:.0f} per cent.",
             base=[hd, src], steps=[VGroup(tl, tt)] + list(bars))

    def verdict(self):
        C = R["called"]
        g = VGroup(tx(f"the two fiscal years to March 2025: {C['avg_23_25']:.1f}% a year on average", 20, IN, bold=True),
                   tx(f"the forecast: {C['target']:.0f}%", 20, STOCK, bold=True),
                   tx("scored: almost exactly right, then growth slowed", 24, IN, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.4, 0])
        why = tx("by this series' reading, every new user and shop is a smaller share of a larger base", 16, GREY_A).to_edge(DOWN, buff=1.2)
        tag = estimate_tag("this series' arithmetic and reading", size=12)
        beat(self,
             f"<bookmark mark='a'/> Over the two fiscal years to March 2025 UPI grew an average of {C['avg_23_25']:.1f} per cent a "
             f"year, <bookmark mark='b'/> against a forecast of {C['target']:.0f}. <bookmark mark='c'/> Scored: almost exactly "
             "right, and then growth slowed. <bookmark mark='d'/> In this series' reading that is what happens to every network "
             "as it fills its country: each new user and shop adds a smaller share to a larger base.",
             base=[tag], steps=[g[0], g[1], g[2], why])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, STOCK, bold=True),
                       tx(f"UPI will process {C['call']:.0f} billion or more payments in at least one month of 2027.", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        need = 100 * (C["call"] / C["oct26"] - 1)
        why = bullets([f"for: {C['oct26']:.2f} billion in October 2026; {C['call']:.0f} billion needs {need:.0f}% more by December 2027",
                       f"for: {C['growth'][2026]:.0f}% growth in the last fiscal year; half that pace would be enough",
                       "against: October is a festival month, and quieter months run lower",
                       "against: a merchant fee, if it comes, could slow small payments"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on NPCI's monthly UPI statistics for January to December 2027", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             f"Now ours. <bookmark mark='a'/> We say UPI will process {C['call']:.0f} billion payments or more in at least one "
             f"month of 2027, and we give it {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it processed "
             f"{C['oct26']:.1f} billion in October 2026, so it needs about {need:.0f} per cent more within fourteen months, half "
             "of last year's pace. Against: October is a festival month, so the base is flattering; and a merchant fee, if it "
             "comes, could slow the smallest payments. <bookmark mark='c'/> NPCI's monthly statistics will settle it.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        fy = C["fy"]
        pts = {y - 1 + 0.75: fy[y] / 12 for y in fy}
        pts[2026 + 9 / 12] = C["oct26"]
        ch = line_chart({"UPI payments a month": (pts, A2A)}, x=(2022, 2028), y=(0, 35), xticks=[2022, 2023, 2024, 2025, 2026, 2027, 2028],
                        yticks=[0, 10, 20, 30], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}bn",
                        ylabel="fiscal-year averages, and October 2026", width=8.4, height=4.2, center=(-1.2, -0.45))
        tgt = DashedLine(ch.ax.c2p(2027, C["call"]), ch.ax.c2p(2028, C["call"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call: {C['call']:.0f}bn in a month of 2027", 15, STOCK, bold=True).next_to(ch.ax.c2p(2027, C["call"]), UP, buff=0.1, aligned_edge=LEFT)
        L, Lb = ch.lines, ch.labels
        src = source("NPCI, the RBI and India's Ministry of Finance, as reported; this series' call", size=12)
        beat(self,
             f"<bookmark mark='a'/> The path so far, as a monthly average: about {fy[2023] / 12:.0f} billion a month in the year to "
             f"March 2023, {fy[2026] / 12:.0f} billion in the year to March 2026, and {C['oct26']:.1f} billion in October 2026. "
             "<bookmark mark='b'/> The call is the dashed line.",
             base=[ch.frame, src], steps=[VGroup(L["UPI payments a month"], Lb["UPI payments a month"]), VGroup(tgt, tl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("India's merchant fee: whether anyone starts paying for UPI", 18, A2A),
                   tx("America's rules: a lower debit cap, and credit card routing", 18, IN),
                   tx("Europe's own scheme, and its banks' wallet", 18, ISSUER),
                   tx("new rails: whether payments move to dollar tokens and bank tokens", 18, STOCK)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four things to watch. <bookmark mark='a'/> India's merchant fee: whether anyone starts paying for UPI. "
             "<bookmark mark='b'/> America's rules: the Federal Reserve's lower debit cap, and the bill on credit card routing. "
             "<bookmark mark='c'/> Europe's banks and their own wallet. <bookmark mark='d'/> And whether some payments move to "
             "new rails, such as digital tokens backed by dollars or by bank deposits.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])
