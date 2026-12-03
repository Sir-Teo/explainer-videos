from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403

STEPS = [("sweep", "read the filings and the official statistics first", OLD),
         ("register", "enter every figure with its source and date", NEW),
         ("extract", "keep the data you use, with its licence", CORE),
         ("drivers", "find the unit and the few numbers that move it", LIVE),
         ("model", "build it, and lay it beside the filings", CASH),
         ("back-test", "score it on periods it never saw", BET),
         ("call", "write a forecast: probability, rule, date", DEAD),
         ("score", "when the date comes, publish the result", PAPER)]


class Machines(VoiceoverScene):
    def construct(self):
        card(self, 9, "Machines, and the method", "What does a language model change about this work?",
             "Chapter nine. Machines, and the method. What does a language model change about this work?",
             lit=("change", "moat"))
        self.study()
        self.withdrawn()
        self.cando()
        self.method()
        self.register()
        self.lesson_()

    def study(self):
        q = quote(["'Even without narrative or industry-specific information,",
                   "the LLM outperforms financial analysts in its ability",
                   "to predict earnings changes directionally.'"],
                  "Kim, Muhn and Nikolaev, working paper, first posted 25 July 2024", size=23)
        q.move_to([0, 0.5, 0])
        src = source("arXiv:2407.17866, version 1 abstract", size=12)
        beat(self,
             "<bookmark mark='a'/> In July 2024 three accounting researchers posted a paper that travelled fast. They gave "
             "a large language model companies' financial statements, standardized and with the names removed, and asked "
             "it whether each company's earnings would rise or fall. "
             "<bookmark mark='b'/> Their abstract said the model outperformed financial analysts at calling the direction, "
             "and matched a specialist machine-learning model.",
             base=[src], steps=[VGroup(), q])

    def withdrawn(self):
        dates = VGroup()
        for d, what, col in (("25 July 2024", "first version posted", LIVE), ("10 November 2024", "second version", CORE),
                             ("20 February 2025", "withdrawn", DEAD)):
            dot = Dot(radius=0.1, color=col)
            t = VGroup(tx(d, 17, col, bold=True), tx(what, 15, WHITE)).arrange(DOWN, buff=0.08)
            dates.add(VGroup(dot, t.next_to(dot, DOWN, buff=0.2)))
        dates.arrange(RIGHT, buff=2.2).move_to([0, 1.4, 0])
        line = Line(dates[0][0].get_center(), dates[-1][0].get_center(), color=GREY_B, stroke_width=2)
        q = quote(["'A co-author identified inconsistencies in the data and analyses",
                   "while attempting to replicate past analyses from the working paper.'"],
                  "the paper's record on arXiv, 20 February 2025", size=21)
        q.move_to([0, -1.2, 0])
        src = source("arXiv:2407.17866, submission history and comments", size=12)
        beat(self,
             "<bookmark mark='a'/> Then this. A second version followed in November. <bookmark mark='b'/> On the twentieth "
             "of February 2025 the authors withdrew the paper: one of them, trying to reproduce earlier results, had found "
             "inconsistencies in the data and the analyses, and they were reviewing the findings. Whether machines read "
             "accounts better than analysts is still an open question. That the most famous answer was withdrawn is a lesson "
             "of its own: a claim is worth its replication.",
             base=[src, line, dates[:2]], steps=[VGroup(), VGroup(dates[2], q)])

    def cando(self):
        left = VGroup(tx("what a model does well", 21, LIVE, bold=True),
                      tx("reads a 10-K in seconds, and finds the item", 16, WHITE),
                      tx("drafts the primer and the summary", 16, WHITE),
                      tx("writes the code for a model or a back-test", 16, WHITE),
                      tx("compares a hundred filings at once", 16, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        right = VGroup(tx("what it does not do", 21, DEAD, bold=True),
                       tx("know what nobody wrote down", 16, WHITE),
                       tx("visit a store, or hear a supplier's hesitation", 16, WHITE),
                       tx("carry the responsibility for a call", 16, WHITE),
                       tx("refuse to give a number it cannot source", 16, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        VGroup(left, right).arrange(RIGHT, buff=1.2, aligned_edge=UP).move_to([0, 0.0, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> What does a language model change? Our judgement, for what it is worth: it reads a long filing in "
             "seconds and finds the paragraph about the fifty-third week. It drafts the primer, writes the code for a "
             "model and a back-test, and compares a hundred filings at once. The slow, cheap parts of the job get fast and "
             "cheaper. <bookmark mark='b'/> What it does not do: know what nobody wrote down, stand in a store, or hear the "
             "hesitation in a supplier's voice. It carries no responsibility for a call. And left to itself it will give a "
             "confident number with no source. So the rules of the craft matter more, not less.",
             base=[tag], steps=[left, right])

    def method(self):
        boxes = VGroup()
        for i, (name, what, col) in enumerate(STEPS):
            b = RoundedRectangle(corner_radius=0.08, width=2.9, height=1.25, stroke_color=col, stroke_width=2.5,
                                 fill_color="#1A2130", fill_opacity=1)
            t = VGroup(tx(f"{i + 1}. {name}", 17, col, bold=True), tx(what, 12, WHITE)).arrange(DOWN, buff=0.1)
            if t.width > 2.7:
                t.scale_to_fit_width(2.7)
            t.move_to(b)
            boxes.add(VGroup(b, t))
        top = VGroup(*boxes[:4]).arrange(RIGHT, buff=0.35)
        bot = VGroup(*boxes[4:]).arrange(RIGHT, buff=0.35)
        VGroup(top, bot).arrange(DOWN, buff=0.6).move_to([0, -0.2, 0])
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, stroke_width=3, color=GREY_B,
                                max_tip_length_to_length_ratio=0.3) for i in (0, 1, 2, 4, 5, 6)])
        down = Arrow(boxes[3].get_bottom(), boxes[4].get_top(), buff=0.05, stroke_width=3, color=GREY_B,
                     max_tip_length_to_length_ratio=0.03)
        hd = tx("The films' method, as a procedure anyone can run", 21, NEW, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' standard (SYLLABUS 1.2-1.3), restated", size=12)
        beat(self,
             "<bookmark mark='a'/> So here is the method behind these films, restated as a procedure anyone can run, with or "
             "without a machine. Sweep the sources: the latest filings and the official statistics first. Enter every "
             "figure you will use in a register, with its source and the date it describes. Keep the data you use, with "
             "its licence. Find the unit and the few drivers that move it. <bookmark mark='b'/> Build a model, and lay it "
             "beside the filings until it agrees. Back-test it on periods it never saw. Write down a forecast with a "
             "probability, a rule for scoring it and a date. And when the date comes, publish the score, especially when "
             "it is bad.",
             base=[hd, tag], steps=[VGroup(top, *arrows[:3]), VGroup(down, bot, *arrows[3:])])

    def register(self):
        G = R["register"]
        c = stat_cards([(f"{G['part']}", "Register rows behind this part", NEW),
                        (f"{G['total']:,}", "in the series' Register so far", CORE),
                        (f"{G['parts']}", "parts covered", LIVE)], y=0.4, size=38, span=11.0)
        src = source("explainer/industry/register.py and data/rows_pNN.py", size=12)
        beat(self,
             f"<bookmark mark='a'/> The register is the guard against the confident number. Behind this part are "
             f"{G['part']} rows, each a figure with its definition, its source and the date it was checked. "
             f"<bookmark mark='b'/> Across the series there are {G['total']:,}, <bookmark mark='c'/> covering "
             f"{G['parts']} parts so far. A machine can help fill it. It cannot be allowed to skip it.",
             base=[src], steps=list(c))

    def lesson_(self):
        lesson(self, "Machines, and the method",
               [("the famous study of machines beating analysts was withdrawn", DEAD),
                ("a model makes reading, drafting and coding fast", LIVE),
                ("it does not know what nobody wrote, or carry the call", OLD),
                ("so the rules matter more: source, back-test, call, score", NEW)],
               "<bookmark mark='a'/> The best-known evidence that machines beat analysts was withdrawn for checking. "
               "<bookmark mark='b'/> Language models make the reading, drafting and coding fast. <bookmark mark='c'/> They "
               "do not know what nobody wrote down, and they do not carry the call. <bookmark mark='d'/> So the rules of "
               "the craft matter more than ever: source every number, back-test, write the call down, and score it.")
