from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403

ARTS = ("pop", "jazz", "sleep", "farm")
GRPS = ("heavy", "casual", "niche", "loop")
GRP_COL = {"heavy": "#FF8FB1", "casual": "#C9D3E0", "niche": "#7EC8F5", "loop": "#9AA3B2"}


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: share out a month of streams", "If the subscribers pay one pot, how should it be split among the artists?",
             "Chapter one. Run it. You run a music service for a month, and you must decide how its money is shared among the "
             "artists your subscribers played.", lit=("sold", "dollar"))
        self.board()
        self.listeners()
        self.streams()
        self.prorata()
        self.usercentric()
        self.whose()
        self.loops()
        self.lesson()

    def board(self):
        U = R["run"]
        ph = draw.phone(2.4).move_to([-4.4, -0.2, 0])
        lines = VGroup(tx(f"{U['accounts'] / 1e6:.0f} million subscribers, ${U['price']:.0f} a month each", 20, SERVICE, bold=True),
                       tx(f"{100 * U['rights']:.0f}% of the money goes to the owners of the music", 20, LABEL, bold=True),
                       tx(f"a pot of ${U['money'] / 1e6:.2f} million to share out", 20, ARTIST, bold=True),
                       tx("four artists: a pop star, a jazz trio, sleep sounds, and a loop farm", 18, GREY_A)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([1.6, 0.2, 0])
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/catalogue.py)", size=12)
        beat(self,
             f"Here is the month. <bookmark mark='a'/> A million subscribers each pay {U['price']:.0f} dollars. "
             f"<bookmark mark='b'/> As the real services do, you pay out about {100 * U['rights']:.0f} per cent of that to the "
             f"owners of the recordings and the songs: <bookmark mark='c'/> a pot of {U['money'] / 1e6:.2f} million dollars. "
             "<bookmark mark='d'/> To keep it simple, there are four artists: a pop star, a jazz trio, a track of rain sounds "
             "people sleep to, and a loop farm, an operation that plays its own tracks over and over from a handful of accounts.",
             base=[ph, tag], steps=list(lines))

    def listeners(self):
        U = R["run"]
        G = U["groups"]
        cols = VGroup()
        for i, g in enumerate(GRPS):
            v = G[g]
            n = max(1, round(20 * v["share"])) if g != "loop" else 1
            cr = draw.crowd(n, 0.32, GRP_COL[g], cols=5)
            mix = ", ".join(f"{100 * x:.0f}% {ART_NAME[a].replace('the ', '')}" for a, x in zip(ARTS, v["mix"]) if x > 0)
            box = VGroup(tx(GRP_NAME[g], 19, GRP_COL[g], bold=True), cr,
                         tx(f"{100 * v['share']:.1f}% of accounts" if v["share"] < 0.01 else f"{100 * v['share']:.0f}% of accounts", 15, GREY_A),
                         tx(f"{v['streams']:,.0f} plays a month", 15, GREY_A), tx(mix, 14, WHITE)).arrange(DOWN, buff=0.16)
            if box.width > 3.0:
                box.scale_to_fit_width(3.0)
            box.move_to([-4.8 + 3.2 * i, 0.0, 0])
            cols.add(box)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Your subscribers come in four kinds. <bookmark mark='a'/> A fifth are heavy listeners, playing music most of the "
             f"day, {G['heavy']['streams']:,.0f} plays a month, mostly pop, some rain sounds to sleep to. <bookmark mark='b'/> Most "
             f"are casual, about {G['casual']['streams']:,.0f} plays a month, mostly pop. <bookmark mark='c'/> A quarter are jazz "
             f"fans who listen a little, {G['niche']['streams']:,.0f} plays a month, nearly all jazz. <bookmark mark='d'/> And a "
             f"handful of accounts, {100 * G['loop']['share']:.1f} per cent, belong to the loop farm, playing its tracks "
             f"{G['loop']['streams']:,.0f} times a month each. They pay the same {U['price']:.0f} dollars as everyone else.",
             base=[head("Your subscribers"), tag], steps=list(cols))

    def streams(self):
        U = R["run"]
        st = U["streams"]
        tot = sum(st.values())
        items = [(ART_NAME[a], 100 * st[a] / tot, ART_COL[a], f"{100 * st[a] / tot:.0f}% of plays") for a in ARTS]
        rows = hbars(items, max_value=80, x0=0.2, top=1.4, row=0.95, length=5.4, size=17, bar_h=0.55)
        hd = tx("Each artist's share of the month's plays", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"Count the plays. <bookmark mark='a'/> The pop star has {100 * st['pop'] / tot:.0f} per cent of them. "
             f"<bookmark mark='b'/> The jazz trio, only {100 * st['jazz'] / tot:.0f}, though a quarter of your subscribers came "
             f"for it. <bookmark mark='c'/> The rain sounds, {100 * st['sleep'] / tot:.0f}, because they play all night. "
             f"<bookmark mark='d'/> And the loop farm, {100 * st['farm'] / tot:.0f} per cent, from a few accounts.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def prorata(self):
        U = R["run"]
        P = U["rules"]["pro_rata"]
        items = [(ART_NAME[a], P[a] / 1e6, ART_COL[a], m(P[a])) for a in ARTS]
        rows = hbars(items, max_value=6, x0=0.2, top=1.4, row=0.95, length=5.4, size=17, bar_h=0.55)
        hd = tx("Rule one, pro rata: one pot, split by share of all plays", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Rule one is the one the big services have long used: put all the money in one pot and split it by each artist's share "
             f"of all plays. A play is worth {100 * U['per_stream']:.2f} cents to whoever owns it. <bookmark mark='a'/> The pop "
             f"star gets {P['pop'] / 1e6:.2f} million dollars. <bookmark mark='b'/> The jazz trio, {P['jazz'] / 1e6:.2f} million. "
             f"<bookmark mark='c'/> The rain sounds, {P['sleep'] / 1e6:.2f} million. <bookmark mark='d'/> And the loop farm, "
             f"{P['farm'] / 1e6:.2f} million dollars, paid for by everyone.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def usercentric(self):
        U = R["run"]
        P, Q = U["rules"]["pro_rata"], U["rules"]["user_centric"]
        rows = [["artist", "pro rata", "user-centric", "change"]]
        rows += [[ART_NAME[a], m(P[a]), m(Q[a]), f"{100 * (Q[a] / P[a] - 1):+.0f}%"] for a in ARTS]
        cols = [None] + [[ART_COL[a], GREY_A, STOCK, PROFIT if Q[a] > P[a] else LOSS] for a in ARTS]
        t = table(rows, col_x=[-5.6, -1.6, 1.2, 4.2], top=1.6, row_h=0.8, size=18, colors=cols)
        hd = tx("Rule two, user-centric: each subscriber's money goes only to what they played", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Rule two splits each subscriber's money only among the artists that subscriber played. "
             f"<bookmark mark='a'/> The pop star loses a little, {100 * (1 - Q['pop'] / P['pop']):.0f} per cent. "
             f"<bookmark mark='b'/> The jazz trio's money more than triples, to {Q['jazz'] / 1e6:.2f} million, because its fans' "
             f"money now stays with it. <bookmark mark='c'/> The rain sounds lose half: playing all night no longer buys a "
             f"bigger share. <bookmark mark='d'/> And the loop farm gets only what its own accounts paid, {Q['farm'] / 1e3:,.0f} "
             "thousand dollars. Nothing about the music changed; only the rule.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def whose(self):
        U = R["run"]
        B = U["by_group"]["pro_rata"]["niche"]
        tot = sum(B.values())
        bars = viz.bar_split([(ART_NAME[a], B[a], ART_COL[a]) for a in ARTS], tot, width=11.0, height=0.7)
        bars.move_to([0, 0.6, 0])
        lab = VGroup(*[tx(f"{ART_NAME[a].replace('the ', '')}: {100 * B[a] / tot:.0f}%", 15, ART_COL[a]) for a in ARTS]
                     ).arrange(RIGHT, buff=0.5).next_to(bars, DOWN, buff=0.35)
        hd = tx("Under pro rata, where the jazz fans' money goes", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"the jazz fans pay ${tot / 1e6:.2f} million into the pot; {100 * B['jazz'] / tot:.0f}% of it reaches the jazz trio",
                  18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Look at it from the jazz fans' side. <bookmark mark='a'/> Under the first rule their money goes into the pot like "
             f"everyone's, and comes out in proportion to all plays: <bookmark mark='b'/> only {100 * B['jazz'] / tot:.0f} per cent "
             "of it reaches the music they actually listened to. Most of a light listener's subscription pays for the heavy "
             "listeners' favourites. In this series' reading, that is the strongest argument for the second rule, and the "
             "reason it has been hard to adopt: the biggest artists, and the labels that own them, would lose.",
             base=[hd, tag], steps=[VGroup(bars), VGroup(lab, note)])

    def loops(self):
        U = R["run"]
        L = U["loops"]
        sh = sorted(L)
        rows = [["share of accounts on a loop", "loop farm: pro rata", "loop farm: user-centric", "jazz trio: pro rata"]]
        rows += [[f"{100 * s:.1f}%", m(L[s]["pro"]["farm"]), m(L[s]["uc"]["farm"]), m(L[s]["pro"]["jazz"])] for s in sh]
        cols = [None] + [[GREY_A, LOSS, PROFIT, ART_COL["jazz"]]] * len(sh)
        t = table(rows, col_x=[-6.0, -2.0, 1.0, 4.2], top=1.9, row_h=0.72, size=17, colors=cols)
        hd = tx("What a few accounts on a loop take from everyone else", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Now let the farm grow. <bookmark mark='a'/> With no accounts on a loop, the jazz trio gets "
             f"{L[sh[0]]['pro']['jazz'] / 1e6:.2f} million under the first rule. <bookmark mark='b'/> As the share of looping "
             f"accounts rises to {100 * sh[-1]:.0f} per cent, the farm's take under the first rule climbs to "
             f"{L[sh[-1]]['pro']['farm'] / 1e6:.2f} million, and the jazz trio's falls to {L[sh[-1]]['pro']['jazz'] / 1e6:.2f}. "
             f"<bookmark mark='c'/> Under the second rule the farm only ever gets back its own subscriptions. Fraud is a "
             "real problem for the services, and the rule decides whether it pays.",
             base=[hd, tag, t[0]], steps=[t[1], VGroup(*t[2:]), tx("user-centric: the farm only ever gets back its own accounts' money",
                                                                     18, PROFIT, bold=True).to_edge(DOWN, buff=0.75)])

    def lesson(self):
        lines = [("a stream has no price: it is a share of a pot", SERVICE),
                 ("under pro rata, light listeners pay for heavy listeners' favourites", ART_COL["jazz"]),
                 ("the rule moves millions between artists without changing a note", ARTIST),
                 ("and it decides whether plays from fake accounts pay", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "So: <bookmark mark='a'/> a stream has no price of its own; it is a share of a pot. <bookmark mark='b'/> Under the "
             "usual rule, light listeners pay for heavy listeners' favourites. <bookmark mark='c'/> The choice of rule moves "
             "millions between artists without changing a note. <bookmark mark='d'/> And it decides whether plays from fake "
             "accounts are worth faking.",
             base=[head("Run it: what the pool taught")], steps=list(g))
