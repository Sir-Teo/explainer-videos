from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("teaching's productivity barely grows, so its price rises with wages", STUDENT),
                 ("colleges spend what they raise, more and more around teaching", MARKET),
                 ("a high list price with aid charges each family what it can pay", AID),
                 ("when states pay less, students borrow more", LOAN),
                 ("and the best sell scarcity: a place in a queue", COLLEGE)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "Back to the student arriving in the autumn of 1963, for whom a degree was cheap. So why does the price of a degree rise faster than almost anything else? <bookmark mark='a'/> Because teaching's "
             "productivity barely grows, so its price rises with wages. <bookmark mark='b'/> Because colleges spend what they raise, "
             "more and more of it around teaching. <bookmark mark='c'/> Because a high list price with aid lets a college charge each "
             "family close to what it can pay. <bookmark mark='d'/> Because when states paid less, students borrowed more. "
             "<bookmark mark='e'/> And because the best colleges sell scarcity: a place in a queue that grows longer every year.",
             base=[head("A place in a queue")], steps=list(g))

    def numbers(self):
        H, A, L, C = R["hook"], R["accounts"]["pub_exp"], R["listnet"], R["called"]
        W = R["whopays"]
        c1 = stat_cards([(f"${H['pub64']:.0f} to ${H['pub24']:,.0f}", "public tuition, 1963-64 to 2023-24", COLLEGE),
                         (f"{100 * A['instruction'] / A['total']:.0f}%", "of public colleges' spending is teaching", STUDENT),
                         (f"{L['np_share']:.0f}%", "of new private students get a discount", AID)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"${W['loans'][max(W['loans'])]:.2f}tn", "student loans owed", LOAN),
                         (f"{C['act22']:.1f}m vs {C['proj22']:.1f}m", "students in 2022: actual against projected", OUT)],
                        y=-1.3, size=30, span=9.6)
        src = source("NCES Digest Tables 330.10, 331.20, 334.10, 303.10; Federal Reserve via FRED (SLOAS); NCES Projections to 2022", size=12)
        beat(self,
             "What to carry away. <bookmark mark='a'/> After inflation, public tuition is several times what our student paid "
             "in 1963. <bookmark mark='b'/> Teaching is only about a quarter of what public colleges spend. "
             "<bookmark mark='c'/> Most new students at private colleges get a discount from the college itself. "
             f"<bookmark mark='d'/> Americans owe about {W['loans'][max(W['loans'])]:.1f} trillion dollars in student loans. "
             "<bookmark mark='e'/> And the official forecast expected millions more students than came.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.schoolhouse(2.4).move_to([-4.2, 0.3, 0])
        b = draw.mortarboard(2.2).move_to([0, 0.4, 0])
        c = draw.diploma(2.4).move_to([4.2, 0.3, 0])
        nxt = tx("Next: Part 53, Professional Services", 26, STOCK, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("Now an industry that sells nothing but people's time. Every year, in a London law firm, the partners find out "
                            "what their year was worth: hundreds of millions of pounds, shared among a few hundred people, by a firm that "
                            "owns no factory and whose every asset can walk out of the door tonight. How does it do it? Next time: law, "
                            "accounting and consulting, the professional services."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
