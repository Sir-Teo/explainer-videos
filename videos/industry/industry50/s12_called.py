from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "In 2016 Medicare's actuaries forecast a decade of health spending. How close were they?",
             "Chapter ten. Called it? In 2016 the government's health actuaries forecast American health spending to 2025. We score "
             "them, then make our own call.", lit=("change",))
        self.forecast()
        self.growth()
        self.share()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def forecast(self):
        C = R["called"]
        g = VGroup(tx("National Health Expenditure Projections 2015-2025, CMS Office of the Actuary, July 2016", 17, GREY_A),
                   tx(f"spending to grow {C['growth']:.1f}% a year", 26, PAYER, bold=True),
                   tx(f"health's share of GDP: {C['share14']:.1f}% in 2014 to {C['share25']:.1f}% by 2025", 26, STOCK, bold=True)
                   ).arrange(DOWN, buff=0.3).move_to([0, 0.6, 0])
        rule = tx("scored on CMS's own accounts for 2014 to 2024, the latest published", 16, GREY_A).to_edge(DOWN, buff=1.3)
        src = source("CMS Office of the Actuary, National Health Expenditure Projections 2015-2025, Forecast Summary", size=12)
        beat(self,
             "<bookmark mark='a'/> Every year the actuaries who keep America's health accounts publish a ten-year forecast. In July "
             f"2016 they said <bookmark mark='b'/> health spending would grow {C['growth']:.1f} per cent a year to 2025, "
             f"<bookmark mark='c'/> and its share of the economy would rise from {C['share14']:.1f} per cent in 2014 to "
             f"{C['share25']:.1f} per cent. <bookmark mark='d'/> Their own accounts now run to 2024, so we can score most of the "
             "decade.",
             base=[src], steps=[g[0], g[1], g[2], rule])

    def growth(self):
        C = R["called"]
        imp = 100 * ((1 + C["growth"] / 100) / (C["share25"] / C["share14"]) ** (1 / 11) - 1)
        items = [("forecast: health spending a year", C["growth"], PAYER, f"{C['growth']:.1f}%"),
                 ("actual, 2014-2024", C["g_actual"], IN, f"{C['g_actual']:.2f}%"),
                 ("actual GDP growth, 2014-2024", C["gdp_growth"], MARKET, f"{C['gdp_growth']:.1f}%"),
                 ("GDP growth the forecast implied", imp, MARKET, f"about {imp:.1f}%")]
        rows = hbars(items, max_value=7, x0=1.2, top=1.5, row=0.9, length=4.6, size=17, bar_h=0.5)
        hd = tx("Growth a year, in dollars", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("CMS projections (2016) and National Health Expenditure Accounts (2025 release); this series' arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> The growth forecast: {C['growth']:.1f} per cent a year. <bookmark mark='b'/> What happened, from "
             "2014 to 2024: almost exactly that. <bookmark mark='c'/> But the economy grew "
             f"{C['gdp_growth']:.1f} per cent a year in dollars, <bookmark mark='d'/> where the forecast's two numbers imply about "
             f"{imp:.1f}. Most of the gap is the inflation of 2021 to 2023, which raised the economy's dollar size faster than "
             "health's.",
             base=[rows.axis, hd, src], steps=list(rows))

    def share(self):
        C = R["called"]
        ser = {"health's share of GDP, actual": (C["share_path"], PAYER)}
        ch = line_chart(ser, x=(2010, 2026), y=(15, 21), xticks=[2010, 2014, 2018, 2022, 2026], yticks=[15, 17, 19, 21],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="national health spending over GDP", width=8.2,
                        height=4.2, center=(-1.4, -0.45), nudge={"health's share of GDP, actual": 0.3})
        f25 = marker(ch.ax, 2025, C["share25"], f"forecast for 2025: {C['share25']:.1f}%", OUT, side=LEFT)
        a24 = marker(ch.ax, 2024, C["share24"], f"2024: {C['share24']:.1f}%", IN, side=DOWN)
        L, Lb = ch.lines, ch.labels
        src = source("CMS, National Health Expenditure Accounts and 2015-2025 projections", size=12)
        beat(self,
             "<bookmark mark='a'/> So the share came out lower. <bookmark mark='b'/> The forecast had health passing a fifth of the "
             f"economy by 2025. <bookmark mark='c'/> In 2024 it stood at {C['share24']:.0f} per cent, after a jump in 2020, when the "
             "economy shrank and health spending did not.",
             base=[ch.frame, src], steps=[VGroup(L["health's share of GDP, actual"], Lb["health's share of GDP, actual"]), f25, a24])

    def verdict(self):
        g = VGroup(tx("scored: right about health, wrong about the economy", 28, STOCK, bold=True),
                   tx("health spending grew almost exactly as forecast", 20, IN, bold=True),
                   tx("its share fell short because GDP, in dollars, grew faster than expected", 20, PAYER, bold=True)
                   ).arrange(DOWN, buff=0.3).move_to([0, 0.4, 0])
        tag = estimate_tag("this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored: right about health, wrong about the economy. <bookmark mark='b'/> Health spending grew "
             "almost exactly as forecast. <bookmark mark='c'/> Its share fell short because the economy, measured in dollars, grew "
             "faster than anyone expected. A forecast of a ratio has two chances to be wrong.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        h = C["hosp"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, STOCK, bold=True),
                       tx(f"America's spending on hospital care in 2026, as CMS first publishes it, will be ${C['call'] / 1000:.1f} trillion or more.", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for l_ in claim:
            if l_.width > 12.8:
                l_.scale_to_fit_width(12.8)
        need = 100 * ((C["call"] / h[2024]) ** 0.5 - 1)
        g23, g24 = 100 * (h[2023] / h[2022] - 1), 100 * (h[2024] / h[2023] - 1)
        why = bullets([f"for: {bn(h[2022], 0)} in 2022, {bn(h[2023], 0)} in 2023, {bn(h[2024], 0)} in 2024: growth of {g23:.1f}% and {g24:.1f}%",
                       f"for: $1.9 trillion needs about {need:.1f}% a year for two years",
                       f"against: growth fell from {g23:.1f}% to {g24:.1f}%; cuts to Medicaid would slow it",
                       "against: the first published figure is sometimes revised"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on CMS's National Health Expenditure Accounts for 2026 (expected December 2027): hospital care", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             f"Our own call, on the hospitals. <bookmark mark='a'/> America's hospital spending in 2026 will be {C['call'] / 1000:.1f} "
             f"trillion dollars or more, as CMS first reports it; we give that {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it was "
             f"{h[2024] / 1000:.2f} trillion in 2024 after two years of fast growth, and it needs about {need:.0f} per cent a year to "
             "get there. Against: growth is slowing, and cuts to Medicaid would slow it further. <bookmark mark='c'/> The accounts "
             "for 2026, due at the end of 2027, will settle it.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        pts = {float(y): v for y, v in C["hosp"].items()}
        ch = line_chart({"hospital care": (pts, HOSP)}, x=(2015, 2027), y=(900, 2000), xticks=[2015, 2018, 2021, 2024, 2027],
                        yticks=[1000, 1250, 1500, 1750, 2000], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v / 1000:.2f}tn",
                        ylabel="US$, a year", width=8.4, height=4.2, center=(-1.2, -0.45))
        tgt = DashedLine(ch.ax.c2p(2025.5, C["call"]), ch.ax.c2p(2026.5, C["call"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for 2026: ${C['call'] / 1000:.1f}tn or more", 15, STOCK, bold=True).next_to(ch.ax.c2p(2025.5, C["call"]), UP, buff=0.1)
        L, Lb = ch.lines, ch.labels
        src = source("CMS, National Health Expenditure Accounts; this series' call", size=12)
        beat(self,
             "<bookmark mark='a'/> The path so far: hospital spending rose by about two thirds from 2015 to 2024. "
             "<bookmark mark='b'/> The call is the dashed line. It asks for growth a little slower than the last two years', and "
             "the Medicaid cuts are the main reason it might not come.",
             base=[ch.frame, src], steps=[VGroup(L["hospital care"], Lb["hospital care"]), VGroup(tgt, tl)])

    def watch(self):
        items = [("Medicaid enrolment", "as new eligibility rules arrive, fewer covered patients and more unpaid bills", MEDICAID),
                 ("site-neutral payment", "whether Medicare pays the same for a service in a clinic as in a hospital", MEDICARE),
                 ("published prices", "whether hospitals' posted negotiated rates move what private insurers pay", PRIVATE),
                 ("wages", "staff costs grow faster than public prices: the squeeze of Run it", STAFF)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        hd = tx("What would move the call", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "What would move the call? <bookmark mark='a'/> Medicaid enrolment, as new eligibility rules arrive: fewer covered "
             "patients means less revenue and more unpaid bills. <bookmark mark='b'/> Site-neutral payment, if Medicare pays the same "
             "for a service in a clinic as in a hospital. <bookmark mark='c'/> Published prices, if hospitals' posted negotiated rates "
             "begin to move what private insurers pay. <bookmark mark='d'/> And wages, which keep growing faster than the public "
             "payers' prices: the squeeze from Run it.",
             base=[hd, tag], steps=list(g))
