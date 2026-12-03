from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Prices(VoiceoverScene):
    def construct(self):
        card(self, 4, "The price list nobody pays", "Why does a hospital bill say one number and the insurer pay another?",
             "Chapter four. The price list nobody pays: charges, negotiated prices and what things actually cost.", lit=("dollar", "unit"))
        self.bill()
        self.hca()
        self.uncomp()
        self.study()
        self.lesson()

    def bill(self):
        b = draw.hospital_bill(3.6).move_to([-3.4, 0.0, 0])
        lines = VGroup(tx("the chargemaster: a list price for everything", 18, OUT, bold=True),
                       tx("each insurer negotiates its own discount from it", 18, PRIVATE, bold=True),
                       tx("Medicare and Medicaid ignore it and set their own prices", 18, MEDICARE, bold=True),
                       tx("the uninsured are billed from it, often with a discount", 18, OOP, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([2.6, 0.2, 0])
        for l_ in lines:
            if l_.width > 7.2:
                l_.scale_to_fit_width(7.2)
        tag = estimate_tag("this series' explanation; the bill is illustrative", size=12)
        beat(self,
             "<bookmark mark='a'/> A hospital bill lists charges: so much for the room, the pharmacy, the scan. They come from the "
             "hospital's own price list, the chargemaster. <bookmark mark='b'/> But almost nobody pays them. Each private insurer "
             "negotiates its own discount. <bookmark mark='c'/> Medicare and Medicaid set their own prices and ignore the list. "
             "<bookmark mark='d'/> The list is mostly a starting point for bargaining, and the basis of the bill for the few who have no "
             "insurer to bargain for them, often with a discount.",
             base=[b, tag], steps=list(lines))

    def hca(self):
        P_ = R["prices"]
        items = [("HCA's charges, at list prices", P_["charges"], OUT, f"about {bn(P_['charges'], 0)}"),
                 ("its revenue: what it was paid", P_["rev"], IN, bn(P_["rev"], 1)),
                 ("its costs of patient care", P_["care_costs"], STAFF, bn(P_["care_costs"], 1))]
        rows = hbars(items, max_value=700, x0=0.6, top=1.3, row=1.0, length=5.4, size=17, bar_h=0.55)
        hd = tx("HCA Healthcare, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"costs were {P_['ctc']:.1f}% of charges: the list is about ten times what care costs", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("HCA Healthcare, Form 10-K for 2025; charges are this series' arithmetic (costs over the cost-to-charges ratio)", size=12)
        beat(self,
             f"How far apart are they? HCA reports that its patient care costs were {P_['ctc']:.1f} per cent of its gross charges in "
             f"2025. <bookmark mark='a'/> So its charges at list prices came to about {P_['charges']:,.0f} billion dollars. "
             f"<bookmark mark='b'/> It was paid {P_['rev']:.1f} billion, about {P_['collected']:.0f} per cent of the list. "
             f"<bookmark mark='c'/> And its care cost {P_['care_costs']:.1f} billion. The list price is about ten times the cost, and "
             "about nine times what anyone pays.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def uncomp(self):
        P_ = R["prices"]
        items = [("uncompensated care, at charges", P_["uncomp"], OUT, bn(P_["uncomp"], 1)),
                 ("the same care, at cost", P_["uncomp_cost"], STAFF, bn(P_["uncomp_cost"], 1))]
        rows = hbars(items, max_value=55, x0=0.8, top=1.0, row=1.2, length=5.0, size=18, bar_h=0.6)
        hd = tx("Care HCA was not paid for, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("which number a hospital quotes depends on what it wants to show", 18, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("HCA Healthcare, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The list matters most when nobody pays. HCA counts {P_['uncomp']:.1f} billion dollars of "
             "uncompensated care in 2025, charity and unpaid bills valued at list prices. <bookmark mark='b'/> At cost, it says, that "
             f"care was worth {P_['uncomp_cost']:.1f} billion. Both numbers are honest; they answer different questions.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def study(self):
        P_ = R["prices"]
        lines = VGroup(tx(f"spending per privately insured person differs {P_['three']:.0f}-fold across American regions", 18, PRIVATE, bold=True),
                       tx(f"half of that comes from prices, not from how much care is used", 18, OUT, bold=True),
                       tx(f"its correlation with Medicare's spending: {P_['corr']}", 18, MEDICARE, bold=True),
                       tx(f"about a fifth of the price variation of one MRI scan lies within a single hospital", 18, STAFF, bold=True),
                       tx(f"monopoly hospitals charge {P_['monopoly']:.0f}% more than hospitals with four or more rivals", 18, STOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.1, 0])
        for l_ in lines:
            if l_.width > 12.6:
                l_.scale_to_fit_width(12.6)
        src = source("Cooper, Craig, Gaynor and Van Reenen, The Price Ain't Right? (QJE, 2019): claims for 28% of employer-insured Americans", size=12)
        beat(self,
             "What do private insurers actually pay? A study of the insurance claims of more than a quarter of Americans with "
             "employer coverage found: <bookmark mark='a'/> spending per privately insured person differs threefold between regions; "
             "<bookmark mark='b'/> half of that difference is in the prices, not the amount of care; <bookmark mark='c'/> and it is "
             "almost unrelated to Medicare's spending in the same places, where prices are set by rule. <bookmark mark='d'/> Even for "
             "a simple MRI scan, a fifth of the variation in price is inside a single hospital, from one insurer to the next. "
             "<bookmark mark='e'/> And hospitals with no rival nearby charge twelve per cent more.",
             base=[src], steps=list(lines))

    def lesson(self):
        lines = [("the chargemaster is a list price almost nobody pays", OUT),
                 ("at HCA, charges were about ten times the cost of care", STOCK),
                 ("private prices vary by insurer, hospital and town", PRIVATE),
                 ("so nobody, including the hospital, has one price for a stay", PATIENT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> the chargemaster is a list price almost nobody pays. <bookmark mark='b'/> At HCA, charges were "
             "about ten times the cost of care. <bookmark mark='c'/> Private prices vary by insurer, by hospital and by town. "
             "<bookmark mark='d'/> So there is no single price for a hospital stay, even inside the hospital: there are as many prices "
             "as there are payers.",
             base=[head("The price list nobody pays"), tag], steps=list(g))
