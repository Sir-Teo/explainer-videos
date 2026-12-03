from __future__ import annotations

from explainer.industry.works import transition as tr
from videos.industry.industry57.common import *  # noqa: F403


class Why(VoiceoverScene):
    def construct(self):
        card(self, 4, "Why chokepoints form", "If concentration is dangerous, why does it keep happening?",
             "Chapter four. Why chokepoints form. Nobody plans a chokepoint. They grow out of the same forces earlier parts "
             "met in almost every industry: scale, learning, clusters, and the cost of keeping a spare.", lit=("moat", "cost"))
        self.learning()
        self.cluster()
        self.wages()
        self.spare()
        self.lesson_()

    def learning(self):
        leader = tr.Tech("leader", cost=100.0, target=0.0, cumulative=100.0, rate=0.2)
        ratio = leader.cost_at(1.0) / leader.cost_at(100.0)
        items = [("the leader, 100 units made", 100.0, SAFE, "cost 100"),
                 ("a newcomer, 1 unit made", 100.0 * ratio, SHOCK, f"cost {100 * ratio:.0f}")]
        rows = hbars(items, max_value=500, x0=0.4, top=1.2, row=1.1, length=5.4, size=18, bar_h=0.6)
        hd = tx("Two makers on the same learning curve (20% a doubling)", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works' learning curve from Part 56 (transition.Tech)", size=12)
        beat(self,
             "<bookmark mark='a'/> Start with learning, Part 56's subject. If a product gets twenty per cent cheaper with each "
             "doubling of output, the firm that has made the most is cheapest. <bookmark mark='b'/> A newcomer that has made a "
             f"hundredth as much faces costs about {ratio:.1f} times the leader's. Every buyer, choosing the cheapest, gives the "
             "leader more volume, and the leader's lead grows. Nobody chose a single supplier; each buyer chose the cheapest.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def cluster(self):
        lines = VGroup(tx("scale: one large plant is cheaper than three small ones", 19, NODE, bold=True),
                       tx("learning: the leader's costs keep falling faster", 19, SAFE, bold=True),
                       tx("clusters: suppliers, skills and customers gather in one place", 19, STOCK, bold=True),
                       tx("policy: a state that subsidizes a stage can win all of it", 19, SHOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0.4, 0.2, 0])
        for m in lines:
            fit(m, 11)
        tag = estimate_tag("this series' reading, after Parts 4, 5, 15 and 56", size=12)
        beat(self,
             "<bookmark mark='a'/> Scale: one large plant is cheaper than three small ones, Part 4's lesson. "
             "<bookmark mark='b'/> Learning: the leader keeps getting cheaper. <bookmark mark='c'/> Clusters: suppliers, "
             "engineers and customers gather where the industry already is, as chips did in Taiwan. <bookmark mark='d'/> And "
             "policy: a government that subsidizes one stage, as China did solar, can end up holding nearly all of it.",
             base=[tag], steps=list(lines))

    def wages(self):
        w = get("fda57.wage_cn")
        items = [("a Western ingredient maker", 100.0, NODE, "100"),
                 ("an Indian one", 10.0, STOCK, "10"),
                 ("a Chinese one", w, SHOCK, f"{w:.0f}")]
        rows = hbars(items, max_value=110, x0=0.4, top=1.4, row=0.95, length=5.4, size=18, bar_h=0.55)
        hd = tx("Average wages in drug-ingredient plants, index", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("FDA testimony to Congress, 30 October 2019, citing a wage index for ingredient makers", size=12)
        beat(self,
             "<bookmark mark='a'/> Cost drives it too. The FDA's 2019 testimony on medicines cited an index of what ingredient "
             "makers pay: if a Western plant's average wage is a hundred, <bookmark mark='b'/> an Indian plant's is about ten, "
             f"<bookmark mark='c'/> and a Chinese plant's about {w:.0f}. Off-patent medicines, the generics, sell on price, as "
             "Part 20 showed, so their makers buy ingredients wherever they are cheapest to make. That is how a country with no "
             "special advantage but cost came to hold a stage of the medicine chain.",
             base=[rows.axis, hd, src], steps=list(rows))

    def spare(self):
        F = R["firms"]["res"]
        c = stat_cards([(bn(F["cost"]), "a second source, a year, in the Works", STOCK),
                        (bn(F["private"], 1), "what it saves the buyer, on average, a year", SHOCK),
                        (bn(F["social"], 1), "what it saves everyone downstream", SAFE)], y=0.6, size=40, span=12.0)
        tag = estimate_tag("the Works (world.resilience): this series' assumptions; chapter nine returns to them", size=12)
        beat(self,
             "<bookmark mark='a'/> Last, the spare. A second source costs money every year, and pays off only in the rare year "
             f"when the first fails. In the Works it costs a buyer {F['cost']:.0f} billion dollars a year. <bookmark mark='b'/> On "
             f"average it saves that buyer about {F['private']:.1f} billion a year, so the buyer does without. "
             f"<bookmark mark='c'/> But it would save everyone downstream about {F['social']:.0f} billion. The buyer pays for "
             "the spare; the car makers further down would collect most of the benefit. Chapter nine comes back to this.",
             base=[tag], steps=list(c))

    def lesson_(self):
        lesson(self, "Why chokepoints form",
               [("each buyer picks the cheapest supplier", NODE),
                ("scale and learning make the biggest the cheapest", SAFE),
                ("clusters and subsidies pull a stage into one place", STOCK),
                ("and the spare pays off for others more than for the buyer", SHOCK)],
               "Put the forces together. <bookmark mark='a'/> Each buyer picks the cheapest supplier. <bookmark mark='b'/> "
               "Scale and learning make the biggest supplier the cheapest. <bookmark mark='c'/> Clusters and subsidies pull a "
               "stage into one place. <bookmark mark='d'/> And the spare that would protect everyone pays off for others more "
               "than for the buyer. No one decision is foolish; the chokepoint is what they add up to.")
