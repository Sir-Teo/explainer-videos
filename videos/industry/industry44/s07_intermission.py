from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.capital()
        self.dealers()
        self.jobs()

    def capital(self):
        T = R["traffic"]
        st = {k: v for k, v in T["stocks"].items()}
        bd = {k: v for k, v in T["bonds"].items()}
        ch = line_chart({"shares of American companies, at market value": (st, EQ), "their bonds outstanding": (bd, FICC)},
                        x=(1980, 2027), y=(0, 90), xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 20, 40, 60, 80],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}tn",
                        ylabel="nonfinancial corporations, $ trillion (not adjusted for inflation)", width=8.6, height=4.3, center=(-1.2, -0.45))
        hd = tx("Intermission: markets in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Federal Reserve, Financial Accounts of the United States (Z.1), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        s0, s1, b0, b1 = st[min(st)], st[max(st)], bd[min(bd)], bd[max(bd)]
        assert 0.8 < s0 < 1.2 and b0 < 0.5   # 'about a trillion', 'under half a trillion'
        beat(self,
             "An intermission, with the Federal Reserve's accounts of what American companies owe and are worth. "
             f"<bookmark mark='a'/> In 1980 the shares of American businesses were worth about a trillion dollars; now, about "
             f"{s1:.0f} trillion. <bookmark mark='b'/> Their bonds grew from under half a trillion to about {b1:.0f} trillion. "
             "Every one of those shares and bonds was sold to investors by underwriters at least once, and most of the trading "
             "in them passes through a dealer.",
             base=[ch.frame, hd, src], steps=[VGroup(L[k], Lb[k]) for k in ("shares of American companies, at market value",
                                                                            "their bonds outstanding")])

    def dealers(self):
        T = R["traffic"]
        d = {k: v for k, v in T["dealers"].items()}
        ch = line_chart({"brokers and dealers": (d, FICC)}, x=(1980, 2027), y=(0, 8),
                        xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 2, 4, 6, 8], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}tn",
                        ylabel="securities brokers and dealers: total financial assets, $ trillion, quarterly", width=8.6, height=4.3, center=(-1.2, -0.45))
        pre = max((v, k) for k, v in d.items() if k < 2009)
        low = min((v, k) for k, v in d.items() if 2008.5 <= k <= 2012)
        back = min(k for k, v in d.items() if k > low[1] and v >= pre[0])
        m1 = marker(ch.ax, pre[1], pre[0], f"${pre[0]:.1f}tn, {int(pre[1])}", LOSS)
        m2 = marker(ch.ax, low[1], low[0], f"${low[0]:.1f}tn", STAFF, side=DOWN)
        src = source("Federal Reserve, Financial Accounts of the United States (Z.1), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> The dealers' own balance sheets grew to about {pre[0]:.1f} trillion dollars before the crisis "
             "of 2008, <bookmark mark='b'/> shrank by more than a third, and did not pass their "
             f"old peak until {int(back)}. Now they hold about {d[max(d)]:.0f} trillion.",
             base=[ch.frame, src], steps=[VGroup(L["brokers and dealers"],
                                                Lb["brokers and dealers"], m1), m2])

    def jobs(self):
        T = R["traffic"]
        j = T["jobs"]
        crowd = draw.crowd(30, h=0.42, color=STAFF, cols=10).move_to([-3.2, -0.1, 0])
        c = stat_cards([(f"{j[min(j)]:.0f}k", "Americans working in securities and investment firms, 1990", STAFF),
                        (f"{j[max(j)]:,.0f}k", "the latest month", STAFF)], y=0.4, size=44, span=6.5)
        c.shift(RIGHT * 2.9)
        src = source("BLS, all employees: securities, commodity contracts, and other financial investments (CES5552300001), via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> About {j[min(j)]:.0f} thousand Americans worked for securities firms, fund managers and "
             f"brokers in 1990. <bookmark mark='b'/> About {j[max(j)] / 1000:.1f} million do now. The count takes in not only "
             "the investment banks and brokers but the firms that manage and advise on other people's savings, the subject of "
             "Part 46.",
             base=[crowd, src], steps=list(c))
