from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Conflicts(VoiceoverScene):
    def construct(self):
        card(self, 8, "Conflicts of interest", "When one firm advises, sells, trades and recommends, whose side is it on?",
             "Chapter eight. Conflicts of interest: the price of having every business under one roof.", lit=("moat", "change"))
        self.roof()
        self.settlement()
        self.rules()
        self.success()
        self.lesson()

    def roof(self):
        bk = draw.bank_building(2.6, color=GREY_B, sign="THE BANK").move_to([0, 0.3, 0])
        roles = [("advises the company", ADV, UL), ("sells its shares to investors", UW, UR), ("trades the shares", EQ, DL),
                 ("tells investors whether to buy them", STAFF, DR)]
        labs = VGroup()
        for t, c, d in roles:
            labs.add(tx(t, 17, c, bold=True).move_to(bk.get_center() + np.array([4.0 * d[0], 1.6 * d[1], 0])))
        arrows = VGroup(*[Arrow(bk.get_center(), l.get_center(), color=GREY_B, buff=1.2, stroke_width=2) for l in labs])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Put the three businesses together and each client relationship pulls several ways. <bookmark mark='a'/> The same "
             "firm advises a company, <bookmark mark='b'/> sells its new shares to investors, <bookmark mark='c'/> trades those "
             "shares with the same investors, <bookmark mark='d'/> and publishes research telling them whether to buy. The "
             "company wants a high price; the investors want a low one; the bank is paid by both.",
             base=[bk, tag], steps=[VGroup(arrows[i], labs[i]) for i in range(4)])

    def settlement(self):
        C = R["conflicts"]
        bars = viz.bar_split([("penalties and disgorgement", C["penalties"], LOSS), ("independent research", C["research"], ADV),
                              ("investor education", C["education"], AWM)], C["penalties"] + C["research"] + C["education"],
                             width=11.0, height=0.9).move_to([0, 0.5, 0])
        labs = VGroup(tx(f"penalties and disgorgement {mn(C['penalties'])}", 15, LOSS, bold=True).next_to(bars[0], DOWN, buff=0.2),
                      tx(f"independent research {mn(C['research'], 1)}", 15, ADV, bold=True).next_to(bars[1], DOWN, buff=0.2),
                      tx(f"education {mn(C['education'])}", 15, AWM, bold=True).next_to(bars[2], UP, buff=0.2))
        hd = tx(f"The research settlement of 28 April 2003: {C['firms']:.0f} firms, about ${C['total']:.1f} billion", 22, WHITE,
                bold=True).to_edge(UP, buff=0.7)
        src = source("U.S. Securities and Exchange Commission, press release 2003-54 (28 April 2003)", size=12)
        beat(self,
             "In the internet boom the pull became a scandal: regulators investigated 'undue influence of investment banking "
             "interests on securities research'. <bookmark mark='a'/> In April 2003 the SEC, the state regulators and "
             f"the exchanges settled with {C['firms']:.0f} firms: {C['penalties']:.0f} million dollars of penalties and "
             "disgorgement, that is, handing back profits, <bookmark mark='b'/> about "
             f"{C['research']:.0f} million to pay for independent research for investors, "
             f"<bookmark mark='c'/> and the rest for investor education. About {C['total']:.1f} billion "
             "dollars in all.",
             base=[hd, src], steps=[VGroup(bars[0], labs[0]), VGroup(bars[1], labs[1]), VGroup(bars[2], labs[2])])

    def rules(self):
        g = VGroup(tx("what the settlement required", 20, GREY_A, bold=True),
                   tx("research and investment banking separated", 19, ADV, bold=True),
                   tx("analysts not paid for banking business", 19, UW, bold=True),
                   tx("independent research offered to the firms' customers", 19, AWM, bold=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 0.2, 0])
        src = source("U.S. Securities and Exchange Commission, press release 2003-54 (28 April 2003); a summary", size=12)
        get("se44.rules")
        beat(self,
             "<bookmark mark='a'/> The firms also agreed to change how they work: <bookmark mark='b'/> research separated from "
             "investment banking, <bookmark mark='c'/> analysts no longer paid for winning banking business, "
             "<bookmark mark='d'/> and independent research made available to investors. The walls between the businesses inside "
             "a bank are as much a product of regulation as of choice.",
             base=[src], steps=[g[0], g[1], g[2], g[3]])

    def success(self):
        C = R["conflicts"]
        parts = [("on signing", 5.0, GREY_B), ("on the shareholders' vote", 7.5, STAFF), ("only if the merger completes", C["ssb_done"], UW)]
        bars = viz.bar_split(parts, C["ssb"], width=11.0, height=0.9).move_to([0, 0.5, 0])
        labs = VGroup(tx("$5m on signing", 14, GREY_B, bold=True).next_to(bars[0], UP, buff=0.2),
                      tx("$7.5m on the vote", 14, STAFF, bold=True).next_to(bars[1], DOWN, buff=0.2),
                      tx(f"${C['ssb_done']:g}m only if the merger completes", 16, UW, bold=True).next_to(bars[2], DOWN, buff=0.2))
        hd = tx(f"America Online's fee to its adviser, Salomon Smith Barney, 2000: ${C['ssb']:.0f}m", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"Time Warner's adviser, Morgan Stanley: $12.5m on signing, $47.5m on completion, up to $15m more", 15, GREY_A
                  ).move_to([0, -1.9, 0])
        src = source("America Online and Time Warner, joint proxy statement-prospectus (Form S-4/A, 19 May 2000)", size=12)
        beat(self,
             "The second conflict is in how advice is paid. When America Online and Time Warner agreed to merge in January 2000, "
             f"America Online agreed to pay its adviser {C['ssb']:.0f} million dollars. <bookmark mark='a'/> Five million on signing. "
             "<bookmark mark='b'/> Seven and a half million when the shareholders approved. <bookmark mark='c'/> And "
             f"{C['ssb_done']:g} million, four-fifths of it, only if the merger was completed. <bookmark mark='d'/> Time Warner's "
             "adviser, Morgan Stanley, was paid in the same way, and the proxy statement said so. That is normal practice. But an "
             "adviser paid mostly on completion is paid to complete.",
             base=[hd, src], steps=[VGroup(bars[0], labs[0]), VGroup(bars[1], labs[1]), VGroup(bars[2], labs[2]), note])

    def lesson(self):
        lines = [("one firm on several sides of the same shares", STAFF),
                 ("2003: ten firms paid $1.4 billion over tainted research", LOSS),
                 ("advice is paid mostly when deals close", UW),
                 ("disclosure tells you the incentive; it does not remove it", ADV)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Four points on conflicts. <bookmark mark='a'/> One firm sits on several sides of the same shares. <bookmark mark='b'/> In 2003 ten firms "
             "paid about 1.4 billion dollars over research that regulators said was bent by banking. <bookmark mark='c'/> Advice "
             "is paid mostly when deals close. <bookmark mark='d'/> And disclosure tells you the incentive; it does not remove it.",
             base=[head("Conflicts of interest"), tag], steps=list(g))
