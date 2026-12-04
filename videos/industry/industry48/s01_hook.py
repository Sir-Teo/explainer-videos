from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.origin()
        self.chicken()
        self.scale()
        self.money()
        self.title()

    def origin(self):
        H = R["hook"]
        c = draw.pay_card(3.0, color="#3E6FB0", brand="BANKAMERICARD").move_to([-3.4, 0.4, 0])
        q = quote(["'Our journey begins in 1958, the year that Bank of America", "launched the first consumer credit card program in the U.S.'"],
                  "Visa, Our history", size=19).move_to([2.6, 0.9, 0])
        n2 = tx("1976: BankAmericard becomes Visa", 18, NET, bold=True).move_to([2.2, -0.9, 0])
        src = source("Visa, Our history (the company's own account); Visa, Form 10-K for fiscal 2026", size=12)
        get("vh48.1958")
        get("vh48.1976")
        beat(self,
             f"<bookmark mark='a'/> In {H['year']} Bank of America launched a card that let its customers buy now and pay "
             "later, month after month: BankAmericard, which Visa's own history calls the first consumer credit card programme "
             "in America with revolving credit. <bookmark mark='b'/> The bank needed people to carry the card and shops to take "
             "it, at the same time. <bookmark mark='c'/> In 1976 the card became Visa.",
             base=[src], steps=[c, q, n2])

    def chicken(self):
        card_ = draw.pay_card(1.8, color=CARD).move_to([-3.6, 0.6, 0])
        shop = draw.shop(2.0)
        shop.move_to([3.4, 0.6, 0])
        a1 = Arrow([-2.4, 0.9, 0], [2.0, 0.9, 0], color=GREY_B, stroke_width=3)
        a2 = Arrow([2.0, 0.2, 0], [-2.4, 0.2, 0], color=GREY_B, stroke_width=3)
        l1 = tx("people carry a card only if shops take it", 15, CARD).next_to(a1, UP, buff=0.08)
        l2 = tx("shops take a card only if people carry it", 15, MERCH).next_to(a2, DOWN, buff=0.08)
        note = tx("a market with two sides that must be built at once", 19, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> That is the problem at the heart of this film. A card nobody holds is a card no shop accepts, "
             "<bookmark mark='b'/> and a card no shop accepts is a card nobody wants. <bookmark mark='c'/> Payments are a market "
             "with two sides that have to be built at the same time. Whoever solves that puzzle first, the film will argue, is very "
             "hard to dislodge.",
             base=[card_, shop, tag], steps=[VGroup(a1, l1), VGroup(a2, l2), note])

    def scale(self):
        V = R["hook"]["visa"]
        c = stat_cards([(f"{V['cards'] / 1000:.1f}bn", "Visa cards", CARD), (f"{V['transactions']}bn", "transactions in 2025", NET),
                        (tn(V["payments"] / 1000, 1), "payments volume in 2025", STOCK)], y=0.5, size=44, span=12)
        src = source("Visa, Form 10-K for fiscal 2026 (network comparison for calendar 2025)", size=12)
        beat(self,
             f"Sixty-eight years later the solution is everywhere. <bookmark mark='a'/> There are {V['cards'] / 1000:.1f} billion "
             f"Visa cards. <bookmark mark='b'/> In 2025 they were used {V['transactions']} billion times, <bookmark mark='c'/> to pay "
             f"{V['payments'] / 1000:.1f} trillion dollars.",
             base=[src], steps=list(c))

    def money(self):
        H = R["hook"]
        c = stat_cards([(bn(H["rev"], 1), "Visa's net revenue, fiscal 2026", NET), (bn(H["opinc"], 1), "its operating income", IN),
                        (f"{H['margin']:.0f}%", "of revenue kept as operating profit", STOCK)], y=0.5, size=40, span=12)
        note = tx("a fraction of a cent on each dollar, on trillions of dollars", 19, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("Visa, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Visa took in {H['rev']:.1f} billion dollars in the year to September 2026. "
             f"<bookmark mark='b'/> It kept {H['opinc']:.1f} billion as operating profit: <bookmark mark='c'/> {H['margin']:.0f} cents "
             f"on the dollar, with about {H['staff']:,} employees. <bookmark mark='d'/> A fraction of a cent on each dollar spent, "
             "on trillions of dollars.",
             base=[src], steps=list(c) + [note])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-eight: payments. When you tap a card, who is paid, and why is it so hard "
                            "to compete with them?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
