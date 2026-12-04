from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.packers()
        self.law()
        self.teams()
        self.questions()
        self.title()

    def packers(self):
        H = R["hook"]
        ball = draw.football(1.6).move_to([-5.0, 1.9, 0])
        c = stat_cards([(mn(H["national"], 1), "the Packers' share of the league's national money, year to March 2026", TV),
                        (mn(H["net"], 1), "their net income", OWNER),
                        (mn(H["reserve"]), "their reserve fund", GATE)], y=-0.2, size=40, span=12.4)
        src = source("Green Bay Packers, report of the year to 31 March 2026 (packers.com, 24 July 2026)", size=12)
        beat(self,
             "<bookmark mark='a'/> Green Bay, Wisconsin, is a small city with a team in the National Football League. In the "
             f"year to March 2026 the Packers received {H['national']:.1f} million dollars as their share of the league's "
             f"national money, mostly from television. <bookmark mark='b'/> They reported a net income of {H['net']:.1f} "
             "million <bookmark mark='c'/> and a reserve fund larger than a whole year of that national money. The club calls "
             "itself the league's only publicly owned franchise, and it reports its results to its shareholders every summer.",
             base=[ball, src], steps=list(c))

    def law(self):
        q = quote(["“The antitrust laws ... shall not apply to any joint agreement by or among persons engaging in",
                   "or conducting the organized professional team sports of football, baseball, basketball, or hockey,",
                   "by which any league of clubs ... sells or otherwise transfers all or any part of the rights of such",
                   "league’s member clubs in the sponsored telecasting of the games ...”"],
                  "15 U.S.C. 1291, the Sports Broadcasting Act of 1961", size=19, width=12.2).move_to([0, 0.4, 0])
        tv_ = draw.tv(1.8).move_to([0, -2.4, 0])
        beat(self,
             "<bookmark mark='a'/> How can a small town keep a team that big cities would pay a fortune for? Part of the answer "
             f"is a law of {R['hook']['law']}. Congress wrote that the antitrust laws shall not apply when a league of football, "
             "baseball, basketball or hockey clubs sells its members' television rights together. <bookmark mark='b'/> "
             "Thirty-two businesses that compete on the field may agree on one price off it, and split the money.",
             base=[], steps=[q, tv_])

    def teams(self):
        H = R["hook"]
        ser = {"sports teams and clubs": ({float(y): v for y, v in H["teams"].items()}, CLUB)}
        ch = line_chart(ser, x=(1998, 2022), y=(0, 45), xticks=[1998, 2002, 2006, 2010, 2014, 2018, 2022],
                        yticks=[0, 10, 20, 30, 40], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="revenue, US$ billion a year", width=8.4, height=4.2, center=(-0.4, -0.4))
        m0 = marker(ch.ax, 1998, H["t98"], f"1998: {bn(H['t98'])}", CLUB, side=UP)
        m1 = marker(ch.ax, 2022, H["t22"], f"2022: {bn(H['t22'])}", GATE, side=LEFT)
        src = source("Census Bureau, Service Annual Survey via FRED (REVEF711211TAXABL: sports teams and clubs, taxable employer firms)", size=12)
        beat(self,
             "<bookmark mark='a'/> It has been a good arrangement for owners. Follow what America's professional teams and "
             "clubs took in, year by year. <bookmark mark='b'/> In 1998, under ten billion dollars. <bookmark mark='c'/> By "
             f"2022, {H['t22']:.1f} billion: almost five times as much, while prices in general did not double.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["sports teams and clubs"], ch.labels["sports teams and clubs"]), m0, m1])

    def questions(self):
        st = draw.stadium(3.6).move_to([-4.4, 0.2, 0])
        lines = VGroup(tx("what is sold: a contest whose result nobody knows", 19, CLUB, bold=True),
                       tx("who makes it: rivals, who cannot make it alone", 19, BIG, bold=True),
                       tx("what holds it together: rules the rivals agree among themselves", 19, TV, bold=True),
                       tx("who pays: players, fans and taxpayers, each in a different way", 19, PUBLIC, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.6, 0.1, 0])
        for m in lines:
            fit(m, 8.8)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> This part is about that arrangement and the business around it. What a league sells is a "
             "contest whose result nobody knows. <bookmark mark='b'/> It is made by rivals, and no club can make it alone. "
             "<bookmark mark='c'/> What holds the rivals together is a set of rules they agree among themselves: shared "
             "money, caps on pay, drafts of young players. <bookmark mark='d'/> And someone pays for those rules: the players, "
             "the fans and, through the stadiums, the taxpayers, each in a different way.",
             base=[st, tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-five: sports and live entertainment. Why are sports leagues "
                            "allowed to run as cartels, and who pays for it?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
