from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Price(VoiceoverScene):
    def construct(self):
        card(self, 3, "Pricing: frequency, severity and selection", "How is a premium set, and why do the wrong customers stay?",
             "Chapter three. Pricing: how a premium is built, and what happens when it is wrong.", lit=("unit", "dollar"))
        self.build()
        self.factors()
        self.selection()
        self.hazard()
        self.prices()
        self.lesson()

    def build(self):
        Pr = R["price"]
        prem = Pr["premium"]
        parts = [("claims", Pr["pure"], CLAIM), ("costs and commissions", Pr["expense"] * prem, EXP),
                 ("margin", prem - Pr["pure"] - Pr["expense"] * prem, PROFIT)]
        bar = viz.bar_split(parts, prem, width=10.0, height=0.9).move_to([0, 0.2, 0])
        labs = VGroup(tx(f"expected claims ${Pr['pure']:.0f}", 16, CLAIM, bold=True).next_to(bar[0], DOWN, buff=0.2),
                      tx(f"costs ${Pr['expense'] * prem:.0f}", 16, EXP, bold=True).next_to(bar[1], DOWN, buff=0.2),
                      tx(f"margin ${parts[2][1]:.0f}", 16, PROFIT, bold=True).next_to(bar[2], UP, buff=0.2))
        eq = tx(f"{100 * Pr['freq']:.0f}% chance  x  ${Pr['sev']:,.0f} average claim  =  ${Pr['pure']:.0f}  →  premium ${prem:.0f}", 22,
                WHITE, bold=True).move_to([0, 2.0, 0])
        tag = estimate_tag(f"the Works: claims priced at {100 * Pr['target']:.0f}% of the premium", size=12)
        beat(self,
             f"<bookmark mark='a'/> A premium starts with two numbers: how often claims happen, and how big they are. "
             f"{100 * Pr['freq']:.0f} per cent times {Pr['sev']:,.0f} dollars is {Pr['pure']:.0f} dollars of expected claims, "
             f"called the pure premium. <bookmark mark='b'/> If claims should take {100 * Pr['target']:.0f} cents of each dollar, "
             f"the premium is about {prem:.0f} dollars. <bookmark mark='c'/> Most of the rest pays for agents, "
             "advertising, staff and taxes, <bookmark mark='d'/> and a little is left as margin, before the "
             "income on the float.",
             base=[tag], steps=[eq, VGroup(bar[0], labs[0]), VGroup(bar[1], labs[1]), VGroup(bar[2], labs[2])])

    def factors(self):
        items = [("your age and how long you have driven", lambda: draw.person(0.5, PREM)),
                 ("your car: what it costs to repair", lambda: draw.car(1.0, PREM)),
                 ("where you live and park", lambda: draw.house(0.6, PREM)),
                 ("your claims and convictions", lambda: draw.gavel()),
                 ("how much and how you drive, if you let them measure it", lambda: draw.phone(0.55))]
        hd = tx("What changes your price", 20, PREM, bold=True)
        rows = VGroup()
        for t, mk in items:
            ic = mk()
            ic.scale_to_fit_height(0.72)
            if ic.width > 1.4:
                ic.scale_to_fit_width(1.4)
            box = VGroup(ic).move_to(ORIGIN)
            slot = RoundedRectangle(corner_radius=0.08, width=1.6, height=0.86, stroke_width=0, fill_color="#161B24",
                                    fill_opacity=1).move_to(box)
            rows.add(VGroup(VGroup(slot, box), tx(t, 18, WHITE)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        g = VGroup(hd, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.1, 0])
        tag = estimate_tag("our summary of common rating factors; they differ by state and country", size=12)
        beat(self,
             "Then the insurer splits the pool, because drivers are not alike. <bookmark mark='a'/> It prices each one by what "
             "it can observe: <bookmark mark='b'/> age and experience, <bookmark mark='c'/> the car, <bookmark mark='d'/> where it "
             "is kept, <bookmark mark='e'/> past claims, <bookmark mark='f'/> and, for drivers who agree to a device or an app, "
             "how they actually drive. Each factor is a bet that the insurer can tell risks apart better than its rivals.",
             base=[tag], steps=[hd] + list(rows))

    def selection(self):
        Pr = R["price"]
        careful, risky = 0.03, 0.07
        avg = (careful + risky) / 2 * Pr["sev"] / Pr["target"]
        c_price, r_price = careful * Pr["sev"] / Pr["target"], risky * Pr["sev"] / Pr["target"]
        left = VGroup(tx("careful drivers", 18, FLOAT, bold=True), tx(f"{100 * careful:.0f}% chance: worth ${c_price:.0f}", 16, WHITE),
                      draw.crowd(6, h=0.4, color=FLOAT, cols=6)).arrange(DOWN, buff=0.2).move_to([-3.4, 0.9, 0])
        right = VGroup(tx("risky drivers", 18, CLAIM, bold=True), tx(f"{100 * risky:.0f}% chance: worth ${r_price:.0f}", 16, WHITE),
                       draw.crowd(6, h=0.4, color=CLAIM, cols=6)).arrange(DOWN, buff=0.2).move_to([3.4, 0.9, 0])
        one = tx(f"one price for both: ${avg:.0f}", 22, STOCK, bold=True).move_to([0, -0.9, 0])
        out = tx(f"the careful leave for a rival who can tell them apart; the price must rise to ${r_price:.0f}", 18, CLAIM,
                 bold=True).move_to([0, -1.8, 0])
        tag = estimate_tag("an illustration with the Works' numbers", size=12)
        beat(self,
             "<bookmark mark='a'/> Suppose an insurer cannot tell careful drivers <bookmark mark='b'/> from risky ones. "
             f"<bookmark mark='c'/> It charges both the average, {avg:.0f} dollars. <bookmark mark='d'/> The careful are "
             f"overcharged, so they leave for a rival who can tell them apart, and the insurer is left with the risky, who cost "
             f"{r_price:.0f}. Economists call it adverse selection; Economics, Built treats it in detail. It is why insurers "
             "spend so much on data, and why the better customers leave first when an insurer prices badly.",
             base=[tag], steps=[left, right, one, out])

    def hazard(self):
        g = VGroup(tx("moral hazard", 22, EXP, bold=True), tx("once insured, people take a little less care", 17, WHITE),
                   tx("so policies leave some of the loss with the customer:", 17, WHITE),
                   tx("an excess (deductible), a no-claims discount, a co-payment", 17, STOCK, bold=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([0, 0.2, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "<bookmark mark='a'/> There is a second problem after the sale. <bookmark mark='b'/> Once insured, people take a "
             "little less care. <bookmark mark='c'/> So policies leave some of every loss with the customer: <bookmark mark='d'/> "
             "the first few hundred dollars of each claim, or a discount that is lost after a claim. Insurers sell protection, but "
             "never all of it.",
             base=[tag], steps=[g[0], g[1], g[2], g[3]])

    def prices(self):
        Pr = R["price"]
        assert abs(Pr["auto_2026"]) < 1   # 'barely moved'
        ser = {"car insurance premiums": (Pr["auto"], PREM), "home insurance premiums": (Pr["home"], CAT), "all consumer prices": (Pr["cpi"], GREY_B)}
        ch = line_chart(ser, x=(2018, 2027), y=(90, 145), xticks=list(range(2018, 2027, 2)), yticks=[90, 100, 110, 120, 130, 140],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="index, January 2018 = 100 (producer prices of "
                        "insurance premiums; consumer price index)", width=8.6, height=4.3, center=(-1.2, -0.45),
                        nudge={"home insurance premiums": 0.25, "all consumer prices": -0.25})
        src = source("BLS, producer price indexes for private passenger auto and homeowner's insurance premiums; CPI-U; via FRED; Allstate, "
                     "Form 10-K for 2025", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "And when costs move, prices follow, slowly. <bookmark mark='a'/> In 2022 and 2023 claims costs ran ahead of "
             f"prices: Allstate's car insurance paid out {R['cycle']['auto23']:.0f} for every 100 of premium in 2023. American "
             f"car insurance premiums rose about {Pr['auto_jump']:.0f} per cent from January 2022. "
             f"<bookmark mark='b'/> Home insurance rose about {Pr['home_jump']:.0f} per cent, <bookmark mark='c'/> against "
             f"{Pr['cpi_jump']:.0f} per cent for prices in general. Since January 2026 car insurance premiums have barely "
             "moved.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def lesson(self):
        lines = [("price = chance x size of a claim, plus costs and margin", PREM),
                 ("insurers split the pool by everything they can observe", STOCK),
                 ("price everyone the same and the best customers leave", CLAIM),
                 ("prices chase costs, a year or two behind", EXP)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Pricing, then. <bookmark mark='a'/> A price is the chance of a claim times its size, plus costs and a margin. "
             "<bookmark mark='b'/> Insurers split the pool by everything they can observe. <bookmark mark='c'/> Price everyone "
             "the same and the best customers leave. <bookmark mark='d'/> And prices chase costs, a year or two behind.",
             base=[head("Pricing"), tag], steps=list(g))
