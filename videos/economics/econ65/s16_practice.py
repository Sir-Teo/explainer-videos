from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ65.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ workforce, \ policy, \ measurement", r"Where is this economics used, \ and "
             r"what goes wrong?", "Chapter fourteen. In practice: workforce, policy, measurement.",
             scale=("firm", "nation"), horizon=("a year",))
        self.jobs()
        self.cautions()

    def jobs(self):
        cards = point_cards([
            (r"workforce strategy", r"break each job into tasks, \ ask which an assistant speeds up and which it "
             r"cannot do, \ and redesign the job around the second kind", WORK, "briefcase"),
            (r"test before rolling out", r"give the tool to a random half, \ measure output, \ quality and "
             r"learning: \ Part 61's experiments, \ on a firm's own staff", TEXT, "ab"),
            (r"AI policy", r"rules for risky uses, \ competition in the chain of chapter ten, \ insurance for "
             r"displaced workers", MACH, "scales"),
            (r"productivity measurement", r"free and cheap services GDP undercounts \ (Part 3), \ intangible "
             r"investment it misses \ (the J-curve), \ adoption surveys that lag", GDP, "ruler"),
        ], width=12.6, cols=2, font_size=19, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"where the economics of AI is used", font_size=30, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Where is this used? <bookmark mark='a'/> In workforce strategy: break each job into its tasks, ask "
            "which an assistant speeds up and which it cannot do, and redesign the job around the second kind. "
            "That is the task model, applied inside one firm. <bookmark mark='b'/> Before rolling a tool out to "
            "everyone, give it to a random half and measure output, quality and what people learn, with the "
            "experiments of Part sixty-one. <bookmark mark='c'/> In policy: rules for risky uses, competition along "
            "the chain of chapter ten, and insurance for the workers who are displaced. <bookmark mark='d'/> And "
            "in measurement: GDP undercounts free and cheap services, misses intangible investment, and the "
            "surveys of adoption lag, so statistical agencies are rebuilding how they count."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def cautions(self):
        with self.voiceover(
            "Three cautions from this part. <bookmark mark='a'/> Exposed is not automated. A task a model could "
            "speed up is a possibility; adoption, cost and new tasks decide what happens. <bookmark mark='b'/> A "
            "task is not a job, and a job is not the economy. Time saved on a set task has to pass through "
            "adoption, prices and Hulten's weights before it becomes growth. <bookmark mark='c'/> And watch the "
            "tasks left to people. When tasks are complements, the work machines cannot do sets the pace of "
            "growth, and what it pays."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[B.note_(str(k), MACH, 100, 1.8) for k in range(1, 4)], buff=0.7), r"three cautions", E.ACCENT),
                B.Panel(B.row(B.named(D.magnifier(1.0), r"exposed", TEXT, 48), label(r"$\neq$", font_size=140), B.named(B.pic("robot_head", 1.9), r"automated", MACH, 48), buff=1.3), r"1. possible isn't done", MACH),
                B.Panel(B.row(B.named(Square(0.7, stroke_width=0, fill_color=MACH, fill_opacity=0.95), r"a task", MACH, 46), label(r"$\neq$", font_size=110), B.named(D.briefcase(1.9), r"a job", WORK, 46), label(r"$\neq$", font_size=110), B.named(B.city(2.8), r"the economy", GDP, 46), buff=0.8), r"2. each step dilutes the time saved", GDP),
                B.Panel(B.row(B.many(lambda j: B.pic("robot_head", 0.9), 4, 4, 0.25), D.person(2.0, color=WORK), B.pic("hourglass", 1.8), buff=0.8), r"3. what's left to people sets the pace, and the pay", WORK),
            ])
        self.clear_scene()
