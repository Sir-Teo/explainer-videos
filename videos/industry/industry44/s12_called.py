from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "What did the biggest merger of its day promise, and what do we say about next year's fees?",
             "Chapter ten. Called it? The numbers America Online and Time Warner told their shareholders to expect from their "
             "merger, against what happened; and our call on next year's fees.", lit=("change",))
        self.promise()
        self.outcome()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def promise(self):
        C = R["called"]
        rows = [["the joint proxy statement, May 2000", ""],
                ["revenue in the first full year", f"over ${C['rev_proj']:.0f} billion"],
                ["EBITDA in the first full year, with synergies", f"about ${C['ebitda_proj']:.0f} billion"],
                ["of which synergies", f"about ${C['synergy']:.0f} billion"]]
        cols = [None, [GREY_A, ADV], [GREY_A, ADV], [GREY_A, UW]]
        t = table(rows, col_x=[-5.6, 1.6], top=1.6, row_h=0.9, size=19, colors=cols)
        src = source("America Online and Time Warner, joint proxy statement-prospectus (Form S-4/A, 19 May 2000)", size=12)
        beat(self,
             "In January 2000 America Online, the online service, agreed to combine with Time Warner, the film, television, "
             "cable and magazine company. The shareholders were told what to expect. <bookmark mark='a'/> A revenue base of more than "
             f"{C['rev_proj']:.0f} billion dollars in the first full year, <bookmark mark='b'/> operating earnings before "
             f"depreciation and amortisation of about {C['ebitda_proj']:.0f} billion, <bookmark mark='c'/> including about "
             "a billion of synergies: savings and new revenue from putting the two together.",
             base=[src, t[0]], steps=[t[1], t[2], t[3]])

    def outcome(self):
        C = R["called"]
        items = [("promised EBITDA, first full year", C["ebitda_proj"], ADV, bn(C["ebitda_proj"], 0)),
                 ("actual EBITDA, 2001", C["ebitda01"], STAFF, bn(C["ebitda01"], 1)),
                 ("actual EBITDA, 2002", C["ebitda02"], STAFF, bn(C["ebitda02"], 1))]
        rows = hbars(items, max_value=12, x0=0.6, top=1.6, row=0.95, length=5.4, size=18, bar_h=0.55)
        c = stat_cards([(bn(C["loss02"], 1), "AOL Time Warner's net loss, 2002", LOSS),
                        (bn(C["cum"] + C["impair"], 1), "goodwill and intangibles written off, 2002", LOSS)], y=-1.9, size=34, span=9)
        hd = tx("AOL Time Warner: promised and delivered", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("AOL Time Warner, Form 10-K for 2002", size=12)
        beat(self,
             "<bookmark mark='a'/> First, the promise. <bookmark mark='b'/> In 2001, the first full year, the combined company "
             f"reported {C['ebitda01']:.1f} billion. <bookmark mark='c'/> In 2002, {C['ebitda02']:.1f} billion. "
             f"<bookmark mark='d'/> And in 2002 it reported a net loss of {C['loss02']:.1f} billion dollars, most of it from "
             "writing down the value of what it had paid for: part when it adopted a new accounting rule for goodwill, the "
             "premium paid over a business's assets, and the rest at the year's end.",
             base=[rows.axis, hd, src], steps=list(rows) + [c])

    def verdict(self):
        C = R["called"]
        g = VGroup(tx("Scored: wrong", 24, LOSS, bold=True),
                   tx(f"operating earnings: {C['ebitda01']:.1f} and {C['ebitda02']:.1f} billion against about {C['ebitda_proj']:.0f}", 18, STAFF),
                   tx(f"the value paid for: about ${C['cum'] + C['impair']:.0f} billion written off within three years", 18, LOSS),
                   tx("the advisers' fees, mostly paid on completion, were earned in January 2001", 18, UW)).arrange(DOWN, aligned_edge=LEFT, buff=0.32
                                                                                                     ).move_to([0, 0.3, 0])
        tag = estimate_tag("our scoring", size=12)
        get("aol44.closed")
        assert C["synergy"] == 1.0 and 95 < C["cum"] + C["impair"] < 105   # 'about a billion', 'about a hundred billion'
        beat(self,
             "<bookmark mark='a'/> Scored: wrong. <bookmark mark='b'/> Operating earnings came in about a fifth below the "
             "promise in both years. <bookmark mark='c'/> And about a hundred billion dollars of the value "
             "paid for was written off within three years. <bookmark mark='d'/> The advisers' fees, most of them payable on "
             "completion, were earned when the merger closed, in January 2001. Management made the forecast; the advisers were "
             "paid on whether the deal closed, not on whether the forecast came true.",
             base=[tag], steps=[g[0], g[1], g[2], g[3]])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, UW, bold=True),
                       tx(f"Goldman Sachs's investment banking fees for 2027 will be at least ${C['target']:.0f} billion.", 20, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, UW, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        why = bullets([f"for: ${C['ib9m26']:.1f}bn in the first nine months of 2026, {100 * (C['ib9m26'] / C['ib9m25'] - 1):.0f}% more than a year before",
                       f"for: 2026 on course for about ${C['est26']:.1f}bn if the fourth quarter matches the third",
                       f"against: these fees halved from 2021's ${C['ib21']:.1f}bn in two years when rates rose",
                       "against: the firm said its backlog of fees fell in the third quarter"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on Goldman Sachs's Form 10-K for 2027: 'Investment banking fees' as reported; true if $12.0bn or more", 15,
                  GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("our call, logged in explainer/industry/calls.py", size=12)
        get("gs44.backlog")
        beat(self,
             "Our turn, written down where it can be checked. <bookmark mark='a'/> Goldman Sachs's investment banking fees for "
             f"2027 will reach at least {C['target']:.0f} billion dollars; we put the chance at a little better than even, "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it took in {C['ib9m26']:.1f} billion in the first nine "
             "months of 2026, two-fifths more than a year before, and is on course for close to thirteen billion. Against: "
             "these fees more than halved in two years the last time rates rose, and the firm reported that its backlog of future "
             "fees fell in the third quarter. <bookmark mark='c'/> Its annual report for 2027, due early in 2028, decides it.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        ib = dict(R["advice"]["ibfees"])
        ib[2026] = C["est26"]
        ch = line_chart({"Goldman Sachs: investment banking fees": (ib, UW)}, x=(2017, 2028), y=(0, 16), xticks=list(range(2017, 2029, 2)),
                        yticks=[0, 4, 8, 12, 16], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="$ billion a year (2026: three quarters reported and the fourth assumed equal to the third)", width=8.4,
                        height=4.2, center=(-1.0, -0.45))
        tgt = DashedLine(ch.ax.c2p(2017, C["target"]), ch.ax.c2p(2028, C["target"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for 2027: ${C['target']:.0f}bn", 15, STOCK, bold=True).next_to(ch.ax.c2p(2018, C["target"]), UP, buff=0.1)
        src = source("The Goldman Sachs Group, Forms 10-K and 10-Q; our call", size=12)
        assert 0.35 < C["ib9m26"] / C["ib9m25"] - 1 < 0.45 and 12.5 < C["est26"] < 13   # 'two-fifths more', 'close to thirteen'
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> The path so far, as chapter four told it: the boom of 2021, the slump when rates rose, and "
             "close to thirteen billion in 2026. "
             "<bookmark mark='b'/> The call says next year holds roughly 2026's pace, falling no more than about "
             f"{100 * (1 - C['target'] / C['est26']):.0f} per cent below it.",
             base=[ch.frame, src], steps=[VGroup(L["Goldman Sachs: investment banking fees"], Lb["Goldman Sachs: investment banking fees"]),
                                          VGroup(tgt, tl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("new listings and their first-day jumps: the fee and the pop", 18, UW),
                   tx("financing revenue: the lending to funds, and its next Archegos", 18, FIN),
                   tx("whether the machines and private lenders take more of the balance sheet", 18, MACHINE)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> New listings, their fees and their first-day jumps. "
             "<bookmark mark='b'/> Financing: the fast-growing lending to funds, and whether it has another Archegos in it. "
             "<bookmark mark='c'/> And whether the machines, and the private lenders of Part 47, take more of what the banks "
             "used to do with their balance sheets.",
             base=[tag], steps=[g[:2], g[2], g[3]])
