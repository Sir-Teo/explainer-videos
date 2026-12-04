from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Clearing(VoiceoverScene):
    def construct(self):
        card(self, 3, "Clearing: the counterparty in the middle", "Who makes sure the other side pays, and what does it cost?",
             "Chapter three. Clearing: the counterparty in the middle, and the money it holds to make every trade good.",
             lit=("make", "moat"))
        self.picture()
        self.netting()
        self.margin()
        self.waterfall_()
        self.interest()
        self.lesson()

    def picture(self):
        m = draw.mesh(8, r=1.6, node=CLEAR).move_to([-3.4, 0.1, 0])
        h = draw.hub(8, r=1.6, color=STOCK, node=CLEAR).move_to([3.4, 0.1, 0])
        l1 = tx("every firm owes every other", 17, GREY_A, bold=True).next_to(m, DOWN, buff=0.3)
        l2 = tx("every firm owes the clearing house", 17, STOCK, bold=True).next_to(h, DOWN, buff=0.3)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> When two firms trade a future, each has to trust the other to pay months later. Across a market, "
             "that is a web of promises, where one failure can pull on everyone. <bookmark mark='b'/> A clearing house cuts the web: "
             "it becomes the buyer to every seller and the seller to every buyer, so each firm owes only the clearing house, and the "
             "clearing house owes everyone.",
             base=[tag], steps=[VGroup(m, l1), VGroup(h, l2)])

    def netting(self):
        N = R["clearing"]["net"]
        items = [("every trade added up", N["gross"] / 1000, MARKET, bn(N["gross"] / 1000, 1)),
                 ("netted pair by pair", N["bilateral"] / 1000, EXCH, bn(N["bilateral"] / 1000, 1)),
                 ("netted through a clearing house", N["ccp"] / 1000, CLEAR, bn(N["ccp"] / 1000, 1))]
        rows = hbars(items, max_value=12, x0=0.6, top=1.2, row=1.0, length=5.2, size=17, bar_h=0.55)
        hd = tx(f"{N['trades']} random trades among {N['dealers']} firms: what is owed", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"netting through the middle leaves {100 * N['ccp'] / N['gross']:.0f}% of the gross to be settled", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("the Works: random trades (explainer/industry/works/standard.py)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Netting is the first gain. In the Works, {N['trades']} random trades among {N['dealers']} firms add "
             f"up to {N['gross'] / 1000:.1f} billion dollars. <bookmark mark='b'/> Offsetting each pair's trades against each other "
             "leaves about a third of that owed. <bookmark mark='c'/> Offsetting each firm's trades against the whole "
             "market, through the clearing house, leaves only about a seventh of the gross.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def margin(self):
        C = R["clearing"]
        c = stat_cards([(bn(C["pb_cash"], 0), "cash held as margin for clearing firms", CLEAR), (bn(C["pb_non"], 0), "and securities", EXCH),
                        (f"{C['p99']:.0f}%", "of expected price moves the margin must cover", STOCK)], y=0.5, size=40, span=12.6)
        q = tx("'performance bond requirements to cover at least 99% of expected price changes' (CME Group)", 15, GREY_A).to_edge(DOWN, buff=1.2)
        src = source("CME Group, Form 10-K for 2025 (31 December 2025)", size=12)
        beat(self,
             "The second gain is margin. Every clearing firm posts collateral, called a performance bond, against its positions. "
             f"<bookmark mark='a'/> At the end of 2025 CME held {C['pb_cash']:.0f} billion dollars of cash <bookmark mark='b'/> and "
             f"even more in securities. <bookmark mark='c'/> It sets the margin to cover at least {C['p99']:.0f} per "
             "cent of the price moves it expects.",
             base=[src], steps=list(c) + [q])

    def waterfall_(self):
        C = R["clearing"]
        layers = [("the defaulter's own margin and guaranty deposit", None, CLEAR, 1.0),
                  ("CME's own money", C["corp"], STOCK, 0.4),
                  ("the other members' guaranty fund", C["gf"], EXCH, 1.0),
                  ("calls on the other members", C["assess"], OUT, 1.5)]
        g = VGroup()
        y = 2.2
        for name, v, col, h in layers:
            r_ = Rectangle(width=3.0, height=h, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([-3.6, y - h / 2, 0])
            t = VGroup(tx(name, 17, col, bold=True), tx("first in line" if v is None else (mn(1000 * v) if v < 1 else bn(v, 1)), 16, GREY_A)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.06).next_to(r_, RIGHT, buff=0.4)
            g.add(VGroup(r_, t))
            y -= h + 0.08
        ar = Arrow([-5.6, 2.2, 0], [-5.6, y + 0.1, 0], color=GREY_B, stroke_width=3, buff=0)
        src = source("CME Group, Form 10-K for 2025: futures and options financial safeguards, 31 December 2025", size=12)
        beat(self,
             "If a member fails, the losses are met in a fixed order. <bookmark mark='a'/> First the failed firm's own margin and "
             f"its deposit in the guaranty fund. <bookmark mark='b'/> Then CME's own money: {C['corp'] * 1000:.0f} million dollars. "
             f"<bookmark mark='c'/> Then the other members' guaranty fund, {C['gf']:.1f} billion. <bookmark mark='d'/> Then CME can "
             f"call on the surviving members for up to {C['assess']:.1f} billion more. The clearing house's own stake is small; the "
             "members insure each other.",
             base=[ar, src], steps=list(g))

    def interest(self):
        C = R["clearing"]
        items = [("interest earned on the cash margin", C["earn"], IN, bn(C["earn"], 2)), ("interest paid back out on it", C["paid"], OUT, bn(C["paid"], 2)),
                 ("kept", C["earn"] - C["paid"], STOCK, bn(C["earn"] - C["paid"], 2))]
        rows = hbars(items, max_value=6, x0=0.6, top=1.2, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("CME's interest on the margin it holds, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("CME Group, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> All that cash earns interest: more than {C['earn']:.0f} billion dollars in 2025. "
             "<bookmark mark='b'/> CME paid most of it back to the firms that posted it <bookmark mark='c'/> and kept about "
             f"{(C['earn'] - C['paid']) * 1000:.0f} million. Even the collateral pays a toll.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("the clearing house is buyer to every seller, seller to every buyer", CLEAR),
                 ("netting shrinks what is owed to a fraction of the trades", EXCH),
                 ("margin is set to cover almost all expected price moves", STOCK),
                 ("in a default, the members insure each other", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four things to keep from the clearing house. <bookmark mark='a'/> It is buyer to every seller and seller to every "
             "buyer. <bookmark mark='b'/> Netting shrinks what is owed to a fraction of the trades. <bookmark mark='c'/> Margin is "
             "set to cover almost all the price moves it expects. <bookmark mark='d'/> And in a default, the members insure each "
             "other. That is also why it is so hard to leave: a firm that moves some of its positions to another clearing house "
             "loses the netting against everything it left behind.",
             base=[head("Clearing: the counterparty in the middle"), tag], steps=list(g))
