from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry55.common import *  # noqa: F403


def _cur(c) -> str:
    return {"GBP": "£", "EUR": "€"}.get(c["currency"], "$")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who owns the leagues, the venues and the bets?",
             "Chapter nine. The landscape, as of December 2026: the listed companies in sport and live entertainment, the "
             "bookmakers that returned to America, and the map of everyone else.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.betting()
        self.world()
        board_beat(self, PART)
        self.map()

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"]], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], f"{_cur(c)}{c['revenue']:,.2f}bn ({c['fy'][:4]})") for c in C]
        rows = hbars(items, max_value=27, x0=-0.4, top=2.6, row=0.33, length=6.0, size=13, bar_h=0.22)
        hd = tx("Revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.2)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.75)
        fit(key)
        src = source("SEC company facts (Forms 10-K and 20-F); Manchester United's fiscal 2026 from its 20-F; pounds and euros as reported", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> By revenue, Live Nation is far the largest, {g['LYV']['revenue']:.1f} billion dollars, then "
             f"Flutter, the owner of FanDuel, at {g['FLUT']['revenue']:.1f} billion. <bookmark mark='b'/> Then DraftKings, TKO and "
             "Liberty Media, owner of Formula One and MotoGP; Churchill Downs, the racetrack and betting company; the data "
             "firms that sell live statistics to bookmakers; and the clubs themselves, at around a billion each or less. "
             "Most of the world's great clubs and every major league are privately owned, so they are not on this chart.",
             base=[rows.axis, hd, key, src], steps=[rows[:2], rows[2:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:+.1f}%") for c in C]
        rows = hbars(items, max_value=24, x0=-0.6, top=2.5, row=0.33, length=4.6, size=13, bar_h=0.22)
        hd = tx("Pre-tax income over revenue, median of the last three years", 21, WHITE, bold=True).to_edge(UP, buff=0.2)
        src = source("Forms 10-K and 20-F via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             "<bookmark mark='a'/> Margins are thin almost everywhere. Churchill Downs kept a median "
             f"{g['CHDN']['margin']:.0f} cents of pre-tax profit on the dollar; MSG Entertainment {g['MSGE']['margin']:.0f}; "
             "TKO, Sportradar, Sphere and Live Nation four or five. <bookmark mark='b'/> The listed clubs hover around "
             "nothing or below it, and the newer online bookmakers and data firms have mostly lost money while they bought "
             "customers. Our reading: the value in sport sits in the scarce things, the leagues' rights and the best players, "
             "and those are mostly privately held.",
             base=[rows.axis, hd, src], steps=[rows[:7], rows[7:]])

    def betting(self):
        L = R["landscape"]
        ser = {"Flutter (FanDuel)": ({float(y): v for y, v in L["flut"].items()}, BET),
               "DraftKings": ({float(y): v for y, v in L["dkng"].items()}, PLAYER),
               "Churchill Downs": ({float(y): v for y, v in L["chdn"].items() if y >= 2018}, GATE)}
        ch = line_chart(ser, x=(2018, 2025), y=(0, 18), xticks=[2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025], yticks=[0, 5, 10, 15],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, US$ billion",
                        width=7.8, height=4.0, center=(-1.4, -0.45))
        law = DashedLine(ch.ax.c2p(2018.37, 0), ch.ax.c2p(2018.37, 17), stroke_color=GREY_B, stroke_width=2)
        lab = tx(f"May {L['murphy']}: Murphy v. NCAA", 13, GREY_B).next_to(ch.ax.c2p(2018.37, 16), RIGHT, buff=0.1)
        src = source("SEC company facts (Forms 10-K); the Supreme Court, Murphy v. NCAA (No. 16-476)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The fastest change is betting. In May {L['murphy']} the Supreme Court struck down the "
             "federal law that had stopped most states from authorizing sports betting. <bookmark mark='b'/> Flutter, which "
             "owns FanDuel, has grown by almost three-quarters since 2022, worldwide. <bookmark mark='c'/> DraftKings grew "
             f"almost tenfold from 2020, to {L['dkng'][2025]:.1f} billion dollars last year. <bookmark mark='d'/> Churchill "
             "Downs, built on horse racing, nearly tripled from the year of the ruling. The case had begun when the NCAA and "
             "three professional leagues sued to stop New Jersey's betting law.",
             base=[ch.frame, src], steps=[VGroup(law, lab)] + [VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def world(self):
        W = R["world"]
        col = {"Europe": BIG, "India": OWNER, "Korea": PLAYER, "China": PUBLIC}
        items = [(n, v, col[g], bn(v, 2)) for n, v, g in W["rows"]]
        rows = hbars(items, max_value=2.6, x0=1.3, top=1.95, row=0.8, length=4.4, size=16, bar_h=0.44)
        hd = tx("Beyond America: rights and live money, US$ billion a year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"Damai kept {W['damai_margin']:.0f}% of its live revenue after direct costs and marketing; "
                  f"Alibaba owns {W['damai_owner']:.0f}% of it", 14, PUBLIC).next_to(rows, DOWN, buff=0.45)
        fit(note)
        src = source("BCCI media advisory (15 June 2022); Manchester United 20-F; HYBE business report for 2025 (DART, 20 March "
                     "2026); Damai Entertainment results (HKEX, 27 May 2026); at H.10 rates averaged over each year", size=11)
        beat(self,
             "<bookmark mark='a'/> Beyond America and Europe the same pieces turn up with different owners. Start with the "
             f"yardstick: a season of the Premier League on British screens, about {W['pl']:.1f} billion dollars. "
             "<bookmark mark='b'/> India's richest competition, cricket's Indian Premier League, belongs to the national "
             "cricket board, which sold its media rights by auction in 2022 for the five seasons from 2023: about "
             f"{W['ipl']:.1f} billion dollars a season, more than half the Premier League's British price. As in America, the league "
             "sells for everyone, and the board, not the teams, holds the rights. <bookmark mark='c'/> In Korea the live "
             "money is music. HYBE, the company behind BTS, now takes almost as much from concerts and fan meetings as from "
             "albums and streaming, and more than twice its concert money of two years before. <bookmark mark='d'/> And in "
             "China the ticket seller is Damai, majority-owned by Alibaba, which sold tickets for more than four hundred "
             "thousand shows in its latest year. Its live business kept about half its revenue after the costs of the "
             "service and its marketing. As at Ticketmaster, the margin is in the ticket machine, not on the stage.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], VGroup(rows[3], note)])

    def map(self):
        names = [("American leagues", "NFL, NBA, MLB, NHL, MLS; college sport", CLUB),
                 ("European football", "Premier League, La Liga, Bundesliga, Serie A, UEFA", BIG),
                 ("Leagues in Asia", "the IPL (BCCI), Nippon Professional Baseball, the J.League, the KBO, the Chinese Super League", OWNER),
                 ("Owned by promoters", "Formula One and MotoGP (Liberty), UFC and WWE (TKO)", TV),
                 ("Listed clubs", "Manchester United, Borussia Dortmund, Juventus, Braves, MSG Sports", SMALL),
                 ("Live and tickets", "Live Nation, AEG, CTS Eventim, HYBE, Damai, Sphere, MSG Entertainment, StubHub", LIVE),
                 ("Betting and data", "Flutter, DraftKings, Entain, Churchill Downs, Sportradar, Genius", BET),
                 ("Buyers of rights", "Disney's ESPN, NBCUniversal, Paramount, Fox, Amazon, Netflix, Sky, DAZN", GATE)]
        g = VGroup(*[VGroup(tx(n, 16, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.1, 0])
        for row in g:
            fit(row)
        tag = estimate_tag("this series' map: names are this series' selection; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Last, everyone else, with names but no figures. The American leagues, and college sport "
             "beside them. <bookmark mark='b'/> Europe's football leagues and UEFA. <bookmark mark='c'/> Asia's leagues: "
             "cricket's IPL, baseball in Japan and Korea, football in Japan and China. <bookmark mark='d'/> Competitions "
             "owned by a promoter: Formula One, MotoGP, the UFC and WWE. <bookmark mark='e'/> The few listed clubs. "
             "<bookmark mark='f'/> Promoters, venues and ticket sellers, from Live Nation to Damai. <bookmark mark='g'/> "
             "Bookmakers and data firms. <bookmark mark='h'/> And the buyers of rights: broadcasters and, more and more, "
             "streamers.",
             base=[tag], steps=list(g))
