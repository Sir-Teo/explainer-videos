from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Works(VoiceoverScene):
    def construct(self):
        card(self, 4, "When it works", "What do the conglomerates that last have in common?",
             "Chapter four. When it works. Some conglomerates have lasted for decades and kept their owners. Two of the "
             "best known do it in opposite ways.", lit=("moat", "dollar"))
        self.berkshire()
        self.funds()
        self.flow()
        self.float_()
        self.danaher()
        self.dhr_spins()
        self.lesson_()

    def berkshire(self):
        q = quote(["'Berkshire's numerous and diverse businesses are managed", "on an unusually decentralized basis.'"],
                  "Berkshire Hathaway, Form 10-K for 2025", size=24).move_to([0, 1.2, 0])
        q2 = quote(["'Berkshire's Chief Executive Officer is ultimately responsible", "for significant capital allocation decisions.'"],
                   "the same filing", size=22).move_to([0, -0.9, 0])
        foot = tx(f"{get('brk58.people'):,.0f} people work for Berkshire and its subsidiaries", 17, GREY_A).move_to([0, -2.5, 0])
        src = source("Berkshire Hathaway, Form 10-K for 2025 (Item 1 and risk factors)", size=12)
        beat(self,
             "<bookmark mark='a'/> First, Berkshire Hathaway. Its own annual report says its many businesses are 'managed on an "
             "unusually decentralized basis'. <bookmark mark='b'/> The managers run them; what the top keeps is the money: "
             "the chief executive is 'ultimately responsible for significant capital allocation decisions'. <bookmark mark='c'/> "
             f"Across insurance, railways, power and factories it employs about {get('brk58.people') / 1000:.0f} thousand "
             "people.",
             base=[src], steps=[q, q2, foot])

    def funds(self):
        B = R["berkshire"]
        order = ["insurance", "manufacturing", "BNSF railroad", "service and retailing", "BHE energy"]
        rows = [["segment", "pre-tax earnings, 2023-25", "capital spending, 2023-25"]]
        for n in order:
            rows.append([n, bn(B["pretax3"][n], 1), bn(B["capex3"][n], 1)])
        t = ctable(rows, col_x=[-5.6, -1.4, 2.6], top=1.9, row_h=0.66, size=18, colors=[WHITE, GAIN, CASH])
        hd = tx("Berkshire's segments: what they earn and what they spend", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Berkshire Hathaway, Forms 10-K for 2025 (segment information, inline XBRL); this series' three-year sums", size=12)
        beat(self,
             "<bookmark mark='a'/> Its segments show who funds whom. <bookmark mark='b'/> Over 2023 to 2025 the insurers earned "
             f"about {B['pretax3']['insurance']:.0f} billion dollars before tax and spent almost nothing on fixed assets. The "
             f"factories and shops earned more than they spent. <bookmark mark='c'/> The energy business, BHE, earned "
             f"{B['pretax3']['BHE energy']:.0f} billion and spent {B['capex3']['BHE energy']:.0f}: power lines, plants and "
             "pipes. The railroad in between.",
             base=[t[0], hd, src], steps=[VGroup(*[r_[0] for r_ in t[1:]]), VGroup(*[VGroup(r_[1], r_[2]) for r_ in t[1:4]]),
                                          VGroup(*[VGroup(r_[1], r_[2]) for r_ in t[4:]])])

    def flow(self):
        B = R["berkshire"]
        items = [("insurance: earned less spent", B["pretax3"]["insurance"] - B["capex3"]["insurance"], GAIN, None),
                 ("manufacturing", B["pretax3"]["manufacturing"] - B["capex3"]["manufacturing"], GAIN, None),
                 ("BNSF railroad", B["pretax3"]["BNSF railroad"] - B["capex3"]["BNSF railroad"], GAIN, None),
                 ("BHE energy", B["pretax3"]["BHE energy"] - B["capex3"]["BHE energy"], LOSS, None)]
        items = [(n, abs(v), c, bn(v, 1)) for n, v, c, _ in items]
        rows = hbars(items, max_value=80, x0=0.6, top=1.4, row=0.95, length=5.0, size=18, bar_h=0.5)
        hd = tx("Pre-tax earnings less capital spending, 2023-25", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' arithmetic from Berkshire's segment figures; before tax, depreciation ignored", size=12)
        beat(self,
             "<bookmark mark='a'/> Subtract one from the other. The insurers, the factories and the railroad each produced "
             "more than they used; <bookmark mark='b'/> the energy business used more than it produced. The difference goes "
             "to the top, for the chief executive to place: in the businesses that need it, in a new business, or in "
             "shares and bonds.",
             base=[rows.axis, hd, tag], steps=[VGroup(rows[0], rows[1], rows[2]), rows[3]])

    def float_(self):
        B = R["berkshire"]
        c = stat_cards([(bn(B["float25"]), "Berkshire's insurance float, end of 2025", GAIN),
                        (bn(B["ocf25"], 1), "its operating cash flow, 2025", CORE),
                        (bn(B["capex25"], 1), "its capital spending, 2025", CASH)], y=0.6, size=40, span=12.0)
        src = source("Berkshire Hathaway, Form 10-K for 2025 (float: Part 45's Register; cash flows: SEC company facts)", size=12)
        beat(self,
             "<bookmark mark='a'/> And it has a second source of money, Part 45's subject: the float, premiums collected "
             f"before claims are paid, about {B['float25']:.0f} billion dollars at the end of 2025. <bookmark mark='b'/> Its "
             f"operating cash, the cash its businesses brought in that year, was about {B['ocf25']:.0f} billion. "
             "<bookmark mark='c'/> Its capital spending, on buildings, lines and machines, took less than half of that. Put "
             "the pieces together and the formula is plain: one job is kept at the top, allocating, and it is done with "
             "money that costs little, since the float is the customers' money held until claims fall due.",
             base=[src], steps=list(c))

    def danaher(self):
        q = quote(["'the set of business processes and tools our operating companies", "use on a daily basis in the pursuit of continuous improvement'"],
                  "Danaher, Form 10-K for 2025, on the Danaher Business System", size=22).move_to([0, 0.8, 0])
        note = tx("four pillars: Growth, Lean, Leadership and the DBS Fundamentals", 18, CORE, bold=True).move_to([0, -1.3, 0])
        fit(note)
        src = source("Danaher Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Danaher does the opposite. Its head office does not leave its businesses alone; it brings "
             "them a method. The Danaher Business System is, in its own words, 'the set of business processes and tools our "
             "operating companies use on a daily basis in the pursuit of continuous improvement'. <bookmark mark='b'/> One of "
             "its four pillars is Lean, the Toyota-style production of Part 17; the idea is to buy businesses the method can "
             "improve.",
             base=[src], steps=[q, note])

    def dhr_spins(self):
        rows = [["year", "what Danaher spun off"], [f"{int(get('dhr58.fortive'))}", "Fortive Corporation"],
                [f"{int(get('dhr58.envista'))}", "Envista Holdings"],
                [f"{int(get('dhr58.veralto'))}", "Veralto: its former Environmental & Applied Solutions business"]]
        t = ctable(rows, col_x=[-4.6, -2.8], top=1.4, row_h=0.8, size=20, colors=[HEAD, WHITE])
        src = source("Danaher Corporation, Form 10-K for 2025 (risk factors; Note on the Veralto Separation)", size=12)
        beat(self,
             "<bookmark mark='a'/> And when a group of businesses no longer fits where Danaher is going, it spins them off: "
             "it hands them, as a new company, to its own shareholders. <bookmark mark='b'/> Fortive in "
             f"{int(get('dhr58.fortive'))}, <bookmark mark='c'/> Envista in "
             f"{int(get('dhr58.envista'))}, <bookmark mark='d'/> Veralto in {int(get('dhr58.veralto'))}. A conglomerate that "
             "prunes itself is still a conglomerate, but a deliberate one.",
             base=[t[0], src], steps=[VGroup(), t[1], t[2], t[3]])

    def lesson_(self):
        lesson(self, "When it works",
               [("Berkshire: leave the businesses alone; keep only the money", GAIN),
                ("cheap money (the float) and one allocator at the top", CORE),
                ("Danaher: bring the businesses a method, and prune what doesn't fit", HEAD),
                ("both add something a portfolio of shares could not", BET)],
               "Two ways to make a group last. <bookmark mark='a'/> Berkshire leaves its businesses alone and keeps only the money. <bookmark mark='b'/> "
               "It has cheap money, its float, and one allocator at the top. <bookmark mark='c'/> Danaher brings its businesses "
               "a method, and spins off what no longer fits. <bookmark mark='d'/> Each adds something that a shareholder "
               "holding the same businesses separately could not.")
