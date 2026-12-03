from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Policy(VoiceoverScene):
    def construct(self):
        card(self, 8, "Industrial policy, scored", "When a state builds an industry on purpose, does it pay?",
             "Chapter eight. Industrial policy, scored. What the newest studies find, and the tests a policy has to pass.",
             lit=("change", "moat"))
        self.why()
        self.tests()
        self.evidence()
        self.korea()
        self.blockade()
        self.burned()
        self.lesson_()

    def why(self):
        lines = [("infant industries: costs fall with experience nobody gets without trying", NEW),
                 ("spillovers: one firm's skills and suppliers help the next", LIVE),
                 ("coordination: a steel mill needs ports, power and buyers at once", CORE),
                 ("and the case against: states pick badly, and the favoured lobby", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> The arguments for building an industry on purpose are old. Infant industries: costs "
                   "fall with experience that nobody gains without first making the product at a loss. <bookmark mark='b'/> "
                   "Spillovers: one firm's trained workers and suppliers help the next. <bookmark mark='c'/> Coordination: a "
                   "steel mill needs a port, power and buyers all at once. <bookmark mark='d'/> And the argument against: "
                   "states pick badly, and the firms they favour learn to lobby rather than to compete.",
                   lines, "a summary of the standard arguments for and against")

    def tests(self):
        lines = [("Mill's test: the protected industry must become able to compete unaided", NEW),
                 ("Bastable's test: what it earns later must repay what it cost", CASH),
                 ("and a third: the help must end", DEAD),
                 ("Economics, Built, Part 66 works the tests through", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Two old tests. John Stuart Mill's: the protected industry must eventually stand on "
                   "its own. <bookmark mark='b'/> Charles Bastable's: what it earns later must repay what the protection cost. "
                   "<bookmark mark='c'/> To which experience adds a third: the help must be allowed to end. "
                   "<bookmark mark='d'/> Economics, Built works the tests through in its Part 66.",
                   lines, "Economics, Built Part 66 (tradewar: Mill's and Bastable's tests)")

    def evidence(self):
        q = quote(["'On the whole, the recent crop of papers offers", "a more positive take on industrial policy.'"],
                  "Juhász, Lane and Rodrik, Annual Review of Economics (2024)", size=24).move_to([0, 0.6, 0])
        src = source("Juhász, Lane and Rodrik, 'The New Economics of Industrial Policy' (2024), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> For decades the evidence was weak: countries that subsidized industries and grew were "
             "compared with those that did not, which proves little. Réka Juhász, Nathan Lane and Dani Rodrik reviewed the "
             "new generation of studies, which find natural experiments and measure policy carefully. Their summary: on the "
             "whole, a more positive take, with the effects depending on context.",
             base=[src], steps=[q])

    def korea(self):
        c = stat_cards([("1973-1979", "Korea's heavy and chemical industry drive", KR),
                        ("grew", "targeted industries: output and exports", LIVE),
                        ("lasted", "the gains, after the policy ended", NEW)], y=0.6, size=36, span=12.4)
        src = source("Lane, Quarterly Journal of Economics (2025), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> Korea's drive of 1973 to 1979 passes Mill's test in Nathan Lane's study: "
             "<bookmark mark='b'/> the targeted industries grew and became competitive abroad, <bookmark mark='c'/> and "
             "the gains lasted after the help ended. Whether it passes Bastable's, whether the gains repaid the cost, the "
             "abstract does not say.",
             base=[src], steps=list(c))

    def blockade(self):
        c = stat_cards([("1803-1815", "French regions cut off from British trade", OLD),
                        ("more spinning", "mechanized cotton mills built there", LIVE),
                        ("not later", "the advantage faded after the mid-1800s", DEAD)], y=0.6, size=36, span=12.4)
        src = source("Juhász, American Economic Review (2018), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> An older natural experiment. During the Napoleonic Wars some regions of the French Empire "
             "were, by accident of geography, better protected from British trade than others. <bookmark mark='b'/> Réka "
             "Juhász found they built more mechanized cotton spinning, and kept a higher industrial output per head "
             "<bookmark mark='c'/> until the second half of the nineteenth century, but not later. Temporary protection "
             "created an industry; it did not create a permanent advantage.",
             base=[src], steps=list(c))

    def burned(self):
        res = R["run"]["res"]
        lo, hi = R["policy_cn"]["cut"]
        lines = [(f"Run it, China's rules: Harbour Steel loses about ${abs(res['China']['pv']):.0f}bn", CN),
                 (f"China, 2016: the state orders {lo:.0f}-{hi:.0f}m tonnes of its own capacity shut", DEAD),
                 ("licences: steel at twice its cost, and rents for the licensed", IN),
                 ("the studies measure the winners more easily than the cost", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> And where it burns money. In Run it, China's rules built far more steel than buyers "
                   f"wanted, and Harbour Steel lost about {abs(res['China']['pv']):.0f} billion dollars on its share of it. "
                   "<bookmark mark='b'/> In the real China, the state that had paid for the furnaces ordered "
                   f"{lo:.0f} to {hi:.0f} million tonnes of them shut, and paid again to resettle the workers. "
                   "<bookmark mark='c'/> Licences made steel scarce and handed the difference to the licensed. "
                   "<bookmark mark='d'/> And there is a bias in the evidence itself: a study can count the industry a "
                   "policy grew far more easily than it can count what the subsidies cost everyone else, so the winners "
                   "are better measured than the bill.",
                   lines, "the Works; Guofa [2016] No. 6")

    def lesson_(self):
        lesson(self, "Industrial policy, scored",
               [("the case: infant industries, spillovers, coordination", NEW),
                ("the tests: stand alone (Mill), repay the cost (Bastable), and end", CASH),
                ("the new studies: more positive, and context matters", LIVE),
                ("Korea's drive and France's blockade built industries; neither proves the cost was worth it", KR)],
               "<bookmark mark='a'/> The case for building an industry on purpose rests on infant industries, spillovers "
               "and coordination. <bookmark mark='b'/> A policy passes if the industry comes to stand alone, if it repays "
               "the cost, and if the help ends. <bookmark mark='c'/> The newest studies are kinder than the old ones, with "
               "context deciding. <bookmark mark='d'/> Korea's drive and France's blockade both built industries; neither "
               "study shows the cost was worth it.")
