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
        self.choose()
        self.prorata()
        self.usercentric()
        self.capped()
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
        tag = estimate_tag("the Works: every number is an assumption (explainer/industry/works/catalogue.py)", size=12)
        beat(self,
             "This chapter runs on the Works, the model companies built in code for this course, where every input is an "
             "assumption you can change and every result can be checked. "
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

    def choose(self):
        U = R["run"]
        cap = U["capped"]["cap"]
        opts = [("A", "One pot, by all plays", "pro rata: every play is worth the same", SERVICE),
                ("B", "Each fan's money to what they played", "user-centric: a subscriber pays only their own artists", ART_COL["jazz"]),
                ("C", f"One pot, but no account counts past {cap:,.0f} plays", "pro rata with a cap on any one account", STOCK)]
        cards = VGroup()
        for k, (L, t, sub, col) in enumerate(opts):
            box = RoundedRectangle(corner_radius=0.12, width=3.8, height=2.6, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1F2633", fill_opacity=1)
            txt = VGroup(tx(L, 40, col, bold=True), tx(t, 17, WHITE, bold=True), tx(sub, 13, GREY_A)).arrange(DOWN, buff=0.18)
            if txt.width > 3.5:
                txt.scale_to_fit_width(3.5)
            cards.add(VGroup(box, txt.move_to(box)))
        cards.arrange(RIGHT, buff=0.35).move_to([0, 0.2, 0])
        ask = tx("Pause, and choose", 22, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        hd = tx("You want the jazz fans to stay and the loop farm to starve: which rule?", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Now decide how to share the pot, before you see what it pays. You want two things: the jazz fans to feel their "
             "money reaches jazz, and the loop farm to earn nothing. <bookmark mark='a'/> A: one pot, split by each artist's "
             "share of all plays, as the big services have long done. <bookmark mark='b'/> B: split each subscriber's money only "
             "among the artists that subscriber played. <bookmark mark='c'/> C: keep the one pot, but stop counting any account's "
             f"plays past {cap:,.0f} a month, more than even your heaviest listeners play. <bookmark mark='d'/> Pause here, and "
             "pick one.",
             base=[hd, tag], steps=[cards[0], cards[1], cards[2], ask])

    def prorata(self):
        U = R["run"]
        P = U["rules"]["pro_rata"]
        items = [(ART_NAME[a], P[a] / 1e6, ART_COL[a], m(P[a])) for a in ARTS]
        rows = hbars(items, max_value=6, x0=0.2, top=1.4, row=0.95, length=5.4, size=17, bar_h=0.55)
        hd = tx("A, pro rata: one pot, split by share of all plays", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Here is what each choice pays. A, pro rata, is the rule the big services have long used: one pot, split by each "
             f"artist's share of all plays. A play is worth about {100 * U['per_stream']:.1f} cents to whoever owns it. "
             f"<bookmark mark='a'/> The pop star gets {P['pop'] / 1e6:.1f} million dollars. <bookmark mark='b'/> The jazz trio, "
             f"{P['jazz'] / 1e6:.1f} million. <bookmark mark='c'/> The rain sounds, about a million. <bookmark mark='d'/> And the "
             "loop farm, almost half a million dollars, paid for by everyone.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def usercentric(self):
        U = R["run"]
        P, Q = U["rules"]["pro_rata"], U["rules"]["user_centric"]
        rows = [["artist", "pro rata", "user-centric", "change"]]
        rows += [[ART_NAME[a], m(P[a]), m(Q[a]), f"{100 * (Q[a] / P[a] - 1):+.0f}%"] for a in ARTS]
        cols = [None] + [[ART_COL[a], GREY_A, STOCK, PROFIT if Q[a] > P[a] else LOSS] for a in ARTS]
        t = table(rows, col_x=[-5.6, -1.6, 1.2, 4.2], top=1.6, row_h=0.8, size=18, colors=cols)
        hd = tx("B, user-centric: each subscriber's money goes only to what they played", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "B, user-centric, splits each subscriber's money only among the artists that subscriber played. "
             f"<bookmark mark='a'/> The pop star loses a little, {100 * (1 - Q['pop'] / P['pop']):.0f} per cent. "
             f"<bookmark mark='b'/> The jazz trio's money more than triples, to {Q['jazz'] / 1e6:.1f} million, because its fans' "
             "money now stays with it. <bookmark mark='c'/> The rain sounds lose half: playing all night no longer buys a "
             "bigger share. <bookmark mark='d'/> And the loop farm gets only what its own accounts paid, a few thousand dollars. "
             "Nothing about the music changed; only the rule.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def capped(self):
        U = R["run"]
        P, C_ = U["rules"]["pro_rata"], U["capped"]["pay"]
        rows = [["artist", "A: pro rata", "C: with the cap", "change"]]
        rows += [[ART_NAME[a], m(P[a]), m(C_[a]), f"{100 * (C_[a] / P[a] - 1):+.0f}%"] for a in ARTS]
        cols = [None] + [[ART_COL[a], GREY_A, STOCK, PROFIT if C_[a] > P[a] else LOSS] for a in ARTS]
        t = table(rows, col_x=[-5.6, -1.6, 1.2, 4.2], top=1.6, row_h=0.8, size=18, colors=cols)
        hd = tx(f"C: pro rata, counting no account past {U['capped']['cap']:,.0f} plays a month", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works; the cap is an assumption", size=12)
        beat(self,
             "And C, the cap. <bookmark mark='a'/> The farm's accounts now count for a few thousand plays each, not tens of "
             f"thousands, and its take falls by about {100 * (1 - C_['farm'] / P['farm']):.0f} per cent. "
             "<bookmark mark='b'/> The money it loses goes back into the pot, and most of it goes to the pop star "
             "<bookmark mark='c'/> and the rain sounds. <bookmark mark='d'/> The jazz trio barely moves: the cap stops the fraud, "
             "but the jazz fans' money still pays for everyone else's favourites.",
             base=[hd, tag, t[0]], steps=[t[4], t[1], t[3], t[2]])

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
             "Look at it from the jazz fans' side. <bookmark mark='a'/> Under option A their money goes into the pot like "
             f"everyone's, and comes out in proportion to all plays: <bookmark mark='b'/> only {100 * B['jazz'] / tot:.0f} per cent "
             "of it reaches the music they actually listened to. Most of a light listener's subscription pays for the heavy "
             "listeners' favourites. That is the strongest argument for option B, and the reason it has been hard to adopt: the "
             "biggest artists, and the labels that own them, would lose.",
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
             f"{L[sh[0]]['pro']['jazz'] / 1e6:.1f} million under pro rata. <bookmark mark='b'/> As the share of looping "
             f"accounts rises to {100 * sh[-1]:.0f} per cent, the farm's take under pro rata climbs to "
             f"{L[sh[-1]]['pro']['farm'] / 1e6:.1f} million, and the jazz trio's falls. "
             "<bookmark mark='c'/> Under user-centric rules the farm only ever gets back its own subscriptions. Fraud is a "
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
             "What the pool taught. <bookmark mark='a'/> A stream has no price of its own; it is a share of a pot. "
             "<bookmark mark='b'/> Under the usual rule, light listeners pay for heavy listeners' favourites, and only option B "
             "changes that. <bookmark mark='c'/> The choice of rule moves millions between artists without changing a note. "
             "<bookmark mark='d'/> And it decides whether plays from fake accounts are worth faking: B and C both stop the farm, "
             "but only B pays the jazz fans' money to jazz.",
             base=[head("Run it: what the pool taught")], steps=list(g))
