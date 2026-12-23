from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ50.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 13, r"In practice: \ how memos are used", r"Who writes them, \ who reads them, \ and how they go "
                                                               r"wrong",
             "Chapter thirteen. In practice: how memos are used, and misused.",
             lit={1974: r"CBO", 2003: r"Circular A-4", 2021: r"Corinth et al."}, scale=("nation",),
             horizon=("a year", "a decade"))
        self.people()
        self.misuse()
        self.called()

    def people(self):
        POLICY_ = NEW
        with self.voiceover(
            "Who writes memos like this, and for whom? <bookmark mark='a'/> Budget offices, such as America's "
            "Congressional Budget Office, created in 1974, which estimate what a bill costs, year by year, over a "
            "ten-year window. <bookmark mark='b'/> Tax analysts, who estimate revenue and who pays it, by income "
            "group. <bookmark mark='c'/> Regulators, who weigh costs and benefits under written guidance: "
            "America's Circular A-4, Britain's Green Book. <bookmark mark='d'/> Ministries and think tanks, who "
            "write memos for and against a policy, often from the same numbers. <bookmark mark='e'/> And "
            "evaluators, who test a policy after it starts, when it is designed so that it can be tested."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.newspaper(2.2), D.briefcase(2.2), buff=1.0), r"who writes memos like this?", E.ACCENT),
                B.Panel(B.row(D.capitol(2.4), D.calculator(1.8), B.named(label(r"10", font_size=130, color=BUDGET), r"years", BUDGET, 46), buff=0.9), r"budget offices: what will this bill cost?", BUDGET),
                B.Panel(B.row(D.invoice(1.9), D.person(1.0), D.person(1.6), D.person(2.3), buff=0.6, edge=DOWN), r"tax analysts: who pays, by income", OLD),
                B.Panel(B.row(D.scales(2.6), D.book(2.0), buff=1.1), r"regulators, by a written guide", POLICY_),
                B.Panel(B.row(B.bubble(r"for", GAIN, 64), B.table_(2.6, 1.8), B.bubble(r"against", LOSS, 64), buff=0.6), r"ministries and think tanks, often from the same numbers", HOLD),
                B.Panel(B.row(D.magnifier(1.2), B.pic("clipboard", 1.9), D.folder(1.9), buff=0.9), r"and evaluators, once it has begun", EVIDENCE),
            ])
        self.clear_scene()

    def misuse(self):
        cards = point_cards([
            (r"the window", r"a policy made temporary to look cheap: \ the 2021 credit was enacted for one year",
             BUDGET, "calendar"),
            (r"one number", r"a point estimate with no range, \ read as a fact", HOLD, "ruler"),
            (r"the chosen dial", r"an elasticity picked for the answer it gives, \ high or low", LOSS, "gauge_face"),
            (r"static or dynamic", r"ignoring behaviour, \ or assuming too much of it", WORK, "robot_head"),
            (r"the missing table", r"an average gain that hides who loses", CHILD, "eye_crossed"),
            (r"the hidden judgment", r"a value judgment presented as a finding", NEW, "mask"),
        ], width=12.6, cols=3, font_size=20, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"six ways a memo goes wrong", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "And how do memos go wrong? Six ways, each of which this film has tried to avoid. <bookmark mark='a'/> "
            "The window: a policy made temporary so that its cost within the window looks small. The 2021 credit "
            "was enacted for a single year. <bookmark mark='b'/> One number: a point estimate with no range, read "
            "as a fact. <bookmark mark='c'/> The chosen dial: an elasticity picked for the answer it gives, by "
            "supporters or by opponents. <bookmark mark='d'/> Static or dynamic: a cost that ignores behaviour, or "
            "one that assumes far more of it than the evidence supports. <bookmark mark='e'/> The missing table: "
            "an average gain that hides who loses. <bookmark mark='f'/> And the hidden judgment: a value judgment, "
            "such as the weight on poor children's incomes, dressed as a finding."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcdef", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def called(self):
        c = calls.CALLS["corinth_2021"]
        A = tables.ALLOWANCE_50.data
        I = load("island")
        cc = call_card(tex_safe(c.who), c.when, tex_safe(c.said), tex_safe(c.outcome), c.verdict, width=12.6,
                       font_size=17)
        cc.move_to(UP * 1.5)
        ax = plane([0, 3], [0, 3.2], center=DOWN * 2.1 + LEFT * 1.2, x_length=6.4, y_length=2.4, xticks=[],
                   yticks=[0, 1, 2, 3], ylabel=r"working parents who stop, \ \%", yfmt=lambda v: f"{v:.0f}",
                   font_size=12)

        def bar(x, v, col, txt):
            p0, p1 = ax.ax.c2p(x - 0.35, 0), ax.ax.c2p(x + 0.35, max(v, 0.02))
            r = Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], stroke_width=0, fill_color=col,
                          fill_opacity=0.85).move_to((p0 + p1) / 2)
            return VGroup(r, label(txt, font_size=13, color=col).next_to(ax.ax.c2p(x, 0), DOWN, buff=0.1))

        b1 = bar(0.5, float(A["exit_share"]), LOSS, r"their simulation")
        b2 = bar(1.5, 100 * I["exit_share"], NEW, r"the Island, \ 0.25")
        b3 = VGroup(label(r"$\approx 0$?", font_size=22, color=EVIDENCE).move_to(ax.ax.c2p(2.5, 0.5)),
                    label(r"2021, \ measured", font_size=13, color=EVIDENCE).next_to(ax.ax.c2p(2.5, 0), DOWN,
                                                                                    buff=0.1))
        cap = label(r"temporary payments: \\ effects too small \\ to detect", font_size=12, color=GREY_A).next_to(
            ax, RIGHT, buff=0.35)
        tag = published_tag(r"Corinth et al. (2021); \ Ananat et al. (2022); \ Baker et al. (2023)", corner=DR,
                            font_size=11)
        with self.voiceover(
            "Called it? A forecast about this very policy. <bookmark mark='a'/> In September 2021, while the "
            "monthly payments were arriving, Kevin Corinth, Bruce Meyer, Matthew Stadnicki and Derek Wu "
            f"forecast that a permanent allowance would lead about {A['exits']} million working parents to leave "
            f"work, {A['exit_share']} percent of them, and that child poverty would fall by at most "
            f"{A['max_cut']} percent. <bookmark mark='b'/> The Island's central case is gentler, "
            f"{100 * I['exit_share']:.1f} percent. <bookmark mark='c'/> What happened: the temporary payments of "
            "2021 showed no detectable effect on parents' work, and Canada's permanent benefit showed none "
            "either. <bookmark mark='d'/> The verdict: too early to say. America has not tried a permanent "
            "allowance, and a payment expected to end may not change behaviour as a permanent one would. The "
            "forecast was the right question, asked carefully; the evidence that would settle it does not yet "
            "exist."
        ) as vo:
            self.play(FadeIn(cc.card), FadeIn(cc[1][0]), FadeIn(cc.left), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(ax), GrowFromEdge(b1[0], DOWN), FadeIn(b1[1]), run_time=1.0)
            vo.wait_until("b")
            self.play(GrowFromEdge(b2[0], DOWN), FadeIn(b2[1]))
            vo.wait_until("c")
            self.play(FadeIn(cc.right), FadeIn(b3), FadeIn(cap))
            vo.wait_until("d")
            self.play(FadeIn(cc.stamp, scale=1.3))
        self.clear_scene()
