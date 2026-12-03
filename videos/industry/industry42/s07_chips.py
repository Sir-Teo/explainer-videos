from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Chips(VoiceoverScene):
    def construct(self):
        card(self, 6, "The chip layer", "Why does one chip designer keep so much of the money?",
             "Chapter six. The chip layer: the designer that keeps most of the money, and the memory that became the bottleneck.",
             lit=("moat", "made"))
        self.revenue()
        self.margin()
        self.package()
        self.memory()
        self.rivals()
        self.lesson()

    def revenue(self):
        nv = R["chips"]["nv"]
        ys = [y for y in sorted(nv) if y >= 2016]
        items = [(f"FY{y}", nv[y]["rev"], CHIP, bn(nv[y]["rev"], 0)) for y in ys]
        bars = vbars(items, base_y=-2.0, height=3.8, width=0.8, gap=0.35, size=14, max_value=220)
        bars.move_to([-0.4, -0.4, 0])
        hd = tx("Nvidia's revenue, fiscal years to January, $bn", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("NVIDIA, Forms 10-K via SEC company facts", size=12)
        beat(self,
             f"<bookmark mark='a'/> For most of its life Nvidia was a maker of graphics cards for gamers: {nv[2016]['rev']:.0f} "
             f"billion dollars of sales in the year to January 2016. <bookmark mark='b'/> In the year to January 2026, "
             f"{nv[2026]['rev']:.0f} billion. Nearly all of the growth is chips for data centres.",
             base=[hd, src], steps=[VGroup(*bars[:7]), VGroup(*bars[7:])])

    def margin(self):
        nv = R["chips"]["nv"]
        gm = {y: 100 * v["gm"] for y, v in nv.items() if y >= 2016}
        ch = line_chart({"Nvidia's gross margin": (gm, CHIP)}, x=(2016, 2026), y=(40, 80), xticks=[2016, 2018, 2020, 2022, 2024, 2026],
                        yticks=[40, 50, 60, 70, 80], xfmt=lambda v: f"FY{int(v)}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="revenue less the cost of making the chips, as a share of revenue", width=8.4, height=4.2, center=(-1.0, -0.45))
        mk = marker(ch.ax, 2026, gm[2026], f"FY2026: {gm[2026]:.0f}% (after a $4.5bn charge for China)", CHIP, side=DOWN)
        src = source("NVIDIA, Forms 10-K via SEC company facts", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> And it kept more of each dollar as it grew: a gross margin of about {gm[2016]:.0f} per cent "
             f"a decade ago, {gm[2025]:.0f} per cent two years ago. <bookmark mark='b'/> Last year's dipped to {gm[2026]:.0f}, "
             "partly because of a charge of four and a half billion dollars when it could no longer sell a chip designed for "
             "China. A manufacturer with margins like a software company's is one whose customers have no ready substitute. "
             "Nvidia's moat is not one chip but three things together: its chips, the networking that joins thousands of them "
             "into one machine, and the software that developers have written for them over many years.",
             base=[ch.frame, src], steps=[VGroup(L["Nvidia's gross margin"], Lb["Nvidia's gross margin"]), mk])

    def package(self):
        pk = draw.chip_package(4.4).move_to([-2.0, 0.2, 0])
        la = tx("the processor: designed by Nvidia, made by foundries such as TSMC", 17, CHIP, bold=True).move_to([3.4, 2.2, 0])
        lb = tx("high-bandwidth memory, in stacks: Micron, SK Hynix, Samsung", 17, MEM, bold=True).move_to([2.6, -2.3, 0])
        a = VGroup(la, Line(la.get_bottom(), pk[1][1].get_center(), stroke_color=CHIP, stroke_width=1.5))
        b = VGroup(lb, Line(lb.get_top(), pk[3][4].get_center(), stroke_color=MEM, stroke_width=1.5))
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Look inside one of the accelerators. <bookmark mark='a'/> In the middle, the processor itself, designed by Nvidia "
             "and made by foundries such as Taiwan's TSMC, the subject of Part 15. <bookmark mark='b'/> Around it, stacks of a special memory, "
             "high-bandwidth memory, that feed it data fast enough. A model's size is limited by memory as much as by "
             "arithmetic, which is why the makers of memory have been the surprise winners of the boom.",
             base=[pk, tag], steps=[a, b])

    def memory(self):
        Ch = R["chips"]
        items = [("Micron's cloud memory unit, fiscal 2024", Ch["cmbu24"], MEM, bn(Ch["cmbu24"], 1)),
                 ("fiscal 2026", Ch["cmbu"], MEM, bn(Ch["cmbu"], 1)),
                 ("all of Micron, fiscal 2025", Ch["mu25"], RIVAL, bn(Ch["mu25"], 1)),
                 ("all of Micron, fiscal 2026", Ch["mu"], STOCK, bn(Ch["mu"], 1))]
        rows = hbars(items, max_value=140, x0=0.6, top=1.4, row=0.95, length=5.0, size=16, bar_h=0.55)
        hd = tx("Memory: Micron's revenue, $bn (years to early September)", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Micron Technology, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Micron's unit that sells memory to the big clouds took in "
             f"{Ch['cmbu24']:.1f} billion dollars two years ago <bookmark mark='b'/> and {Ch['cmbu']:.1f} billion in the year to "
             f"September. <bookmark mark='c'/> The whole company went from {Ch['mu25']:.0f} billion <bookmark mark='d'/> to "
             f"{Ch['mu']:.0f} billion in one year. AI's appetite for memory lifted the whole company, not only the part "
             "that sells to the clouds.",
             base=[rows.axis, hd, src], steps=list(rows))

    def rivals(self):
        Ch = R["chips"]
        o = Ch["others"]
        items = [("Nvidia, fiscal 2026", Ch["rev26"], CHIP, bn(Ch["rev26"], 0)),
                 ("Broadcom: custom chips for the clouds, networking", o["AVGO"], CLOUD, bn(o["AVGO"], 0)),
                 ("AMD: rival accelerators and processors", o["AMD"], LOSS, bn(o["AMD"], 0)),
                 ("Marvell: custom chips, networking", o["MRVL"], RIVAL, bn(o["MRVL"], 0))]
        rows = hbars(items, max_value=220, x0=1.2, top=1.4, row=0.95, length=4.6, size=16, bar_h=0.55)
        hd = tx("The chip designers' revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Forms 10-K via SEC company facts (whole companies, not only AI)", size=12)
        beat(self,
             "<bookmark mark='a'/> Nvidia's rivals are far smaller. <bookmark mark='b'/> Broadcom designs custom chips with the "
             "clouds themselves, and the networks that join them; <bookmark mark='c'/> AMD sells rival "
             "accelerators; <bookmark mark='d'/> Marvell, custom chips too. Each cloud would like a second source: Amazon's "
             "filings already speak of contracts tied to the performance of its own AWS chips.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("the chip designer keeps the most of each AI dollar", CHIP),
                 ("its moat: the chips, the networking and the software together", STOCK),
                 ("memory became the bottleneck, and its makers boomed", MEM),
                 ("the clouds are designing their own chips to escape", CLOUD)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> the chip designer keeps the most of each dollar. <bookmark mark='b'/> Its moat is the "
             "chips, the networking and the software together. <bookmark mark='c'/> Memory became the bottleneck. "
             "<bookmark mark='d'/> And its biggest customers are trying to design their way out.",
             base=[head("The chip layer"), tag], steps=list(g))
