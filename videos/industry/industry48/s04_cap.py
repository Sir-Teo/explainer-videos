from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Cap(VoiceoverScene):
    def construct(self):
        card(self, 3, "Interchange and its regulators", "If merchants pay interchange, why don't they just refuse it?",
             "Chapter three. Interchange and its regulators: why governments cap the fee, and what a cap does.",
             lit=("dollar", "change"))
        self.why()
        self.rules()
        self.durbin()
        self.networks()
        self.works()
        self.lesson()

    def why(self):
        lines = VGroup(tx("one shop cannot refuse cards: its customers would go next door", 18, MERCH, bold=True),
                       tx("so every shop pays, and passes the fee on in its prices", 18, OUT, bold=True),
                       tx("the shopper choosing the card does not see the fee", 18, CARD, bold=True),
                       tx("banks compete for cardholders with rewards, which raises interchange", 18, REWARD, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, 0.0, 0])
        tag = estimate_tag("this series' reading of the economics of two-sided markets", size=12)
        beat(self,
             "Why not refuse the fee? <bookmark mark='a'/> Because one shop alone cannot: if it stops taking cards, its customers "
             "walk next door. <bookmark mark='b'/> So every shop pays, and builds the fee into its prices. <bookmark mark='c'/> The "
             "shopper who chooses the card never sees the fee. <bookmark mark='d'/> And the banks compete for cardholders with "
             "rewards, which pushes interchange up rather than down. That is the case for regulation, and many governments have "
             "made it.",
             base=[tag], steps=list(lines))

    def rules(self):
        q1 = quote(["'U.S. Federal Reserve regulations cap U.S. debit IRFs for large issuers'"], "Visa, Form 10-K for fiscal 2026 (IRF: interchange reimbursement fee)", size=18)
        q2 = quote(["'EU's Interchange Fee Regulation caps consumer credit and debit IRFs", "for transactions within the EEA'"], "Visa, Form 10-K for fiscal 2026", size=18)
        q3 = quote(["'Congress has reintroduced the Credit Card Competition Act (CCCA), legislation", "requiring, among other things, large issuers "
                    "to offer routing choices for credit transactions'"], "Visa, Form 10-K for fiscal 2026", size=18)
        g = VGroup(q1, q2, q3).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, 0.1, 0])
        if g.width > 12.6:
            g.scale_to_fit_width(12.6)
        for k in ("vi48.durbin", "vi48.eu", "vi48.ccca"):
            get(k)
        src = source("Visa, Form 10-K for fiscal 2026, risk factors", size=12)
        beat(self,
             "Visa lists the rules among its risks. <bookmark mark='a'/> In America, the Federal Reserve caps the debit "
             "interchange that large banks may receive, and proposes to cut it again. <bookmark mark='b'/> In "
             "Europe, a regulation caps interchange on consumer credit and debit cards alike. <bookmark mark='c'/> And Congress "
             "has again been offered a bill that would make large banks let merchants route credit card payments over a second "
             "network, so that the networks compete for the merchant too.",
             base=[src], steps=[q1, q2, q3])

    def durbin(self):
        Cp = R["cap"]
        items = [("small issuers, exempt from the cap", Cp["exempt_pct"], ISSUER, f"{Cp['exempt_pct']:.2f}% ({usd(Cp['exempt'])} a transaction)"),
                 ("large issuers, covered by the cap", Cp["covered_pct"], IN, f"{Cp['covered_pct']:.2f}% ({usd(Cp['covered'])} a transaction)")]
        rows = hbars(items, max_value=1.6, x0=0.6, top=1.0, row=1.1, length=4.6, size=18, bar_h=0.6)
        hd = tx("American debit card interchange, 2024", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"the covered banks handled {Cp['covered_share']:.0f}% of debit transactions", 18, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("Federal Reserve Board, average debit card interchange fee by network (Regulation II), 2024", size=12)
        beat(self,
             "The cap at work. <bookmark mark='a'/> Banks with less than ten billion dollars of assets are exempt, and in 2024 "
             f"they received {Cp['exempt_pct']:.2f} per cent of an average debit purchase, about {Cp['exempt'] * 100:.0f} cents. "
             f"<bookmark mark='b'/> Large banks, under the cap, received {Cp['covered_pct']:.2f} per cent, about "
             f"{Cp['covered'] * 100:.0f} cents. <bookmark mark='c'/> And those large banks handled {Cp['covered_share']:.0f} per "
             "cent of all debit transactions.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def networks(self):
        D = R["cap"]["debit"]
        order = ["Visa", "Mastercard", "Discover", "single-message (PIN) networks"]
        items = [(n if len(n) < 20 else "PIN networks", D[n]["exempt_pct"], D[n]["covered_pct"]) for n in order]
        db = dumbbell(items, x=(0, 1.6), center=(1.0, -0.4), width=8.0, height=4.0, xticks=[0, 0.4, 0.8, 1.2, 1.6], xfmt=lambda v: f"{v:.1f}%")
        for row in db.rows:
            row[2].set_color(IN)
            row[3].set_color(IN)
        key = VGroup(tx("grey: exempt issuers", 14, GREY_B), tx("green: issuers under the cap", 14, IN)).arrange(RIGHT, buff=0.6).to_edge(UP, buff=0.9)
        hd = tx("Debit interchange by network, share of the average purchase, 2024", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        src = source("Federal Reserve Board, Regulation II statistics, 2024", size=12)
        beat(self,
             "<bookmark mark='a'/> On the two big networks the cap cuts the fee by more than half: Visa's from "
             f"{D['Visa']['exempt_pct']:.2f} to {D['Visa']['covered_pct']:.2f} per cent, <bookmark mark='b'/> Mastercard's from "
             f"{D['Mastercard']['exempt_pct']:.2f} to {D['Mastercard']['covered_pct']:.2f}. <bookmark mark='c'/> Discover's "
             "small debit network keeps more. <bookmark mark='d'/> The PIN networks, which compete on price for the merchant, "
             f"were already cheaper for the small banks, at {D['single-message (PIN) networks']['exempt_pct']:.2f} per cent.",
             base=[db.frame, key, hd, src], steps=list(db.rows))

    def works(self):
        U = R["run"]
        Cp = R["cap"]["capped"]
        items = [("no cap: rewards per $100", 100 * (U["best"] - U["params"]["issuer_cost"]), REWARD, usd(100 * (U["best"] - U["params"]["issuer_cost"]))),
                 ("capped at 0.5%: rewards per $100", 0.0001, REWARD, "$0.00"),
                 ("no cap: card spending", 100 * U["at_best"]["volume"], NET, f"{100 * U['at_best']['volume']:.0f}% of all spending"),
                 ("capped at 0.5%: card spending", 100 * Cp["volume"], NET, f"{100 * Cp['volume']:.0f}%")]
        rows = VGroup(*hbars(items[:2], max_value=1.2, x0=0.6, top=1.8, row=0.8, length=4.4, size=17, bar_h=0.45),
                      *hbars(items[2:], max_value=60, x0=0.6, top=-0.4, row=0.8, length=4.4, size=17, bar_h=0.45))
        axis = VGroup(Line([0.6, 2.3, 0], [0.6, 0.6, 0], stroke_color=GREY_B, stroke_width=2), Line([0.6, 0.1, 0], [0.6, -1.6, 0], stroke_color=GREY_B, stroke_width=2))
        hd = tx("A cap in the Works", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("cheaper for shops; no rewards; fewer card payments", 18, STOCK, bold=True).to_edge(DOWN, buff=0.9)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> What does a cap do in the Works? Without one, the issuer turns interchange into about "
             f"{100 * (U['best'] - U['params']['issuer_cost']):.2f} dollars of rewards on every hundred. <bookmark mark='b'/> Capped "
             "at half a per cent, below the issuer's costs, there is nothing left to give back. <bookmark mark='c'/> Card spending "
             f"was {100 * U['at_best']['volume']:.0f} per cent of everything; <bookmark mark='d'/> with the cap, "
             f"{100 * Cp['volume']:.0f}. <bookmark mark='e'/> Shops pay much less per card sale, cardholders lose their rewards, "
             "and more people pay some other way. Who wins depends on what you count, which is why the argument never ends.",
             base=[axis, hd, tag], steps=list(rows) + [note])

    def lesson(self):
        lines = [("a single shop cannot refuse cards, so the fee survives", MERCH),
                 ("America caps debit for large banks; Europe caps credit too", IN),
                 ("under the cap, debit interchange fell to under half a per cent", ISSUER),
                 ("a cap moves money from cardholders' rewards to shops", REWARD)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a single shop cannot refuse cards, so the fee survives. <bookmark mark='b'/> America caps "
             "debit interchange for large banks; Europe caps credit as well. <bookmark mark='c'/> Under the cap, debit interchange "
             "is under half a per cent. <bookmark mark='d'/> And a cap moves money from cardholders' rewards to shops, and perhaps "
             "on to shoppers, if competition makes the shops pass it on.",
             base=[head("Interchange and its regulators"), tag], steps=list(g))
