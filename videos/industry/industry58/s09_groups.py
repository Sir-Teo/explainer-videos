from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Groups(VoiceoverScene):
    def construct(self):
        card(self, 7, "Business groups and pyramids", "Why are the giants outside America often families' groups?",
             "Chapter seven. Business groups and pyramids. Outside America and Britain, the largest private businesses are "
             "often not single companies but groups: many listed companies, controlled by one family.", lit=("moat", "dollar"))
        self.what()
        self.why()
        self.pyramid()
        self.claims()
        self.tunnel()
        self.samsung()
        self.state()
        self.lesson_()

    def what(self):
        lines = [("Korea: the chaebol, groups of affiliates around a family", HEAD),
                 ("India: the business houses, generations old", CORE),
                 ("Japan: the keiretsu, linked by cross-holdings and a main bank", BET),
                 ("Europe: family holding companies with listed subsidiaries", GAIN)]
        lines_beat(self,
                   "<bookmark mark='a'/> In Korea they are the chaebol, dozens of affiliated companies around a founding "
                   "family. <bookmark mark='b'/> In India, the business houses, some more than a century old. "
                   "<bookmark mark='c'/> In Japan, the keiretsu, companies tied by holdings in each other and a common bank. "
                   "<bookmark mark='d'/> In much of Europe, family holding companies that control listed subsidiaries.",
                   lines, "this series' summary, after Khanna and Yafeh (2007) and Morck, Wolfenzon and Yeung (2005)")

    def why(self):
        W = R["run"]["wedge"]
        lines = [("where outside money is dear and contracts are weak", HEAD),
                 ("a group's internal market fills the gap: cash, managers, a trusted name", GAIN),
                 (f"the Works: the group's edge grows from {bn(W[0.0]['pick'] - W[0.0]['alone'], 1)} to "
                  f"{bn(W[0.1]['pick'] - W[0.1]['alone'], 1)} as outside money's premium rises", CORE),
                 ("but the same structure can serve the family at the other owners' expense", LOSS)]
        lines_beat(self,
                   "<bookmark mark='a'/> Why groups? Where outside money is expensive and contracts are hard to enforce, "
                   "<bookmark mark='b'/> a group can do inside what markets do badly outside: move cash, move managers, lend "
                   "its name to a new venture. <bookmark mark='c'/> In the Works, the group's advantage grows from less than nothing to "
                   f"about {W[0.1]['pick'] - W[0.1]['alone']:.0f} billion dollars as the premium on outside money rises. "
                   "<bookmark mark='d'/> But the same structure can serve the family at the expense of the other "
                   "shareholders, and the arithmetic of pyramids shows how.",
                   lines, "after Khanna and Palepu's 'institutional voids'; the Works")

    def pyramid(self):
        st = R["groups"]["stake"]
        g = draw.holding_chain((st, st, st), w=9.0).move_to([0, 0.4, 0])
        note = tx(f"each holder owns {100 * st:.0f}% of the next: a majority at every step", 17, GREY_A).move_to([0, -2.2, 0])
        fit(note)
        tag = estimate_tag(f"the Works (group.pyramid): each stake {100 * st:.0f}%, this series' assumption", size=12)
        beat(self,
             f"<bookmark mark='a'/> A family owns {100 * st:.0f} per cent of company A. <bookmark mark='b'/> A owns "
             f"{100 * st:.0f} per cent of B, and B the same of C. <bookmark mark='c'/> With a majority at every step, the "
             "family controls all three: it picks their boards and their managers.",
             base=[tag], steps=[VGroup(g[0]), VGroup(g[1][0], g[2][0], g[3][0]), VGroup(g[1][1:], g[2][1:], g[3][1:], note)])

    def claims(self):
        L = R["groups"]["levels"]
        rows = [["company", "the family's control", "the family's share of its profits"]]
        for k, nm in zip((1, 2, 3, 4), ("A", "B", "C", "D")):
            rows.append([nm, "control: a majority", f"{100 * L[k]['claim']:.1f}%"])
        t = ctable(rows, col_x=[-4.6, -2.2, 1.8], top=1.8, row_h=0.72, size=19, colors=[WHITE, HEAD, CORE])
        tag = estimate_tag("the Works (group.pyramid)", size=12)
        beat(self,
             "<bookmark mark='a'/> But look at what it owns. <bookmark mark='b'/> Of company A's profits, "
             f"{100 * L[1]['claim']:.0f} per cent. Of B's, {100 * L[2]['claim']:.0f}. Of C's, {100 * L[3]['claim']:.1f} per cent, "
             f"<bookmark mark='c'/> and one more step down, {100 * L[4]['claim']:.1f}. Control stays whole while the claim on "
             "profits roughly halves at every step. Economists call the "
             "gap the separation of control from cash-flow rights.",
             base=[t[0], tag], steps=[VGroup(), VGroup(t[1], t[2], t[3]), t[4]])

    def tunnel(self):
        L = R["groups"]["levels"]
        c = stat_cards([(f"{100 * L[3]['claim']:.1f} cents", "the family's share of a dollar of profit in company C", CORE),
                        (f"{100 * L[3]['gain_per_dollar_moved']:.1f} cents", "what it gains if that dollar is moved to a company it owns outright", LOSS)],
                       y=0.6, size=42, span=11.0)
        tag = estimate_tag("the Works; 'tunnelling' after Johnson, La Porta, Lopez-de-Silanes and Shleifer (2000)", size=12)
        beat(self,
             "<bookmark mark='a'/> Now the temptation. A dollar of profit left in company C is worth "
             f"{100 * L[3]['claim']:.1f} cents to the family. <bookmark mark='b'/> If C overpays, by a dollar, a firm the family "
             f"owns outright, the family gains {100 * L[3]['gain_per_dollar_moved']:.1f} cents and C's other shareholders lose "
             "the rest. That is called tunnelling, and it is why rules on dealings between related companies matter so much "
             "in group economies.",
             base=[tag], steps=list(c))

    def samsung(self):
        G = R["groups"]
        c = stat_cards([(f"KRW {G['ds']:.1f}tn", "Samsung Electronics' chip division (DS): operating profit, Q3 2026", CORE),
                        (f"KRW {G['mx']:.1f}tn", "its phones and networks division (MX): operating profit, Q3 2026", LOSS)],
                       y=0.6, size=42, span=11.0)
        src = source("Samsung Electronics, Third Quarter 2026 Results (Part 1's Register)", size=12)
        beat(self,
             "<bookmark mark='a'/> Inside a group the same cross-funding happens within companies too. Samsung Electronics, "
             "the Samsung group's flagship, earned "
             f"{G['ds']:.1f} trillion won from its chip division in the third quarter of 2026, <bookmark mark='b'/> while its "
             f"phone and network division lost {-G['mx']:.1f} trillion. Memory chips, Part 15's subject, are a cycle; for now "
             "they pay for the rest.",
             base=[src], steps=list(c))

    def state(self):
        lines = [("state holding companies: Singapore's Temasek, China's central enterprises", HEAD),
                 ("sovereign funds: the Gulf states' and Norway's", CORE),
                 ("the owner allocates capital, as Berkshire's chief does", GAIN),
                 ("but answers to a government, with aims besides returns", LOSS)]
        lines_beat(self,
                   "<bookmark mark='a'/> The largest groups of all are owned by states: holding companies like Singapore's "
                   "Temasek, China's centrally owned enterprises, <bookmark mark='b'/> and the sovereign funds of the Gulf "
                   "states and Norway. <bookmark mark='c'/> Their owners allocate capital across industries, as Berkshire's "
                   "chief executive does, <bookmark mark='d'/> but answer to a government whose aims include more than "
                   "returns: jobs, strategy, influence.",
                   lines, "this series' summary; their own reports are left for a later sweep")

    def lesson_(self):
        lesson(self, "Business groups and pyramids",
               [("groups fill gaps where capital markets and contracts are weak", GAIN),
                ("pyramids give a family control with a small share of the profits", HEAD),
                ("so the risk is tunnelling: moving profit to where the family owns more", LOSS),
                ("states run the largest groups of all, for more than profit", BET)],
               "So: <bookmark mark='a'/> business groups fill gaps where capital markets and contracts are weak. "
               "<bookmark mark='b'/> Pyramids give a family control with a small share of the profits. <bookmark mark='c'/> So "
               "the risk is tunnelling, moving profit to where the family owns more. <bookmark mark='d'/> And states run the "
               "largest groups of all, for more than profit.")
