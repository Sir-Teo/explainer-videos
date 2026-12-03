from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403

NAMES = {"AAPL": "Apple", "MSFT": "Microsoft", "GOOGL": "Alphabet", "META": "Meta", "AMZN": "Amazon", "NVDA": "Nvidia",
         "BRK": "Berkshire"}


class Capital(VoiceoverScene):
    def construct(self):
        card(self, 8, "Capital allocation", "What do the giants do with their cash?",
             "Chapter eight. Capital allocation. Every year a giant's operating cash has to go somewhere: back into the "
             "business, into other businesses, or back to its owners.", lit=("dollar",))
        self.choices()
        self.uses()
        self.reinvest()
        self.apple()
        self.berkshire()
        self.lesson_()

    def choices(self):
        lines = [("reinvest: capital spending in the businesses it has", CORE),
                 ("acquire: buy businesses it does not have", BET),
                 ("pay out: dividends", GAIN),
                 ("buy back its own shares", HEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> There are only four things to do with the cash. Reinvest it in the businesses the "
                   "company has. <bookmark mark='b'/> Buy businesses it does not have. <bookmark mark='c'/> Pay it to the "
                   "owners as dividends. <bookmark mark='d'/> Or buy back its own shares, which pays out to the owners who "
                   "sell and raises the share of the ones who stay. The chief executive's job, more than anything, is to "
                   "choose.",
                   lines, "this series' summary, after Thorndike, The Outsiders (2012)")

    def uses(self):
        L = R["capital"]["latest"]
        order = ("AMZN", "MSFT", "META", "GOOGL", "BRK", "NVDA", "AAPL")
        rows = [["company (fiscal year)", "operating cash", "capital spending", "buybacks", "dividends"]]
        for k in order:
            d = L[k]
            rows.append([f"{NAMES[k]} ({d['year']})", bn(d["ocf"]), f"{100 * d['capex'] / d['ocf']:.0f}%",
                         f"{100 * d['buybacks'] / d['ocf']:.0f}%", f"{100 * d['dividends'] / d['ocf']:.0f}%"])
        t = ctable(rows, col_x=[-6.2, -2.6, -0.6, 1.8, 3.9], top=2.2, row_h=0.6, size=17, colors=[WHITE, GREY_A, CORE, HEAD, GAIN])
        src = source("SEC company facts (Forms 10-K, latest fiscal year): operating cash flow, payments for property and equipment, repurchases, dividends", size=12)
        beat(self,
             "<bookmark mark='a'/> Seven giants in their latest year, each column a share of their operating cash, the cash "
             f"their businesses brought in. <bookmark mark='b'/> Amazon put {100 * L['AMZN']['capex'] / L['AMZN']['ocf']:.0f} "
             "per cent of it back into buildings and machines; Microsoft, Meta and Alphabet, more than half. "
             f"<bookmark mark='c'/> Apple spent only {100 * L['AAPL']['capex'] / L['AAPL']['ocf']:.0f} per cent, and used more "
             "than half to buy back its shares. Nvidia, whose chips are made by others, also bought back more than it "
             "invested. Same industry, roughly; opposite answers to the same question.",
             base=[t[0], src], steps=[VGroup(*[r_[0] for r_ in t[1:]]), VGroup(*[VGroup(*r_[1:]) for r_ in t[1:5]]),
                                      VGroup(*[VGroup(*r_[1:]) for r_ in t[5:]])])

    def reinvest(self):
        lines = [("reinvest when the business's own projects beat the cost of capital", CORE),
                 ("pay out when they do not: the Works' soap brands", GAIN),
                 ("the mistake is the empire: investing because the cash is there", LOSS),
                 ("so a high reinvestment rate is good news only if the projects are", HEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Which is right? The Works' answer from chapter one: reinvest where the projects return "
                   "more than the money costs, <bookmark mark='b'/> and pay out the rest, as the soap brands should. "
                   "<bookmark mark='c'/> The mistake is the empire: investing because the cash is there. <bookmark mark='d'/> So "
                   "a company that reinvests nearly all its cash, as Amazon now does, mostly in data centres, is making a bet that its "
                   "projects return more than its owners could earn elsewhere. The accounts will say in a few years.",
                   lines, "the Works; this series' reading")

    def apple(self):
        C = R["capital"]
        items = [(str(y), v, HEAD, bn(v)) for y, v in sorted(C["aapl_bb"].items())]
        rows = hbars(items, max_value=100, x0=-0.4, top=2.6, row=0.37, length=5.6, size=13, bar_h=0.26)
        hd = tx("Apple's share buybacks, by fiscal year", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        foot = tx(f"{C['aapl_years'][0]}-{C['aapl_years'][1]}: {bn(C['aapl_bb_cum'])}", 20, HEAD, bold=True).move_to([3.6, -2.6, 0])
        src = source("Apple, Forms 10-K (SEC company facts: payments for repurchase of common stock)", size=12)
        beat(self,
             "<bookmark mark='a'/> The largest payer of all is Apple. Since 2013 it has bought back its own shares every "
             f"year, <bookmark mark='b'/> about {C['aapl_bb_cum']:.0f} billion dollars in all by fiscal 2026. A business that "
             "makes more cash than it can use, giving it back: the soap brands' choice, at the scale of a giant. Each "
             "buyback leaves the remaining owners with a bigger share of the same business.",
             base=[rows.axis, hd, src], steps=[rows, foot])

    def berkshire(self):
        C = R["capital"]
        bb = {y: v for y, v in C["brk_bb"].items() if v}
        items = [(str(y), v, CORE, bn(v, 1)) for y, v in sorted(bb.items())] + [("2025", 0.0, GREYED, "none")]
        rows = hbars(items, max_value=30, x0=0.0, top=2.0, row=0.55, length=5.4, size=15, bar_h=0.34)
        hd = tx("Berkshire's share buybacks", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Berkshire Hathaway, Forms 10-K (SEC company facts; Form 10-K for 2025 on its repurchase rule and on 2025)", size=12)
        beat(self,
             "<bookmark mark='a'/> Berkshire buys back its shares only when its chief executive believes the price is below "
             f"what they are worth, 'conservatively determined'. It bought about {bb[2020]:.0f} billion dollars' worth in 2020 "
             f"and {bb[2021]:.0f} in 2021; <bookmark mark='b'/> {bb[2024]:.1f} in 2024, and 'there were no share repurchases "
             "in 2025'. The buyback, used this way, is an investment decision like any other.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:-2]), VGroup(rows[-2], rows[-1])])

    def lesson_(self):
        lesson(self, "Capital allocation",
               [("four uses: reinvest, acquire, pay dividends, buy back", CORE),
                ("the largest technology companies now reinvest most of their cash", BET),
                ("Apple pays most of its out; Berkshire buys back only when it is cheap", HEAD),
                ("the test: do the projects beat what owners could earn elsewhere?", GAIN)],
               "Four uses, one test. <bookmark mark='a'/> Cash can be reinvested, spent on other businesses, paid out as "
               "dividends, or used to buy back shares. "
               "<bookmark mark='b'/> The largest technology companies now reinvest most of theirs. <bookmark mark='c'/> Apple "
               "pays most of its out; Berkshire buys back only when it thinks it is cheap. <bookmark mark='d'/> The test is "
               "always the same: do the projects beat what the owners could earn elsewhere?")
