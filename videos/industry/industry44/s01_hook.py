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
        beat(self,
             f"In 1998 one of the most famous firms on Wall Street, founded by Marcus Goldman in {H['founded']}, was still a "
             "partnership, run by partners whose own money was in the firm. <bookmark mark='a'/> Its partners had "
             f"{H['capital98']:.1f} billion dollars of their own money in the firm, and with it, and borrowed money, it held "
             f"{H['assets98']:.0f} billion dollars of securities and loans: about {H['lev98']:.0f} dollars for each of theirs. "
             f"<bookmark mark='b'/> That year it earned, before tax and before paying the partners, {H['roc98']} per cent on their "
             "capital.",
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
             f"<bookmark mark='a'/> In May 1999 it sold shares to the public at {H['price']:.0f} dollars each. "
             f"<bookmark mark='b'/> And of every share's price, {H['fee']:.2f} dollars, about {H['fee_pct']:.0f} per cent, went to "
             "the banks that sold the shares. By its own count, the firm had led the world's share offerings for the five years "
             f"before, with {H['ipo_share']:.0f} per cent of the money raised in new listings; it still paid the fee to sell its "
             "own.",
             base=[src], steps=[tk, fee])

    def now(self):
        H = R["hook"]
        c = stat_cards([(bn(H["nr98"], 1), "Goldman's net revenues, 1998", STAFF), (bn(H["nr25"], 1), "Goldman's net revenues, 2025", PROFIT),
                        (f"{H['staff99']:,}", "its people, February 1999", STAFF), (f"{H['staff25']:,}", "its people, end of 2025", PROFIT)],
                       y=0.4, size=38, span=12.4)
        src = source("The Goldman Sachs Group, prospectus of 3 May 1999; Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> It took in {H['nr98']:.1f} billion dollars of net revenue that year. <bookmark mark='b'/> In "
             f"2025, {H['nr25']:.0f} billion. <bookmark mark='c'/> It had about {H['staff99']:,} people <bookmark mark='d'/> and "
             f"now has {H['staff25']:,}. This film asks what those revenues are paid for: what an investment bank sells, what it "
             "costs to make, and who keeps the money.",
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
