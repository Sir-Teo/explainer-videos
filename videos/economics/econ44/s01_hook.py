from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ44.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.ledger()
        self.question_of_rust()
        self.question()
        self.title()

    def ledger(self):
        L = load("ledger")
        R = load("rust")
        ax = plane([1975.5, 1985.5], [0, 400], center=LEFT * 1.8 + DOWN * 0.4, x_length=8.4, y_length=4.8,
                   xticks=[1976, 1978, 1980, 1982, 1984], yticks=[0, 100, 200, 300, 400],
                   ylabel=r"miles since the engine was last rebuilt, \ thousands", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.0f}", font_size=14)
        lines, marks = VGroup(), VGroup()
        for k, b in enumerate(L["buses"]):
            col = interpolate_color(ManimColor(KEEP), ManimColor(BUS), k / max(len(L["buses"]) - 1, 1))
            lines.add(path(ax, b["t"], b["since"], col, 2.0, smooth=False, xr=(1975.5, 1985.5), yr=(0, 400)))
            for t in b["rebuilds"]:
                y = float(np.interp(t, b["t"], b["since"]))
                marks.add(dot(ax, t, y, REBUILD, 0.07))
        side = VGroup(
            flush(r"Madison, \ Wisconsin: \\ ten of the city's 1975 \\ GMC buses", font_size=19, color=WHITE),
            flush(r"each line: \ one bus's \\ engine mileage", font_size=18, color=BUS),
            flush(r"red: \ Zurcher orders \\ the engine rebuilt", font_size=18, color=REBUILD),
            flush(rf"{R['buses_all']} buses, \ 1974--1985; \\ on average rebuilt at \\ about "
                  rf"{round(R['mean_at'] / 1000, -1):.0f},000 miles", font_size=18, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.35)
        tag = data_tag(r"Rust's data \ (Madison Metropolitan bus company), \ group 4", corner=DR, font_size=11)
        with self.voiceover(
            "In the 1970s and 1980s Harold Zurcher was the superintendent of maintenance at the bus company of "
            "Madison, Wisconsin. Every month, for every bus, Zurcher made the same decision. <bookmark mark='a'/> Each "
            "line here is one of the city's 1975 GMC buses, and it shows the miles on its engine since the engine "
            "was last rebuilt. The miles climb, month after month. <bookmark mark='b'/> At some point Zurcher "
            "ordered the engine taken out and rebuilt, at a large cost, and the count started again from zero. "
            f"<bookmark mark='c'/> Zurcher's records cover {R['buses_all']} buses from 1974 to 1985. On average an "
            f"engine was rebuilt at about {round(R['mean_at'] / 1000, -1):.0f} thousand miles, but not always: some "
            "engines went far longer, some much less."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), FadeIn(side[0]), run_time=1.0)
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(ln) for ln in lines], lag_ratio=0.1), FadeIn(side[1]), run_time=3.0)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(m, scale=1.6) for m in marks], lag_ratio=0.1), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def question_of_rust(self):
        cards = point_cards([
            (r"the trade", r"rebuild early: \\ pay often; \\ rebuild late: \\ breakdowns, \ upkeep", BUS, "bus"),
            (r"looking ahead", r"today's choice \\ changes every \\ future month", PATIENT, "crystal"),
            (r"what we see", r"the choices, \\ not the costs \\ or the reasons", HOLD, "eye_crossed"),
            (r"John Rust, \ 1987", r"from the choices, \\ the costs Zurcher \\ must have believed", GAIN, "trophy"),
        ], width=12.8, cols=4, font_size=19, fill=5.3).move_to(DOWN * 0.1)
        head = label(r"what was Zurcher thinking?", font_size=28, color=E.ACCENT).to_edge(UP, buff=0.6)
        tag = published_tag(tables.RUST_1987.tag, corner=DR, font_size=11)
        with self.voiceover(
            "The decision is a trade-off over time. <bookmark mark='a'/> Rebuild early and you pay for rebuilds "
            "often; rebuild late and you pay in breakdowns and rising upkeep. <bookmark mark='b'/> Today's choice "
            "changes every month that follows. <bookmark mark='c'/> We see Zurcher's choices, but not the costs "
            "or the reasons behind them. <bookmark mark='d'/> In 1987 the economist John Rust took the records and "
            "recovered, from the choices alone, what Zurcher must have believed a rebuild and an ageing engine cost. "
            "The method became the foundation of how economists estimate dynamic decisions, including how firms "
            "compete over time, the first theme of this part."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(cards.cards[0], shift=UP * 0.1))
            for mk, c in zip("bcd", cards.cards[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks how firms compete over time, and what is different when the product is a network. "
            "<bookmark mark='a'/> How do you estimate decisions that look ahead? <bookmark mark='b'/> How do firms "
            "compete when today's investment shapes tomorrow's market? <bookmark mark='c'/> What changes when the "
            "product is a platform that brings two groups together, or a network whose value grows with its users? "
            "<bookmark mark='d'/> And what should antitrust do about innovation, acquisitions and pricing "
            "algorithms?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.factory(2.2), VGroup(B.arrow(1.8), B.arrow(1.8).flip()).arrange(DOWN, buff=0.35), D.factory(2.2), B.pic("clock", 2.0), buff=0.8), r"how do firms compete over time, and on networks?", E.ACCENT),
                B.Panel(B.row(D.person(2.3, color=BUS), B.pic("two_paths", 2.4), B.pic("hourglass", 1.9), buff=0.9), r"how to measure a choice that looks ahead?", BUS),
                B.Panel(B.row(B.coins(4, 1.5), B.arrow(), D.factory(2.4), B.arrow(), B.pic("clock", 1.9), buff=0.7), r"what today's investment does to tomorrow", PATIENT),
                B.Panel(B.row(B.people(4, FIRM1, 1.2, 2), B.arrow(1.2), D.phone(2.4), B.arrow(1.2).flip(), B.people(4, FIRM2, 1.2, 2), buff=0.6), r"what if the product joins two groups?", FIRM2),
                B.Panel(B.row(D.gavel(1.9), *[B.named(m, t, LOSS, 40) for m, t in ((B.pic("light_bulb", 1.5), r"innovation"), (D.briefcase(1.7), r"buyouts"), (D.laptop(1.9), r"algorithms"))], buff=0.9), r"and what should antitrust do?", LOSS),
            ])
        self.clear_scene()

    def title(self):
        F = load("film")
        mini = plane([1974.9, 1985.4], [0, 1], x_length=4.2, y_length=1.4)
        v = np.array(F["v"])
        v = (v - v.min()) / (v.max() - v.min())
        logo = path(mini, F["t"], v, BUS, 2.6, smooth=False)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 44 \ $\cdot$ \ Dynamics, \ Platforms and Antitrust", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part forty-four: dynamics, platforms and antitrust."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
