from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Hits(VoiceoverScene):
    def construct(self):
        card(self, 4, "Hits and sequels", "Why does the industry make the same games again and again?",
             "Chapter four. Hits and sequels. A big game takes years to make, and faces the same lottery as a film: most "
             "titles disappoint and a few pay for the rest. The industry's answer is the franchise.", lit=("moat", "change"))
        self.franchise()
        self.sequel()
        self.wait_()
        self.bookings()
        self.lesson()

    def franchise(self):
        H = R["hook"]
        disks = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.9, height=1.2, stroke_color=PUB, stroke_width=2, fill_color="#1F2633",
                                          fill_opacity=1) for _ in range(6)]).arrange(RIGHT, buff=0.25).move_to([0, 0.6, 0])
        nums = VGroup(*[tx(t, 16, PUB, bold=True).move_to(d) for t, d in zip(("III", "VC", "SA", "IV", "V", "VI"), disks)])
        c = tx(f"the series: over {H['series']:.0f} million copies shipped; Grand Theft Auto V alone, over {H['gta5']} million", 18, STOCK, bold=True).move_to([0, -1.4, 0])
        src = source("Take-Two Interactive, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "Grand Theft Auto is a franchise of numbered games stretching back decades. <bookmark mark='a'/> Each new one "
             "arrives to players who already know what they are buying. <bookmark mark='b'/> Take-Two says the series has sold "
             f"over {H['series']:.0f} million copies, and every new one starts with that audience. A sequel does not remove the "
             "lottery, but it buys a better ticket.",
             base=[src], steps=[VGroup(disks, nums), c])

    def sequel(self):
        S = R["sequel"]
        o, q = S["original"], S["sequel"]
        rows = [["ten titles a year, picked by judgment", "new ideas", "sequels"],
                ["a title's median earnings, times its cost", f"{S['median']:.2f}x", f"{S['median_seq']:.2f}x"],
                ["average return on the slate", f"{100 * o['ret']:+.0f}%", f"{100 * q['ret']:+.0f}%"],
                ["a bad year (one in ten)", f"-${-o['p10'] / 1e6:,.0f}m", f"-${-q['p10'] / 1e6:,.0f}m"],
                ["a great year (one in ten)", f"+${o['p90'] / 1e6:,.0f}m", f"+${q['p90'] / 1e6:,.0f}m"]]
        cols = [None, [GREY_A, PUB, STOCK]] + [[GREY_A, PUB, STOCK]] * 3
        t = table(rows, col_x=[-6.0, 0.6, 3.6], top=1.6, row_h=0.8, size=17, colors=cols)
        hd = tx("Sequels as insurance, in the Works' slate from Part 39", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works: sequels with a higher median (0.90x) and a narrower spread (0.6 against 1.1)", size=12)
        beat(self,
             "Put numbers on it with the slate from Part 39. <bookmark mark='a'/> Suppose a sequel's median earnings are higher, "
             f"{S['median_seq']:.2f} times its cost against {S['median']:.2f} for a new idea, and far less spread out. "
             f"<bookmark mark='b'/> A slate of sequels returns less on average, {100 * q['ret']:.0f} per cent against "
             f"{100 * o['ret']:.0f}, <bookmark mark='c'/> but its bad years are much milder, <bookmark mark='d'/> and its great "
             "years far smaller. Sequels trade the upside for safety, which is the trade a company with shareholders and "
             "salaries to pay every quarter usually makes.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def wait_(self):
        C = R["called"]
        c = stat_cards([(bn(C["q2"], 2), "Take-Two's net bookings, July to September 2026, before the launch", LOSS),
                        (f"{100 * (C['q2'] / C['q2p'] - 1):+.0f}%", "against a year before", LOSS)], y=0.4, size=44, span=10)
        src = source("Take-Two Interactive, Form 10-Q for the quarter to September 2026", size=12)
        beat(self,
             "The months before a hit are lean. <bookmark mark='a'/> In the quarter before Grand Theft Auto VI's launch, "
             f"Take-Two's net bookings, what players committed to spend, were {C['q2']:.1f} billion dollars, <bookmark mark='b'/> "
             f"{100 * (1 - C['q2'] / C['q2p']):.0f} per cent less than a year before. Then came the launch day of the hook, when "
             "players spent more in a day, by the company's estimate, than it had booked in the whole quarter.",
             base=[src], steps=list(c))

    def bookings(self):
        L = R["live"]
        C = R["called"]
        items = [("Take-Two's net bookings, fiscal 2025", L["tt_nb25"], PUB, bn(L["tt_nb25"], 2)),
                 ("fiscal 2026", L["tt_nb"], PUB, bn(L["tt_nb"], 2)),
                 ("its outlook for fiscal 2027, with the new game", (C["lo"] + C["hi"]) / 2, STOCK, f"${C['lo']:.1f}-{C['hi']:.1f}bn")]
        rows = hbars(items, max_value=9, x0=1.2, top=1.2, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx("A franchise's year arrives all at once", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Take-Two Interactive, Form 10-K for fiscal 2026 and earnings release of 9 November 2026 (Form 8-K)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Take-Two's bookings were {L['tt_nb25']:.1f} billion dollars in the year to March 2025, "
             f"<bookmark mark='b'/> {L['tt_nb']:.1f} billion the next. <bookmark mark='c'/> For the year that includes the new game, "
             f"it told investors in November to expect {C['lo']:.1f} to {C['hi']:.1f} billion. A publisher's results follow its "
             "release calendar.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("a big game takes years and faces the same lottery as a film", PUB),
                 ("franchises are the industry's insurance: known worlds, returning players", STOCK),
                 ("a publisher's year depends on when its biggest game ships", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Hits and sequels, in three lines. <bookmark mark='a'/> A big game takes years to make and faces the same lottery as a "
             "film. "
             "<bookmark mark='b'/> Franchises are the industry's insurance: a world players know, and players who come back. "
             "<bookmark mark='c'/> And a publisher's year depends on when its biggest game ships.",
             base=[head("Hits and sequels"), tag], steps=list(g))
