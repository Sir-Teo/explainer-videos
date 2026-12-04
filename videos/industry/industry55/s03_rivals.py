from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Rivals(VoiceoverScene):
    def construct(self):
        card(self, 2, "A team needs its rivals", "Why can no club make its product alone?",
             "Chapter two. A team needs its rivals. Most firms would love to see their competitors vanish. A sports club "
             "that drove every rival out of business would have nothing left to sell.", lit=("unit", "make"))
        self.paradox()
        self.relative()
        self.luck()
        self.spread()
        self.joint()
        self.lesson_()

    def paradox(self):
        sb = draw.scoreboard(3.4, "HOME", "AWAY", (3, 2)).move_to([-3.4, 0.2, 0])
        lines = VGroup(tx("a car maker wants rivals' cars to be worse", 19, GREY_A, bold=True),
                       tx("a club wants rivals good enough to beat it sometimes", 19, CLUB, bold=True),
                       tx("the product is the game, made by two firms at once", 19, BIG, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([2.6, 0.2, 0])
        for m in lines:
            fit(m, 7.4)
        tag = estimate_tag("after Walter Neale, 'The Peculiar Economics of Professional Sports' (1964)", size=12)
        beat(self,
             "<bookmark mark='a'/> In 1964 the economist Walter Neale called this the peculiar economics of professional sport. "
             "A car maker is happiest when its rivals' cars are worse than its own. <bookmark mark='b'/> A club is happiest "
             "when its rivals are good enough to beat it now and then, because people pay to watch a contest, not a "
             "demonstration. <bookmark mark='c'/> The product, a game, is made by two firms at once, and a season by all "
             "of them together.",
             base=[sb, tag], steps=list(lines))

    def relative(self):
        C = R["rivals"]["curve"]
        ser = {"winning percentage": ({c["talent"]: 100 * c["w"] for c in C}, CLUB)}
        ch = line_chart(ser, x=(0, 4), y=(0, 100), xticks=[0, 1, 2, 3, 4], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{v:.0f}x", yfmt=lambda v: f"{v:.0f}%", ylabel="one club's winning percentage",
                        xlabel="its talent against each of seven equal rivals", width=8.0, height=4.4, center=(-0.6, -0.3))
        w1 = next(c["w"] for c in C if abs(c["talent"] - 1.0) < 1e-6)
        w2 = min(C, key=lambda c: abs(c["talent"] - 2.0))
        w4 = C[-1]
        m1 = marker(ch.ax, 1.0, 100 * w1, "equal: 50%", CLUB, side=LEFT)
        m2 = marker(ch.ax, w2["talent"], 100 * w2["w"], f"twice as good: {100 * w2['w']:.0f}%", BIG, side=UP)
        m4 = marker(ch.ax, 4.0, 100 * w4["w"], f"four times: {100 * w4['w']:.0f}%", GATE, side=LEFT)
        tag = estimate_tag("the Works: a club beats a rival with probability t / (t + t')", size=12)
        beat(self,
             "<bookmark mark='a'/> In the Works, a club beats a rival with a probability that depends on their talent: twice "
             "as good means winning two games in three against that rival. <bookmark mark='b'/> With equal talent, a club "
             "wins half its games. <bookmark mark='c'/> Double its talent against seven ordinary rivals and it wins about "
             f"{100 * w2['w']:.0f} per cent. <bookmark mark='d'/> Quadruple it and it still wins only about "
             f"{100 * w4['w']:.0f} per cent. Each extra dollar of talent buys fewer extra wins, and every win one club buys is "
             "a loss for another: across a league, winning percentages always average one half.",
             base=[ch.frame, tag], steps=[ch.lines["winning percentage"], m1, m2, m4])

    def luck(self):
        L = R["rivals"]
        pts = sorted(L["luck_season"], reverse=True)
        st = league_strip(pts, colors=[LUCK] * len(pts))
        hd = tx("Thirty clubs of equal talent: one season of 82 coin-toss games each", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx(f"luck alone spreads records by about {100 * L['luck']:.1f} points (this season: {100 * L['luck_sd']:.1f})", 18, LUCK,
                  bold=True).move_to([0, 1.7, 0])
        tag = estimate_tag("the Works: one simulated season", size=12)
        beat(self,
             "<bookmark mark='a'/> Luck matters too. Give thirty clubs exactly equal talent and play an 82-game season of coin "
             "tosses. <bookmark mark='b'/> Records still spread out: some clubs win fifty, some thirty-odd. "
             f"<bookmark mark='c'/> The typical distance from .500 is about {100 * L['luck']:.1f} percentage points, half "
             "divided by the square root of the number of games. Economists compare a real league's spread with that one.",
             base=[hd, st.half, tag], steps=[VGroup(), st, note])

    def spread(self):
        L = R["rivals"]
        st0 = league_strip(sorted(L["luck_season"], reverse=True), colors=[LUCK] * 30)
        st1 = league_strip(L["base_w"])
        note = tx(f"the Works' league with no rules: {L['ns']:.2f} times luck's spread", 19, BIG, bold=True).move_to([0, 1.7, 0])
        tag = estimate_tag("the Works: the Noll-Scully ratio, spread of records over luck's", size=12)
        beat(self,
             "<bookmark mark='a'/> The ratio of the two is called the Noll-Scully measure, after the economists Roger Noll "
             "and Gerald Scully. <bookmark mark='b'/> In the Works' league with no rules, money buys talent, and records spread "
             f"{L['ns']:.2f} times as much as luck alone would spread them. <bookmark mark='c'/> A ratio near one would be a "
             "league of coin tosses, which might bore fans as much as a league with one permanent champion. Where the best "
             "point lies is an argument, not a fact.",
             base=[st0.half, tag], steps=[ghost(st0), st1, note])

    def joint(self):
        icons = VGroup(draw.jersey(1.1, CLUB, "7"), draw.jersey(1.1, BIG, "23"), draw.jersey(1.1, SMALL, "11"),
                       draw.jersey(1.1, TV, "4")).arrange(RIGHT, buff=0.5).move_to([0, 1.6, 0])
        lines = VGroup(tx("as thirty firms: they compete for players, fans and sponsors", 19, CLUB, bold=True),
                       tx("as one firm: they sell one product, a season, and set its rules together", 19, TV, bold=True),
                       tx("the law treats them as both, depending on what they are agreeing", 19, GATE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, -1.1, 0])
        for m in lines:
            fit(m, 12)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> So is a league thirty firms or one? <bookmark mark='b'/> As thirty, its clubs compete for "
             "players, fans and sponsors. <bookmark mark='c'/> As one, they sell a single product, a season, and must agree "
             "its rules: the schedule, the number of teams, who may join. <bookmark mark='d'/> American law has treated "
             "them as both, depending on what they are agreeing. Selling television rights together is protected by statute; "
             "much else that clubs agree has been argued over in court.",
             base=[tag], steps=[icons, lines[0], lines[1], lines[2]])

    def lesson_(self):
        lesson(self, "A team needs its rivals",
               [("the product is a contest, made jointly by rivals", CLUB),
                ("every win one club buys is another club's loss", BIG),
                ("luck alone spreads records; money spreads them further", LUCK),
                ("so a league must agree rules no ordinary industry could", TV)],
               "Four things to keep from this chapter. <bookmark mark='a'/> The product is a contest made jointly by rivals. <bookmark mark='b'/> Every win one club "
               "buys is another's loss, so spending on players is partly an arms race. <bookmark mark='c'/> Luck spreads "
               "records; money spreads them further. <bookmark mark='d'/> And so a league agrees rules that, in any ordinary "
               "industry, would be called a cartel.")
