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
                   tx(f"UPI to register average annualised growth of {C['target']:.0f}%", 26, STOCK, bold=True),
                   tx("one of ten outcomes it expected by December 2025", 15, GREY_B)
                   ).arrange(DOWN, buff=0.2).move_to([0, 0.6, 0])
        rule = tx("scored: UPI's payments in each calendar year, by the Reserve Bank's own count", 17, GREY_A).to_edge(DOWN, buff=1.3)
        tag = source("Reserve Bank of India, Payments Vision 2025 (June 2022), section 3.6", size=12)
        beat(self,
             "<bookmark mark='a'/> In June 2022 the Reserve Bank of India set out what it expected of the country's payments by "
             f"the end of 2025. One of its ten expected outcomes: UPI would grow by an average of {C['target']:.0f} per cent a "
             "year. <bookmark mark='b'/> A forecast of a public system's growth, by the body that oversees it. "
             "<bookmark mark='c'/> We score it on the Reserve Bank's own count of UPI payments in each calendar year.",
             base=[tag], steps=[q[:2], q[2], rule])

    def score(self):
        C = R["called"]
        G = C["cy_growth"]
        bars = vbars([(str(y), v, IN if v >= C["target"] else (STOCK if v >= 0.8 * C["target"] else OUT), f"{v:.0f}%") for y, v in G.items()],
                     base_y=-2.3, height=3.8, width=1.4, gap=1.0, max_value=100, size=18)
        x0 = bars[0][0].get_left()[0] - 0.4
        x1 = bars[-1][0].get_right()[0] + 0.4
        y = -2.3 + 3.8 * C["target"] / 100
        tl = DashedLine([x0, y, 0], [x1, y, 0], color=STOCK, stroke_width=2)
        tt = tx(f"the forecast: {C['target']:.0f}% a year", 15, STOCK, bold=True).next_to([x1, y, 0], RIGHT, buff=0.1)
        hd = tx("Growth in UPI payments over the year before", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Reserve Bank of India, Payment System Report, December 2025 (half-yearly table, summed); our arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> The forecast is the dashed line. <bookmark mark='b'/> In 2022 the number of UPI payments "
             f"nearly doubled. <bookmark mark='c'/> In 2023 it grew {G[2023]:.0f} per cent, <bookmark mark='d'/> in 2024 "
             f"{G[2024]:.0f}, <bookmark mark='e'/> and in 2025 {G[2025]:.0f}.",
             base=[hd, src], steps=[VGroup(tl, tt)] + list(bars))

    def verdict(self):
        C = R["called"]
        items = [("UPI's growth, 2021 to 2025, by the Reserve Bank's count", C["cagr"], IN, f"{C['cagr']:.1f}% a year"),
                 ("the forecast", C["target"], STOCK, f"{C['target']:.0f}% a year")]
        rows = hbars(items, max_value=70, x0=-0.4, top=1.6, row=1.1, length=5.6, size=18, bar_h=0.6)
        hd = tx("UPI's payments: growth a year on average", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        verdict = tx("scored: beaten, though growth slowed every year", 24, IN, bold=True).move_to([0, -1.0, 0])
        why = tx("each new user and shop adds a smaller share to a larger base", 16, GREY_A).to_edge(DOWN, buff=1.2)
        tag = estimate_tag("the score and the reason are our reading", size=12)
        g = [rows[0], rows[1], verdict]
        beat(self,
             "<bookmark mark='a'/> Taken over the whole period, from 2021 to 2025, the Reserve Bank's own report puts UPI's "
             f"growth at {C['cagr']:.1f} per cent a year, <bookmark mark='b'/> against a forecast of {C['target']:.0f}. "
             "<bookmark mark='c'/> Scored: beaten. But the average hides the shape: growth was fastest at the start and slowed "
             "every year after. <bookmark mark='d'/> That is what happens as a network fills its country: each new user and each "
             "new shop adds a smaller share to a larger base.",
             base=[rows.axis, hd, tag], steps=[g[0], g[1], g[2], why])

    def ours(self):
        C = R["called"]
        G = C["cy_growth"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, STOCK, bold=True),
                       tx(f"UPI will process {C['call']:.0f} billion or more payments in at least one month of 2027.", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        need = 100 * (C["call"] / C["oct26"] - 1)
        why = bullets([f"for: {C['sep26']:.2f} billion in September 2026 (the RBI), {C['yoy']:.0f}% more than a year before",
                       f"for: {C['oct26']:.2f} billion in October 2026 (NPCI); {C['call']:.0f} billion is {need:.0f}% more",
                       f"against: yearly growth fell from {G[2022]:.0f}% in 2022 to {G[2025]:.0f}% in 2025",
                       "against: October is a festival month, and a merchant fee could slow small payments"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on NPCI's monthly UPI statistics for January to December 2027", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("our call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             f"Our turn. <bookmark mark='a'/> We say UPI will process {C['call']:.0f} billion payments or more in at least one "
             f"month of 2027, and we give it {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: in September 2026 it "
             f"processed {C['sep26']:.1f} billion by the Reserve Bank's count, almost a quarter more than a year before, and "
             "another year at that pace would carry a busy month past the line. Against: growth has slowed every year, the busiest "
             "months owe something to the festival season, and a merchant fee, if it comes, could slow the smallest payments. "
             "<bookmark mark='c'/> The operator's own monthly statistics will settle it.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        cy = C["cy"]
        pts = {y + 0.5: cy[y] / 12 for y in cy}
        pts[2026 + 8.5 / 12] = C["sep26"]
        pts[2026 + 9.5 / 12] = C["oct26"]
        ch = line_chart({"UPI payments a month": (pts, A2A)}, x=(2021, 2028), y=(0, 35), xticks=[2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028],
                        yticks=[0, 10, 20, 30], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}bn",
                        ylabel="calendar-year averages, then September and October 2026", width=8.4, height=4.2, center=(-1.2, -0.45))
        tgt = DashedLine(ch.ax.c2p(2027, C["call"]), ch.ax.c2p(2028, C["call"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call: {C['call']:.0f}bn in a month of 2027", 15, STOCK, bold=True).next_to(ch.ax.c2p(2027, C["call"]), UP, buff=0.1, aligned_edge=LEFT)
        L, Lb = ch.lines, ch.labels
        src = source("Reserve Bank of India (yearly averages; September 2026); NPCI as reported (October 2026); our call", size=12)
        beat(self,
             f"<bookmark mark='a'/> The path so far, as a monthly average: about {cy[2021] / 12:.0f} billion payments a month in "
             f"2021, {cy[2025] / 12:.0f} billion in 2025, and {C['sep26']:.0f} billion in September 2026. "
             "<bookmark mark='b'/> The call is the dashed line.",
             base=[ch.frame, src], steps=[VGroup(L["UPI payments a month"], Lb["UPI payments a month"]), VGroup(tgt, tl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("India's merchant fee: whether anyone starts paying for UPI", 18, A2A),
                   tx("America's rules: a lower debit cap, and credit card routing", 18, IN),
                   tx("Europe's own scheme, and its banks' wallet", 18, ISSUER),
                   tx("new rails: whether payments move to dollar tokens and bank tokens", 18, STOCK)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Four things to watch. <bookmark mark='a'/> India's merchant fee: whether anyone starts paying for UPI. "
             "<bookmark mark='b'/> America's rules: the Federal Reserve's lower debit cap, and the bill on credit card routing. "
             "<bookmark mark='c'/> Europe's banks and their own wallet. <bookmark mark='d'/> And whether some payments move to "
             "new rails, such as digital tokens backed by dollars or by bank deposits.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])
