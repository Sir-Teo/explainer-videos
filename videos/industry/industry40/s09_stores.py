from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Stores(VoiceoverScene):
    def construct(self):
        card(self, 7, "The stores and the courts", "Can the owner of a phone decide how every game on it is paid for?",
             "Chapter seven. The stores and the courts. In 2020 the maker of Fortnite went to court against Apple over the "
             "thirty per cent. The case shows what the fee is, and how hard it is to move.", lit=("moat", "change"))
        self.rule()
        self.ruling()
        self.response()
        self.ten()
        self.contempt()
        self.lesson()

    def rule(self):
        ph = draw.phone(2.6).move_to([-3.4, -0.2, 0])
        lines = VGroup(tx("pay inside the app: Apple's system, 30% to Apple", 18, STORE, bold=True),
                       tx("tell players about a cheaper price elsewhere: forbidden", 18, LOSS, bold=True),
                       tx("the rule the court called 'anti-steering'", 16, GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([2.2, 0.2, 0])
        src = source("Epic Games v. Apple (N.D. Cal.), Rule 52 Order, 10 September 2021", size=12)
        beat(self,
             "The rules were simple. <bookmark mark='a'/> A game on an iPhone that sells anything inside itself must use Apple's "
             "payment system, and Apple keeps thirty per cent. <bookmark mark='b'/> And the game may not tell players that the "
             "same thing is cheaper on its own website. <bookmark mark='c'/> The court called that second rule anti-steering.",
             base=[ph, src], steps=list(lines))

    def ruling(self):
        q = quote(["'although Epic Games has not proven a present antitrust violation, the anti-steering provisions",
                   "\u201cthreaten[] an incipient violation of an antitrust law\u201d by preventing informed choice",
                   "among users of the iOS platform'"], "Judge Yvonne Gonzalez Rogers, Epic Games v. Apple, 10 September 2021",
                  size=19).move_to([0, 0.9, 0])
        note = tx("Apple could keep its 30%; it had to let games point players to other ways to pay", 18, STOCK, bold=True).move_to([0, -1.4, 0])
        src = source("Epic Games v. Apple (N.D. Cal.), Rule 52 Order, 10 September 2021", size=12)
        beat(self,
             "<bookmark mark='a'/> In September 2021 the judge found that Epic had not proven Apple a monopolist under federal "
             "law. But she held that the anti-steering rules broke California's law against unfair competition. "
             "<bookmark mark='b'/> Apple could keep its fee; it had to let games tell players about other ways to pay.",
             base=[src], steps=[q, note])

    def response(self):
        S = R["store"]
        c = stat_cards([(f"{S['cut']}%", "Apple's commission on purchases inside the app", STORE),
                        (f"{S['link']}%", "its new commission on purchases made through a link out of the app", LOSS)], y=0.4, size=44, span=10)
        src = source("Epic Games v. Apple (N.D. Cal.), Order of 30 April 2025", size=12)
        beat(self,
             "How did Apple comply? <bookmark mark='a'/> It kept thirty per cent inside the app <bookmark mark='b'/> and set a "
             f"{S['link']} per cent commission on purchases players made after following a link out of it, with new rules on "
             "how such links could look. A three-point discount for leaving the store.",
             base=[src], steps=list(c))

    def ten(self):
        S = R["store"]
        items = [(n, a + c, STORE if a else LOSS, " + ".join(([f"${a:.2f} to Apple"] if a else []) + ([f"${c:.2f} to a card processor"] if c else [])))
                 for n, a, c in S["ten"]]
        rows = hbars(items, max_value=3.5, x0=-0.6, top=1.3, row=1.1, length=4.4, size=16, bar_h=0.6)
        hd = tx("Out of a $10 purchase, what the developer gives up", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"on its own website a developer still pays a card processor, about {100 * S['card']:.0f}%: this series' assumption", 16, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Epic Games v. Apple orders of 2021 and 2025; this series' calculation", size=12)
        beat(self,
             "Do the arithmetic on a ten-dollar purchase. <bookmark mark='a'/> Inside the app, Apple keeps three dollars, and "
             "handles the payment. <bookmark mark='b'/> Through a link, under Apple's 2024 rules, it kept "
             f"{10 * S['link'] / 100:.2f}, and the developer still paid a card processor about {10 * S['card']:.2f}: "
             "the same three dollars, and more work. No one had a reason to link. <bookmark mark='c'/> After the 2025 order, the "
             f"link costs only the processor's {10 * S['card']:.2f}. That is the money the case was about.",
             base=[rows.axis, hd, src, note], steps=list(rows))

    def contempt(self):
        q = quote(["'This is an injunction, not a negotiation. There are no do-overs once a party",
                   "willfully disregards a court order.'"], "Judge Yvonne Gonzalez Rogers, Epic Games v. Apple, 30 April 2025",
                  size=22).move_to([0, 0.8, 0])
        note = tx("the court referred the matter to federal prosecutors to consider criminal contempt", 18, LOSS, bold=True).move_to([0, -1.4, 0])
        src = source("Epic Games v. Apple (N.D. Cal.), Order granting Epic's motion to enforce injunction, 30 April 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> In April 2025 the same judge found that Apple had willfully defied her order, and barred it "
             "from charging any commission on purchases made outside the app. <bookmark mark='b'/> She referred the matter to "
             "the United States Attorney to consider whether criminal contempt proceedings were appropriate.",
             base=[src], steps=[q, note])

    def lesson(self):
        lines = [("in Epic's case, the 30% itself survived", STORE),
                 ("the fight moved to whether players may be told about another way to pay", LOSS),
                 ("the door is the business", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "What the courts settled, and what they did not. <bookmark mark='a'/> In Epic's case, the thirty per cent itself "
             "survived: the court did not set what Apple may charge inside the app. <bookmark mark='b'/> The fight moved to "
             "whether players may be told about another way to pay. "
             "<bookmark mark='c'/> And the lesson, as with Google's search in Part 38, is that the door is the business.",
             base=[head("The stores and the courts"), tag], steps=list(g))
