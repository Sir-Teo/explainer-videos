from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ43.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ merger review", r"Who decides whether a merger may go ahead, and how?",
             "Chapter fourteen. In practice: merger review.", lit={2008: r"MillerCoors", 2023: r"Merger Guidelines"},
             scale=("firm", "market"), horizon=("a year",))
        self.screens()
        self.upp()
        self.called()
        self.who()

    def screens(self):
        Mg = tables.MERGER_2023.data
        G = load("playit")
        M = load("merger")
        tag = published_tag(tables.MERGER_2023.tag, corner=DR, font_size=11)
        with self.voiceover(
            "In America, mergers above a certain size must be notified to the Federal Trade Commission and the "
            "Department of Justice, which can sue to stop them. Their guidelines begin with concentration. "
            "<bookmark mark='a'/> Since December 2023, a merger is presumed to lessen competition if it leaves a "
            f"Herfindahl index above {Mg['hhi']:,} and raises it by more than {Mg['delta']} points, or creates a firm "
            f"with more than {Mg['share']} percent of the market and raises the index by more than {Mg['delta']}. "
            "<bookmark mark='b'/> Those are the thresholds of 1982, restored; from 2010 they were higher. "
            "<bookmark mark='c'/> Both of the game's mergers trip the screen, though one raised prices ten times "
            "as much as the other. <bookmark mark='d'/> The Island aisle's merger trips it too, with simulated "
            f"prices {say_pct(M['dp_merged'], 1)} higher. <bookmark mark='e'/> The presumption can be rebutted, and "
            "the argument then turns to the tools of this part: diversion ratios, margins and simulation."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.shop(2.2), label("+", font_size=110), D.shop(2.2), B.arrow(), D.capitol(2.4), buff=0.6), r"large mergers must be notified", E.ACCENT),
                B.Panel(B.row(B.named(label(rf"{Mg['hhi']:,}".replace(",", "{,}"), font_size=130, color=LOSS), rf"and up {Mg['delta']}", LOSS, 48), label(r"or", font_size=60), B.named(label(rf"{Mg['share']}\%", font_size=130, color=PRICE), rf"and up {Mg['delta']}", PRICE, 48), buff=1.2), r"presumed harmful above: the index, or one firm's share", LOSS),
                B.Panel(B.row(*[B.named(label(v, font_size=100, color=c), y, c, 46) for v, y, c in ((rf"{Mg['hhi']:,}".replace(",", "{,}"), r"1982", LOSS), (rf"{Mg['hhi2010']:,}".replace(",", "{,}"), r"2010", GREY_B), (rf"{Mg['hhi']:,}".replace(",", "{,}"), r"2023", LOSS))], buff=1.2), r"raised, then restored", GREY_A),
                B.Panel(B.bars([(100 * G["x"]["merged"], rf"+{100 * G['x']['merged']:.0f}\%", r"merger X", NEST[2]), (100 * G["y"]["merged"], rf"+{100 * G['y']['merged']:.0f}\%", r"merger Y", NEST[0])], width=1.8, buff=2.8), r"both trip the screen. one was ten times worse", NEST[2]),
                B.Panel(B.row(D.cereal_box(2.4), B.say_(rf"$+{100 * M['dp_merged']:.1f}\%$", LOSS, 170), buff=1.0), r"the Island's aisle trips it too", LOSS),
                B.Panel(B.row(D.gavel(2.4), *[B.note_(t, c, 46, 3.0) for t, c in ((r"diversion", GAIN), (r"margins", PRICE), (r"simulation", BLP_C))], buff=0.5), r"it can be rebutted, with this part's tools", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def upp(self):
        G = load("playit")
        D = np.array(G["diversion"])
        p, mc = np.array(G["p0"]), np.array(G["mc"])
        e = 0.10
        ux = D[3][4] * (p[4] - mc[4]) - e * mc[3]
        uy = D[0][2] * (p[2] - mc[2]) - e * mc[0]
        tag = published_tag(r"Farrell and Shapiro (2010); \ the Island", corner=DR, font_size=11)
        from explainer.industry import draw as Dr
        with self.voiceover(
            "Between the index and a full simulation sits a test from Joseph Farrell and Carl Shapiro, upward "
            "pricing pressure. <bookmark mark='a'/> When product one's owner buys product two, raising one's price "
            "now keeps the profit on the sales diverted to two: the diversion ratio times two's margin. "
            "<bookmark mark='b'/> Against that, credit the merger with some saving in one's cost, say ten percent. "
            f"<bookmark mark='c'/> For merger X: {D[3][4]:.2f} times {p[4] - mc[4]:.2f}, less a tenth of "
            f"{mc[3]:.2f}, is positive, so prices are pushed up. <bookmark mark='d'/> For merger Y the pressure is "
            f"{'smaller' if uy > 0 else 'gone'}: {say_num(uy, 3)}. <bookmark mark='e'/> The test needs no market "
            "definition and no full demand system, only diversion ratios and margins, which is why agencies use it "
            "as a screen."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.named(B.say_(r"HHI", GREY_B, 80), r"an index", GREY_A, 44), B.arrow(1.2), B.named(B.say_(r"UPP", GAIN, 130), r"Farrell and Shapiro", GAIN, 44), B.arrow(1.2).flip(), B.named(Dr.laptop(2.2), r"a full simulation", GREY_A, 44), buff=0.6), r"a test in between", E.ACCENT),
                B.Panel(MathTex(r"\underbrace{D_{12}}_{\text{diversion}} \times \underbrace{(p_2 - c_2)}_{\text{its margin}}", font_size=130), r"profit no longer lost: pushes prices up", LOSS),
                B.Panel(MathTex(r"D_{12}\,(p_2 - c_2) - 0.10\, c_1", font_size=150), r"less a saving in cost, say ten percent", GAIN),
                B.Panel(VGroup(label(rf"${D[3][4]:.2f} \times {p[4] - mc[4]:.2f} - 0.10 \times {mc[3]:.2f}$", font_size=88), label(rf"$= {ux:+.3f}$", font_size=140, color=LOSS)).arrange(DOWN, buff=0.4), r"merger X: prices pushed up", LOSS),
                B.Panel(VGroup(label(rf"${D[0][2]:.2f} \times {p[2] - mc[2]:.2f} - 0.10 \times {mc[0]:.2f}$", font_size=88), label(rf"$= {uy:+.3f}$", font_size=140, color=GAIN)).arrange(DOWN, buff=0.4), r"merger Y", GAIN),
                B.Panel(B.row(B.crossed(B.say_(r"market definition", GREY_B, 60)), B.crossed(B.say_(r"demand system", GREY_B, 60)), B.pic("shield_check", 1.8), buff=0.8), r"two facts are enough, so agencies screen with it", GAIN),
            ], tag=tag)
        self.clear_scene()

    def called(self):
        c = calls.CALLS["millercoors_2008"]
        Mc = tables.MILLERCOORS.data
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=20, tall=4.2)
        tag = published_tag(tables.MILLERCOORS.tag, corner=DR, font_size=11)
        with self.voiceover(
            "Called it? <bookmark mark='a'/> In June 2008 the Department of Justice let SABMiller and Molson Coors "
            "combine their American brewing in a joint venture, MillerCoors. After an eight-month investigation it "
            "judged the venture not likely to lessen competition substantially, and its cost savings substantial "
            "and credible. <bookmark mark='b'/> The savings were real. Coors beer could now be brewed in Miller's "
            f"plants, nearer its drinkers, cutting the average shipping distance by {Mc['miles']} miles, and Orley "
            "Ashenfelter, Daniel Hosken and Matthew Weinberg found that the savings offset, on average, the roughly "
            f"{Mc['concentration']:.0f} percent that higher concentration added to prices. But prices of MillerCoors "
            "and of Anheuser-Busch, its rival, jumped together soon after, and Nathan Miller and Weinberg estimate "
            f"them {Mc['lo']} to {Mc['hi']} percent above what competition with those savings would give, "
            "consistent with the two leaders coordinating. <bookmark mark='c'/> The verdict: partly right. The "
            "review weighed the savings against each firm's own incentive to raise prices; the risk that fewer, "
            "larger rivals would follow one another's prices was harder to put a number on."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1]), FadeIn(tag))
            vo.wait_until("b")
            self.play(Indicate(cc.right, color=WHITE, scale_factor=1.01))
            vo.wait_until("c")
            self.play(FadeIn(cc.stamp, scale=1.3))
        self.clear_scene()

    def who(self):
        with self.voiceover(
            "Who does this work? <bookmark mark='a'/> Economists at the agencies: the Federal Trade Commission's "
            "Bureau of Economics, the Justice Department's Economic Analysis Group, the European Commission's "
            "competition directorate, Britain's Competition and Markets Authority. <bookmark mark='b'/> "
            "Consultancies and expert witnesses on both sides of a case, who estimate diversion, simulate mergers "
            "and defend their numbers in court. <bookmark mark='c'/> In industry, pricing and strategy teams "
            "estimate the same demand systems to set prices and plan products, the subject of Part fifty-nine. "
            "<bookmark mark='d'/> And academics who study mergers after the fact, like the beer studies, which keep "
            "the simulations honest."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.briefcase(2.4), B.pic("scatter", 2.4), buff=1.0), r"who does this work?", E.ACCENT),
                B.Panel(B.row(*[B.named(D.capitol(1.8), t, GREY_A, 38) for t in (r"FTC", r"Justice", r"Europe", r"Britain")], buff=0.8), r"economists at the agencies", THEORY),
                B.Panel(B.row(D.person(2.2, color=LOSS), D.gavel(2.2), D.person(2.2, color=GAIN), buff=0.9), r"experts on both sides of a case", LOSS),
                B.Panel(B.row(D.price_tag("$ ?", 2.2), D.cereal_box(2.2), B.plot((lambda x: 0.9 - 0.75 * x, DEMAND), w=3.0, h=2.0), buff=0.9), r"pricing teams, with the same demand systems", PRICE),
                B.Panel(B.row(D.mortarboard(2.2), B.pic("hourglass", 1.9), D.magnifier(1.0), buff=0.9), r"and those who check, years later", TRUTH_C),
            ])
        self.clear_scene()
