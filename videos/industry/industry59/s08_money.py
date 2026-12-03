from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Money(VoiceoverScene):
    def construct(self):
        card(self, 6, "Financing the rush", "Whose money builds a new industry?",
             "Chapter six. Financing the rush. An infant industry's dollar is mostly investors' money, not customers'.",
             lit=("dollar",))
        self.dollar()
        self.compare()
        self.ionq()
        self.planet()
        self.bubbles()
        self.lesson_()

    def dollar(self):
        M = R["money"]
        order = ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "PONY")
        rows = [["company", "revenue, 2020-25", "operating losses, 2020-25", "losses per dollar of revenue"]]
        for t in order:
            d = M[t]
            per = (f"{-d['opinc'] / d['revenue']:.0f}" if d["revenue"] > 0.005 else "no revenue to speak of")
            rows.append([d["name"], bn(d["revenue"], 2), bn(-d["opinc"], 2), per])
        t = ctable(rows, col_x=[-6.4, -2.4, 0.2, 3.2], top=2.0, row_h=0.62, size=16, colors=[WHITE, LIVE, DEAD, NEW])
        src = source("SEC company facts (Forms 10-K and 20-F): revenue and operating income, 2020-2025; this series' sums", size=12)
        beat(self,
             "<bookmark mark='a'/> Here are six listed companies in industries still being born. <bookmark mark='b'/> From 2020 "
             f"to 2025 the two air-taxi makers, Joby and Archer, had almost no revenue and lost about "
             f"{-M['JOBY']['opinc']:.1f} and {-M['ACHR']['opinc']:.1f} billion dollars from operations. "
             "<bookmark mark='c'/> Virgin Galactic, the space-tourism company, and QuantumScape, the battery maker, much the "
             "same. IonQ, the quantum-computer maker, and Pony.ai, the robotaxi company, have customers, but lost several "
             "dollars for each dollar of sales. Investors, not customers, paid for all of it. All six file accounts with "
             "America's securities regulator, Pony.ai from China among them, which is why their numbers can be read here.",
             base=[t[0], src], steps=[VGroup(*[r_[0] for r_ in t[1:]]), VGroup(*t[1][1:], *t[2][1:]), VGroup(*[VGroup(*r_[1:]) for r_ in t[3:]])])

    def compare(self):
        M = R["money"]
        items = [(M[t]["name"].split(" (")[0], -M[t]["opinc"], DEAD, bn(-M[t]["opinc"], 1)) for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY")]
        items.append(("their revenue, all seven together", sum(M[t]["revenue"] for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY")),
                      LIVE, bn(sum(M[t]["revenue"] for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY")), 1)))
        rows = hbars(items, max_value=3.2, x0=0.6, top=2.0, row=0.55, length=5.0, size=16, bar_h=0.34)
        hd = tx("Operating losses, 2020-2025, and all seven companies' revenue", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("SEC company facts; this series' sums", size=12)
        total_loss = sum(-M[t]["opinc"] for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY"))
        beat(self,
             "<bookmark mark='a'/> Add Rocket Lab, the furthest along, which over those years sold "
             + ("more launches and spacecraft than the other six sold of anything, "
                if M['RKLB']['revenue'] > sum(M[t]['revenue'] for t in ('JOBY', 'ACHR', 'SPCE', 'QS', 'IONQ', 'PONY'))
                else "launches and spacecraft, ")
             + f"and still lost money. <bookmark mark='b'/> Together the seven lost about {total_loss:.0f} billion dollars "
             "from operations, about "
             f"{total_loss / sum(M[t]['revenue'] for t in ('JOBY', 'ACHR', 'SPCE', 'QS', 'IONQ', 'RKLB', 'PONY')):.0f} times "
             "what they took in from customers.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:-1]), rows[-1]])

    def ionq(self):
        I = R["ionq"]
        items = [(str(y), v * 1000, NEW, f"${v * 1000:,.0f}m") for y, v in I.items()]
        rows = hbars(items, max_value=150, x0=-0.4, top=1.7, row=0.72, length=5.6, size=18, bar_h=0.45)
        hd = tx("IonQ's revenue, by year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("IonQ, Forms 10-K (SEC company facts)", size=12)
        M = R["money"]["IONQ"]
        beat(self,
             "<bookmark mark='a'/> The revenue can grow fast from nothing. IonQ's went from about "
             f"{I[2021] * 1000:.0f} million dollars in 2021 to {I[2025] * 1000:.0f} million in 2025. <bookmark mark='b'/> Its "
             f"operating loss in 2025 was {-M['op25'] * 1000:,.0f} million: the business was growing, and so was the bill.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:-1]), rows[-1]])

    def planet(self):
        from explainer.industry.data.fetch import read
        rows_ = [r for r in read("sec_birth") if r["ticker"] == "PL" and r["ocf"] not in ("", None)]
        pts = sorted((str(r["year_end"])[:10], float(r["ocf"])) for r in rows_)
        last_d, last_v = pts[-1]
        items = [(d[:4] if d[5:7] != "01" else f"year to Jan {d[:4]}", 1000 * v, LIVE if v > 0 else DEAD, f"{'-' if v < 0 else ''}${abs(1000 * v):,.0f}m")
                 for d, v in pts[-4:]]
        rows = hbars(items, max_value=150, x0=0.4, top=1.5, row=0.9, length=5.0, size=18, bar_h=0.5)
        hd = tx("Planet Labs: cash from operations, by fiscal year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Planet Labs PBC, Forms 10-K (SEC company facts); fiscal years end on 31 January", size=12)
        beat(self,
             "<bookmark mark='a'/> Some newborns cross over. Planet, which photographs the whole Earth every day with small "
             "satellites, burned cash from its operations for years; <bookmark mark='b'/> in the fiscal year to January "
             f"{last_d[:4]} its operations brought in about {1000 * last_v:,.0f} million dollars. From that point, customers' "
             "money, not investors', pays the bills.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:-1]), rows[-1]])

    def bubbles(self):
        lines = [("railways in the 1840s, telegraphs, radio in the 1920s", OLD),
                 ("fibre-optic networks and the internet around 2000", CORE),
                 ("each time: a rush of capital, a crash, and an industry left behind", NEW),
                 ("the investors often lose; the infrastructure stays", LIVE)]
        lines_beat(self,
                   "<bookmark mark='a'/> This is how capital has always reached new industries: in rushes. Britain's railways "
                   "in the 1840s, the telegraph, radio in the 1920s, <bookmark mark='b'/> and the fibre-optic networks laid "
                   "around 2000. <bookmark mark='c'/> Each time a rush of money, a crash, and an industry left "
                   "behind. <bookmark mark='d'/> The investors in the rush often lose; the railways and the fibre stay, and "
                   "later owners run them at a profit.",
                   lines, "this series' summary, after Perez (2002) and Janeway (2012); Part 47 on venture capital")

    def lesson_(self):
        M = R["money"]
        loss = sum(-M[t]["opinc"] for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY"))
        lesson(self, "Financing the rush",
               [("an infant industry's dollar is investors' money, not customers'", DEAD),
                (f"seven listed newborns lost about ${loss:.0f}bn from operations in six years", DEAD),
                ("revenue can grow fast from nothing, and losses with it", NEW),
                ("bubbles are how capital reaches new industries", CORE)],
               "So: <bookmark mark='a'/> an infant industry's dollar is investors' money, not customers'. "
               f"<bookmark mark='b'/> Seven listed newborns lost about {loss:.0f} billion dollars from operations in six years. "
               "<bookmark mark='c'/> Revenue can grow fast from nothing, and the losses with it. <bookmark mark='d'/> And "
               "bubbles, painful as they are, are how capital reaches new industries.")
