from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Cinema(VoiceoverScene):
    def construct(self):
        card(self, 6, "Cinema and popcorn", "Who keeps the price of a ticket, and why does a cinema sell popcorn?",
             "Chapter six. Cinema. The first window is a business of its own, with a split of the ticket that favours the "
             "studio, and a counter that keeps the lights on.", lit=("dollar", "change"))
        self.box()
        self.attendance()
        self.ticket()
        self.popcorn()
        self.patron()
        self.premium()
        self.amc()

    def box(self):
        Cn = R["cinema"]
        B = Cn["box"]
        items = [(str(y), v, CINEMA if y not in (2020, 2021) else LOSS, f"${v:.1f}bn") for y, v in B.items()]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.0, gap=0.6, size=15, max_value=13)
        hd = tx("US and Canadian box office", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Comscore, as reported in AMC Entertainment's Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> <bookmark mark='b'/> Before the pandemic, American and Canadian cinemas sold about "
             f"{B[2019]:.1f} billion dollars of tickets a year. <bookmark mark='c'/> In 2020, with cinemas closed, barely a "
             "fifth of that. <bookmark mark='d'/> <bookmark mark='e'/> <bookmark mark='f'/> The recovery came year by year, "
             f"<bookmark mark='g'/> and stalled in 2024 at {B[2024]:.1f} billion, nearly a quarter below where it was before.",
             base=[hd, src], steps=list(bars))

    def attendance(self):
        Cn = R["cinema"]
        crowd1 = draw.crowd(12, 0.55, CINEMA, cols=6).move_to([-3.2, 0.0, 0])
        crowd2 = draw.crowd(7, 0.55, CINEMA, cols=6).move_to([3.2, 0.0, 0])
        l1 = tx(f"{Cn['att19']:,} million tickets, 2019", 18, CINEMA, bold=True).next_to(crowd1, DOWN, buff=0.4)
        l2 = tx(f"{Cn['att24']:,} million, 2024", 18, LOSS, bold=True).next_to(crowd2, DOWN, buff=0.4)
        src = source("Comscore, as reported in AMC Entertainment's Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Measured in visits, the fall is steeper: {Cn['att19']:,} million tickets in 2019, "
             f"<bookmark mark='b'/> {Cn['att24']} million in 2024, close to four in ten fewer. Higher prices made up some of the "
             "difference. Where did the missing audience go? Most likely to the sofa, where the same films now arrive on a "
             "streaming service a few weeks after they open.",
             base=[src], steps=[VGroup(crowd1, l1), VGroup(crowd2, l2)])

    def ticket(self):
        Cn = R["cinema"]
        share = Cn["film"] / Cn["adm"]
        bar = viz.bar_split([("studio", share, DIS), ("cinema", 1 - share, CINEMA)], total=1, width=10, height=0.8).move_to([0, 0.3, 0])
        l1 = tx(f"{100 * share:.0f}% to the studio as film rent", 17, DIS, bold=True).next_to(bar[0], DOWN, buff=0.2)
        l2 = tx(f"{100 * (1 - share):.0f}% to the cinema", 17, CINEMA, bold=True).next_to(bar[1], DOWN, buff=0.2)
        hd = tx(f"A ticket at AMC: ${Cn['ticket']:.2f} on average in 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("AMC Entertainment, Form 10-K for 2025: film exhibition costs against admissions revenues", size=12)
        beat(self,
             f"Where does the ticket go? AMC, which calls itself the world's largest cinema company, charged {Cn['ticket']:.2f} dollars "
             f"on average in 2025. <bookmark mark='a'/> It paid the studios {100 * share:.0f} per cent of its ticket revenue as "
             "film rent: the studio's share of every ticket, set film by film in each licence. <bookmark mark='b'/> It kept "
             "the rest, and from that it pays for the building, the staff and the screens.",
             base=[hd, src], steps=[VGroup(bar[0], l1), VGroup(bar[1], l2)])

    def popcorn(self):
        Cn = R["cinema"]
        share = Cn["fbcost"] / Cn["fb"]
        bar = viz.bar_split([("cost", share, LOSS), ("margin", 1 - share, PROFIT)], total=1, width=10, height=0.8).move_to([0, 0.3, 0])
        l1 = tx(f"{100 * share:.0f}¢ of food and drink", 17, LOSS, bold=True).next_to(bar[0], DOWN, buff=0.2)
        l2 = tx(f"{100 * (1 - share):.0f}¢ left over", 17, PROFIT, bold=True).next_to(bar[1], DOWN, buff=0.2)
        hd = tx(f"A dollar at the counter: AMC sold {bn(Cn['fb'], 2)} of food and drink in 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("AMC Entertainment, Form 10-K for 2025", size=12)
        beat(self,
             "Now the counter. <bookmark mark='a'/> For each dollar of popcorn, drinks and sweets AMC sold in 2025, the food "
             f"itself cost {100 * share:.0f} cents. <bookmark mark='b'/> The rest was left to pay for everything else. The "
             "studio takes much of the ticket; the cinema keeps nearly all of the popcorn. In a sense a cinema is a snack bar "
             "with a very expensive advertisement attached.",
             base=[hd, src], steps=[VGroup(bar[0], l1), VGroup(bar[1], l2)])

    def patron(self):
        Cn = R["cinema"]
        c = stat_cards([(f"${Cn['ticket']:.2f}", "average ticket", CINEMA), (f"${Cn['perpatron']:.2f}", "food and drink per visitor", PROFIT),
                        (f"{Cn['top3']}%", "of the box office taken by the three largest chains", STOCK)], y=0.4, size=40, span=11)
        src = source("AMC Entertainment, Form 10-K for 2025 (the share from Comscore)", size=12)
        beat(self,
             "<bookmark mark='a'/> So a visitor paid AMC for a seat, <bookmark mark='b'/> and another "
             f"{Cn['perpatron']:.2f} dollars at the counter: almost two-thirds as much again, and far more of the profit. "
             f"<bookmark mark='c'/> And three chains, AMC, Regal and Cinemark, take {Cn['top3']} per cent of the American box "
             "office between them.",
             base=[src], steps=list(c))

    def premium(self):
        Cn = R["cinema"]
        c = stat_cards([(f"{Cn['imax']}%", "AMC's share of IMAX screens' US market, end of 2025", CINEMA),
                        (f"${1e3 * Cn['imax_rev']:.0f}m", "IMAX's revenue, 2025", STOCK), (f"${1e3 * Cn['imax_op']:.0f}m", "its operating income", PROFIT)],
                       y=0.4, size=40, span=11)
        src = source("AMC Entertainment, Form 10-K for 2025; IMAX via SEC company facts", size=12)
        beat(self,
             "The cinemas' answer to the home screen is a bigger one. <bookmark mark='a'/> AMC says it ran "
             f"{Cn['imax']} per cent of the American market for IMAX, the giant-screen format with its own cameras, projectors "
             f"and sound. <bookmark mark='b'/> IMAX itself took in {1e3 * Cn['imax_rev']:.0f} million dollars in 2025 "
             f"<bookmark mark='c'/> and kept about a fifth of it as operating income, selling an experience a living room "
             "cannot match, at a higher price per seat.",
             base=[src], steps=list(c))

    def amc(self):
        Cn = R["cinema"]
        ch = line_chart({"operating income": ({y: v for y, v in Cn["amc_op"].items() if v is not None}, CINEMA)}, x=(2015, 2025), y=(-4.5, 1),
                        xticks=[2015, 2017, 2019, 2021, 2023, 2025], yticks=[-4, -3, -2, -1, 0, 1], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.0f}bn", ylabel="AMC Entertainment's operating income, $bn", width=8.4, height=4.2, center=(-1.0, -0.45))
        zero = DashedLine(ch.ax.c2p(2015, 0), ch.ax.c2p(2025, 0), color=GREY_B, stroke_width=1.5)
        src = source("AMC Entertainment, Forms 10-K via SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> AMC made a small operating profit every year before 2020, lost four billion dollars when the "
             "cinemas closed, and has run at a loss or close to it every year since. A cinema's costs are mostly fixed: the "
             "lease, the screens, the staff on a Saturday night. Fewer visits spread the same buildings over less revenue. It "
             "is the streamer's lesson, played backwards.",
             base=[ch.frame, zero, src], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])
