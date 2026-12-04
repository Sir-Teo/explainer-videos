from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.partnership()
        self.ipo()
        self.now()
        self.title()

    def partnership(self):
        H = R["hook"]
        bs = draw.balance_sheet([("what it owned", round(H["assets98"]), FICC)],
                                [("borrowed", round(H["assets98"] - H["capital98"]), MACHINE), ("partners", round(H["capital98"], 1), PROFIT)],
                                w=5.0, h=4.6).move_to([-3.6, -0.3, 0])
        heads = VGroup(tx("$ billion, November 1998", 15, GREY_A).next_to(bs, UP, buff=0.2))
        c = VGroup(tx(f"{H['lev98']:.0f} to 1", 44, FICC, bold=True), tx("assets for each dollar of the partners' own money", 15, GREY_A),
                   tx(f"{H['roc98']}%", 44, PROFIT, bold=True), tx("pre-tax return on the partners' capital, 1998", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.2, 0.0, 0])
        src = source("The Goldman Sachs Group, prospectus of 3 May 1999 (Form 424B4)", size=12)
        assert 1860 <= H["founded"] < 1870   # 'the eighteen-sixties'
        beat(self,
             f"In 1998 one of the most famous firms on Wall Street, founded by Marcus Goldman in the eighteen-sixties, was still a "
             "partnership: the people who ran it owned it, and their own money was in it. <bookmark mark='a'/> They had about "
             f"six billion dollars there. With that, and a great deal of borrowed money, the firm held {H['assets98']:.0f} billion "
             f"dollars of securities and loans: about {H['lev98']:.0f} dollars for each dollar of the partners' own. "
             f"<bookmark mark='b'/> That year it earned, before tax and before paying the partners, {H['roc98']} per cent on their "
             "money. A good year on that much borrowing is a very good year for the owners; a bad one could take everything they had.",
             base=[src], steps=[VGroup(bs, heads), c])

    def ipo(self):
        H = R["hook"]
        tk = VGroup(RoundedRectangle(corner_radius=0.12, width=5.4, height=2.6, stroke_color=UW, stroke_width=2, fill_color="#1A1F2B",
                                     fill_opacity=1),
                    tx("THE GOLDMAN SACHS GROUP, INC.", 17, UW, bold=True), tx("common stock, 3 May 1999", 14, GREY_A),
                    tx(f"${H['price']:.2f} a share", 30, WHITE, bold=True)).move_to([-3.2, 0.3, 0])
        tk[1].move_to(tk[0].get_top() + DOWN * 0.45)
        tk[2].next_to(tk[1], DOWN, buff=0.15)
        tk[3].next_to(tk[2], DOWN, buff=0.35)
        fee = VGroup(tx(f"${H['fee']:.2f}", 44, UW, bold=True), tx("of each share's price went to the banks that sold it", 15, GREY_A),
                     tx(f"{H['fee_pct']:.1f}%", 44, UW, bold=True), tx("the underwriting fee, paid even by Goldman Sachs", 15, GREY_A)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.4, 0.2, 0])
        src = source("The Goldman Sachs Group, prospectus of 3 May 1999 (Form 424B4)", size=12)
        beat(self,
             f"<bookmark mark='a'/> In May 1999 the partners sold part of the firm to the public, at {H['price']:.0f} dollars a "
             "share. <bookmark mark='b'/> Of every share's price, a little over four per cent went to the banks that sold the "
             "shares. By its own count the firm had led the world's share offerings for the five years before. Even so, it paid "
             "the fee to sell its own.",
             base=[src], steps=[tk, fee])

    def now(self):
        H = R["hook"]
        c = stat_cards([(bn(H["nr98"], 1), "Goldman's net revenues, 1998", STAFF), (bn(H["nr25"], 1), "Goldman's net revenues, 2025", PROFIT),
                        (f"{H['staff99']:,}", "its people, February 1999", STAFF), (f"{H['staff25']:,}", "its people, end of 2025", PROFIT)],
                       y=0.4, size=38, span=12.4)
        src = source("The Goldman Sachs Group, prospectus of 3 May 1999; Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Its net revenue in 1998, what was left after paying interest on all that borrowing, was "
             f"{H['nr98']:.1f} billion dollars. <bookmark mark='b'/> In 2025 it was {H['nr25']:.0f} billion. <bookmark mark='c'/> "
             "It had about thirteen thousand people then, <bookmark mark='d'/> and about forty-seven thousand at the end of 2025. "
             "Where does that much money come from? This film asks what an investment bank sells, what it costs to make, and "
             "who keeps the money: the staff, the owners, or the clients.",
             base=[src], steps=list(c))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-four: investment banks and markets. What are an investment bank's fees "
                            "for, and who keeps them?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
