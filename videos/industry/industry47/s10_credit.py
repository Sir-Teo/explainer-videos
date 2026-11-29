from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Credit(VoiceoverScene):
    def construct(self):
        card(self, 8, "Private credit and the insurers", "Why are buyout firms now mostly lenders?",
             "Chapter eight. Private credit: lending moved out of the banks, into funds, and the insurers that fund them.",
             lit=("make", "change"))
        self.what()
        self.segments()
        self.others()
        self.bdc()
        self.funding()
        self.floating()
        self.lesson()

    def what(self):
        bank = VGroup(draw.bank_building(1.3, color=MARKET, sign="BANK"), tx("the old way: a bank arranges, sells the loan on", 15, MARKET, bold=True)
                      ).arrange(DOWN, buff=0.12).move_to([-4.0, 0.6, 0])
        fund = VGroup(RoundedRectangle(width=2.2, height=1.4, corner_radius=0.12, stroke_color=CREDIT, stroke_width=3, fill_color=CREDIT, fill_opacity=0.12),
                      tx("a credit fund", 17, CREDIT, bold=True)).move_to([0.2, 0.6, 0])
        fund[1].move_to(fund[0])
        co = VGroup(draw.factory(1.3), tx("a company, often owned by a buyout fund", 14, GREY_A)).arrange(DOWN, buff=0.1).move_to([5.0, 0.6, 0])
        ar = Arrow(fund.get_right(), co.get_left(), buff=0.15, color=CREDIT)
        al = tx("lends directly, holds to the end", 14, CREDIT).next_to(ar, UP, buff=0.08)
        note = tx("floating interest, set a few points above the market rate; covenants negotiated privately", 16, GREY_A).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> A bank used to arrange a buyout's loan and sell it on. <bookmark mark='b'/> Now, more and more, "
             "a fund run by an asset manager <bookmark mark='c'/> lends directly to the company, which is often owned by a "
             "buyout fund, and holds the loan until it is repaid. <bookmark mark='d'/> The interest floats a few points above "
             "the market rate, and the terms are negotiated in private. The industry calls it private credit.",
             base=[tag], steps=[bank, fund, VGroup(co, ar, al), note])

    def segments(self):
        C = R["credit"]
        items = [("Credit & Insurance", C["bx_credit"], CREDIT, bn(C["bx_credit"], 0)), ("Private Equity", C["bx_pe"], EQUITY, bn(C["bx_pe"], 0)),
                 ("Real Estate", C["bx_re"], LP, bn(C["bx_re"], 0))]
        rows = hbars(items, max_value=480, x0=0.4, top=1.4, row=0.95, length=5.6, size=18, bar_h=0.5)
        hd = tx("Blackstone's segments: total assets under management, end of 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Blackstone, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> At Blackstone, the credit and insurance business, {C['bx_credit']:.0f} billion dollars, is now "
             f"the largest, <bookmark mark='b'/> ahead of private equity at {C['bx_pe']:.0f} billion <bookmark mark='c'/> and "
             f"property at {C['bx_re']:.0f}. It grew by 67 billion in 2025 alone.",
             base=[rows.axis, hd, src], steps=list(rows))

    def others(self):
        C = R["credit"]
        items = [("Ares: Credit Group", get("ar47.credit"), CREDIT, bn(get("ar47.credit"), 0)), ("Ares: everything else", C["ares"] - get("ar47.credit"), MARKET,
                                                                                                    bn(C["ares"] - get("ar47.credit"), 0)),
                 ("KKR: Credit and Liquid Strategies", C["kkr_credit"], CREDIT, bn(C["kkr_credit"], 0)), ("KKR: everything else", get("kk47.aum") - C["kkr_credit"],
                                                                                                          MARKET, bn(get("kk47.aum") - C["kkr_credit"], 0))]
        rows = hbars(items, max_value=480, x0=1.0, top=1.6, row=0.85, length=5.0, size=17, bar_h=0.45)
        hd = tx("Two more firms, end of 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Ares Management and KKR & Co., Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Ares has {get('ar47.credit'):.0f} billion dollars in its credit group, "
             f"<bookmark mark='b'/> two thirds of its assets. <bookmark mark='c'/> KKR, the buyout pioneer, has {C['kkr_credit']:.0f} "
             "billion in credit, <bookmark mark='d'/> against the rest of its business. The firms that once borrowed to buy "
             "companies now lend to them.",
             base=[rows.axis, hd, src], steps=list(rows))

    def bdc(self):
        C = R["credit"]
        ser = {"total investment income": (C["arcc"], CREDIT), "net income": (C["arcc_profit"], EQUITY)}
        ch = line_chart(ser, x=(2020, 2025), y=(0, 3.5), xticks=list(range(2020, 2026)), yticks=[0, 1, 2, 3], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.0f}bn", ylabel="Ares Capital, a listed private credit fund", width=8.4, height=4.2, center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("Ares Capital, Forms 10-K via SEC company facts", size=12)
        beat(self,
             "Some private credit funds are listed, so their accounts are public. The largest is Ares Capital, a business "
             "development company: a fund, listed on the stock exchange, that lends to mid-sized American companies. "
             f"<bookmark mark='a'/> Its interest and fees doubled from {C['arcc'][2020]:.1f} billion dollars in 2020 to "
             f"{C['arcc'][2025]:.1f} billion in 2025. <bookmark mark='b'/> Its net income, after "
             f"costs and losses, was {C['arcc_profit'][2025]:.1f} billion.",
             base=[ch.frame, src], steps=[VGroup(L["total investment income"], Lb["total investment income"]), VGroup(L["net income"], Lb["net income"])])

    def funding(self):
        C = R["credit"]
        um = draw.umbrella(1.6, color=CARRY).move_to([-4.8, 0.6, 0])
        ul = tx("annuities and life policies", 15, CARRY, bold=True).next_to(um, DOWN, buff=0.2)
        ins = VGroup(RoundedRectangle(width=2.4, height=1.2, corner_radius=0.12, stroke_color=CARRY, stroke_width=3, fill_color=CARRY, fill_opacity=0.12),
                     tx("the insurer it owns", 16, CARRY, bold=True)).move_to([-1.0, 0.6, 0])
        ins[1].move_to(ins[0])
        cr = VGroup(RoundedRectangle(width=2.4, height=1.2, corner_radius=0.12, stroke_color=CREDIT, stroke_width=3, fill_color=CREDIT, fill_opacity=0.12),
                    tx("its credit funds", 16, CREDIT, bold=True)).move_to([3.0, 0.6, 0])
        cr[1].move_to(cr[0])
        a1 = Arrow(ul.get_right() + UP * 0.6, ins.get_left(), buff=0.15, color=GREY_B)
        a2 = Arrow(ins.get_right(), cr.get_left(), buff=0.15, color=GREY_B)
        c = tx(f"Athene: {bn(C['athene'], 0)} managed by Apollo; Global Atlantic: {bn(C['ga'], 0)} of KKR's assets", 17, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Apollo Global Management and KKR & Co., Forms 10-K for 2025; the chain is this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Where does the lending money come from? Increasingly from insurance. People buy annuities and "
             "life policies; <bookmark mark='b'/> the insurer must invest the premiums for decades; <bookmark mark='c'/> and if "
             "the insurer belongs to a firm with credit funds, much of that money becomes private loans. <bookmark mark='d'/> "
             f"Apollo manages {C['athene']:.0f} billion dollars for Athene; Global Atlantic supplies {C['ga']:.0f} billion of KKR's "
             "assets.",
             base=[src], steps=[VGroup(um, ul), VGroup(ins, a1), VGroup(cr, a2), c])

    def floating(self):
        fl = get("ar47.float")
        pie = VGroup(Circle(radius=1.5, stroke_width=0, fill_color=MARKET, fill_opacity=0.35),
                     Sector(radius=1.5, angle=TAU * fl / 100, start_angle=PI / 2, stroke_width=0, fill_color=CREDIT, fill_opacity=0.95)).move_to([-3.4, 0.2, 0])
        lab = tx(f"{fl}%", 30, "#0E1117", bold=True).move_to(pie.get_center() + np.array([0.3, -0.3, 0]))
        g = VGroup(tx("of Ares's credit assets pay a floating rate", 18, CREDIT, bold=True),
                   tx("when rates rise, the lender earns more", 16, GREY_A), tx("and the borrower, often a buyout, pays more", 16, GREY_A),
                   tx("the test comes in a recession: loans that never trade", 16, GREY_A), tx("are valued by the funds that hold them", 16, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.6, 0.2, 0])
        src = source("Ares Management, Form 10-K for 2025; the consequences are this series' reading", size=12)
        beat(self,
             f"<bookmark mark='a'/> Most of these loans float: {fl} per cent of Ares's credit assets, by its own count. "
             "<bookmark mark='b'/> When rates rose after 2022, the lenders earned more and the borrowers, many of them companies "
             "owned by buyout funds, paid more. In this series' reading, the real test of private credit is a recession: these "
             "loans rarely trade, so their value is whatever the funds that hold them say until they are repaid, or not.",
             base=[src], steps=[VGroup(pie, lab), g])

    def lesson(self):
        lines = [("private credit: funds lend directly and hold the loans", CREDIT),
                 ("the buyout firms' credit businesses now rival their buyouts", EQUITY),
                 ("insurers' long-term money funds much of the lending", CARRY),
                 ("floating rates and private valuations: the test is a recession", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> in private credit, funds lend directly and hold the loans. <bookmark mark='b'/> The buyout "
             "firms' credit businesses now rival their buyouts. <bookmark mark='c'/> Insurers' long-term money funds much of the "
             "lending. <bookmark mark='d'/> And with floating rates and private valuations, the real test is a recession.",
             base=[head("Private credit and the insurers"), tag], steps=list(g))
