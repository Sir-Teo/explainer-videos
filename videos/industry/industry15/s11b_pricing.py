from __future__ import annotations

from videos.industry.industry15.common import *  # noqa: F403


def _column(pic, title, lines, col, x):
    pic.scale_to_fit_height(min(pic.height, 1.3))
    if pic.width > 2.6:
        pic.scale_to_fit_width(2.6)
    pic.move_to([x, 1.15, 0])
    t = VGroup(tx(title, 21, col, bold=True), *[tx(s_, 15, GREY_A) for s_ in lines]).arrange(DOWN, buff=0.08)
    t.move_to([x, -0.75, 0], aligned_edge=UP)
    return VGroup(pic, t)


def _swing(w=1.9, h=0.9, col=PRICE):
    xs = np.linspace(-w / 2, w / 2, 40)
    ys = 0.45 * h * (np.sin(xs * 5.1) + 0.6 * np.sin(xs * 11.3 + 1.0)) / 1.6
    return VMobject(stroke_color=col, stroke_width=4).set_points_as_corners([[x, y, 0] for x, y in zip(xs, ys)])


class Pricing(VoiceoverScene):
    def construct(self):
        card(self, 12, "Who sets the price", "Who sets the price of a chip?",
             "Chapter twelve. Who sets the price.", lit=("unit", "dollar"))
        self.four()
        self.foundry()
        self.memory()
        self.contracts()
        self.catalogue()
        self.ladder()
        self.lesson()

    def four(self):
        mem = VGroup(draw.chip(1.0, GROUP_COL["memory"]), _swing().shift(DOWN * 0.95))
        cols = [_column(draw.wafer(0.7, 0.14, DIE), "The contract", ["a foundry's wafer price,", "agreed customer by customer"],
                        GROUP_COL["foundry"], -4.8),
                _column(mem, "The market", ["memory: a commodity price", "that swings with supply"], GROUP_COL["memory"], -1.6),
                _column(VGroup(*[draw.price_tag(t, 0.75, PRICE) for t in ("$0.40", "$2.10", "$9.75")]).arrange(DOWN, buff=0.12),
                        "The catalogue", ["tens of thousands of parts", "at list prices"], GROUP_COL["integrated"], 1.6),
                _column(draw.gpu_board(2.2, GROUP_COL["fabless"]), "The scarce product", ["an accelerator, priced at", "what buyers will pay"],
                        GROUP_COL["fabless"], 4.8)]
        hd = head("Four ways a chip gets its price")
        beat(self,
             "A chip has no single price. Prices in this industry are set in at least four different ways. "
             "<bookmark mark='a'/> A foundry agrees a price for its wafers with each customer. <bookmark mark='b'/> Memory "
             "trades almost like a commodity, at whatever buyers will pay this quarter. <bookmark mark='c'/> The analog "
             "makers sell from a catalogue of tens of thousands of parts. <bookmark mark='d'/> And a scarce accelerator is "
             "priced at what it is worth to the few who can use it, for as long as no one else can make one.",
             base=[hd], steps=cols)

    def foundry(self):
        P = R["pricing"]
        pic = pictogram(P["wafer_share"], 100, cols=10, cell=0.34, color=GROUP_COL["foundry"]).move_to([-4.3, 0.1, 0])
        pl = tx(f"wafers: {P['wafer_share']:.0f}% of TSMC's revenue, 2025", 15, GREY_A).next_to(pic, DOWN, buff=0.25)
        q = quote(["'We establish pricing levels for specific periods of time with our",
                   "customers, some of which are subject to adjustment during the",
                   "course of that period to take into account market conditions'"],
                  "TSMC, Form 20-F 2025", size=16, width=7.4).move_to([2.4, 1.35, 0])
        w = draw.wafer(0.9, 0.16, DIE).move_to([0.9, -1.55, 0])
        tag = draw.price_tag(f"${round(P['per_wafer'], -2):,.0f}", 1.3, PRICE).next_to(w, RIGHT, buff=0.3)
        tl = tx("average revenue per wafer shipped, every node", 14, GREY_A).next_to(tag, RIGHT, buff=0.2)
        if tl.get_right()[0] > 6.9:
            tl.next_to(VGroup(w, tag), DOWN, buff=0.15)
        hd = head("The contract: the foundry's wafer")
        src = source("TSMC, Form 20-F 2025 (wafer sales' share of net revenue; pricing; shipments)", size=12)
        beat(self,
             f"Start with the foundry. <bookmark mark='a'/> Wafers made about {words(P['wafer_share'])} per cent of TSMC's "
             "revenue in 2025; the rest came mainly from packaging and test, masks and design services. "
             "<bookmark mark='b'/> Its annual report describes its pricing in one sentence: it sets price levels with each "
             "customer for a period of time, and some of them are adjusted during that period for market conditions. "
             f"<bookmark mark='c'/> On average it came to about {words(P['per_wafer'] / 1000)} thousand dollars for every "
             "wafer it shipped, old processes and new together, as chapter five showed. The price of a wafer on the newest "
             "node is not published, and every customer's is its own.",
             base=[hd, src, pl], steps=[pic, q, VGroup(w, tag, tl)])

    def memory(self):
        P = R["pricing"]
        lo, hi = P["mu_range"][1], P["mu_range"][0]

        def X(v):
            return -5.6 + (v + 60) / 280 * 10.6
        y0 = 1.25
        axis = Line([X(-60), y0, 0], [X(220), y0, 0], stroke_color=GREY_B, stroke_width=2)
        ticks = VGroup(*[VGroup(Line([X(v), y0 - 0.08, 0], [X(v), y0 + 0.08, 0], stroke_color=GREY_B, stroke_width=2),
                                tx(f"{v:+.0f}%" if v else "0", 13, GREY_B).move_to([X(v), y0 - 0.62, 0])) for v in (-50, 0, 100, 200)])
        down = Rectangle(width=X(0) - X(lo), height=0.42, stroke_width=0, fill_color=BAD, fill_opacity=0.9).move_to(
            [(X(lo) + X(0)) / 2, y0 + 0.28, 0])
        down.grow = RIGHT
        up = Rectangle(width=X(hi) - X(0), height=0.42, stroke_width=0, fill_color=GOOD, fill_opacity=0.9).move_to(
            [(X(0) + X(hi)) / 2, y0 + 0.28, 0])
        up.grow = LEFT
        rl = tx("yearly change in Micron's average selling prices, past five fiscal years: the range", 15, GREY_A).move_to([0, y0 + 0.85, 0])
        dram = VGroup(Triangle(fill_color=PRICE, fill_opacity=1, stroke_width=0).scale(0.11).rotate(PI).move_to([X(P["mu_dram"]), y0 + 0.62, 0]),
                      tx(f"DRAM, fiscal 2026: about +{P['mu_dram']:.0f}%", 14, PRICE, bold=True).move_to([X(P["mu_dram"]) - 1.3, y0 - 0.25, 0]))
        cols = {"fiscal 2024": GROUP_COL["memory"], "fiscal 2025": GROUP_COL["memory"], "fiscal 2026": PRICE}
        bars = vbars([(k, v, cols[k], f"{v:.0f}%") for k, v in P["mu_gm"].items()], base_y=-2.55, height=2.3, width=1.1, gap=0.7,
                     size=15, max_value=85)
        bars.move_to([-1.2, -1.45, 0])
        bl = tx("Micron's gross margin", 15, GREY_A).next_to(bars, RIGHT, buff=0.4)
        nv = tx(f"Nvidia's, fiscal 2026: {P['nvda_gm'][1]:.0f}%", 14, GROUP_COL["fabless"]).next_to(bl, DOWN, buff=0.15).align_to(bl, LEFT)
        hd = head("The market: memory")
        src = source("Micron Technology, Form 10-K for fiscal 2026 (to 3 September 2026); NVIDIA, Form 10-K FY2026", size=12)
        beat(self,
             "Memory is priced the opposite way. <bookmark mark='a'/> Micron's annual report says that over the past five "
             "years the yearly change in its average selling prices has ranged from a rise of about two hundred per cent "
             "to a fall of about fifty, and that in some years it sold below its cost of making. <bookmark mark='b'/> In "
             f"its latest year the average price of its DRAM, the working memory of computers, rose about "
             f"{words(P['mu_dram'])} per cent. "
             f"<bookmark mark='c'/> Its gross margin went from {words(P['mu_gm']['fiscal 2024'])} per cent two years "
             f"earlier to {words(P['mu_gm']['fiscal 2026'])}: higher than Nvidia's. Nothing about the chips changed that "
             "much. The scarcity did.",
             base=[hd, src, axis, ticks, rl], steps=[VGroup(down, up), dram, VGroup(bars, bl, nv)])

    def contracts(self):
        xs = np.linspace(-5.4, 2.0, 120)
        mkt = 0.55 + 1.25 * np.sin(xs * 0.95 + 0.4) + 0.35 * np.sin(xs * 2.7)
        lo_, hi_ = 0.0, 1.15
        mline = VMobject(stroke_color=PRICE, stroke_width=4).set_points_as_corners([[x, y, 0] for x, y in zip(xs, mkt)])
        mline.is_line = True
        cline = VMobject(stroke_color=DIE, stroke_width=5).set_points_as_corners(
            [[x, float(np.clip(y, lo_, hi_)), 0] for x, y in zip(xs, mkt)])
        cline.is_line = True
        band = VGroup(Rectangle(width=7.4, height=hi_ - lo_, stroke_width=0, fill_color=DIE, fill_opacity=0.12).move_to([-1.7, (lo_ + hi_) / 2, 0]),
                      DashedLine([-5.4, hi_, 0], [2.0, hi_, 0], stroke_color=DIE, stroke_width=2, dash_length=0.1),
                      DashedLine([-5.4, lo_, 0], [2.0, lo_, 0], stroke_color=DIE, stroke_width=2, dash_length=0.1),
                      tx("ceiling", 14, DIE).next_to([2.0, hi_, 0], RIGHT, buff=0.1),
                      tx("floor", 14, DIE).next_to([2.0, lo_, 0], RIGHT, buff=0.1))
        ml = tx("the market price", 15, PRICE, bold=True).move_to([-4.3, 2.35, 0])
        cl = tx("the contract price, kept inside the band", 15, DIE, bold=True).move_to([-2.6, -1.8, 0])
        q = quote(["'take-or-pay agreements, with binding commitments",
                   "for specific volumes over the multi-year contract",
                   "terms ... the majority ... having pricing that is",
                   "subject to minimum and maximum bands'"],
                  "Micron Technology, Form 10-K for fiscal 2026", size=15, width=3.8).move_to([5.0, 0.5, 0])
        hd = head("Memory's new contracts: volumes fixed, prices fenced")
        tag = estimate_tag("illustration of a price band, not Micron's prices", size=12)
        beat(self,
             "Now the biggest buyers are trying to tame that swing. <bookmark mark='a'/> A market price rises and falls "
             "with every glut and shortage. <bookmark mark='b'/> In its last two quarters Micron signed what it calls "
             "strategic customer agreements: take-or-pay contracts, in which a customer commits to buy fixed volumes for "
             "several years and must pay even for what it does not take, mostly at prices allowed to move only between a "
             "floor and a ceiling. <bookmark mark='c'/> The buyer gives up the bargains of the next glut to be sure of "
             "supply now; the seller gives up the top of the boom to be sure of its customers when the boom turns.",
             base=[hd, tag], steps=[VGroup(mline, ml), VGroup(band, cline, cl, mline.copy().set_stroke(opacity=0.35)), q])

    def catalogue(self):
        T = R["pricing"]["txn"]
        palette = [GROUP_COL["integrated"], DIE, GOOD, PRICE, LIGHT, "#F2A65A"]
        parts = VGroup(*[draw.chip(0.36, palette[(3 * i + i // 7) % len(palette)]) for i in range(30)]).arrange_in_grid(
            rows=2, buff=(0.22, 0.2)).move_to([0, 1.75, 0])
        cards = stat_cards([(f"{T['products'] / 1000:.0f},000+", "different products", GROUP_COL["integrated"]),
                            (f"{T['customers'] / 1000:.0f},000+", "customers", DIE),
                            (f"{T['direct']:.0f}%+", "of revenue sold direct, including TI.com", GOOD),
                            (f"{T['gm']:.0f}%", "gross margin, 2025", PRICE)], y=-0.95, size=36)
        hd = head("The catalogue: Texas Instruments")
        src = source("Texas Instruments, Form 10-K 2025 (Item 1: products, customers, sales channels; income statement)", size=12)
        beat(self,
             "Texas Instruments works the third way. <bookmark mark='a'/> It sells more than "
             f"{words(T['products'] / 1000)} thousand different products, mostly analog and power chips, "
             "<bookmark mark='b'/> to more than a hundred thousand customers. <bookmark mark='c'/> More than four-fifths "
             "of its revenue comes direct, much of it through its own website, rather than through distributors, and about "
             "half from customers outside its fifty largest. No single buyer can set its prices, and no single product "
             "matters much. <bookmark mark='d'/> Its gross "
             f"margin in 2025 was about {words(T['gm'])} per cent: the reward for owning a catalogue of thousands of small, "
             "durable prices instead of one big one.",
             base=[hd, src, parts], steps=list(cards))

    def ladder(self):
        L = R["pricing"]["ladder"]
        rows = hbars([(name, v, GROUP_COL[g], f"{v:.0f}%") for name, g, v in L], max_value=85, x0=-1.2, top=2.3,
                     row=0.62, length=6.6, size=17, bar_h=0.42)
        hd = head("Gross margin, latest year: who can be replaced?")
        src = source("Forms 10-K and 20-F: Micron (FY2026), NVIDIA (FY2026), TSMC, Texas Instruments, ASML, ASE Technology, "
                     "Amkor (2025)", size=12)
        beat(self,
             "Put the four side by side, with a toolmaker and the packagers, and you can read who holds the power to set "
             "a price. <bookmark mark='a'/> At the top in their latest years: Micron, at the peak of a boom, and Nvidia, "
             "whose accelerators had no ready substitute. <bookmark mark='b'/> Then TSMC, Texas Instruments and ASML, each "
             "the hard-to-replace supplier of something. <bookmark mark='c'/> At the bottom, the packagers, whose work many "
             "firms can do. Who sets the price comes down to who can be replaced.",
             base=[hd, src, rows.axis], steps=[VGroup(*rows[:2]), VGroup(*rows[2:5]), VGroup(*rows[5:])])

    def lesson(self):
        lines = [("the foundry: a contract price per wafer, customer by customer", GROUP_COL["foundry"]),
                 ("memory: a market price, now fenced by take-or-pay bands", GROUP_COL["memory"]),
                 ("analog: a catalogue of small, steady prices", GROUP_COL["integrated"]),
                 ("the scarce accelerator: what the buyer will pay", GROUP_COL["fabless"])]
        g = VGroup(*[tx(t, 21, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.1, 0])
        beat(self,
             "Four prices, then, and four kinds of power. <bookmark mark='a'/> The foundry negotiates. "
             "<bookmark mark='b'/> Memory takes what the market gives, and now hedges it. <bookmark mark='c'/> The "
             "catalogue spreads its risk across a hundred thousand buyers. <bookmark mark='d'/> And the scarce product "
             "names its price, until a rival can make one too.",
             base=[head("Who sets the price")], steps=list(g))
