from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class MForm(VoiceoverScene):
    def construct(self):
        card(self, 2, "The head office as a capital market", "Where did the shape come from, and when does it pay?",
             "Chapter two. The head office as a capital market. The shape of the giant company was invented about a century "
             "ago, to solve a problem of size.", lit=("make", "dollar"))
        self.sloan()
        self.waves()
        self.stein()
        self.wedge()
        self.noise()
        self.amazon()
        self.amazon_capex()
        self.lesson_()

    def sloan(self):
        g = draw.org_chart(5, w=9.0, labels=["Chevrolet", "Pontiac", "Oldsmobile", "Buick", "Cadillac"]).move_to([0, 0.5, 0])
        note = tx("divisions run their own business; the head office sets policy, judges results and allocates capital",
                  16, GREY_A).move_to([0, -1.6, 0])
        fit(note)
        tag = estimate_tag("this series' summary, after Chandler, Strategy and Structure (1962), and Sloan, My Years with General Motors (1963)", size=12)
        beat(self,
             "<bookmark mark='a'/> In the early 1920s General Motors, a collection of car makers bought in a hurry, nearly "
             "ran out of money. Its new leaders, Pierre du Pont and Alfred Sloan, reorganized it into divisions, "
             "<bookmark mark='b'/> each with its own cars and its own price range, from Chevrolet up to Cadillac. "
             "<bookmark mark='c'/> The divisions ran their businesses. A small head office set policy, judged each "
             "division by its return on capital, and decided who got the money. The business historian Alfred Chandler called "
             "it the multidivisional form; within forty years most large American companies had copied it.",
             base=[tag], steps=[g[0], VGroup(g[1], g[2]), note])

    def waves(self):
        lines = [("1920s-50s: the multidivisional firm: related divisions, one head office", CORE),
                 ("1960s: the conglomerates: unrelated businesses bought for growth", HEAD),
                 ("1980s: raiders and buyouts break many of them up (Part 47)", LOSS),
                 ("2000s-20s: giants built around one core; and a new wave of break-ups", BET)]
        lines_beat(self,
                   "<bookmark mark='a'/> The shape then went further than anyone planned. <bookmark mark='b'/> In the 1960s "
                   "conglomerates bought businesses with nothing in common, on the theory that good managers could manage "
                   "anything. <bookmark mark='c'/> In the 1980s raiders and buyout firms, Part 47's subject, bought many of "
                   "them and sold the pieces for more than the whole. <bookmark mark='d'/> And today's giants are built around "
                   "one core business, while the last of the old industrial conglomerates take themselves apart.",
                   lines, "this series' summary of the business-history literature")

    def stein(self):
        lines = [("the head office sees inside: it can tell a good project from a bad one", GAIN),
                 ("it can move cash without the premium outsiders charge", GAIN),
                 ("but it has its own interests: size, peace among divisions", LOSS),
                 ("and it sees less than the divisions, and adds a layer of cost", LOSS)]
        lines_beat(self,
                   "<bookmark mark='a'/> When does the head office beat the market? The economist Jeremy Stein's answer: when "
                   "it knows more. It can look inside a division in a way no outside investor can. <bookmark mark='b'/> So it "
                   "can move cash where it is needed without the premium outsiders charge for not knowing. "
                   "<bookmark mark='c'/> Against that: the managers at the top have interests of their own, size and peace "
                   "among the divisions, <bookmark mark='d'/> and they know less than the divisions themselves. And the head "
                   "office itself costs money every year, whether it adds anything or not.",
                   lines, "after Stein (1997), 'Internal Capital Markets and the Competition for Corporate Resources'")

    def wedge(self):
        W = R["run"]["wedge"]
        rows = [["outside money's premium", "standing alone", "the group picks winners", "the group's advantage"]]
        for w, d in W.items():
            rows.append([f"{100 * w:.0f} points", bn(d["alone"], 1), bn(d["pick"], 1), bn(d["pick"] - d["alone"], 1)])
        t = ctable(rows, col_x=[-6.0, -2.4, 0.6, 3.8], top=1.8, row_h=0.7, size=18,
                   colors=[WHITE, RULE_COLORS["alone"], RULE_COLORS["pick"], HEAD])
        hd = tx("Value created in ten years, by the price of outside money", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> The Works shows both halves. Vary what outside money costs a business standing alone. "
             "<bookmark mark='b'/> If outsiders charge no premium, the businesses do as well alone, and the group is worth "
             "slightly less: it pays for a head office and adds nothing. <bookmark mark='c'/> The dearer outside money is, "
             "the more the group adds. So the model predicts that diversified groups should do best where capital markets "
             "are thin, where outsiders know little and lend dear, and worst where they are deep. Chapter seven goes looking "
             "for them in exactly those places.",
             base=[t[0], hd, tag], steps=[t[1], VGroup(*t[2:])])

    def noise(self):
        Rn = R["run"]
        items = [(f"misreads returns by {n:.2g} log points" if n else "the head office sees returns exactly", v,
                  RULE_COLORS["pick"] if v > Rn["value"]["alone"] else LOSS, bn(v, 1)) for n, v in Rn["noise"].items()]
        items.append(("each business standing alone", Rn["value"]["alone"], RULE_COLORS["alone"], bn(Rn["value"]["alone"], 1)))
        rows = hbars(items, max_value=60, x0=1.2, top=1.7, row=0.8, length=4.6, size=17, bar_h=0.48)
        hd = tx("Picking winners, with a head office that sees less", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: noise is a lognormal error in each business's return, as the head office sees it", size=12)
        beat(self,
             "<bookmark mark='a'/> And vary what the head office knows. With exact knowledge, picking winners made about "
             f"{Rn['noise'][0.0]:.0f} billion. <bookmark mark='b'/> As its view of each business's returns gets blurrier, the "
             f"value falls, <bookmark mark='c'/> and a head office that badly misreads its divisions makes "
             f"{Rn['noise'][1.0]:.0f} billion, <bookmark mark='d'/> less than the businesses would have made alone. The "
             "internal capital market is only worth having if it knows more than the external one.",
             base=[rows.axis, hd, tag], steps=[rows[0], VGroup(rows[1], rows[2]), rows[3], rows[4]])

    def amazon(self):
        A = R["amazon"]
        ser = {"AWS": ({float(y): v for y, v in A["opinc"]["AWS"].items()}, CORE),
               "North America": ({float(y): v for y, v in A["opinc"]["North America"].items()}, CASH),
               "International": ({float(y): v for y, v in A["opinc"]["International"].items()}, BET)}
        ch = line_chart(ser, x=(2020, 2025), y=(-10, 50), xticks=[2020, 2021, 2022, 2023, 2024, 2025], yticks=[-10, 0, 10, 20, 30, 40, 50],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{'-' if v < 0 else ''}${abs(v):.0f}bn", ylabel="Amazon's operating income by segment",
                        width=8.2, height=4.4, center=(-1.0, -0.3))
        src = source("Amazon.com, Forms 10-K for 2022 and 2025 (segment information, inline XBRL)", size=12)
        beat(self,
             "<bookmark mark='a'/> A real internal capital market: Amazon's. Its cloud business, AWS, earned "
             f"{A['opinc']['AWS'][2022]:.0f} billion dollars of operating income in 2022, <bookmark mark='b'/> while its North "
             "American segment, the shops and the rest, lost money, <bookmark mark='c'/> and so did its international "
             f"segment. The cloud paid for the shops that year. By 2025 AWS made {A['aws_share25']:.0f} per cent of the "
             f"segments' operating income on only {A['aws_rev_share25']:.0f} per cent of their sales.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def amazon_capex(self):
        A = R["amazon"]
        items = [(n, A["capex"][n][2025], {"AWS": CORE, "North America": CASH, "International": BET}[n], bn(A["capex"][n][2025], 1))
                 for n in ("AWS", "North America", "International")]
        rows = hbars(items, max_value=110, x0=0.2, top=1.3, row=1.0, length=5.6, size=19, bar_h=0.55)
        hd = tx("Amazon's additions to long-lived assets, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Amazon.com, Form 10-K for 2025 (segment expenditures for additions to long-lived assets)", size=12)
        beat(self,
             "<bookmark mark='a'/> And the money follows. In 2025 Amazon added about "
             f"{A['capex']['AWS'][2025]:.0f} billion dollars of long-lived assets to AWS, data centres and their machines, "
             f"<bookmark mark='b'/> {A['aws_capex_share25']:.0f} per cent of the total. <bookmark mark='c'/> The two "
             "shopping segments got the rest. No outside lender or shareholder voted on that split; one head office decided "
             "where the money went, because it could see where the returns were.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson_(self):
        lesson(self, "The head office as a capital market",
               [("the multidivisional firm: divisions run; the head office allocates", CORE),
                ("it beats the market when it knows more, and outside money is dear", GAIN),
                ("it loses when it knows less, or allocates for peace and size", LOSS),
                ("Amazon's cloud earned through its shops' losses, and takes most of its capital", HEAD)],
               "The head office, then, is a capital market of its own. <bookmark mark='a'/> The multidivisional firm lets divisions run their businesses while the head office "
               "allocates the money. <bookmark mark='b'/> It beats the market when it knows more and outside money is dear. "
               "<bookmark mark='c'/> It loses when it knows less, or allocates for peace and size. <bookmark mark='d'/> "
               "Amazon's cloud earned most of its profit through its shops' losses, and now takes most of its capital.")
