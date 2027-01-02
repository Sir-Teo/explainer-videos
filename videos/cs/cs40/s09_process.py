from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs40.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load)


class Process(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.review()
        self.methods()
        self.integration()
        self.wip()
        self.dora()

    def way_in(self):
        with self.voiceover(
            "There are four jobs to do in the house. <bookmark mark='a'/> You start all four on Monday, so that "
            "everything is moving. By Friday there are tools in every room, and nothing is finished. <bookmark "
            "mark='b'/> Your neighbour has the same four jobs, and does one at a time. By Friday, three are done. "
            "<bookmark mark='c'/> You were both busy all week. What did the neighbour know that you didn't?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("wrench > house"), r"four jobs in the house"),
                B.Panel(B.row(*[pix.box('half', '#FF7A7A', 54, w=2.1, h=1.5) for _ in range(4)], buff=0.35), r"all started, none finished"),
                B.Panel(B.row(*[pix.box('done', c, 54, w=2.1, h=1.5) for c in ('#4CD98A', '#4CD98A', '#4CD98A')], pix.box('', '#9AA4B2', 54, w=2.1, h=1.5), buff=0.35), r"one at a time: three done"),
                B.Panel(picture("p1 vs p1"), r"both were busy all week"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Review and process", r"How does a team turn work into shipped software?", lit=(1970, 2018), extra=((1970, r"Royce: \ the waterfall, \ criticized"),
                                                     (2001, r"the Agile Manifesto"),
                                                     (2013, r"Bacchelli and Bird: \ code review"),
                                                     (2018, r"Forsgren, Humble and Kim: \ Accelerate")), part=PART, said="Chapter eight. Review and process.")

    def review(self):
        with self.voiceover(
            
            "Before a change goes in, someone else reads it. <bookmark mark='a'/> At IBM in the nineteen "
            "seventies these were formal meetings that walked through the code line by line, and they caught many "
            "defects before testing. <bookmark mark='b'/> Today it's a list of changes and a conversation. At "
            "Microsoft, developers said they reviewed to find defects, but most comments were about understanding "
            "the change. What spread through the team was knowledge. <bookmark mark='c'/> Size matters. Reviewers "
            "do well on a few hundred lines at a time, and poorly beyond that. <bookmark mark='d'/> The "
            "mechanical part, such as style and types, belongs to machines, on every change."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.4, DATA), pix.code("- x = 1", "+ x = 2", size=52, color=YES), D.person(2.4, YES), buff=0.8), r"someone else reads it first", HEAD),
                B.Panel(B.row(B.people(5, DATA, h=1.6), B.pic("code_page", 2.4), buff=0.9), r"IBM, 1970s: a meeting, line by line", WHITE),
                B.Panel(B.row(B.pic("speech", 2.2), B.people(4, HEAD, h=1.6), buff=1.0), r"today the main gain is shared knowledge", HEAD),
                B.Panel(B.row(B.named(VGroup(pix.box(r"300 lines", YES, 60)), r"careful", YES, 52), B.named(pix.box(r"3000 lines", NO, 60, h=2.6), r"``looks good''", NO, 52), buff=1.4), r"small changes get read", YES),
                B.Panel(B.row(B.pic("robot_head", 2.2), pix.over(*[label(t, font_size=56, color=LAM) for t in (r"format", r"lint", r"types")], buff=0.25, align=LEFT), pix.tick(1.1), buff=0.9), r"leave the mechanical part to machines", LAM),
            ])
        self.clear_scene()

    def methods(self):
        head = label(r"From waterfall to iterations", font_size=36).to_edge(UP, buff=0.3)
        phases = [r"requirements", r"design", r"code", r"test", r"operate"]
        wf = VGroup()
        for i, p in enumerate(phases):
            b = RoundedRectangle(width=2.2, height=0.5, corner_radius=0.08, stroke_color=DATA, fill_color=DATA,
                                 fill_opacity=0.12).move_to([-5.2 + i * 1.4, 2.0 - i * 0.6, 0])
            wf.add(VGroup(b, label(p, font_size=16, color=WHITE).move_to(b)))
        loop = VGroup()
        cx, cy, R = 3.6, 1.0, 1.3
        for i, p in enumerate([r"plan", r"build", r"review", r"ship", r"learn"]):
            a = PI / 2 - i * TAU / 5
            pos = [cx + (R + 0.45) * math.cos(a), cy + (R + 0.35) * math.sin(a), 0]
            loop.add(label(p, font_size=21, color=YES).move_to(pos))
        ring = Circle(radius=R, color=YES, stroke_width=1.5, fill_opacity=0).move_to([cx, cy, 0]).set_stroke(opacity=0.5)
        lines = VGroup(
            wrapped_label(r"Royce's 1970 paper drew the waterfall \ --- \ and called it ``risky and invites "
                          r"failure'': \ testing comes last, \ when changes cost most", 12.4, font_size=21,
                          color=NO),
            wrapped_label(r"iterative development: \ short cycles that end in working software; \ Scrum's "
                          r"sprints, \ Kanban's flow, \ the Agile Manifesto \ (2001)", 12.4, font_size=21,
                          color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "How should the work itself be organized? <bookmark mark='a'/> The waterfall goes through one phase "
            "after another, from requirements to operation. It's usually traced to a paper by Winston Royce in "
            "1970. But Royce drew it in order to criticize it. Testing comes last, when mistakes cost the most, "
            "and he called that risky, and an invitation to failure. <bookmark mark='b'/> What won is going round "
            "in short cycles, each ending in something that works, so that people can use it and react. Scrum "
            "calls the cycles sprints, of a few weeks each. Kanban keeps a steady flow of cards across a board. "
            "And in 2001 seventeen practitioners met at a ski resort in Utah and gave the movement its name, in "
            "the Agile Manifesto: working software over documentation, and responding to change over following a "
            "plan."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.1) for b in wf], lag_ratio=0.25), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(Create(ring), FadeIn(loop), FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()

    def wip(self):
        self.ask(r"Lower the limit on work in progress. \\ Time to finish each item...", [r"rises", r"falls"], 1,
                 say="A team lowers its limit on work in progress. What happens to the time each item takes to finish?",
                 reveal="It falls: by Little's law, fewer items in the system at the same throughput.")
        k = load("kanban")
        head = label(r"Work in progress is a queue", font_size=36).to_edge(UP, buff=0.3)
        rows = []
        for r in k["rows"]:
            lim = r"none" if r["wip_limit"] is None else f"{r['wip_limit']}"
            rows.append([lim, f"{r['wip']:,.1f}", f"{r['throughput']:.2f}", f"{r['cycle_time']:,.1f} days",
                         f"{r['lead_time']:,.1f} days"])
        tab = grid_table([r"WIP limit", r"items in progress", r"done per day", r"start to done",
                          r"request to done"], rows, widths=[1.9, 2.5, 2.2, 2.6, 2.8], row_h=0.48, font_size=20,
                         mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        tab.cells[1][1].set_color(NO)
        tab.cells[1][3].set_color(NO)
        for i in range(2, len(rows) + 1):
            tab.cells[i][3].set_color(YES)
        lines = VGroup(
            MathTex(r"L = \lambda W", font_size=36, color=HEAD),
            wrapped_label(r"four people, \ 0.8 new items a day, \ 4 days of work each; \ juggling items costs "
                          r"5\% per extra item: \ with no limit everything is started, \ nothing finishes", 11.0,
                          font_size=20, color=WHITE),
            wrapped_label(r"Little's law \ (Part 31): \ at a steady throughput, \ fewer items in progress means "
                          r"each finishes sooner; \ limit what you start, \ finish what you started", 11.0,
                          font_size=20, color=YES),
        ).arrange(DOWN, buff=0.25).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            "Kanban's central rule is a limit on work in progress, and Part 31's queueing explains why. "
            "<bookmark mark='a'/> We simulated four people receiving new items at random, eight every ten days on "
            "average, each needing four days of work, where juggling several items costs a little focus for each extra "
            "one. With no limit, everyone starts everything: over a thousand items end up in progress, output "
            "collapses, and an item takes years. <bookmark mark='b'/> With a limit of eight, throughput matches the "
            "arrivals and an item started is done in about six days. Tighter limits shorten that further, while the "
            "wait in the backlog grows: from request to done stays about ten days. <bookmark mark='c'/> It is "
            "Little's law, L equals lambda W: at a given throughput, the time each item spends in progress is "
            "proportional to the number in progress. Stop starting; start finishing."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), Create(tab.rule), FadeIn(VGroup(*tab.cells[1])),
                      FadeIn(lines[1]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*tab.cells[i])) for i in range(2, len(rows) + 1)],
                                  lag_ratio=0.3))
            vo.wait_until("c")
            self.play(FadeIn(lines[0]), FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def dora(self):
        head = label(r"Measuring delivery", font_size=36).to_edge(UP, buff=0.3)
        rows = [[r"deployment frequency", r"on demand, \ many times a day", r"between once a month and once every "
                 r"six months"],
                [r"lead time for changes", r"less than a day", r"one to six months"],
                [r"change failure rate", r"0--15\%", r"46--60\%"],
                [r"time to restore service", r"less than an hour", r"one week to one month"]]
        tab = grid_table([r"metric", r"elite teams", r"low performers"], rows, widths=[3.6, 3.6, 5.4], row_h=0.6,
                         font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        for i in range(1, 5):
            tab.cells[i][1].set_color(YES)
            tab.cells[i][2].set_color(NO)
        lines = VGroup(
            wrapped_label(r"the DORA research programme \ (Forsgren, Humble and Kim, \ \textit{Accelerate}, \ 2018; "
                          r"\ State of DevOps reports, \ figures from 2019): \ survey data from tens of thousands of "
                          r"professionals", 12.4, font_size=20, color=GREY_A),
            wrapped_label(r"the striking finding: \ speed and stability go together; \ the teams that deploy most "
                          r"often also fail least and recover fastest", 12.4, font_size=21, color=HEAD),
            wrapped_label(r"Goodhart's caution: \ a measure that becomes a target stops measuring", 12.4,
                          font_size=21, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            "Can delivery be measured at all? Nicole Forsgren, Jez Humble and Gene Kim proposed four numbers, from "
            "years of surveys of tens of thousands of professionals. <bookmark mark='a'/> How often a team deploys; "
            "how long a change takes from commit to production; what fraction of changes cause a failure; and how "
            "long it takes to restore service. In their 2019 report the elite teams deployed many times a day, "
            "shipped changes within a day, failed on at most fifteen percent of them and recovered within an hour. "
            "<bookmark mark='b'/> The striking finding is that speed and stability were not a trade-off: the teams "
            "that deployed most often also failed least. Small, frequent changes are easier to review, test and "
            "undo. <bookmark mark='c'/> And a caution from the economist Charles Goodhart: once a measure becomes a "
            "target, it stops being a good measure."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
        self.wait(0.4)
        self.clear_scene()

    def integration(self):
        m = load("merges")
        head = label(r"Integrate often", font_size=36).to_edge(UP, buff=0.3)

        def iv(h):
            return {1: r"every hour", 4: r"every 4 hours", 24: r"daily", 72: r"every 3 days", 168: r"weekly",
                    336: r"every 2 weeks"}[h]
        rows = [[iv(r["interval_h"]), f"{r['conflict_share'] * 100:.0f}\\%", f"{r['hunks_per_merge']:.2f}",
                 f"{r['hunks_per_week']:.1f}"] for r in m["rows"]]
        tab = grid_table([r"each branch merged", r"merges that conflict", r"conflicts per merge",
                          r"conflicts per week of work"], rows, widths=[3.0, 3.0, 2.8, 3.6], row_h=0.46,
                         font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        for k in range(1, len(rows) + 1):
            tab.cells[k][3].set_color(YES if m["rows"][k - 1]["hunks_per_week"] < 2 else NO)
        lines = VGroup(
            wrapped_label(rf"{m['devs']} people, \ {m['files']} files \ (a few hot ones), \ "
                          rf"{m['edits_per_day']:.0f} edits a day each; \ a conflict is two branches changing the "
                          r"same region of a file", 12.4, font_size=20, color=GREY_A),
            wrapped_label(r"long branches pay more than in proportion: \ conflicts per week of work grow with the "
                          r"branch's life; \ hence \textbf{continuous integration} \ (Beck, Fowler) \ and "
                          r"trunk-based development", 12.4, font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "How often should your work join everyone else's? <bookmark mark='a'/> We simulated ten people "
            "editing four hundred files, a few of them very popular, with six edits a day each. Everyone works on "
            "a branch, and merges it back at a fixed interval. If two branches change the same part of a file, "
            "that's a conflict. <bookmark mark='b'/> Merge every hour, and almost nothing conflicts. Every day, a "
            "third of merges do, lightly. Every week, nearly all of them, with eleven clashes to sort out. And "
            "waiting doesn't save work: daily merging costs three conflicts a week, and two-week branches cost "
            "fifteen. <bookmark mark='c'/> That's the case for continuous integration: merge to the main line at "
            "least once a day, and run the tests on every merge."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), Create(tab.rule))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*tab.cells[k])) for k in range(1, len(rows) + 1)],
                                  lag_ratio=0.3), run_time=3)
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()
        self.checkpoint(
            [(r"What does a surviving mutant tell you?", r"A wrong program the tests can't tell from right"),
             (r"Why integrate often?", r"Small merges conflict less")],
            narration="Checkpoint. What does a surviving mutant tell you? And why integrate changes often?",
            answers_narration="That the suite cannot tell a wrong program from the right one. And small, frequent merges "
                              "conflict far less than big, late ones.")


_ = (DATA, KERN)
