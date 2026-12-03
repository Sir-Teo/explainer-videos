from __future__ import annotations

from videos.industry.industry15.common import *  # noqa: F403

PACK = GROUP_COL["packaging"]


def _probe():
    w = draw.wafer(0.72, 0.15, DIE)
    for k in (3, 11, 17, 26):
        if k < len(w.dies):
            w.dies[k].set_fill(DEFECT, opacity=1)
    needle = VGroup(Line([0.5, 1.05, 0], [0.12, 0.1, 0], stroke_color=GREY_A, stroke_width=3),
                    Rectangle(width=0.5, height=0.16, stroke_width=0, fill_color=SILICON, fill_opacity=1).move_to([0.62, 1.1, 0]))
    return VGroup(w, needle)


def _saw():
    return VGroup(*[Square(0.3, stroke_width=0, fill_color=DIE, fill_opacity=0.9).move_to([0.42 * i, 0.42 * j, 0])
                    for i in (-1, 0, 1) for j in (-1, 0, 1)])


def _attach():
    base = RoundedRectangle(corner_radius=0.05, width=1.5, height=1.1, stroke_width=0, fill_color="#2F6B4F", fill_opacity=1)
    die = Square(0.55, stroke_width=0, fill_color=DIE, fill_opacity=1)
    pads, wires = VGroup(), VGroup()
    for k in range(4):
        x = -0.21 + 0.14 * k
        for s in (1, -1):
            pad = Square(0.07, stroke_width=0, fill_color=PRICE, fill_opacity=1).move_to([x * 1.9, s * 0.46, 0])
            pads.add(pad)
            wires.add(ArcBetweenPoints([x, s * 0.24, 0], [x * 1.9, s * 0.46, 0], angle=-s * 0.9, stroke_color=PRICE,
                                       stroke_width=1.6))
    return VGroup(base, die, pads, wires)


def _tested():
    c = draw.chip(0.95, DIE)
    tick = VMobject(stroke_color=GOOD, stroke_width=7).set_points_as_corners([[-0.22, 0.0, 0], [-0.05, -0.18, 0], [0.26, 0.2, 0]])
    return VGroup(c, tick)


class Packaging(VoiceoverScene):
    def construct(self):
        card(self, 9, "Packaging and test", "What happens to a chip after the fab?",
             "Chapter nine. Packaging and test.", lit=("make", "dollar"))
        self.steps()
        self.who()
        self.margins()
        self.advanced()
        self.where()
        self.lesson()

    def steps(self):
        fl = flow(["probe every die", "saw the wafer", "attach and wire", "seal in a package", "final test"],
                  colors=[DIE, SILICON, PRICE, PACK, GOOD], width=12.6, h=0.75, size=16, y=-1.45)
        pics = [_probe(), _saw(), _attach(), draw.chip(0.95, PACK), _tested()]
        for p, box in zip(pics, fl):
            p.scale_to_fit_height(min(p.height, 1.5)).move_to([box[0].get_center()[0], 0.55, 0])
        fe = tx("the front end: the fab", 15, GREY_B).move_to([-4.6, 2.45, 0])
        be = VGroup(Line([-6.3, -2.25, 0], [6.3, -2.25, 0], stroke_color=PACK, stroke_width=3),
                    tx("the back end: packaging and test", 17, PACK, bold=True).move_to([0, -2.6, 0]))
        hd = head("After the fab: the back end")
        src = source("Amkor Technology, Form 10-K 2025 (Item 1: packaging and test services); ASE Technology, Form 20-F 2025",
                     size=12)
        beat(self,
             "A finished wafer is not yet a product. <bookmark mark='a'/> First every die on it is tested with fine "
             "needles, a step called probing, and the bad ones are marked. <bookmark mark='b'/> Then the wafer is sawn "
             "apart. <bookmark mark='c'/> Each good die is fixed to a base and wired to it, so its signals can reach the "
             "outside world. <bookmark mark='d'/> It is sealed in a package, which protects it and carries away its heat. "
             "<bookmark mark='e'/> And it is tested again, at speed and at temperature, before it is sold. The industry "
             "calls the fab the front end, and all of this the back end.",
             base=[hd, src, fe, be], steps=[VGroup(b, p) for b, p in zip(fl, pics)])

    def who(self):
        K = R["packaging"]
        cols = {"TSMC": GROUP_COL["foundry"], "Amkor": PACK, "ASE": PACK}
        order = ("TSMC", "Amkor", "ASE")
        rows = hbars([(k, K["per_staff"][k] / 1000, cols[k], f"${K['per_staff'][k] / 1000:,.0f}k") for k in order],
                     max_value=1400, x0=-2.6, top=1.4, row=1.0, length=7.6, size=19, bar_h=0.6)
        crowd = draw.crowd(20, 0.32, PACK, cols=10).move_to([3.2, -2.0, 0])
        note = VGroup(tx(f"ASE: {K['ase_staff']:,.0f} employees,", 15, GREY_A),
                      tx(f"{K['ase_direct']:,.0f} of them in direct labour", 15, GREY_A)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.04).next_to(crowd, LEFT, buff=0.35)
        part = {4: "a quarter", 5: "a fifth", 6: "a sixth", 7: "a seventh", 8: "an eighth"}[
            round(K["per_staff"]["TSMC"] / K["per_staff"]["Amkor"])]
        hd = head("Revenue per employee, 2025")
        src = source("TSMC, Form 20-F 2025; ASE Technology, Form 20-F 2025 (US$ convenience translation); Amkor Technology, "
                     "Form 10-K 2025 (employees at year end)", size=12)
        beat(self,
             "Some chipmakers do their own back end. Much of it is done by specialists, the outsourced assembly and test "
             "companies, known as OSATs. Two of them file accounts in America: ASE, in Taiwan, and Amkor, the largest "
             "with its headquarters in America, though it works mostly in Asia. Theirs is a different kind of factory. "
             f"<bookmark mark='a'/> TSMC took in about {K['per_staff']['TSMC'] / 1e6:.1f} million dollars of revenue for "
             f"each employee in 2025. <bookmark mark='b'/> Amkor took in about {part} of that, <bookmark mark='c'/> and "
             "ASE a little less. <bookmark mark='d'/> Packaging needs more hands and cheaper machines: ASE alone employs "
             f"about {words(K['ase_direct'] / 1000)} thousand people on its production lines.",
             base=[hd, src, rows.axis], steps=[rows[0], rows[1], rows[2], VGroup(crowd, note)])

    def margins(self):
        K = R["packaging"]
        cols = {"TSMC": GROUP_COL["foundry"], "ASE, testing": PACK, "ASE, packaging": PACK, "Amkor": PACK}
        rows = hbars([(k, v, cols[k], f"{v:.1f}%") for k, v in K["gm"].items()], max_value=65, x0=-2.6, top=2.05,
                     row=0.72, length=7.2, size=18, bar_h=0.48)
        q = quote(["'the historical downward pressure on the prices of our packaging and test services'",
                   "'we typically do not have long-term contracts that permit us to impose price adjustments'"],
                  "Amkor Technology, Form 10-K 2025, risk factors", size=16, width=11.4).move_to([0, -2.0, 0])
        hd = head("Gross margin, 2025: what is left of each dollar of sales after the cost of making it")
        src = source("TSMC, Form 20-F 2025; ASE Technology, Form 20-F 2025 (by service); Amkor Technology, Form 10-K 2025",
                     size=12)
        beat(self,
             "And they keep far less of each dollar. Gross margin is what is left of a dollar of sales after the cost of "
             f"making what was sold. <bookmark mark='a'/> TSMC kept about {words(K['gm']['TSMC'])} cents. "
             f"<bookmark mark='b'/> ASE kept about {words(K['gm']['ASE, testing'])} on testing, whose machines cost more "
             f"<bookmark mark='c'/> and about {words(K['gm']['ASE, packaging'])} on packaging. <bookmark mark='d'/> Amkor, "
             f"about {words(K['gm']['Amkor'])}. <bookmark mark='e'/> Amkor's filing names the reason: steady pressure on "
             "its prices, and few long-term contracts. Its customers usually send their own wafers, which stay theirs; it "
             "sells a service, and many firms can offer the same one.",
             base=[hd, src, rows.axis], steps=[*rows, q])

    def advanced(self):
        K = R["packaging"]
        pk = draw.chip_package(4.6, die=DIE, hbm=LIGHT).move_to([-3.3, 0.15, 0])
        la = tx("processor dies", 17, DIE, bold=True).move_to([-3.3, 2.45, 0])
        lb = tx("stacks of high-bandwidth memory", 17, LIGHT, bold=True).move_to([-3.3, -2.0, 0])
        lc = tx("all on a silicon interposer", 17, PRICE, bold=True).move_to([-3.3, -2.55, 0])
        a = VGroup(la, Line(la.get_bottom(), pk[1][0].get_top(), stroke_color=DIE, stroke_width=1.5))
        b = VGroup(lb, Line(lb.get_top(), pk[3][0].get_bottom(), stroke_color=LIGHT, stroke_width=1.5))
        c = VGroup(lc, pk[0].copy().set_fill(opacity=0).set_stroke(PRICE, width=4))
        bars = vbars([("TSMC: packaging, test,\nmasks and other", K["tsm_other"], GROUP_COL["foundry"], f"${K['tsm_other']:.0f}bn"),
                      ("Amkor: all sales", K["amkr_rev"], PACK, f"${K['amkr_rev']:.1f}bn")],
                     base_y=-2.1, height=3.4, width=1.2, gap=1.0, size=16, max_value=18)
        bars.move_to([3.6, -0.3, 0])
        hd = head("Inside an AI accelerator's package")
        src = source("Amkor Technology, Form 10-K 2025 (2.5D packaging); TSMC, Form 20-F 2025 (wafers 86% of revenue; "
                     "CoWoS and SoIC services); NVIDIA, Form 10-K FY2026", size=12)
        tag = estimate_tag("drawing: an illustration, not to scale", size=12)
        beat(self,
             "Packaging used to be the cheap end of the business. The AI accelerator changed that. "
             "<bookmark mark='a'/> In the middle sit one or two big processor dies. <bookmark mark='b'/> Around them, "
             "stacks of high-bandwidth memory: memory chips piled on top of one another and wired straight through, so "
             "the processor can be fed data fast enough. <bookmark mark='c'/> They sit side by side on a thin slice of "
             "silicon called an interposer, laced with wiring far finer than any circuit board's. Amkor calls this two "
             "and a half D packaging. TSMC makes its own version, called CoWoS, and Nvidia's annual report names it among "
             "the services it buys. <bookmark mark='d'/> Packaging, testing, masks and its other services brought TSMC "
             f"about {words(K['tsm_other'])} billion dollars in 2025, more than twice Amkor's entire sales.",
             base=[hd, src, tag, pk], steps=[a, b, c, bars])

    def where(self):
        K = R["packaging"]
        asia, eu = int(round(K["amkr_asia"])), 4
        cells = VGroup()
        for k in range(100):
            col = DIE if k < asia else (LIGHT if k < asia + eu else PRICE)
            cells.add(RoundedRectangle(corner_radius=0.03, width=0.3, height=0.3, stroke_width=0, fill_color=col,
                                       fill_opacity=1).move_to([0.36 * (k % 10), -0.36 * (k // 10), 0]))
        cells.move_to([-3.7, -0.2, 0])
        key = VGroup(*[VGroup(Square(0.2, stroke_width=0, fill_color=c, fill_opacity=1), tx(t, 14, GREY_A)).arrange(RIGHT, buff=0.1)
                       for c, t in ((DIE, "Asia-Pacific"), (LIGHT, "Europe"), (PRICE, "United States"))]).arrange(
            RIGHT, buff=0.35).next_to(cells, DOWN, buff=0.3)
        cl = tx(f"Amkor's {K['amkr_staff']:,.0f} employees, per hundred", 15, GREY_A).next_to(cells, UP, buff=0.25)
        us = VGroup(cells[-1].copy().set_stroke(WHITE, width=3), key)
        f1 = draw.chip_fab(2.0, accent=PACK).move_to([2.2, 1.0, 0])
        t1 = VGroup(tx("Amkor, Arizona", 17, PACK, bold=True), tx("building since 2025", 14, GREY_A),
                    tx(f"up to ${K['amkr_chips'] * 1000:.0f}m of CHIPS Act grants", 14, PRICE)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.04).next_to(f1, RIGHT, buff=0.3)
        f2 = draw.chip_fab(2.0, accent=DIE).move_to([2.2, -1.6, 0])
        t2 = VGroup(tx("TSMC, United States", 17, DIE, bold=True), tx("two advanced packaging plants", 14, GREY_A),
                    tx(f"in a ${K['us']:.0f}bn American plan", 14, PRICE)).arrange(DOWN, aligned_edge=LEFT, buff=0.04).next_to(
            f2, RIGHT, buff=0.3)
        hd = head("Where the back end is")
        src = source("Amkor Technology, Form 10-K 2025 (employees by region; CHIPS Act award); TSMC, Form 6-K of 4 March 2025",
                     size=12)
        beat(self,
             "The back end is even more Asian than the front. <bookmark mark='a'/> Of every hundred people Amkor employs, "
             f"about {words(K['amkr_asia'])} work in Asia, <bookmark mark='b'/> and about one in the United States, where "
             "the company has its headquarters. <bookmark mark='c'/> That is starting to change at the top of the market. "
             "Amkor began building a plant in Arizona in 2025, with the promise of a CHIPS Act grant, "
             "<bookmark mark='d'/> and TSMC's American plan includes two advanced packaging plants. A chip "
             "whose wafer is made in Arizona, but which must cross the Pacific to be packaged, is only half made at home.",
             base=[hd, src, cl], steps=[cells, us, VGroup(f1, t1), VGroup(f2, t2)])

    def lesson(self):
        lines = [("after the fab, every chip is probed, cut, wired, sealed and tested", DIE),
                 ("most of that is a service business on thin margins, in Asia", PACK),
                 ("the AI accelerator made packaging a frontier technology again", LIGHT)]
        g = VGroup(*[tx(t, 21, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, 0.2, 0])
        beat(self,
             "What the back end adds up to. <bookmark mark='a'/> Every chip passes through it on the way to a customer. "
             "<bookmark mark='b'/> For most chips it is a low-margin service, done in Asia by companies that compete on "
             "price. <bookmark mark='c'/> But for the most valuable chips of all, packaging has become as hard as the fab, "
             "and the few who can do it are as scarce.",
             base=[head("Packaging and test")], steps=list(g))
