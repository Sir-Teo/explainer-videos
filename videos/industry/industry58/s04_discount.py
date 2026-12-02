from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Discount(VoiceoverScene):
    def construct(self):
        card(self, 3, "The conglomerate discount", "Are diversified companies worth less, and is that their fault?",
             "Chapter three. The conglomerate discount. For thirty years the best-known fact about diversified companies was "
             "that the stock market values them at less than their parts.", lit=("dollar", "moat"))
        self.measure()
        self.found()
        self.select()
        self.sim()
        self.both()
        self.lesson_()

    def measure(self):
        steps = VGroup(tx("1. take a company with several segments", 19, WHITE, bold=True),
                       tx("2. value each segment like single-business companies in its industry", 19, CORE, bold=True),
                       tx("3. add them up: what the parts would be worth alone", 19, CORE, bold=True),
                       tx("4. compare with what the market pays for the whole", 19, HEAD, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.4, 0])
        for m in steps:
            fit(m)
        f = MathTex(r"\text{excess value} = \ln\frac{\text{market value of the company}}{\sum_s \text{value of segment } s \text{ alone}}",
                    font_size=34, color=GREY_A).move_to([0, -2.0, 0])
        fit(f, 11)
        tag = estimate_tag("the method of Lang and Stulz (1994) and Berger and Ofek (1995)", size=12)
        beat(self,
             "<bookmark mark='a'/> How do you measure it? Take a company with several segments. <bookmark mark='b'/> Value each "
             "segment as the market values companies that do only that, <bookmark mark='c'/> and add the pieces up. "
             "<bookmark mark='d'/> Then compare the market's price for the whole. If the whole is worth less, the company "
             "trades at a discount.",
             base=[tag, f], steps=list(steps))

    def found(self):
        q = quote(["'diversified firms have lower q's than comparable", "portfolios of pure-play firms'"],
                  "Lang and Stulz, Journal of Political Economy (1994)", size=24).move_to([0, 0.8, 0])
        q2 = quote(["'firms that choose to diversify are poor performers", "relative to firms that do not'"],
                   "the same paper", size=20).move_to([0, -1.2, 0])
        src = source("Lang and Stulz (1994), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> In 1994 Larry Lang and René Stulz compared diversified American companies in the 1980s with "
             "portfolios of single-business ones: the diversified firms were worth less for their assets. A year later Philip "
             "Berger and Eli Ofek measured the same gap segment by segment, the method on the last screen. <bookmark mark='b'/> But Lang and Stulz "
             "noticed something else: the companies that chose to diversify were already doing worse than those that did not.",
             base=[src], steps=[q, q2])

    def select(self):
        q = quote(["'Firms choose to diversify.'", "'The diversification discount always drops,", "and sometimes turns into a premium.'"],
                  "Campa and Kedia, Journal of Finance (2002)", size=24).move_to([0, 0.4, 0])
        src = source("Campa and Kedia (2002), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> That is the catch. Companies are not assigned to diversify at random; they choose to, and "
             "the ones that choose may be the ones whose core business is running out of good projects. José Manuel Campa and "
             "Simi Kedia controlled for that choice in 2002, and found the discount always shrank, and sometimes became a "
             "premium.",
             base=[src], steps=[q])

    def sim(self):
        D = R["discount"]
        items = [("the measured discount", -D["measured"], LOSS, f"{D['measured']:.1f}%"),
                 ("already there before they diversified", -D["before"], GREYED, f"{D['before']:.1f}%"),
                 ("the true effect of diversifying, built in", -D["true"], HEAD, f"{D['true']:.1f}%")]
        rows = hbars(items, max_value=15, x0=0.6, top=1.4, row=1.0, length=5.0, size=18, bar_h=0.55)
        hd = tx("2,000 simulated companies: the discount, taken apart", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("Economics, Built Part 62 (agora.org.conglomerates): simulated firms, this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> A simulation shows how much selection can matter. Two thousand made-up companies; those "
             "that diversify were already worth a little less, and diversifying itself costs them a further six per cent. "
             f"<bookmark mark='b'/> Measured the usual way, the discount is about {-D['measured']:.0f} per cent. "
             f"<bookmark mark='c'/> But about {-D['before']:.0f} points were there before they diversified, "
             f"<bookmark mark='d'/> and only {-D['true']:.0f} are the effect of diversifying.",
             base=[rows.axis, hd, tag], steps=[VGroup(), rows[0], rows[1], rows[2]])

    def both(self):
        D = R["discount"]
        lines = [(f"no true effect at all, and the method still finds a discount of {-D['measured_none']:.0f}%", LOSS),
                 ("so a discount is not proof that diversifying destroys value", HEAD),
                 ("nor is its absence proof that it creates it", HEAD),
                 ("which is why the Works asks how the money is allocated instead", GAIN)]
        lines_beat(self,
                   "<bookmark mark='a'/> Set the true effect to zero, and the same method still reports a discount of about "
                   f"{-D['measured_none']:.0f} per cent, all of it selection. <bookmark mark='b'/> So a discount is not proof "
                   "that diversifying destroys value, <bookmark mark='c'/> and no discount would not prove that it creates "
                   "any. <bookmark mark='d'/> That is why this part asks a different question: not whether giants are worth "
                   "less, but how they allocate their money.",
                   lines, "Economics, Built Part 62; this series' reading")

    def lesson_(self):
        lesson(self, "The conglomerate discount",
               [("diversified companies have traded below the sum of their parts", LOSS),
                ("but the firms that diversify were often already weaker", GREYED),
                ("allowing for that choice, the discount shrinks, sometimes to a premium", HEAD),
                ("the question is allocation, not diversification as such", GAIN)],
               "So: <bookmark mark='a'/> diversified companies have traded below the sum of their parts. <bookmark mark='b'/> "
               "But the companies that diversify were often weaker already. <bookmark mark='c'/> Allowing for that choice, "
               "the discount shrinks, and sometimes becomes a premium. <bookmark mark='d'/> The real question is how the "
               "money is allocated, not whether a company is in one business or ten.")
