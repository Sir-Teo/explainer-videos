from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: set the interchange", "You run a card network: how much should the merchant's bank pay the cardholder's?",
             "Chapter one. Run it. You run a card network, and you set one price that neither shoppers nor shops pay directly: "
             "the interchange fee.", lit=("unit", "make", "change"))
        self.board()
        self.acceptance()
        self.usage()
        self.volume()
        self.extremes()
        self.lesson()

    def board(self):
        P = R["run"]["params"]
        lines = VGroup(tx("on every card purchase, the merchant's bank pays the cardholder's bank a fee: interchange", 18, ISSUER, bold=True),
                       tx(f"the cardholder's bank keeps {100 * P['issuer_cost']:.1f}% for its costs and pays the rest out as rewards", 18, REWARD, bold=True),
                       tx("rewards make people pay by card", 18, CARD, bold=True),
                       tx(f"merchants pay interchange plus {100 * P['acquirer']:.2f}% to their bank and {100 * P['network']:.2f}% to you", 18, MERCH, bold=True),
                       tx("merchants refuse cards when the fee is too high", 18, OUT, bold=True),
                       tx(f"you earn your {100 * P['network']:.2f}% on every purchase: you want the most card spending", 18, NET, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).move_to([0.6, 0.0, 0])
        for l_ in lines:
            if l_.width > 11.6:
                l_.scale_to_fit_width(11.6)
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/cards.py)", size=12)
        beat(self,
             "Your network is one of the Works: companies built in code for these films, whose every number follows from rules "
             "you can see, so that one price can be changed and the rest watched. Here is the game. <bookmark mark='a'/> On "
             "every card purchase, the merchant's bank pays the cardholder's bank a fee "
             "set by the network: interchange. <bookmark mark='b'/> The cardholder's bank keeps enough for its costs and hands "
             "the rest back as rewards, <bookmark mark='c'/> which make people pay by card. <bookmark mark='d'/> The merchant pays "
             "interchange plus its own bank's margin and the network's fee, <bookmark mark='e'/> and refuses cards if the total "
             "is too high. <bookmark mark='f'/> You, the network, earn a small fee on every purchase, so you want as much card "
             "spending as possible. Where do you set it? Low, at half a per cent, so that every shop takes cards; high, at three "
             "per cent, so that the banks can pay big rewards; or somewhere in between? Pause here and pick a number. Then we "
             "will see what it does to each side.",
             base=[tag], steps=list(lines))

    def acceptance(self):
        S = R["run"]["sweep"]
        ser = {"merchants accepting cards": ({100 * k: 100 * v["acceptance"] for k, v in S.items()}, MERCH)}
        ch = line_chart(ser, x=(0, 3.5), y=(0, 100), xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{v:.1f}%", yfmt=lambda v: f"{v:.0f}%", ylabel="share of merchants", xlabel="interchange",
                        width=8.4, height=4.0, center=(-1.2, -0.3))
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> The merchants' side first. At low interchange almost every shop takes cards; as interchange "
             "rises past about two per cent, the total fee nears what many shops will bear, and acceptance falls away fast.",
             base=[ch.frame, tag], steps=[VGroup(L["merchants accepting cards"], Lb["merchants accepting cards"])])

    def usage(self):
        S = R["run"]["sweep"]
        ser = {"spending put on cards, where accepted": ({100 * k: 100 * v["usage"] for k, v in S.items()}, CARD)}
        ch = line_chart(ser, x=(0, 3.5), y=(0, 100), xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{v:.1f}%", yfmt=lambda v: f"{v:.0f}%", ylabel="share of spending", xlabel="interchange",
                        width=8.4, height=4.0, center=(-1.2, -0.3))
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        P = R["run"]["params"]
        beat(self,
             f"<bookmark mark='a'/> Now the cardholders. Below {100 * P['issuer_cost']:.1f} per cent the banks need every cent "
             "for their own costs and have nothing to give back, so people put less than a third of their spending on cards. "
             "Above it, every extra tenth of a point becomes rewards, and card use climbs.",
             base=[ch.frame, tag], steps=[VGroup(L["spending put on cards, where accepted"], Lb["spending put on cards, where accepted"])])

    def volume(self):
        U = R["run"]
        S = U["sweep"]
        ser = {"card spending, share of all spending": ({100 * k: 100 * v["volume"] for k, v in S.items()}, NET)}
        ch = line_chart(ser, x=(0, 3.5), y=(0, 60), xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{v:.1f}%", yfmt=lambda v: f"{v:.0f}%", ylabel="acceptance x usage", xlabel="interchange",
                        width=8.4, height=4.0, center=(-1.2, -0.3))
        L, Lb = ch.lines, ch.labels
        b = U["best"]
        mk = marker(ch.ax, 100 * b, 100 * U["at_best"]["volume"], f"best: {100 * b:.2f}%", STOCK, side=UP)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Multiply the two: card spending is the share of shops that accept times the share of spending "
             f"people put on cards. <bookmark mark='b'/> It peaks at an interchange of about {100 * b:.1f} per cent, where three "
             "shops in four still accept and people put about two thirds of their spending on cards: just over half of "
             "everything, paid by card.",
             base=[ch.frame, tag], steps=[VGroup(L["card spending, share of all spending"], Lb["card spending, share of all spending"]), mk])

    def extremes(self):
        U = R["run"]
        items = [(f"interchange {100 * U['low']['i']:.1f}%", 100 * U["low"]["volume"], CARD, f"{100 * U['low']['volume']:.0f}% by card: no rewards, cash stays"),
                 (f"interchange {100 * U['best']:.2f}%", 100 * U["at_best"]["volume"], NET, f"{100 * U['at_best']['volume']:.0f}% by card"),
                 (f"interchange {100 * U['high']['i']:.1f}%", 100 * U["high"]["volume"], OUT, f"{100 * U['high']['volume']:.0f}% by card: shops refuse")]
        rows = hbars(items, max_value=60, x0=-1.0, top=1.2, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("Card spending at three interchange fees", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> So, your choice. If you picked half a per cent, every shop takes cards but the banks have no "
             "rewards to offer, and fewer than a third of all purchases go on cards. <bookmark mark='b'/> If you picked the "
             "middle, you found the peak. <bookmark mark='c'/> If you picked three per cent, the rewards are rich but most shops "
             "refuse, and less than a tenth of spending goes on cards. The network's job is to find the middle, and to keep both "
             "sides on board.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def lesson(self):
        lines = [("interchange is a price one side's bank pays the other's", ISSUER),
                 ("it pays for rewards, which bring cardholders", REWARD),
                 ("merchants bear it, up to a point", MERCH),
                 ("the network sets it to make the most card spending", NET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "Four things the game shows. <bookmark mark='a'/> Interchange is a price one side's bank pays the other's. "
             "<bookmark mark='b'/> It pays for "
             "the rewards that bring cardholders in. <bookmark mark='c'/> Merchants bear it, up to a point. <bookmark mark='d'/> And "
             "the network sets it to make the most card spending, which is not the same as the lowest price for anyone.",
             base=[head("Run it: set the interchange"), tag], steps=list(g))
