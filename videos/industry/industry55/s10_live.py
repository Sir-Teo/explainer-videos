from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Live(VoiceoverScene):
    def construct(self):
        card(self, 8, "Concerts, fights and tickets", "Where is the money in a night out?",
             "Chapter eight. Concerts, fights and tickets. Beside the leagues sits the rest of live entertainment: tours, "
             "festivals, fights and shows. Its economics are different, and the biggest company in it makes most of its "
             "profit somewhere other than on stage.", lit=("unit", "dollar"))
        self.scale()
        self.segments()
        self.margins()
        self.path()
        self.tko()
        self.census()
        self.antitrust()
        self.lesson_()

    def scale(self):
        L = R["live"]
        stg = draw.stage(4.2).move_to([0, 1.6, 0])
        c = stat_cards([(f"{L['fans']:.0f}m", "fans at Live Nation's events, 2025", LIVE),
                        (f"{L['tickets']:.0f}m", "fee-bearing tickets sold by Ticketmaster", TICKET),
                        (f"${L['gtv']:.1f}bn", "the value of those tickets", SPONSOR),
                        (f"{L['venues']:.0f}", "venues it owns, runs or books", CLUB)], y=-1.3, size=34, span=12.6)
        src = source("Live Nation Entertainment, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Live Nation, a concert promoter that merged with Ticketmaster, put on "
             f"events for {L['fans']:.0f} million fans in 2025, at 55,000 events for more than 11,000 artists. "
             f"<bookmark mark='b'/> Ticketmaster sold {L['tickets']:.0f} million tickets that carried its fees, "
             f"<bookmark mark='c'/> worth {L['gtv']:.1f} billion dollars. <bookmark mark='d'/> And the company owns, operates, "
             f"books or holds a stake in {L['venues']:.0f} venues.",
             base=[stg, src], steps=list(c))

    def segments(self):
        L = R["live"]["seg"]
        cols = {"concerts": LIVE, "ticketing": TICKET, "sponsorship": SPONSOR}
        items = [(k, v[0] / 1000, cols[k], bn(v[0] / 1000, 2)) for k, v in L.items()]
        rows = hbars(items, max_value=22, x0=-0.6, top=1.4, row=1.0, length=6.4, size=19, bar_h=0.55)
        hd = tx("Live Nation's revenue by business, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Live Nation Entertainment, Form 10-K for 2025 (segment results)", size=12)
        beat(self,
             f"<bookmark mark='a'/> By revenue, concerts dominate: {L['concerts'][0] / 1000:.1f} billion dollars, almost all of "
             "it ticket money that passes through to artists and the costs of the show. <bookmark mark='b'/> Ticketing brought "
             f"{L['ticketing'][0] / 1000:.1f} billion, <bookmark mark='c'/> and sponsorship and advertising "
             f"{L['sponsorship'][0] / 1000:.1f} billion.",
             base=[rows.axis, hd, src], steps=list(rows))

    def margins(self):
        L = R["live"]["seg"]
        cols = {"concerts": LIVE, "ticketing": TICKET, "sponsorship": SPONSOR}
        items = [(k, v[1], cols[k], f"{mn(v[1], 0)}  ({100 * v[1] / v[0]:.1f}% of revenue)") for k, v in L.items()]
        rows = hbars(items, max_value=1000, x0=-0.6, top=1.4, row=1.0, length=5.0, size=19, bar_h=0.55)
        hd = tx("Live Nation's operating income by business, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Live Nation Entertainment, Form 10-K for 2025 (segment results)", size=12)
        d = R["live"]["direct"]
        beat(self,
             "<bookmark mark='a'/> By profit the picture turns over. Concerts earned an operating income of "
             f"{L['concerts'][1]:.0f} million dollars, {100 * L['concerts'][1] / L['concerts'][0]:.1f} per cent of their revenue: "
             f"{d / 1000:.1f} billion went in direct costs, mostly to artists. <bookmark mark='b'/> Ticketing earned "
             f"{L['ticketing'][1]:.0f} million, {100 * L['ticketing'][1] / L['ticketing'][0]:.0f} per cent of its revenue. "
             f"<bookmark mark='c'/> Sponsorship earned {L['sponsorship'][1]:.0f} million, "
             f"{100 * L['sponsorship'][1] / L['sponsorship'][0]:.0f} per cent. The concerts are the reason fans come; the "
             "fees and the sponsors' banners are where the company makes its money.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2]])

    def path(self):
        L = R["live"]
        ser = {"Live Nation's revenue": ({float(y): v for y, v in L["lyv"].items()}, LIVE)}
        ch = line_chart(ser, x=(2015, 2025), y=(0, 28), xticks=[2015, 2017, 2019, 2021, 2023, 2025], yticks=[0, 10, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="US$ billion a year",
                        width=8.0, height=4.2, center=(-0.8, -0.4))
        m = marker(ch.ax, 2020, L["lyv"][2020], f"2020: {bn(L['lyv'][2020], 2)}", PUBLIC, side=RIGHT)
        m2 = marker(ch.ax, 2025, L["lyv"][2025], f"2025: {bn(L['lyv'][2025], 1)}", LIVE, side=LEFT)
        src = source("SEC company facts from Live Nation's Forms 10-K (the Filing Room's sec_sport extract)", size=12)
        hd = tx("Live Nation's revenue", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        beat(self,
             f"<bookmark mark='a'/> The business can stop dead. Live Nation took in {L['lyv'][2019]:.1f} billion dollars in "
             f"2019. <bookmark mark='b'/> In 2020, with gatherings banned, {L['lyv'][2020]:.1f} billion. "
             f"<bookmark mark='c'/> Then demand came back with a rush: {L['lyv'][2025]:.1f} billion in 2025, more than double "
             "the year before the pandemic.",
             base=[ch.frame, hd, src], steps=[ch.lines["Live Nation's revenue"], m, m2])

    def tko(self):
        L = R["live"]
        items = [("UFC revenue", L["ufc"][0], TV, mn(L["ufc"][0], 1)), ("UFC adjusted EBITDA", L["ufc"][1], OWNER,
                 f"{mn(L['ufc'][1], 1)} ({100 * L['ufc'][1] / L['ufc'][0]:.0f}%)"),
                 ("WWE revenue", L["wwe"][0], TV, mn(L["wwe"][0], 1)), ("WWE adjusted EBITDA", L["wwe"][1], OWNER,
                 f"{mn(L['wwe'][1], 1)} ({100 * L['wwe'][1] / L['wwe'][0]:.0f}%)")]
        rows = hbars(items, max_value=1900, x0=-0.4, top=1.6, row=0.85, length=5.6, size=18, bar_h=0.5)
        oc = draw.octagon(1.5).move_to([-5.4, -2.4, 0])
        hd = tx("TKO's two promotions, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("TKO Group Holdings, Form 10-K for 2025 (adjusted EBITDA as the company defines it)", size=12)
        beat(self,
             "<bookmark mark='a'/> Fighting and wrestling are leagues owned outright by a promoter, and the margins show it. "
             f"The UFC took in {L['ufc'][0]:,.0f} million dollars in 2025 <bookmark mark='b'/> and kept {L['ufc'][1]:.0f} "
             f"million as adjusted EBITDA, {100 * L['ufc'][1] / L['ufc'][0]:.0f} per cent of revenue. <bookmark mark='c'/> WWE "
             f"took in {L['wwe'][0]:,.0f} million <bookmark mark='d'/> and kept {L['wwe'][1]:.0f} million, "
             f"{100 * L['wwe'][1] / L['wwe'][0]:.0f} per cent. There are no club owners to share it with.",
             base=[rows.axis, hd, oc, src], steps=list(rows))

    def census(self):
        L = R["live"]
        ser = {"sports teams and clubs": ({float(y): v for y, v in L["teams"].items()}, CLUB),
               "promoters of arts, sports and events": ({float(y): v for y, v in L["promo"].items()}, LIVE),
               "performing arts companies": ({float(y): v for y, v in L["arts"].items()}, GREY_B)}
        ch = line_chart(ser, x=(1998, 2022), y=(0, 45), xticks=[1998, 2002, 2006, 2010, 2014, 2018, 2022], yticks=[0, 10, 20, 30, 40],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, US$ billion a year",
                        width=8.0, height=4.2, center=(-1.4, -0.4), nudge={"performing arts companies": -0.1})
        src = source("Census Bureau, Service Annual Survey via FRED (taxable employer firms)", size=12)
        beat(self,
             "<bookmark mark='a'/> Across America, the Census Bureau's surveys show the shape of it. Sports teams and clubs "
             f"took in {L['teams'][2022]:.1f} billion dollars in 2022. <bookmark mark='b'/> Promoters of concerts, sports and "
             f"other events, {L['promo'][2022]:.1f} billion, up from {L['promo'][1998]:.1f} billion in 1998. "
             f"<bookmark mark='c'/> Performing arts companies, theatre, dance and music groups, {L['arts'][2022]:.1f} billion, "
             f"up from {L['arts'][1998]:.1f} billion: far more slowly.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def antitrust(self):
        sc = draw.scales(1.6).move_to([-4.8, 0.4, 0])
        t = draw.ticket(2.2, TICKET, "ADMIT ONE").move_to([-4.8, -1.8, 0])
        q = quote(["“The U.S. Department of Justice and the attorneys general of certain states have sued us alleging",
                   "violations of various federal and state laws pertaining to antitrust, competition, unlawful or unfair",
                   "business practices, restraint of trade, and other causes of action.”"],
                  "Live Nation Entertainment, Form 10-K for 2025, risk factors", size=17, width=8.6).move_to([1.6, 0.3, 0])
        beat(self,
             "<bookmark mark='a'/> Owning the promoter, the venues and the ticket seller at once has drawn the government's "
             "attention. <bookmark mark='b'/> Live Nation's own filing reports that the Justice Department and several states "
             "have sued it under the antitrust laws, and that the Federal Trade Commission and some states have sued over its "
             "ticketing practices. The leagues' cartel is legal by statute; a promoter's reach is tested in court.",
             base=[sc, t], steps=[VGroup(), q])

    def lesson_(self):
        lesson(self, "Concerts, fights and tickets",
               [("on stage, the artist takes most of the money", LIVE),
                ("the fees and the sponsors carry the profits", TICKET),
                ("a league owned by its promoter keeps far more", OWNER),
                ("and controlling the venue and the ticket invites the regulator", PUBLIC)],
               "So: <bookmark mark='a'/> on stage, the artists take most of the money. <bookmark mark='b'/> The ticket fees and the "
               "sponsors carry the profits. <bookmark mark='c'/> A league owned outright by its promoter keeps far more than one "
               "owned by its clubs. <bookmark mark='d'/> And controlling the venue and the ticket at once invites the regulator.")
