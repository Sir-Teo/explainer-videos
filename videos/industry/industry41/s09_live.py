from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403

SEG_COL = {"Concerts": LIVE, "Ticketing": ARTIST, "Sponsorship & Advertising": PROFIT}


class Live(VoiceoverScene):
    def construct(self):
        card(self, 7, "Live: the ticket and the fee", "Where does the money from a concert go, and why is the ticket company worth so much?",
             "Chapter seven. Live: the part of music that cannot be copied, and the company that sits on most of it.",
             lit=("sold", "dollar", "moat"))
        self.scale()
        self.segments()
        self.margins()
        self.ticket()
        self.history()
        self.court()
        self.lesson()

    def scale(self):
        L = R["live"]
        st = draw.stage(4.6).move_to([-3.0, 0.0, 0])
        crowd = draw.crowd(14, 0.3, GREY_B, cols=14).next_to(st, DOWN, buff=0.15)
        c = VGroup(tx(f"{L['fans']} million", 36, LIVE, bold=True), tx("fans at its concerts in 2025", 15, GREY_A),
                   tx(f"{L['tickets']} million", 36, ARTIST, bold=True), tx("tickets sold for a fee", 15, GREY_A),
                   tx(f"{L['venues']}", 36, PROFIT, bold=True), tx("venues owned, operated or booked", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.8, 0.1, 0])
        src = source("Live Nation Entertainment, Form 10-K for 2025", size=12)
        beat(self,
             "One company stands at the centre of live music. <bookmark mark='a'/> Live Nation promoted concerts for "
             f"{L['fans']} million fans last year. <bookmark mark='b'/> Its Ticketmaster sold {L['tickets']} million tickets on "
             f"which it was paid a fee. <bookmark mark='c'/> And it owns, runs or books {L['venues']} venues. The promoter, the "
             "ticket seller and the hall are often the same company.",
             base=[VGroup(st, crowd), src], steps=[c[:2], c[2:4], c[4:]])

    def segments(self):
        S = R["live"]["seg"]
        items = [(k, v[0], SEG_COL[k], bn(v[0], 2)) for k, v in S.items()]
        rows = hbars(items, max_value=22, x0=0.4, top=1.2, row=1.1, length=5.2, size=16, bar_h=0.6)
        hd = tx("Live Nation's revenue by segment, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Live Nation Entertainment, Form 10-K for 2025", size=12)
        beat(self,
             f"Split its revenue. <bookmark mark='a'/> Concerts bring in {S['Concerts'][0]:.0f} billion dollars, most of what "
             "fans pay for tickets to its shows. <bookmark mark='b'/> Ticketing brings in far less, because it counts only the "
             "fees, not the tickets' face value. <bookmark mark='c'/> And sponsorship and advertising, the brands on the festival "
             "stage, less again.",
             base=[rows.axis, hd, src], steps=list(rows))

    def margins(self):
        S = R["live"]["seg"]
        items = [(k, 100 * v[1] / v[0], SEG_COL[k], f"{100 * v[1] / v[0]:.1f}% ({bn(v[1], 2)})") for k, v in S.items()]
        rows = hbars(items, max_value=70, x0=0.4, top=1.2, row=1.1, length=5.2, size=16, bar_h=0.6)
        hd = tx("Adjusted operating income per dollar of revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Live Nation Entertainment, Form 10-K for 2025 (adjusted operating income, as the company defines it)", size=12)
        c, t, s = (100 * S[k][1] / S[k][0] for k in S)
        aoi = sum(v[1] for v in S.values())
        rev = sum(v[0] for v in S.values())
        top = S["Ticketing"][1] + S["Sponsorship & Advertising"][1]
        topr = S["Ticketing"][0] + S["Sponsorship & Advertising"][0]
        beat(self,
             "Now what each keeps. <bookmark mark='a'/> On concerts, Live Nation keeps about "
             f"{c:.0f} cents of each dollar: most goes to the artists, the venues and the crews. <bookmark mark='b'/> On tickets, "
             f"{t:.0f} cents. <bookmark mark='c'/> On sponsorship, {s:.0f}. The promoting is the volume; the ticket fees and the "
             f"brands are the profit: together they bring {100 * top / aoi:.0f} per cent of the three segments' adjusted operating "
             f"income from {100 * topr / rev:.0f} per cent of their revenue.",
             base=[rows.axis, hd, src], steps=list(rows))

    def ticket(self):
        L = R["live"]
        T = L["ticket"]
        face = sum(v for n, v in T[1:])
        tk = draw.ticket(2.4, ARTIST, "ADMIT ONE").move_to([-4.6, 2.0, 0])
        W = 8.4
        cols = (GREY_B, "#5B6B84", LIVE, ARTIST)
        bar = viz.bar_split([(n, v, c) for (n, v), c in zip(T[1:], cols)], face, width=W, height=0.8).move_to([-1.3, 0.1, 0])
        fee = Rectangle(width=W * T[0][1] / face, height=0.8, stroke_width=0, fill_color=PROFIT, fill_opacity=1).next_to(bar, RIGHT, buff=0.08)
        segs = list(bar) + [fee]
        names = [n for n, _ in T[1:]] + [T[0][0]]
        vals = [v for _, v in T[1:]] + [T[0][1]]
        cs = list(cols) + [PROFIT]
        labs = VGroup()
        for k, (rct, n, v, c) in enumerate(zip(segs, names, vals, cs)):
            lab = VGroup(tx(n, 14, c, bold=True), tx(f"${v:.0f}", 18, c, bold=True)).arrange(DOWN, buff=0.05)
            lab.next_to(rct, DOWN if k % 2 == 0 else UP, buff=0.2)
            labs.add(lab)
        face_l = tx(f"face value ${face:.0f}", 16, GREY_A).next_to(bar, DOWN, buff=1.2)
        tag = estimate_tag("the Works: an illustrative arena show; every share is this series' assumption", size=12)
        beat(self,
             f"Follow a {face:.0f}-dollar ticket in the Works. <bookmark mark='a'/> The venue takes its rent and its staff, the "
             "show's lights, sound, crew and travel cost more, and the promoter keeps a slice for the risk of empty seats. "
             f"<bookmark mark='b'/> The artist gets the rest, about {T[4][1]:.0f} dollars. <bookmark mark='c'/> And on top of the "
             f"face value, the fan pays about {T[0][1]:.0f} dollars of fees, which is where the ticket seller earns.",
             base=[tk, tag], steps=[VGroup(bar[0], bar[1], bar[2], labs[0], labs[1], labs[2], face_l), VGroup(bar[3], labs[3]),
                                    VGroup(fee, labs[4])])

    def history(self):
        H = R["live"]["hist"]
        ys = [y for y in sorted(H) if y >= 2016]
        items = [(str(y), H[y]["rev"], LIVE if y not in (2020, 2021) else LOSS, f"${H[y]['rev']:.1f}bn") for y in ys]
        bars = vbars(items, base_y=-2.0, height=3.6, width=0.8, gap=0.4, size=14, max_value=26)
        bars.move_to([0, -0.4, 0])
        hd = tx("Live Nation's revenue, $bn a year", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Live Nation Entertainment, Forms 10-K via SEC company facts", size=12)
        beat(self,
             f"<bookmark mark='a'/> The business that cannot be copied can be stopped. Live Nation's revenue fell from "
             f"{H[2019]['rev']:.1f} billion dollars in 2019 to {H[2020]['rev']:.1f} billion in 2020, when the halls closed. "
             f"<bookmark mark='b'/> By 2025 it was {H[2025]['rev']:.1f} billion, more than twice what it was before the pandemic.",
             base=[hd, src], steps=[VGroup(*bars[:5]), VGroup(*bars[5:])])

    def court(self):
        L = R["live"]
        rows = [["when", "what happened"],
                ["May 2024", "the Justice Department and states sue to break up Live Nation and Ticketmaster"],
                ["March 2026", f"the United States settles in the first days of trial; a ${L['settle']}m fund for the states"],
                ["15 April 2026", "a jury finds for the states that did not settle, with damages per ticket"],
                ["November 2026", "the company's motions to overturn the verdict are pending"]]
        cols = [None, [GREY_A, LOSS], [GREY_A, STOCK], [GREY_A, LOSS], [GREY_A, GREY_B]]
        t = table(rows, col_x=[-6.2, -3.4], top=1.8, row_h=0.85, size=16, colors=cols)
        src = source("Live Nation Entertainment, Form 10-Q for the quarter to 30 September 2026", size=12)
        beat(self,
             "Regulators have noticed. <bookmark mark='a'/> In May 2024 the Justice Department and dozens of states sued, asking "
             "among other things for Ticketmaster to be sold off. <bookmark mark='b'/> In March 2026, early in the trial, the "
             f"United States settled, for changes to how the company does business and a fund of {L['settle']} million dollars. "
             "<bookmark mark='c'/> The states that did not settle carried on, and in April a jury found for them on every claim "
             "that remained. <bookmark mark='d'/> The company is asking the judge to overturn the verdict; the remedies are "
             "still to be decided.",
             base=[src, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def lesson(self):
        lines = [("the concert is the part of music that cannot be copied", LIVE),
                 ("promoting is the volume; tickets and sponsors are the profit", ARTIST),
                 ("one company owns many of the doors, and the courts are deciding", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Live, in three lines. <bookmark mark='a'/> The concert is the part of music that cannot be copied, and the money "
             "has moved there. "
             "<bookmark mark='b'/> Promoting brings the volume; the tickets and the sponsors bring the profit. "
             "<bookmark mark='c'/> And one company owns many of the doors, which the courts are now deciding about.",
             base=[head("Live"), tag], steps=list(g))
