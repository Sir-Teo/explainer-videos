from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Breakups(VoiceoverScene):
    def construct(self):
        card(self, 9, "Spin-offs and break-ups", "Why are the old giants taking themselves apart?",
             "Chapter nine. Spin-offs and break-ups. For much of the twentieth century General Electric was the model of a "
             "conglomerate. In 2021 it decided to become three companies.", lit=("change",))
        self.ge()
        self.timeline()
        self.honeywell()
        self.why()
        self.spin()
        self.lesson_()

    def ge(self):
        B = R["breakups"]
        cols = {"Aerospace": CORE, "HealthCare": GAIN, "Power": CASH, "Renewable Energy": BET}
        items = [(n, v, cols[n], bn(v, 1)) for n, v in sorted(B["ge_rev"].items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=30, x0=0.6, top=1.5, row=0.95, length=5.0, size=19, bar_h=0.55)
        hd = tx("GE's four businesses: revenue, 2022", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("General Electric, Form 10-K for 2022 (segment revenues, inline XBRL)", size=12)
        beat(self,
             "<bookmark mark='a'/> In 2022, its last full year together, GE had four businesses. Jet engines, "
             f"{B['ge_rev']['Aerospace']:.0f} billion dollars of revenue; <bookmark mark='b'/> medical scanners, "
             f"{B['ge_rev']['HealthCare']:.0f}; <bookmark mark='c'/> gas turbines for power stations, "
             f"{B['ge_rev']['Power']:.0f}; <bookmark mark='d'/> and wind turbines and grid equipment, "
             f"{B['ge_rev']['Renewable Energy']:.0f}. Each had different customers, cycles and technologies. The head office "
             "connected them by owning them.",
             base=[rows.axis, hd, src], steps=list(rows))

    def timeline(self):
        sp = R["breakups"]["spins"]
        rows = [["year", "parent", "what was spun off"]] + [[str(y), p, c] for p, c, y in sp]
        t = ctable(rows, col_x=[-5.6, -4.2, -1.4], top=2.6, row_h=0.46, size=15, colors=[HEAD, CORE, WHITE])
        src = source("Forms 10-K, 10-Q and 20-F of each parent, and Holcim's release (Parts 11, 18, 29 and 35's Registers and this part's)", size=12)
        beat(self,
             "<bookmark mark='a'/> GE was not alone. Danaher spun off Fortive in 2016 and Envista in 2019; Hilton split off the "
             "owner of its hotels in 2017. <bookmark mark='b'/> Since 2023 GE twice, Danaher again, Holcim, Sony and Honeywell "
             "have followed, <bookmark mark='c'/> and in 2026 FedEx its trucking business and Honeywell its aerospace one. "
             "Many of the old industrial conglomerates of America are now separate companies, or becoming them.",
             base=[t[0], src], steps=[VGroup(t[1], t[2], t[3]), VGroup(*t[4:10]), VGroup(*t[10:])])

    def honeywell(self):
        B = R["breakups"]
        rows = [["Honeywell's 2025 segments", "revenue", "segment profit", "margin"]]
        for n, (rev, op) in B["hon"].items():
            rows.append([n, bn(rev, 1), bn(op, 1), f"{100 * op / rev:.0f}%"])
        t = ctable(rows, col_x=[-6.0, -1.0, 1.4, 4.0], top=1.8, row_h=0.72, size=18, colors=[WHITE, GREY_A, GAIN, HEAD])
        src = source("Honeywell International, Form 10-K for 2025 (segment information, inline XBRL)", size=12)
        beat(self,
             "<bookmark mark='a'/> Honeywell, in 2025, before its own split. <bookmark mark='b'/> Aerospace was the largest "
             f"segment and earned the most: {B['hon']['Aerospace'][0]:.1f} billion dollars of revenue at a margin of about "
             f"{100 * B['hon']['Aerospace'][1] / B['hon']['Aerospace'][0]:.0f} per cent. <bookmark mark='c'/> The automation "
             "businesses, for factories and buildings, were smaller, though building automation's margin was higher. In October 2025 it spun off its materials business, "
             "Solstice; in June 2026, Honeywell Aerospace.",
             base=[t[0], src], steps=[VGroup(*[r_[0] for r_ in t[1:]]), VGroup(*t[1][1:]), VGroup(*[VGroup(*r_[1:]) for r_ in t[2:]])])

    def why(self):
        q = quote(["'to better position both companies to focus on and pursue", "opportunities for long-term growth and profitability",
                   "unique to each company's sector'"], "Honeywell, Form 10-Q for the third quarter of 2026, on the separation",
                  size=22).move_to([0, 0.9, 0])
        lines = VGroup(tx("investors can buy the parts they want, and own the mix themselves", 17, GAIN),
                       tx("each company's managers are paid on their own business", 17, CORE),
                       tx("and no head office stands between a business and the market for capital", 17, HEAD)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, -1.6, 0])
        for m in lines:
            fit(m)
        src = source("Honeywell International, Form 10-Q for the quarter to 30 September 2026; this series' reading below", size=12)
        beat(self,
             "<bookmark mark='a'/> Why break up? Honeywell's stated reason is focus: 'to better position both companies to "
             "focus on and pursue opportunities ... unique to each company's sector'. <bookmark mark='b'/> In this series' "
             "reading, there is more. Investors can now own the parts they want and build the mix themselves; each "
             "management is paid on its own results; and in a deep capital market, chapter two's Works said, a head office "
             "between a business and its investors adds a cost and little else.",
             base=[src], steps=[q, lines])

    def spin(self):
        lines = [("a spin-off: the parent gives shares of the new company to its own shareholders", CORE),
                 ("no buyer, no auction: the owners simply hold two companies instead of one", GAIN),
                 ("in America, usually tax-free under section 355 if the rules are met", HEAD),
                 ("the parent may keep a stake: FedEx kept 19.9% of FedEx Freight", BET)]
        lines_beat(self,
                   "<bookmark mark='a'/> The mechanics are simple. In a spin-off, the parent hands shares of the new company "
                   "to its own shareholders. <bookmark mark='b'/> Nothing is sold: the same owners now hold two companies "
                   "instead of one. <bookmark mark='c'/> In America it is usually free of tax if the rules are met, which is "
                   "why Danaher's filing worries about the tax opinions on its three. <bookmark mark='d'/> And the parent may "
                   "keep a slice: FedEx kept about a fifth of FedEx Freight.",
                   lines, "Danaher's 10-K (Sections 355 and 368 of the Internal Revenue Code); FedEx's (Part 29's Register)")

    def lesson_(self):
        lesson(self, "Spin-offs and break-ups",
               [("many old industrial conglomerates are becoming separate companies", LOSS),
                ("the stated reason is focus; the deeper one is deep capital markets", HEAD),
                ("a spin-off sells nothing: owners hold the pieces directly", CORE),
                ("the giants that stay together are built around one core", GAIN)],
               "So: <bookmark mark='a'/> many of America's old industrial conglomerates are becoming separate companies. "
               "<bookmark mark='b'/> The stated reason is focus; the deeper one, in this series' reading, is that deep capital "
               "markets leave a head office little to add. <bookmark mark='c'/> A spin-off sells nothing: the owners simply "
               "hold the pieces directly. <bookmark mark='d'/> The giants that stay together are built around one great "
               "business.")
