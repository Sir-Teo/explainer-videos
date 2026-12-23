from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ25.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card(self, 15, r"Frontier: \ stablecoins and central bank digital money", r"Will private digital money "
             r"work, \ and should central banks issue their own?",
             "Chapter fifteen. Frontier: stablecoins and central bank digital money.",
             lit={2023: r"Gorton and Zhang", 2025: r"the GENIUS Act"}, scale=("market", "world"),
             horizon=("years",))
        self.stablecoins()
        self.wildcat()
        self.cbdc()
        self.open_()

    def stablecoins(self):
        tag = published_tag(r"market size: \ DeFi Llama, \ as reported in December 2025", corner=DR, font_size=16)
        with self.voiceover(
            "The frontier is new private money. <bookmark mark='a'/> A stablecoin is a token on a blockchain whose "
            "issuer promises to redeem it one for one in dollars, and holds reserves to back the promise. "
            "<bookmark mark='b'/> Their total value grew from about two hundred and five billion dollars in January "
            "2025 to about three hundred and six billion by the end of November. <bookmark mark='c'/> In July 2025 "
            "the United States passed its first federal rules for them, the GENIUS Act, which requires backing one "
            "for one in safe assets. <bookmark mark='d'/> A stablecoin is a promise to pay dollars on demand, like a "
            "deposit, issued outside the banking system."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[D.coin(0.9, color=c) for c in (MONEY, CB, COCO)], buff=0.8), r"the frontier is new private money", E.ACCENT),
                B.Panel(B.row(D.coin(1.2, color=CB), label("=", font_size=120), D.note_bill(3.0), buff=0.9), r"a stablecoin: a token that promises a dollar", MONEY),
                B.Panel(B.bars([(205, r"\$205bn", r"January 2025", GREY_B), (306, r"\$306bn", r"November 2025", MONEY)], width=1.8, buff=2.6), r"their total value, about", MONEY),
                B.Panel(B.row(D.capitol(3.0), D.certificate(3.0, title="GENIUS ACT"), buff=1.0), r"July 2025: America's first federal rules", CB),
                B.Panel(B.row(D.coin(1.0, color=CB), B.crossed(D.bank_building(3.0)), buff=1.4), r"like a deposit, but outside the banks", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def wildcat(self):
        tag = published_tag(r"Gorton and Zhang, \ University of Chicago Law Review 90(3) (2023): \ 909--972",
                            corner=DR, font_size=16)
        with self.voiceover(
            "Gary Gorton and Jeffery Zhang argue that we have seen this before. <bookmark mark='a'/> Before the "
            "American Civil War, in the free banking era, state-chartered banks issued their own notes. "
            "<bookmark mark='b'/> Those notes were often not accepted at par: their value depended on the issuer and "
            "on how far you were from it, and banks were prone to runs. <bookmark mark='c'/> In 1863 the National "
            "Bank Act created a uniform national currency, backed by Treasury bonds, and later laws taxed the state "
            "notes out of existence. <bookmark mark='d'/> Their proposal: treat stablecoin issuers as banks, or let "
            "the central bank offer digital money of its own. Not everyone agrees: George Selgin, among others, "
            "reads that history differently."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("clock", 2.6), B.pic("repeat", 2.6), buff=1.0), r"we have been here before", E.ACCENT),
                B.Panel(B.row(*[VGroup(D.bank_building(1.9), D.certificate(1.6, title=t)).arrange(DOWN, buff=0.25) for t in ("OHIO", "MAINE", "TEXAS")], buff=1.2), r"every bank printed its own (schematic)", GREY_A),
                B.Panel(B.row(B.named(D.certificate(2.4, title="$1"), r"near the bank", MONEY, 40), B.arrow(), B.named(D.certificate(2.4, title="$1").set_opacity(0.55), r"far away: worth less", PRICE, 40), buff=0.9), r"value faded with distance and doubt", PRICE),
                B.Panel(B.row(label(r"1863", font_size=130, color=CB), D.note_bill(3.2), buff=1.0), r"one national currency, backed by Treasuries", CB),
                B.Panel(B.row(B.named(D.bank_building(2.6), r"treat issuers as banks", BANK, 38), label(r"or", font_size=64), B.named(D.bank_building(2.6, sign="FED"), r"public digital money", CB, 38), buff=1.0), r"their proposal, and not everyone agrees", MONEY),
            ], tag=tag)
        self.clear_scene()

    def cbdc(self):
        with self.voiceover(
            "The public alternative is central bank digital currency: a digital version of cash, a direct claim "
            "on the central bank rather than on a bank. <bookmark mark='a'/> The Bahamas launched one in 2020; China "
            "has run large pilots; the euro area is preparing a digital euro. <bookmark mark='b'/> The case for: "
            "public money that can never trade below par, and competition for the payment system. "
            "<bookmark mark='c'/> The case against: in a panic, depositors could move their money out of banks into "
            "the central bank with a click, and a state could watch every payment. <bookmark mark='d'/> The series' "
            "sister course, Quant, Built, takes up crypto and decentralized finance in Part thirty-nine."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.bank_building(3.0, sign="FED"), B.arrow(), D.phone(2.8), buff=0.9), r"cash's digital twin", CB),
                B.Panel(B.row(*[B.named(D.phone(1.9), t, CB, 36) for t in (r"Bahamas, 2020", r"China: pilots", r"euro: preparing")], buff=1.5), r"who is trying", GREY_A),
                B.Panel(B.row(D.phone(2.6), label(r"$= \$1$, always", font_size=100, color=MONEY), buff=0.9), r"for: it never trades below par", MONEY),
                B.Panel(B.row(B.named(VGroup(D.bank_building(2.0), B.arrow(1.2, PRICE), D.bank_building(2.0, sign="FED")).arrange(RIGHT, buff=0.25), r"a run in one click", PRICE, 40), B.named(B.pic("eye", 2.0), r"every payment watched", PRICE, 40), buff=1.6), r"against", PRICE),
                B.Panel(B.row(D.server_rack(2.6), D.coin(0.9, color=GREY_B), buff=1.0), r"more on crypto: Quant, Built, Part 39", GREY_B),
            ])
        self.clear_scene()

    def open_(self):
        cards = point_cards([
            (r"at par?", r"will private digital dollars \\ always be worth a dollar?", MONEY, "pay_card"),
            (r"banks", r"if deposits move to tokens, \\ who makes the loans?", BANK, "bank_building"),
            (r"privacy", r"cash is anonymous; \\ should digital money be?", CB, "eye_crossed"),
            (r"many moneys", r"Kiyotaki and Wright again: \\ which will people accept?", PRICE, "phone"),
        ], width=12.0, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"open questions", font_size=34, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "Four open questions. <bookmark mark='a'/> Will private digital dollars always be worth a dollar? "
            "<bookmark mark='b'/> If deposits move into tokens, who makes the loans that deposits now fund? "
            "<bookmark mark='c'/> Cash is anonymous; should digital money be? <bookmark mark='d'/> And when many "
            "moneys compete, which will people accept? That is chapter three's question, now asked of software."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(cards.cards[0], shift=UP * 0.1))
            for mk, c in zip("bcd", cards.cards[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
