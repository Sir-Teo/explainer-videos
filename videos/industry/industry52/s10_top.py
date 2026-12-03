from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Top(VoiceoverScene):
    def construct(self):
        card(self, 8, "Research, hospitals and the top", "Why don't the best universities grow?",
             "Chapter eight. Research, hospitals, and why the most famous universities stay small.", lit=("moat",))
        self.research()
        self.hospitals()
        self.expand()
        self.scarcity()
        self.lesson()

    def research(self):
        A = R["accounts"]
        items = [("public universities: research spending", A["pub_exp"]["research"], RESEARCH, bn(A["pub_exp"]["research"], 0)),
                 ("private non-profits: research spending", A["pnp_exp"]["research"], RESEARCH, bn(A["pnp_exp"]["research"], 0)),
                 ("federal grants and contracts to public universities", A["pub_rev"]["fed_grants"], FED, bn(A["pub_rev"]["fed_grants"], 0))]
        rows = hbars(items, max_value=55, x0=1.6, top=1.3, row=0.95, length=4.4, size=16, bar_h=0.5)
        hd = tx("Research, 2021-22", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("NCES, Digest of Education Statistics 2023, Tables 333.10, 334.10 and 334.30", size=12)
        beat(self,
             f"<bookmark mark='a'/> Universities are also America's laboratories. Public universities spent {A['pub_exp']['research']:.0f} "
             f"billion dollars on research in 2021-22, <bookmark mark='b'/> private ones {A['pnp_exp']['research']:.0f} billion, "
             f"<bookmark mark='c'/> paid largely by federal grants: {A['pub_rev']['fed_grants']:.0f} billion to public universities "
             "alone. In this series' reading, research is what the rankings and the best faculty reward, and part of each grant pays "
             "for the buildings and administration around it.",
             base=[rows.axis, hd, src], steps=list(rows))

    def hospitals(self):
        A = R["accounts"]
        c = stat_cards([(bn(A["pub_rev"]["hospital"], 0), "public universities' hospital revenue", HOSP),
                        (bn(A["pnp_rev"]["hospital"], 0), "private non-profits' hospital revenue", HOSP),
                        (f"{100 * (A['pub_rev']['hospital'] + A['pnp_rev']['hospital']) / (A['pub_rev']['total'] + A['pnp_rev']['total']):.0f}%",
                         "of all their revenue", STOCK)], y=0.4, size=36, span=12.4)
        src = source("NCES, Digest of Education Statistics 2023, Tables 333.10 and 333.40; this series' share", size=12)
        beat(self,
             f"<bookmark mark='a'/> And many run hospitals, the business of Part 50: {A['pub_rev']['hospital']:.0f} billion dollars of "
             f"revenue at public universities <bookmark mark='b'/> and {A['pnp_rev']['hospital']:.0f} billion at private ones, "
             f"<bookmark mark='c'/> about a sixth of everything they took in.",
             base=[src], steps=list(c))

    def expand(self):
        U = R["run"]
        a, b = U["schemes"]["list, need and merit aid"], U["big"]
        rows = [["the Works' college", f"{U['seats']:,} places", "1,500 places"],
                ["revenue", f"${a['revenue'] / 1e6:.1f}m", f"${b['revenue'] / 1e6:.1f}m"],
                ["the class's average ability", f"{a['ability']:.2f}", f"{b['ability']:.2f}"],
                ["lower-income students", f"{100 * a['poor_share']:.0f}%", f"{100 * b['poor_share']:.0f}%"]]
        t = table(rows, col_x=[-5.0, 0.4, 3.2], top=1.4, row_h=0.8, size=19,
                  colors=[None, [WHITE, COLLEGE, IN], [WHITE, STUDENT, OUT], [WHITE, AID, AID]])
        tag = estimate_tag("the Works: the same list price and aid, half as many places again", size=12)
        beat(self,
             "<bookmark mark='a'/> So why don't the most famous universities grow? Go back to the Works. Add five hundred places to "
             f"the college. <bookmark mark='b'/> Revenue rises, from {a['revenue'] / 1e6:.0f} to {b['revenue'] / 1e6:.0f} million "
             f"dollars. <bookmark mark='c'/> But the class's average ability falls from {a['ability']:.2f} to {b['ability']:.2f}, and "
             "the rankings, which measure the class, punish it.",
             base=[t[0], tag], steps=[VGroup(), t[1], VGroup(t[2], t[3])])

    def scarcity(self):
        g = VGroup(tx("what a famous university sells is partly its scarcity", 22, COLLEGE, bold=True),
                   tx("its graduates' peers, its alumni network, a signal to employers", 18, WHITE),
                   tx("grow too fast and each of these is worth less", 18, OUT),
                   tx("so the queue lengthens, and the price of a place in it rises", 18, STOCK)).arrange(DOWN, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> In this series' reading, what a famous university sells is partly its scarcity: "
             "<bookmark mark='b'/> the classmates, the alumni, the signal a degree sends to an employer. <bookmark mark='c'/> Grow too "
             "fast and each is worth less. <bookmark mark='d'/> So the queue gets longer, and the price of a place in it rises.",
             base=[tag], steps=list(g))

    def lesson(self):
        lines = [("universities are laboratories, paid largely by federal grants", RESEARCH),
                 ("and hospital operators: a sixth of their revenue", HOSP),
                 ("the top sells scarcity, so it does not expand", COLLEGE),
                 ("a degree from it is a place in a queue", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> universities are laboratories, paid largely by federal grants, <bookmark mark='b'/> and hospital "
             "operators, a sixth of their revenue. <bookmark mark='c'/> The top sells scarcity, so it does not expand, "
             "<bookmark mark='d'/> and a degree from it is a place in a queue.",
             base=[head("Research, hospitals and the top"), tag], steps=list(g))
