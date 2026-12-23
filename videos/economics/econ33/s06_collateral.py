from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ33.common import *  # noqa: F403


class Collateral(VoiceoverScene):
    def construct(self):
        card(self, 5, r"Collateral cycles", r"What happens when land is both an input and the security for loans?",
             "Chapter five. Collateral cycles.", lit={1997: r"Kiyotaki and Moore"}, scale=("household", "nation"),
             horizon=("a year", "a decade"))
        self.model()
        self.paths()

    def model(self):
        tag = published_tag(r"Kiyotaki and Moore, \ ``Credit Cycles'', \ \emph{JPE} 105(2) (1997)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "In 1997 Nobuhiro Kiyotaki and John Moore found a mechanism that needs no information problem at all, "
            "only the fact that lenders want security. <bookmark mark='a'/> Farmers are the productive users of "
            "land, but they can borrow only against it: no more than what their land will be worth next period. "
            "<bookmark mark='b'/> So they put all their net worth into the down payment on land. The land they can "
            "hold equals their net worth, divided by the part of the price they must pay themselves, the user cost. "
            "<bookmark mark='c'/> The rest of the land is held by gatherers, who use it less well; the user cost is "
            "their marginal product, and the price of land is the discounted sum of future user costs. "
            "<bookmark mark='d'/> Land is a factor of production and the collateral for the loans that pay for it. "
            "That double role is the whole story."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.bank_building(2.2), B.arrow(), D.field(4.0), buff=0.8), r"Kiyotaki and Moore, 1997: lenders only want security", E.ACCENT),
                B.Panel(B.row(D.tractor(2.4), label(r"debt $\leq$ next year's land", font_size=80, color=CREDIT), buff=0.9), r"farmers can borrow only against their land", CREDIT),
                B.Panel(MathTex(r"\text{land} = \frac{\text{net worth}}{\text{the part they pay themselves}}", font_size=104), r"so all they own goes into the down payment", HOUSE),
                B.Panel(B.row(B.named(D.tractor(2.2), r"farmers: use it well", OUTPUT, 44), B.named(D.person(1.9, color=GREY_B), r"gatherers: less well", GREY_A, 44), buff=1.8), r"the rest goes to gatherers, and they set the price", HOUSE),
                B.Panel(B.row(B.named(D.field(3.0, 3, 5), r"grows food", OUTPUT, 46), label("=", font_size=110), B.named(B.pic("lock", 1.8), r"backs the loan", CREDIT, 46), buff=1.0), r"land does two jobs: that's the whole story", HOUSE),
            ], tag=tag)
        self.clear_scene()

    def paths(self):
        K = load("km")
        t = np.array(K["t"])
        ax = plane([0, 15], [-6, 0.5], center=LEFT * 3.3 + DOWN * 0.3, x_length=5.6, y_length=4.4,
                   xticks=[0, 5, 10, 15], yticks=[-6, -4, -2, 0], xlabel=r"periods after the shock",
                   ylabel=r"farmers' land, \ \% from normal", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}",
                   font_size=14)
        ax2 = plane([0, 15], [-0.8, 0.1], center=RIGHT * 3.3 + DOWN * 0.3, x_length=5.6, y_length=4.4,
                    xticks=[0, 5, 10, 15], yticks=[-0.8, -0.6, -0.4, -0.2, 0], xlabel=r"periods after the shock",
                    ylabel=r"\% from normal", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.1f}", font_size=14)
        zero = seg(ax, 0, 0, 15, 0, GREY_C, 1.2)
        zero2 = seg(ax2, 0, 0, 15, 0, GREY_C, 1.2)
        ks = path(ax, t, K["k_static"], GREY_B, 3.0, xr=(0, 15), smooth=False)
        kd = path(ax, t, K["k"], HOUSE, 3.5, xr=(0, 15), smooth=False)
        qd = path(ax2, t, K["q"], CREDIT, 3.2, xr=(0, 15), smooth=False)
        yd = path(ax2, t, K["Y"], OUTPUT, 3.2, xr=(0, 15), smooth=False)
        direct = seg(ax2, 0, -K["direct"], 1.0, -K["direct"], CRISIS, 3.0, dashed=True)
        k1 = VGroup(label(rf"grey: \ price held fixed: \ {K['static']:.2f} $\times$ the shock", font_size=16,
                          color=GREY_B),
                    label(rf"gold: \ with the price's feedback: \ {K['dynamic']:.1f} $\times$", font_size=16,
                          color=HOUSE)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(ax, UP, buff=0.1)
        k2 = VGroup(label(rf"purple: \ the land price, \ {K['q0']:.2f}\%", font_size=16, color=CREDIT),
                    label(rf"green: \ output, \ {K['Y0']:.2f}\% \ (the shock alone: \ "
                          rf"$-{K['direct']:.2f}\%$, \ red)", font_size=16, color=OUTPUT)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06).next_to(ax2, UP, buff=0.1)
        foot = label(r"a 1\% loss for the farmers; \ at 2\%, \ this calibration has no equilibrium at all",
                     font_size=21, color=GREY_A).to_edge(DOWN, buff=0.3)
        tag = island_tag(corner=DR, font_size=13)
        with self.voiceover(
            "Now an unexpected bad harvest: the farmers' saleable output falls one percent for one period. "
            "<bookmark mark='a'/> If the price of land stayed put, farmers would have one percent less to put down, "
            f"and their landholding would fall {K['static']:.2f} percent. That is the static effect, and it is "
            "small. <bookmark mark='b'/> But the price does not stay put. With less land in farmers' hands, more "
            "goes to gatherers, the user cost falls, and so, now and for years ahead, does the price of land. "
            "Farmers hold land bought on credit, so a lower price is a capital loss on their whole holding, which "
            "cuts their net worth again. Solving for the price and the path together, the fall in the farmers' "
            f"land is {K['dynamic']:.1f} times the shock. <bookmark mark='c'/> And it lasts: with less net worth "
            "this period, farmers hold less land next period, earn less, and rebuild slowly. "
            "<bookmark mark='d'/> The price of land falls by less than one percent, but on a balance sheet "
            f"leveraged {K['leverage']:.0f} to one that is enough. <bookmark mark='e'/> Output falls "
            f"{abs(K['Y0']):.2f} percent, more than twice the direct loss, and stays low for years as land "
            "sits in the wrong hands. <bookmark mark='f'/> Make the shock two percent and, in this calibration, "
            "there is no price at which the farmers can keep any land on credit: the model breaks, as balance "
            "sheets do in a crisis."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(zero), FadeIn(tag))
            vo.wait_until("a")
            self.play(Create(ks), FadeIn(k1[0]), run_time=1.4)
            vo.wait_until("b")
            self.play(Create(kd), FadeIn(k1[1]), run_time=1.8)
            vo.wait_until("c")
            self.play(Indicate(kd, color=WHITE, scale_factor=1.0))
            vo.wait_until("d")
            self.play(FadeIn(ax2), FadeIn(zero2), Create(qd), FadeIn(k2[0]), run_time=1.5)
            vo.wait_until("e")
            self.play(Create(yd), Create(direct), FadeIn(k2[1]), run_time=1.5)
            vo.wait_until("f")
            self.play(FadeIn(foot))
        self.clear_scene()
