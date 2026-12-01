from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Rights(VoiceoverScene):
    def construct(self):
        card(self, 3, "Media rights", "Why is a live game the most valuable thing on television?",
             "Chapter three. Media rights. A club's money comes from three places: people in the stadium, companies that "
             "want their name beside the team, and broadcasters. The third has grown fastest, and it is the one the league "
             "sells for everybody.", lit=("dollar", "unit"))
        self.manu()
        self.premier()
        self.braves()
        self.local_tv()
        self.f1()
        self.tko()
        self.packers()
        self.lesson_()

    def manu(self):
        G = R["rights"]
        items = [(k, v, {"commercial": SPONSOR, "broadcasting": TV, "matchday": GATE}[k], f"{gbp(v, 1)}  ({100 * v / G['mu_rev']:.0f}%)")
                 for k, v in sorted(G["mu"].items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=360, x0=-0.6, top=1.4, row=1.0, length=6.0, size=18, bar_h=0.55)
        ball = draw.soccer_ball(0.7).move_to([-5.2, 2.4, 0])
        hd = tx(f"Manchester United's revenue, year to June 2026: {gbp(G['mu_rev'], 1)}", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Manchester United plc, Form 20-F for the year to 30 June 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Manchester United, one of the few football clubs whose accounts are filed with American "
             f"regulators, took in {G['mu_rev']:.1f} million pounds in the year to June 2026. <bookmark mark='b'/> The biggest "
             f"part, {G['mu']['commercial']:.0f} million, was commercial: sponsors, and shirts and scarves. "
             f"<bookmark mark='c'/> Broadcasting brought {G['mu']['broadcasting']:.0f} million, almost all of it from domestic "
             "competitions, mostly the Premier League's collective deals; the club played no European football that season. "
             f"<bookmark mark='d'/> Match days, tickets and hospitality at Old Trafford, brought {G['mu']['matchday']:.0f} million.",
             base=[rows.axis, hd, ball, src], steps=[VGroup()] + list(rows))

    def premier(self):
        G = R["rights"]
        c = stat_cards([(f"£{G['pl']:.1f}bn", "the Premier League's domestic media rights, four seasons from 2025/26", TV),
                        (f"£{G['pl'] / 4:.2f}bn", "a season, sold once for all twenty clubs", CLUB)], y=0.8, size=44, span=10.4)
        q = quote(["“the largest sports media deal ever completed in the UK”"], "Manchester United's Form 20-F for fiscal 2026",
                  size=19).move_to([0, -1.6, 0])
        beat(self,
             f"<bookmark mark='a'/> The league sells its domestic rights for four seasons at a time. The cycle that began in "
             f"2025 is worth {G['pl']:.1f} billion pounds, <bookmark mark='b'/> about {G['pl'] / 4:.2f} billion a season, sold "
             "once on behalf of all twenty clubs and paid out partly equally and partly by results and by how often a club is "
             "shown. <bookmark mark='c'/> Manchester United's annual report calls it the largest sports media deal ever "
             "completed in Britain.",
             base=[], steps=[c[0], c[1], q])

    def braves(self):
        G = R["rights"]
        tot = sum(G["braves"].values())
        cols = {"tickets and games": GATE, "broadcasting": TV, "retail and licensing": SPONSOR, "other": GREY_B}
        items = [(k, v, cols[k], f"{mn(v, 1)}  ({100 * v / tot:.0f}%)") for k, v in G["braves"].items()]
        rows = hbars(items, max_value=420, x0=-0.4, top=1.6, row=0.85, length=6.0, size=18, bar_h=0.5)
        hd = tx(f"The Atlanta Braves' baseball revenue, 2025: {mn(tot, 1)}", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Atlanta Braves Holdings, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Baseball leans more on the ballpark. The Atlanta Braves, also a listed company, took in "
             f"{tot:.0f} million dollars from baseball in 2025: <bookmark mark='b'/> {G['braves']['tickets and games']:.0f} million "
             f"from games and the park, <bookmark mark='c'/> {G['braves']['broadcasting']:.0f} million from broadcasting, local "
             "and the league's shared national money, <bookmark mark='d'/> and the rest from shirts, licences and other things.",
             base=[rows.axis, hd, src], steps=[VGroup(), rows[0], rows[1], VGroup(rows[2], rows[3])])

    def local_tv(self):
        tv_ = draw.tv(2.2).move_to([-4.6, 0.4, 0])
        x = Cross(tv_, stroke_color=PUBLIC, stroke_width=6)
        lines = VGroup(tx("2023: the regional sports network carrying the Braves files for bankruptcy", 18, GREY_A, bold=True),
                       tx("January 2025: it emerges, renamed, and keeps paying through the season", 18, TV, bold=True),
                       tx("late 2025: it misses payments; the Braves end the contract", 18, PUBLIC, bold=True),
                       tx("2026: BravesVision, the club's own channel, which 'may provide less revenue'", 18, CLUB, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([1.6, 0.3, 0])
        for m in lines:
            fit(m, 8.6)
        src = source("Atlanta Braves Holdings, Form 10-K for 2025 (Diamond Sports Group, later Main Street Sports Group)", size=12)
        beat(self,
             "<bookmark mark='a'/> But broadcasters can fail. Local cable channels paid American clubs for decades to show "
             "their games in their home region, and as households cancelled cable several of those channels ran into trouble. The channel that "
             "carried the Braves, part of Diamond Sports Group, filed for bankruptcy in 2023. <bookmark mark='b'/> It emerged "
             "in January 2025 as Main Street Sports Group and kept paying through that season. <bookmark mark='c'/> In late "
             "2025 it missed payments, and the Braves ended the contract. <bookmark mark='d'/> From 2026 the club shows its own "
             "games on its own service, which, its filing warns, may bring in less than the old contract did.",
             base=[tv_, src], steps=[lines[0], lines[1], VGroup(lines[2], x), lines[3]])

    def f1(self):
        G = R["rights"]
        cols = {"media rights": TV, "race promotion": GATE, "sponsorship": SPONSOR, "other": GREY_B}
        items = [(k, v, cols[k], f"{v:.1f}%") for k, v in G["f1"].items()]
        rows = hbars(items, max_value=40, x0=-0.4, top=1.5, row=0.85, length=5.6, size=18, bar_h=0.5)
        car = draw.race_car(2.6).move_to([-4.6, -2.4, 0])
        hd = tx(f"Formula 1's revenue, 2025: {bn(G['f1_rev'] / 1000, 2)}", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Liberty Media Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Formula One is a league owned by a company, Liberty Media, rather than by its teams. In 2025 "
             f"it took in {G['f1_rev'] / 1000:.2f} billion dollars. <bookmark mark='b'/> Media rights were "
             f"{G['f1']['media rights']:.0f} per cent; <bookmark mark='c'/> the fees cities and circuits pay to host a race, "
             f"{G['f1']['race promotion']:.0f} per cent; <bookmark mark='d'/> sponsorship {G['f1']['sponsorship']:.0f} per "
             "cent, and the rest hospitality, freight and other things.",
             base=[rows.axis, hd, car, src], steps=[VGroup(), rows[0], rows[1], VGroup(rows[2], rows[3])])

    def tko(self):
        G = R["rights"]
        u, w = G["ufc"], G["wwe"]
        rows = [["2025, US$ million", "media", "live events", "partnerships", "consumer", "media share"],
                ["UFC", f"{u['media']:,.0f}", f"{u['live events']:,.0f}", f"{u['partnerships']:,.0f}", f"{u['consumer']:,.0f}",
                 f"{100 * u['media'] / sum(u.values()):.0f}%"],
                ["WWE", f"{w['media']:,.0f}", f"{w['live events']:,.0f}", f"{w['partnerships']:,.0f}", f"{w['consumer']:,.0f}",
                 f"{100 * w['media'] / sum(w.values()):.0f}%"]]
        t = ctable(rows, col_x=[-6.2, -3.0, -1.3, 0.8, 3.0, 4.9], top=1.2, row_h=0.8, size=19, colors=[WHITE, TV, GATE, SPONSOR, GREY_A, TV])
        oc = draw.octagon(1.4).move_to([-5.2, -2.2, 0])
        src = source("TKO Group Holdings, Form 10-K for 2025 (revenue by source, before eliminations)", size=12)
        beat(self,
             "<bookmark mark='a'/> The same is true of fighting and wrestling, sold by one company, TKO. <bookmark mark='b'/> "
             f"The UFC took in {sum(u.values()):,.0f} million dollars in 2025, {100 * u['media'] / sum(u.values()):.0f} per cent "
             f"of it from media; <bookmark mark='c'/> WWE {sum(w.values()):,.0f} million, {100 * w['media'] / sum(w.values()):.0f} "
             "per cent from media, with Netflix, ESPN and others among its distributors.",
             base=[t[0], oc, src], steps=[VGroup(), t[1], t[2]])

    def packers(self):
        G = R["rights"]
        c = stat_cards([(mn(G["national"], 1), "the Packers' national revenue, year to March 2026", TV),
                        (f"+{mn(G['national_up'], 1)}", "that year (4.8%)", CLUB),
                        (f"+{mn(G['national_up25'], 1)}", "the year before (7.5%)", CLUB)], y=0.4, size=38, span=12.0)
        src = source("Green Bay Packers' reports of 2025 and 2026 (packers.com)", size=12)
        tag = estimate_tag("why live games hold their price: this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> And in American football the league's national money dwarfs the rest. The Packers' share was "
             f"{G['national']:.1f} million dollars in the year to March 2026, <bookmark mark='b'/> up {G['national_up']:.1f} "
             f"million, <bookmark mark='c'/> after {G['national_up25']:.1f} million the year before, as the league's "
             "television and streaming contracts stepped up. Live games are among the last programmes that large audiences "
             "watch as they happen, advertisements included, and broadcasters and streamers pay for that.",
             base=[src, tag], steps=list(c))

    def lesson_(self):
        lesson(self, "Media rights",
               [("a club earns from the stadium, from sponsors and from broadcasters", GATE),
                ("the broadcast money is sold by the league, for everyone", TV),
                ("live games hold audiences that other television has lost", CLUB),
                ("but a buyer can fail, as the regional channels did", PUBLIC)],
               "So: <bookmark mark='a'/> a club earns from its stadium, its sponsors and its broadcasters. <bookmark mark='b'/> "
               "The broadcast money is mostly sold by the league, for everyone at once. <bookmark mark='c'/> Live games hold "
               "audiences that the rest of television has lost, which is why their price has kept rising. <bookmark mark='d'/> "
               "But a buyer can fail, as America's regional sports channels did, and a club's income falls with it.")
