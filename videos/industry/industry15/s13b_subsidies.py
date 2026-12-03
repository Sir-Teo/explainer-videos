from __future__ import annotations

from videos.industry.industry15.common import *  # noqa: F403

REGION = {"America": "#7EC8F5", "Europe": "#B58CFF", "Japan": "#E8554E", "China": "#F2A65A", "India": "#7BD88F"}


def _bar(x0, y, length, h, col, op=0.9):
    b = Rectangle(width=length, height=h, stroke_width=0, fill_color=col, fill_opacity=op).move_to([x0 + length / 2, y, 0])
    b.grow = LEFT
    return b


class Subsidies(VoiceoverScene):
    def construct(self):
        card(self, 15, "The subsidy race", "Can money move a chip industry?",
             "Chapter fifteen. The subsidy race.", lit=("change", "moat"))
        self.america()
        self.europe()
        self.japan()
        self.china()
        self.india()
        self.compare()
        self.works()
        self.lesson()

    def america(self):
        U = R["subsidies"]["us"]
        cap = draw.capitol(1.7, "#C9D3E0").move_to([-5.4, 1.45, 0])
        x0, L, y = -4.2, 9.6, 1.45
        k = L / U["fund"]
        whole = VGroup(_bar(x0, y, L, 0.62, SILICON, 0.5),
                       tx(f"CHIPS for America Fund: ${U['fund']:.0f}bn, fiscal 2022-2026", 15, WHITE).move_to([x0 + L / 2, y + 0.6, 0]))
        mfg = VGroup(_bar(x0, y, U["mfg"] * k, 0.62, PRICE),
                     tx(f"${U['mfg']:.0f}bn of grants to build plants", 16, PRICE, bold=True).move_to([x0 + U["mfg"] * k / 2, y - 0.62, 0]),
                     tx(f"${U['other']:.0f}bn: research and other", 13, GREY_B).move_to([x0 + U["mfg"] * k + U["other"] * k / 2, y - 0.62, 0]))
        awards = VGroup()
        for i, (who, amt) in enumerate((("TSMC Arizona", f"up to ${U['tsm']:.1f}bn"), ("Amkor, Arizona", f"up to ${U['amkr'] * 1000:.0f}m"))):
            f = draw.chip_fab(1.4, accent=PRICE)
            t = VGroup(tx(who, 16, WHITE, bold=True), tx(amt, 15, PRICE)).arrange(DOWN, aligned_edge=LEFT, buff=0.04)
            awards.add(VGroup(f, t).arrange(RIGHT, buff=0.25).move_to([-3.6 + 4.3 * i, -0.55, 0]))
        credit = vbars([("as enacted, 2022", U["credit"][0], SILICON, f"{U['credit'][0]:.0f}%"),
                        ("from 2026", U["credit"][1], PRICE, f"{U['credit'][1]:.0f}%")],
                       base_y=-2.9, height=1.35, width=0.9, gap=0.6, size=14, max_value=36)
        credit.move_to([4.6, -1.95, 0])
        cl = tx("investment tax credit", 14, GREY_A).next_to(credit, LEFT, buff=0.3)
        hd = head("America: the CHIPS Act")
        src = source("CHIPS Act of 2022 (Public Law 117-167, secs. 102 and 107); Public Law 119-21, sec. 70308; TSMC, Form 20-F "
                     "2025; Amkor Technology, Form 10-K 2025", size=12)
        beat(self,
             "Chapter fourteen showed governments writing cheques to single companies. Behind the cheques are national "
             "programmes, and every big chipmaking region now has one. <bookmark mark='a'/> America's CHIPS Act of 2022 "
             f"gave a new fund {words(U['fund'])} billion dollars over five years, <bookmark mark='b'/> "
             f"{words(U['mfg'])} billion of it for grants to build plants. <bookmark mark='c'/> That money is behind "
             "TSMC's award in Arizona, and Amkor's. <bookmark mark='d'/> The act also created a tax credit worth a quarter "
             "of what a company spends on chip plants and their machines, and a 2025 law raised it to "
             f"{words(U['credit'][1])} per cent from 2026. The grants are fixed sums; the credit grows with every dollar "
             "spent, so for the biggest builders it may well matter more.",
             base=[hd, src, cap], steps=[whole, mfg, awards, VGroup(credit, cl)])

    def europe(self):
        E = R["subsidies"]["eu"]
        bars = vbars([("the target for 2030", E["target"], GOOD, f"{E['target']:.0f}%"),
                      ("the forecast for 2030", E["forecast"], BAD, f"{E['forecast']:.1f}%")],
                     base_y=-2.5, height=3.6, width=1.4, gap=0.9, size=17, max_value=22)
        bars.move_to([-3.9, -0.45, 0])
        bl = tx("the EU's share of the world chip market", 15, GREY_A).next_to(bars, UP, buff=0.25)
        money = VGroup(VGroup(draw.coin_stack(12, r=0.2), draw.coin_stack(10, r=0.2), draw.coin_stack(11, r=0.2)).arrange(RIGHT, buff=0.12),
                       VGroup(tx(f"at least €{E['policy']:.0f}bn of", 18, PRICE, bold=True), tx("'policy-driven investment'", 15, GREY_A),
                              tx("to be matched by as much private money;", 15, GREY_A),
                              tx(f"the Commission: about {E['commission']:.0f}% of the public part", 15, GREY_A)).arrange(
                           DOWN, aligned_edge=LEFT, buff=0.05)).arrange(RIGHT, buff=0.35).move_to([2.9, 1.3, 0])
        q = quote(["the Chips Act strategy 'is very unlikely to be sufficient'",
                   "to reach the 20% target"], "European Court of Auditors, special report 12/2025", size=16,
                  width=6.4).move_to([2.9, -1.4, 0])
        hd = head("Europe: the Chips Act")
        src = source("European Commission, press release IP/23/4518 (21 September 2023); European Court of Auditors, special "
                     "report 12/2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Europe set itself a target: to double its share of the world's chip market, to "
             f"{words(E['target'])} per cent by 2030. <bookmark mark='b'/> Its Chips Act promised at least "
             f"{words(E['policy'])} billion euros of what it called policy-driven investment, to be matched by as much again "
             "from companies. But the European Commission itself supplies only about a tenth of the public money; the rest "
             "is national budgets, such as Germany's aid for TSMC's fab in Dresden. <bookmark mark='c'/> In 2025 the "
             "European Court of Auditors, which checks how the Union spends its money, reported a forecast that the share "
             f"would reach only about {words(E['forecast'])} per cent. <bookmark mark='d'/> The strategy, it concluded, is "
             "very unlikely to be enough.",
             base=[hd, src, bl], steps=[bars[0], money, bars[1], q])

    def japan(self):
        J = R["subsidies"]["jp"]
        x0, L, y = -5.6, 11.0, 1.55
        whole = VGroup(_bar(x0, y, L, 0.6, SILICON, 0.5),
                       tx(f"¥{J['yen'] / 1000:.2f} trillion, fiscal 2022-2030: about ${J['usd']:.1f}bn", 16, WHITE).move_to(
                           [x0 + L / 2, y + 0.6, 0]))
        spent = VGroup(_bar(x0, y, L * J["spent_share"], 0.6, BAD),
                       tx(f"paid out by March 2026: ¥{J['spent']:,.0f}bn", 15, BAD, bold=True).move_to(
                           [x0 + L * J["spent_share"] / 2, y - 0.6, 0]))
        fabs = VGroup()
        for i, (who, what) in enumerate((("JASM (TSMC)", "logic, Kumamoto"), ("Kioxia", "flash memory"), ("Micron", "DRAM"))):
            f = draw.chip_fab(2.0, accent=BAD if i != 1 else PRICE)
            t = VGroup(tx(who, 17, WHITE, bold=True), tx(what, 14, GREY_A)).arrange(DOWN, buff=0.04).next_to(f, DOWN, buff=0.15)
            fabs.add(VGroup(f, t).move_to([-4.2 + 4.2 * i, -1.45, 0]))
        hd = head("Japan: up to half the cost")
        src = source("NEDO, Specified Semiconductor Funding Program (budget, subsidy rate, certified plans, actual expenditure); "
                     "converted at ¥150 to the dollar (2025 average)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Japan set aside about {J['yen'] / 1000:.1f} trillion yen, about {words(J['usd'])} billion "
             "dollars, to pay up to half the cost of approved chip plants. <bookmark mark='b'/> By the end of its 2025 "
             f"financial year it had paid out a little under {words(100 * J['spent_share'] / 10)} tenths of it. "
             "<bookmark mark='c'/> The plants it chose to back are TSMC's in Kumamoto, run by its Japanese company JASM, "
             "and memory fabs of Kioxia and of America's Micron. Two of the three are foreign companies' fabs: Japan is "
             "paying for the chips to be made in Japan, whoever makes them.",
             base=[hd, src], steps=[whole, spent, fabs])

    def china(self):
        C = R["subsidies"]["cn"]
        fund = stat_cards([(f"¥{C['rmb']:.0f}bn", f"Big Fund III, May 2024: about ${C['usd']:.0f}bn", REGION["China"])],
                          y=1.6, size=40, span=6.0)
        fund.move_to([-3.4, 1.55, 0])
        coins = VGroup(*[draw.coin_stack(n_, r=0.18, color=REGION["China"]) for n_ in (8, 11, 14, 11, 8)]).arrange(
            RIGHT, buff=0.1, aligned_edge=DOWN).next_to(fund, RIGHT, buff=0.6)
        who = tx("19 founding investors, including the Ministry of Finance; paid in over ten years", 14, GREY_A).next_to(
            VGroup(fund, coins), DOWN, buff=0.2)
        rows = hbars([("SMIC", 100 * C["smic_share"], REGION["China"], f"{100 * C['smic_share']:.0f}%"),
                      ("TSMC", 100 * R["subsidies"]["tsm_capex_share"], GROUP_COL["foundry"],
                       f"{100 * R['subsidies']['tsm_capex_share']:.0f}%")],
                     max_value=100, x0=-3.2, top=-1.2, row=0.85, length=8.0, size=19, bar_h=0.52)
        rl = tx("spending on plant and equipment as a share of revenue, 2025", 15, GREY_A).next_to(rows, UP, buff=0.2).align_to(rows.axis, LEFT)
        hd = head("China: state equity")
        src = source("China Construction Bank, HKEX announcement of 27 May 2024; SMIC, 2025 annual results (HKEX); TSMC, Form "
                     "20-F 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> China's answer is state equity. In May 2024 a third national investment fund for the "
             f"chip industry was registered, with {C['rmb']:.0f} billion yuan of capital, about {words(C['usd'])} billion "
             "dollars, from nineteen founding investors, among them the Ministry of Finance and China Construction Bank. "
             "<bookmark mark='b'/> Under the export rules of chapter fourteen, China's chipmakers cannot freely buy the "
             "most advanced tools, so they build with what they can get, and they build a lot. The foundry SMIC spent "
             "about nine-tenths of its revenue on plant and equipment in 2025. <bookmark mark='c'/> TSMC, the richest "
             f"chipmaker of all, spent about a {'third' if 0.29 < R['subsidies']['tsm_capex_share'] < 0.37 else 'quarter'} "
             "of its.",
             base=[hd, src, rows.axis, rl], steps=[VGroup(fund, coins, who), rows[0], rows[1]])

    def india(self):
        I = R["subsidies"]["india"]
        prog = stat_cards([(f"₹{I['crore']:,.0f} crore", f"programme of December 2021: about ${I['usd']:.1f}bn", REGION["India"]),
                           ("up to 50%", "of a fab's project cost", PRICE)], y=1.7, size=34, span=11.0)
        fab = draw.chip_fab(2.6, accent=REGION["India"]).move_to([-3.6, -1.1, 0])
        ft = VGroup(tx("Tata Electronics with PSMC, Dholera, Gujarat", 17, WHITE, bold=True),
                    tx(f"approved February 2024: ₹{I['tata']:,.0f} crore, about ${I['tata_usd']:.1f}bn", 15, PRICE),
                    tx("28 nm; 50,000 wafer starts a month", 15, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.05).next_to(
            fab, RIGHT, buff=0.35)
        pk = VGroup(draw.chip(0.45, REGION["India"]), draw.chip(0.45, REGION["India"]), draw.chip(0.45, REGION["India"])).arrange(RIGHT, buff=0.15)
        pt = tx(f"and two assembly and test plants, one for {I['morigaon']:.0f} million chips a day", 15, GREY_A)
        pkg = VGroup(pk, pt).arrange(RIGHT, buff=0.25).move_to([0.3, -2.75, 0])
        hd = head("India: a first fab")
        src = source("Press Information Bureau, Government of India: releases of 15 December 2021 and 29 February 2024; "
                     "converted at ₹87 to the dollar (2025 average)", size=12)
        beat(self,
             "<bookmark mark='a'/> India came last. In December 2021 it announced a programme of seventy-six thousand "
             f"crore rupees, about {words(I['usd'])} billion dollars, offering to pay up to half the cost of a fab. "
             "<bookmark mark='b'/> In February 2024 it approved one: Tata Electronics, with Taiwan's PSMC as its partner, "
             f"at Dholera in Gujarat, an investment of about {words(I['tata_usd'])} billion dollars to start fifty "
             "thousand wafers a month at 28 nanometres, a mature node, for computer chips and the power chips of cars and "
             "telecoms. <bookmark mark='c'/> With it went two assembly and test plants. India is beginning where "
             "newcomers usually begin: at the back end and the trailing edge.",
             base=[hd, src], steps=[prog, VGroup(fab, ft), pkg])

    def compare(self):
        S = R["subsidies"]
        order = sorted(S["pledged"].items(), key=lambda kv: -kv[1])
        what = {"America": "CHIPS Act grants", "Europe": "planned 'policy-driven investment'", "Japan": "NEDO's fund",
                "China": "Big Fund III's capital", "India": "the 2021 programme"}
        items = [(f"{k}: {what[k]}", v, REGION[k], f"${v:.0f}bn") for k, v in order]
        items.append(("TSMC's own spending on plant, 2025 alone", S["tsm_capex25"], GROUP_COL["foundry"], f"${S['tsm_capex25']:.0f}bn"))
        rows = hbars(items, max_value=52, x0=-0.4, top=2.1, row=0.72, length=6.4, size=16, bar_h=0.46)
        hd = head("The programmes side by side, $bn at 2025 average exchange rates")
        tag = estimate_tag("not like for like: grants, credits, equity and plans, over five to ten years", size=12)
        src = source("as in the chapter; FRED, annual average exchange rates for 2025 (AEXUSEU, AEXJPUS, AEXCHUS, AEXINUS)", size=12)
        beat(self,
             "Side by side, at 2025's exchange rates, the programmes look like this. <bookmark mark='a'/> They are not "
             "like for like: grants, tax credits, state equity and planned investment are different things, and they are "
             "spread over five to ten years. <bookmark mark='b'/> Now set one company against them. TSMC spent about "
             f"{words(S['tsm_capex25'])} billion dollars on plant in 2025 alone, as much as some of these programmes in a "
             "decade. Governments can move a fab or two. The industry's own spending is far larger.",
             base=[hd, tag, src, rows.axis], steps=[VGroup(*rows[:-1]), rows[-1]])

    def works(self):
        S = R["subsidies"]
        sl = sliver(S["tsm_capex3"], S["tsm_grants"], f"TSMC's spending on plant, 2023-2025: NT${S['tsm_capex3']:,.0f}bn",
                    f"grants from four governments: NT${S['tsm_grants']:.0f}bn, {100 * S['grant_share']:.0f}%",
                    color=PRICE, width=11.0)
        sl.move_to([0, 1.0, 0])
        q = quote(["'a risk of deadweight, by which public investment does not",
                   "actually generate additional activity and innovation'"],
                  "European Court of Auditors, special report 12/2025", size=17, width=9.0).move_to([0, -1.9, 0])
        hd = head("Does the money work?")
        src = source("TSMC, Form 20-F 2025 (government grants, note 30; payments for property, plant and equipment)", size=12)
        beat(self,
             "Does the money work? <bookmark mark='a'/> From 2023 to 2025 TSMC received about "
             f"{S['tsm_grants']:.0f} billion Taiwan dollars of grants from America, Germany, Japan and China, about "
             f"{words(S['tsm_grants_usd'])} billion US dollars: roughly {words(100 * S['grant_share'])} cents for every "
             "dollar it spent on plant. That can tip a choice of where to build, and help pay for the higher costs abroad; "
             "it does not pay for the building. <bookmark mark='b'/> And Europe's auditors warn of deadweight: public money "
             "paying for factories that would have been built anyway.",
             base=[hd, src], steps=[VGroup(sl[0], sl[1]), VGroup(sl[2], q)])

    def lesson(self):
        lines = [("every big region now pays for chip plants, each in its own coin", PRICE),
                 ("the sums are small beside what the industry spends itself", DIE),
                 ("money can buy a fab; the people and suppliers around it take longer", GOOD)]
        g = VGroup(*[tx(t, 21, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, 0.2, 0])
        beat(self,
             "The race, then, in three lines. <bookmark mark='a'/> Every big region now pays for chip plants: in grants, "
             "credits, equity or loans. <bookmark mark='b'/> The sums are large for governments and small for the industry. "
             "<bookmark mark='c'/> And money can buy a fab. What chapter six showed it cannot simply buy is the cluster of "
             "people and suppliers that makes a fab work.",
             base=[head("The subsidy race")], steps=list(g))
