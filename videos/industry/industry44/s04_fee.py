from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Fee(VoiceoverScene):
    def construct(self):
        card(self, 3, "The underwriting fee", "Why does selling new shares cost seven per cent, and what else does it cost?",
             "Chapter three. The underwriting fee: what a company pays the banks to sell its shares to the public for the first "
             "time.", lit=("unit", "dollar", "moat"))
        self.how()
        self.seven()
        self.big()
        self.pop()
        self.left()
        self.lesson()

    def how(self):
        co = VGroup(draw.bank_building(1.4, color=UW, sign="BANKS"), tx("the underwriters", 15, UW, bold=True)).arrange(DOWN, buff=0.15)
        firm = VGroup(Square(1.2, stroke_color=ADV, fill_color=ADV, fill_opacity=0.25), tx("the company", 15, ADV, bold=True)).arrange(DOWN, buff=0.15)
        inv = VGroup(draw.crowd(8, h=0.4, color=EQ, cols=4), tx("investors", 15, EQ, bold=True)).arrange(DOWN, buff=0.15)
        row = VGroup(firm, co, inv).arrange(RIGHT, buff=2.2).move_to([0, 0.6, 0])
        a1 = Arrow(firm.get_right(), co.get_left(), color=ADV, buff=0.2)
        a2 = Arrow(co.get_right(), inv.get_left(), color=UW, buff=0.2)
        steps_ = VGroup(tx("1. they set a price with the company, after asking big investors what they would pay", 16, WHITE),
                        tx("2. they buy all the shares at that price, less their fee, and resell them to investors", 16, WHITE),
                        tx("3. for a few weeks they support the price if it falls", 16, WHITE)
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, -2.1, 0])
        tag = estimate_tag("a simplified description", size=12)
        beat(self,
             "<bookmark mark='a'/> When a company sells shares to the public for the first time, a group of banks does it. "
             "<bookmark mark='b'/> They sound out the big investors and agree a price with the company. <bookmark mark='c'/> On "
             "the night before trading starts they buy the shares at that price, less their fee, and sell them on to the "
             "investors. <bookmark mark='d'/> For a few weeks after, they stand ready to support the price if it falls.",
             base=[tag], steps=[VGroup(firm, co, a1), VGroup(inv, a2, steps_[0]), steps_[1], steps_[2]])

    def seven(self):
        F = R["fee"]
        sv = {y: v for y, v in F["seven"].items()}
        ch = line_chart({"IPOs with a fee of exactly 7%": (sv, UW)}, x=(1980, 2026), y=(0, 100), xticks=[1980, 1990, 2000, 2010, 2020],
                        yticks=[0, 25, 50, 75, 100], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="share of American IPOs whose gross spread was exactly 7%", width=8.6, height=4.3, center=(-1.2, -0.45))
        m = marker(ch.ax, 1999, sv[1999], f"{sv[1999]:.0f}% in 1999", UW)
        src = source("Jay R. Ritter, IPO underwriting statistics through 2025 (Table 11)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "The fee is called the gross spread, and for a mid-sized listing in America it has a famous number. "
             f"<bookmark mark='a'/> In 1980 only {sv[1980]:.0f} per cent of new listings paid exactly seven per cent. By 1999 "
             f"{sv[1999]:.0f} per cent did. <bookmark mark='b'/> Since 2001, among middling listings, those raising between "
             f"thirty and a hundred and sixty million dollars, {F['mid_seven']:.0f} per cent have paid exactly seven: not six "
             "and a half, not seven and a half. Hsuan-Chi Chen and Jay Ritter, who first studied it, asked why a competitive "
             "market would settle on one price.",
             base=[ch.frame, src], steps=[VGroup(L["IPOs with a fee of exactly 7%"], Lb["IPOs with a fee of exactly 7%"]), m])

    def big(self):
        F = R["fee"]
        items = [("a mid-sized listing", 7.0, UW, "7.0%")]
        items += [(f"{n}, {y}", v, ADV, f"{v:g}%") for n, (y, v) in F["mega"].items()]
        items += [("Goldman Sachs itself, 1999", F["gs_fee"], STAFF, f"{F['gs_fee']:.1f}%")]
        rows = hbars(items, max_value=8, x0=0.6, top=2.0, row=0.75, length=5.4, size=17, bar_h=0.45)
        hd = tx("The fee as a share of the money raised", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Jay R. Ritter, IPO underwriting statistics (Tables 10 and 11); The Goldman Sachs Group, prospectus of 3 May 1999", size=12)
        beat(self,
             "<bookmark mark='a'/> Big listings pay much less, because the banks compete for them and the work does not grow "
             f"with the size. <bookmark mark='b'/> Visa paid {F['mega']['Visa'][1]:g} per cent on its listing. "
             f"<bookmark mark='c'/> General Motors, under one per cent. <bookmark mark='d'/> Facebook, about one. "
             "<bookmark mark='e'/> Uber, a little more. <bookmark mark='f'/> And Goldman Sachs, which led the world's share "
             "offerings, paid over four per cent on its own.",
             base=[rows.axis, hd, src], steps=list(rows))

    def pop(self):
        F = R["fee"]
        fd = {y: v for y, v in F["first_day"].items()}
        ch = line_chart({"average first-day return": (fd, EQ)}, x=(1980, 2026), y=(0, 75), xticks=[1980, 1990, 2000, 2010, 2020],
                        yticks=[0, 25, 50, 75], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="average rise from the offer price to the first day's close, American IPOs", width=8.6, height=4.3,
                        center=(-1.2, -0.45))
        m1 = marker(ch.ax, 1999, fd[1999], f"{fd[1999]:.0f}%, 1999", LOSS)
        m2 = marker(ch.ax, 2025, fd[2025], f"{fd[2025]:.0f}%, 2025", EQ)
        src = source("Jay R. Ritter, IPO statistics (Table 1, equally weighted means)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "There is a second, hidden cost. <bookmark mark='a'/> New shares are usually priced below what the market will pay: "
             "the price jumps on the first day. Since 1980 the average jump has usually been between five and twenty per cent. "
             "<bookmark mark='b'/> "
             f"In 1999 it was {fd[1999]:.0f} per cent. <bookmark mark='c'/> In 2025, {fd[2025]:.0f}. Why would a company "
             "accept that? A cheap first price makes the sale safe for the banks and pleases the buyers. But a company that sells "
             "shares for less than they will fetch the next morning has given the difference to the investors the banks chose.",
             base=[ch.frame, src], steps=[VGroup(L["average first-day return"], Lb["average first-day return"]), m1, m2])

    def left(self):
        F = R["fee"]
        pv = F["pop_vs_fee"]
        assert 4.5 < pv[2021][0] / pv[2021][1] < 5 and pv[2025][0] / pv[2025][1] > 3   # 'nearly five times', 'several times'
        items = []
        for y in (1999, 2021, 2025):
            items.append((f"{y}: left on the table", pv[y][0], EQ, bn(pv[y][0], 1)))
            items.append((f"{y}: fees", pv[y][1], UW, bn(pv[y][1], 1)))
        rows = hbars(items, max_value=40, x0=0.6, top=2.0, row=0.7, length=5.4, size=16, bar_h=0.42)
        hd = tx("What American IPOs cost their issuers, $ billion", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Jay R. Ritter, IPO statistics (Tables 1 and 11); fees are our estimate: each year's proceeds-weighted spread times its proceeds",
                     size=12)
        beat(self,
             f"<bookmark mark='a'/> Add it up. In 1999 the first-day jumps handed investors {pv[1999][0]:.0f} billion dollars "
             f"<bookmark mark='b'/> that the companies could have raised, about ten times what they paid in fees. "
             f"<bookmark mark='c'/> In 2021, <bookmark mark='d'/> nearly five times. <bookmark mark='e'/> In 2025, {pv[2025][0]:.0f} billion, <bookmark mark='f'/> several times "
             f"the fees again. Since 1980 the money left on the table has come to about {F['total_left']:.0f} billion dollars. "
             "The underpricing usually costs a company more than the fee.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("a mid-sized listing pays the banks seven per cent", UW),
                 ("big ones pay one to three, because banks compete for them", ADV),
                 ("the first-day jump usually costs the company more than the fee", EQ),
                 ("and it goes to the investors the banks chose", STAFF)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "What does a listing really cost? <bookmark mark='a'/> A mid-sized one pays the banks seven per cent. "
             "<bookmark mark='b'/> Big ones pay one to three, because the banks compete hard for them. <bookmark mark='c'/> The "
             "first-day jump usually costs the company more than the fee. <bookmark mark='d'/> And that money goes to the "
             "investors the banks chose to sell to.",
             base=[head("The underwriting fee"), tag], steps=list(g))
