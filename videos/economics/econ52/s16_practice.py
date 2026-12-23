from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ52.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ distributions at the central bank", r"Who uses these models, \ and for what?",
             "Chapter fourteen. In practice: distributions at the central bank.",
             lit={1998: r"Krusell and Smith", 2019: r"the Fed's DFA"}, scale=("household", "nation"),
             horizon=("a decade",))
        self.people()
        self.incidence()
        self.called()

    def people(self):
        def hist(hs=(0.7, 1.7, 2.2, 1.7, 1.15, 0.75, 0.5, 0.32, 0.2), c=None):
            # a distribution of households, few of them rich
            return VGroup(*[Rectangle(width=0.32, height=h, stroke_width=0, fill_color=c or DIST, fill_opacity=0.95) for h in hs]).arrange(RIGHT, buff=0.05, aligned_edge=DOWN)
        with self.voiceover(
            "Where is this used? <bookmark mark='a'/> First in measurement. Since 2019 the Federal Reserve has "
            "published distributional financial accounts, which split the nation's balance sheet by wealth, income, "
            "age and education, quarter by quarter back to 1989: the data of chapter six and of the intermission. "
            "<bookmark mark='b'/> Central bank researchers now build HANK models alongside the older "
            "representative-agent ones, <bookmark mark='c'/> often with the open-source sequence-space Jacobian "
            "toolkit. <bookmark mark='d'/> The questions they answer are distributional ones: who gains from a rate "
            "cut, who spends a stimulus cheque, who pays for an inflation. <bookmark mark='e'/> And for firms, the "
            "Census Bureau's Business Dynamics Statistics count entry and exit by firm age and size, the facts "
            "Hopenhayn's industry is fitted to."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.briefcase(2.4), hist(), buff=1.1), r"where is this used?", E.ACCENT),
                B.Panel(B.row(B.table_(3.2, 2.2), hist((0.2, 0.3, 0.45, 0.8, 2.3)), buff=1.0), r"the Fed splits the nation's balance sheet, back to 1989 (schematic)", DATA),
                B.Panel(B.row(D.bank_building(2.4), B.people(8, MANY, 0.9, 4), D.person(2.0, color=REP), buff=0.8), r"central banks build HANK beside the older models", CONTROL),
                B.Panel(B.row(D.laptop(2.8), B.pic("repeat", 1.7), buff=1.0), r"often with an open toolkit", THEORY),
                B.Panel(B.row(*[B.named(m, t, c, 42) for m, t, c in ((B.say_(r"\%\,$\downarrow$", GAIN, 110), r"who gains?", GAIN), (D.note_bill(1.9), r"who spends?", MANY), (D.price_tag("$", 1.7), r"who pays?", LOSS))], buff=1.6), r"rate cuts, cheques, inflation", E.ACCENT),
                B.Panel(B.row(D.factory(1.2), D.factory(1.7), D.factory(2.4), B.crossed(D.factory(1.5)), buff=0.6, edge=DOWN), r"and the Census counts firms that enter, grow and die", FIRM),
            ])
        self.clear_scene()

    def incidence(self):
        P = load("playit")
        rows = P["rows"]
        chain = flow_chain([(r"a policy", DIRECT), (r"paths of rates, \ wages, \ taxes", INDIRECT),
                            (r"every household's rule", MANY), (r"the change in spending, \ by group", DIST)],
                           box_w=2.6, box_h=1.1, font_size=19, buff=0.5,
                           pics=["capitol", "stream", "family", "bars_two"]).move_to(UP * 1.6)
        ax = plane([-0.5, 4.5], [0, 1.4], center=DOWN * 1.6 + LEFT * 1.2, x_length=7.6, y_length=2.6, xticks=[],
                   yticks=[0, 0.6, 1.2], ylabel=r"\%", yfmt=lambda v: f"{v:.1f}", font_size=13)
        bars = VGroup()
        for i, r in enumerate(rows):
            p0, p1 = ax.ax.c2p(i - 0.3, 0), ax.ax.c2p(i + 0.3, r["total"])
            bars.add(Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], stroke_width=0, fill_color=FIFTHS[i],
                               fill_opacity=0.85).move_to((p0 + p1) / 2))
        names = VGroup(*[label(t, font_size=15, color=FIFTHS[i]).next_to(ax.ax.c2p(i, 0), DOWN, buff=0.15)
                         for i, t in enumerate((r"poorest", r"second", r"middle", r"fourth", r"richest"))])
        side = label(r"the Play it, \\ as a central bank \\ would report it", font_size=19, color=E.ACCENT).next_to(
            ax, RIGHT, buff=0.6)
        with self.voiceover(
            "A distributional analysis has a fixed shape. <bookmark mark='a'/> Take a policy; <bookmark mark='b'/> "
            "work out the paths of interest rates, wages and taxes it produces in equilibrium; <bookmark mark='c'/> "
            "feed those paths to every household's rule; <bookmark mark='d'/> and add up the changes by group. "
            "<bookmark mark='e'/> The Play it of chapter five was exactly this, for a rate cut, by fifth of wealth. "
            "The answers depend on the model's liquidity and its fiscal rule, so a careful analysis reports them "
            "beside its assumptions."
        ) as vo:
            for k, mk in enumerate("abcd"):
                vo.wait_until(mk)
                an = [FadeIn(chain.boxes[k], shift=UP * 0.1)]
                if k > 0:
                    an.append(Create(chain.arrows[k - 1]))
                self.play(*an)
            vo.wait_until("e")
            self.play(FadeIn(ax), FadeIn(names), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2),
                      FadeIn(side), run_time=2.0)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["krusell_smith_1998"]
        K = load("ks")
        Hk = load("hank")
        row = next(r for r in Hk["rows"] if r["liquid"] == Hk["island"])
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=17, tall=3.5)
        cc.move_to(UP * 1.2)
        nums = VGroup(
            label(rf"capital, \ chapter seven: \ $R^2$ = {K['r2'][1]:.6f}", font_size=21, color=RULE),
            label(rf"spending after a rate cut, \ chapter nine: \ {100 * (1 - row['share_impact']):.0f}\% through "
                  r"incomes, \ which a single household cannot have", font_size=21, color=INDIRECT),
        ).arrange(DOWN, buff=0.35).next_to(cc, DOWN, buff=0.6)
        tag = published_tag(r"Krusell and Smith (1998); \ Kaplan, \ Moll and Violante (2018)", corner=DR,
                            font_size=12)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> In October 1998 Per Krusell and Anthony Smith wrote that in their "
            "economy the macroeconomic aggregates could be almost perfectly described using only the mean of the "
            "wealth distribution. <bookmark mark='b'/> For capital, it has held up, in their economy and many "
            "others; chapter seven reproduced it. <bookmark mark='c'/> But it was read, for twenty years, as "
            "permission to ignore the distribution altogether. Where many households have little liquid wealth, "
            "spending and the transmission of policy depend on who holds what, as chapters five and nine showed. "
            "<bookmark mark='d'/> The verdict: partly right. Right about capital, and right about the economy they "
            "studied; not a licence to forget the households who do the spending."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1][0]), FadeIn(cc.left), FadeIn(tag))
            vo.wait_until("a")
            self.play(Indicate(cc.left, color=WHITE, scale_factor=1.02))
            vo.wait_until("b")
            self.play(FadeIn(nums[0]))
            vo.wait_until("c")
            self.play(FadeIn(cc.right), FadeIn(nums[1]))
            vo.wait_until("d")
            self.play(FadeIn(cc.stamp, scale=1.3))
        self.clear_scene()
