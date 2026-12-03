from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.seventy_six()
        self.rjr()
        self.interest()
        self.today()
        self.title()

    def seventy_six(self):
        H = R["hook"]
        f = H["f76"]
        bars = vbars([("put in", f["commit"], DEBT, mn(f["commit"])), ("paid back", f["value"], EQUITY, mn(f["value"]))],
                     base_y=-2.2, height=3.8, width=1.5, gap=1.2, size=20, max_value=560, x0=1.4)
        lab = tx(f"{f['moic']:.1f} times the money; {f['net']:.1f}% a year after fees", 18, STOCK, bold=True).move_to([2.6, 2.3, 0])
        firm = VGroup(draw.office_tower(1.1, floors=9, cols=3), tx(f"KKR, founded {H['founded']}", 17, LP, bold=True)).arrange(DOWN, buff=0.15).move_to([-4.4, 0.0, 0])
        src = source("KKR & Co., Form 10-K for 2025 (private equity fund performance)", size=12)
        beat(self,
             f"<bookmark mark='a'/> In {H['founded']} a new firm was founded, named for its three founders, Kohlberg, Kravis "
             "and Roberts: KKR. Its annual report says it pioneered the leveraged buyout: buying a whole company largely with borrowed money, which "
             f"the company itself then repays. <bookmark mark='b'/> Its first fund put {f['commit']} million dollars to work. "
             f"<bookmark mark='c'/> It paid back {f['value']} million, <bookmark mark='d'/> {f['moic']:.1f} times the money: "
             f"{f['net']:.1f} per cent a year for its investors, after the firm's fees.",
             base=[src], steps=[firm, bars[0], bars[1], lab])

    def rjr(self):
        H = R["hook"]
        ck = VGroup(*[draw.cookie(0.45) for _ in range(3)]).arrange(RIGHT, buff=0.15).move_to([-3.6, 0.9, 0])
        pack = VGroup(RoundedRectangle(width=1.1, height=1.6, corner_radius=0.08, stroke_width=0, fill_color="#C9A86A", fill_opacity=1),
                      Rectangle(width=1.1, height=0.4, stroke_width=0, fill_color="#E8EAED", fill_opacity=1).shift(UP * 0.4)).move_to([-3.6, -1.1, 0])
        cap1 = tx("Nabisco: 'the largest manufacturer of cookies and crackers'", 15, GREY_A).move_to([1.6, 0.9, 0])
        cap2 = tx("R. J. Reynolds: 'the second largest manufacturer of cigarettes'", 15, GREY_A).move_to([1.6, -1.1, 0])
        q = tx(f"organized in 1988 'at the direction of' KKR; the purchase completed on 28 April {H['closed']}", 17, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        src = source("RJR Nabisco Holdings, Form 10-K for 1993", size=12)
        get("rj47.brands")
        beat(self,
             "Twelve years later it made the most famous buyout of all. <bookmark mark='a'/> RJR Nabisco made Oreos and Ritz "
             "crackers, <bookmark mark='b'/> and Winston and Camel cigarettes. <bookmark mark='c'/> In 1988, its later annual "
             "report says, a holding company was set up at KKR's direction to buy it, and the purchase was completed on the "
             f"twenty-eighth of April {H['closed']}. The company it bought would carry the debt.",
             base=[src], steps=[VGroup(ck, cap1), VGroup(pack, cap2), q])

    def interest(self):
        Dt = R["debt"]
        c = stat_cards([(bn(Dt["int91"], 1), "interest RJR Nabisco paid in 1991 (this series' arithmetic)", DEBT),
                        (bn(Dt["int92"], 2), "in 1992, after refinancing", DEBT), (bn(Dt["debt93"], 1), "debt still owed at the end of 1993", OUT)],
                       y=0.4, size=40, span=12.4)
        note = tx("the company pays for its own purchase, out of its profits", 19, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("RJR Nabisco Holdings, Form 10-K for 1993 (1992's interest 'decreased 32% from 1991')", size=12)
        beat(self,
             "<bookmark mark='a'/> The debt did not belong to KKR. It belonged to RJR Nabisco, which paid the interest: about "
             f"{Dt['int91']:.1f} billion dollars in 1991, by this series' arithmetic from its filings; <bookmark mark='b'/> "
             f"{Dt['int92']:.2f} billion in 1992, after refinancing. <bookmark mark='c'/> Five years after the purchase it still "
             f"owed {Dt['debt93']:.1f} billion. <bookmark mark='d'/> That is the trick at the heart of this film: the company "
             "pays for its own purchase.",
             base=[src], steps=list(c) + [note])

    def today(self):
        H = R["hook"]
        items = [("end of 2025", H["bx"] / 1000, EQUITY, tn(H["bx"] / 1000, 2)), ("September 2026", H["bx26"] / 1000, EQUITY, tn(H["bx26"] / 1000, 2))]
        bars = vbars(items, base_y=-2.2, height=3.6, width=1.6, gap=1.2, size=20, max_value=1.5, x0=-4.2)
        hd = tx("Blackstone: assets under management", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = VGroup(tx(f"private equity funds reporting to the SEC: {tn(H['pe_nav'] / 1000, 1)} of investors' money", 17, LP, bold=True),
                      tx("buyouts, venture capital, private credit,", 16, GREY_A), tx("property and infrastructure", 16, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([2.6, 0.2, 0])
        src = source("Blackstone, Form 10-K for 2025 and Form 10-Q to September 2026; SEC, Private Funds Statistics, 2025 Q3", size=12)
        beat(self,
             "Fifty years on, the industry KKR helped start is enormous. <bookmark mark='a'/> Blackstone, the largest of the "
             f"listed firms in this film, managed {H['bx'] / 1000:.2f} trillion dollars at the end of 2025 and {H['bx26'] / 1000:.2f} trillion "
             "by September 2026. <bookmark mark='b'/> Private equity funds reporting to America's regulator held "
             f"{H['pe_nav'] / 1000:.1f} trillion of their investors' money, and the firms have moved on from buyouts into "
             "lending, property and infrastructure.",
             base=[hd, src], steps=[bars, note])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-seven: private equity and venture capital. How do you buy a company with "
                            "its own money, and why does anyone let you?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
