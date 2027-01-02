from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs15.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, bar_chart,
                                   grid_table, load, mono, words)


class Generations(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.hypothesis()
        self.nursery()
        self.barrier()

    def way_in(self):
        with self.voiceover(
            "Look at a hall table. There's a flyer from this morning, and a bowl that has been there for thirty "
            "years. <bookmark mark='a'/> Which one will be gone tomorrow? You'd guess the flyer, and you'd nearly "
            "always be right. <bookmark mark='b'/> So you clear the new post every day, and hardly ever think "
            "about the bowl. <bookmark mark='c'/> Could a program tidy its memory in that way?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope + teacup"), r"one is new, one is old"),
                B.Panel(picture("envelope > ?"), r"which goes first?"),
                B.Panel(B.row(B.pic('envelope', 2.1), B.pic('calendar', 2.2), B.say_(r'daily', '#FFD166', 90), buff=0.6), r"clear the new things often"),
                B.Panel(picture("brain > chip"), r"is it true of memory?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Generations", r"Do most objects die young?", lit=(1984,), extra=((1984, r"Ungar: \ generation scavenging"),), part=PART, said="Chapter nine. Generations.")

    def hypothesis(self):
        self.ask(r"Most objects die...", [r"young", r"old"], 0,
                 say="In most programs, do objects tend to die young, or live long?",
                 reveal="Most die young, which is what generational collectors bet on.")
        d = load("gen")
        head = label('Sampling ages, not measuring death', font_size=34).to_edge(UP, buff=.3)
        sv = d["survival"]
        def age(a):
            return str(a) if a < 1000 else str(a//1000)+"k"
        ch = bar_chart([100*r["fraction"] for r in sv], [age(r["age"]) for r in sv],
                       [YES]+[DATA]*(len(sv)-1), height=2.1, bar_w=.43, gap=.22,
                       fmt_=lambda v: str(round(v,1))+chr(92)+'%', font_size=14).move_to(LEFT*3.3+UP*.5)
        xl = label('last-observed-live age; later words allocated', font_size=17, color=GREY_B).next_to(ch, DOWN, buff=.2)
        yl = label('fraction with observed age above threshold', font_size=18, color=GREY_B).next_to(ch, UP, buff=.2)
        obs=d['observations']
        side = VGroup(
            VGroup(label('never observed at a collection',font_size=20,color=YES),
                   mono(f"{100*obs['never_observed_at_collection']/d['objects']:.1f}%",23,YES)).arrange(DOWN,buff=.1),
            label('zero recorded age can still mean live',font_size=21,color=HEAD),
            VGroup(label('reachable at end: end-censored',font_size=20,color=DATA),
                   mono(str(obs['reachable_at_end']),22,DATA)).arrange(DOWN,buff=.1),
            label('generational hypothesis: test each workload',font_size=19,color=GREY_A),
        ).arrange(DOWN,buff=.22).move_to(RIGHT*3.6+UP*.4)
        axis=Arrow(LEFT*5.5,RIGHT*5.5,buff=0,color=GREY_B,stroke_width=2)
        birth=Dot(LEFT*4.4,color=DATA);end=Dot(RIGHT*4.3,color=YES)
        tl=VGroup(axis,birth,end,
            label('allocate three list cells',font_size=18,color=DATA).next_to(birth,UP,buff=.15),
            label('no collections in this run',font_size=18,color=GREY_A).next_to(axis,UP,buff=.2),
            label('result still reachable',font_size=18,color=YES).next_to(end,UP,buff=.15),
            label('all three recorded ages = 0',font_size=19,color=HEAD).next_to(axis,DOWN,buff=.2)
        ).move_to(DOWN*2.6)
        tl.add(label('separate run: [1;2;3]', font_size=18, color=GREY_A).move_to(DOWN*1.7))
        with self.voiceover(
            (
            
            "Do new things really die first? Let's look. <bookmark mark='a'/> For every object in the Job, we "
            "noted when it was made, and the last time the cleaner saw it alive. Here are the ages. They're at "
            "least this old. We can't see the exact moment when a thing dies. <bookmark mark='b'/> There's a trap "
            "here. In this tiny run nobody cleaned at all, so every age says zero, and yet all three objects are "
            "still alive. Not seen doesn't mean dead. <bookmark mark='c'/> And some were still alive at the end, "
            "so they're counted separately. <bookmark mark='d'/> In many programs, most objects do die young. "
            "It's called the generational hypothesis. It's a habit, and not a law."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(yl), FadeIn(xl))
            vo.wait_until("a")
            self.play(FadeIn(ch.names), FadeIn(ch[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in ch.bars], lag_ratio=0.1), FadeIn(ch.vals),
                      FadeIn(side[:2]), FadeIn(tl))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def nursery(self):
        d = load("gen")
        tr = load("tracing")
        head = label(r"A nursery for the young", font_size=34).to_edge(UP, buff=0.3)
        boxes = VGroup(
            VGroup(Rectangle(width=2.6, height=1.0, color=YES, stroke_width=2.5).set_fill(YES, 0.1),
                   label(r"nursery", font_size=22, color=YES)),
            VGroup(Rectangle(width=7.0, height=1.0, color=DATA, stroke_width=2.5).set_fill(DATA, 0.08),
                   label(r"old space", font_size=22, color=DATA)),
        )
        for b in boxes:
            b[1].move_to(b[0])
        boxes.arrange(RIGHT, buff=0.8).next_to(head, DOWN, buff=0.5)
        prom = CurvedArrow(boxes[0].get_top(), boxes[1].get_top() + LEFT * 2.5, angle=-0.8, color=GREY_B,
                           stroke_width=2.2, tip_length=0.14)
        pl = label(r"survivors promoted", font_size=18, color=GREY_B).next_to(prom, UP, buff=0.05)
        sel = [r for r in d["rows"] if r["nursery"] in (1024, 4096, 16384, 32768)]
        rows = [[words(r["nursery"]), str(r["minor"]), f"{100 * r['survival']:.0f}\\%", str(r["major"]),
                 words(r["work"])] for r in sel]
        tab = grid_table([r"nursery, \ words", r"minor collections", 'promoted words / used words', r"major", r"work, \ words"],
                         rows, widths=[2.6, 2.8, 2.2, 1.6, 2.4], row_h=0.48, font_size=20).next_to(boxes, DOWN,
                                                                                               buff=0.5)
        g = next(r for r in tr["rows"] if r["collector"] == "generational")
        c = tr["rows"][0]
        res = label(rf"in the same memory as chapter 7's table: \ {words(g['work'])} words of work against "
                    rf"Cheney's {words(c['work'])}, \ and a shorter longest pause", font_size=20,
                    color=COST).next_to(tab, DOWN, buff=0.35)
        pts = label(r"collect the nursery often and cheaply; \ the old space, \ rarely", font_size=22,
                    color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "So give the new things a small room of their own, the nursery. <bookmark mark='a'/> When it's full, "
            "carry out the few that are still wanted into the old room, and the nursery is empty again. Only when "
            "the old room fills up do we tidy everything. <bookmark mark='b'/> The table tries different sizes. "
            "The percentage says how much of each nursery had to be kept. The smaller it is, the better the guess "
            "was. <bookmark mark='c'/> Below, we gave both methods the same memory in total, and counted words "
            "moved, and the longest wait. <bookmark mark='d'/> Many languages work like this, but not all of "
            "them. Go chose not to. It depends on how your programs behave."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(boxes))
            vo.wait_until("a")
            self.play(Create(prom), FadeIn(pl))
            vo.wait_until("b")
            self.play(FadeIn(tab))
            vo.wait_until("c")
            self.play(FadeIn(res))
            vo.wait_until("d")
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()

    def barrier(self):
        d = load("gen")
        head = label(r"The catch: \ old objects that point at young ones", font_size=34).to_edge(UP, buff=0.3)
        old = VGroup(Rectangle(width=1.6, height=0.8, color=DATA, stroke_width=2.5).set_fill(DATA, 0.12),
                     mono("old", 18, DATA))
        yng = VGroup(Rectangle(width=1.6, height=0.8, color=YES, stroke_width=2.5).set_fill(YES, 0.12),
                     mono("young", 18, YES))
        for b in (old, yng):
            b[1].move_to(b[0])
        VGroup(old, yng).arrange(RIGHT, buff=4.2).next_to(head, DOWN, buff=1.1)
        ar = Arrow(old.get_right(), yng.get_left(), buff=0.05, color=NO, stroke_width=3, tip_length=0.16)
        store = mono("old.field = young", 18, NO).next_to(ar, UP, buff=0.2)
        pts = VGroup(
            label(r"a minor collection scans only the roots and the nursery: \ this pointer would be missed",
                  font_size=21, color=GREY_A),
            label(r"a \textbf{write barrier}: \ a few instructions on every pointer store, \ recording such "
                  r"fields in a \textbf{remembered set}", font_size=21, color=GREY_A),
            label(r"HotSpot and V8 mark ``cards'' of the old space as dirty, \ and scan only those", font_size=21,
                  color=GREY_A),
            label(rf"in the $\lambda$-core: \ {d['rows'][0]['barrier_hits']} barrier hits. \ An object is never "
                  r"changed after it is made, \ so an old object cannot point at a younger one", font_size=21,
                  color=YES),
            label('immutability removes this mutation barrier in our model; collection still costs work', font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "There's a catch. <bookmark mark='a'/> Suppose an old object is made to point at a new one. If we "
            "only look in the nursery, we'd miss that pointer, and throw away something that's still wanted. "
            "<bookmark mark='b'/> So every time the program stores a pointer, a tiny piece of extra code makes a "
            "note: an old thing now points at a new one. The cleaner reads those notes. That extra code is called "
            "a write barrier. <bookmark mark='c'/> In our little language, nothing ever changes once it's made. A "
            "new thing can only point at things that were there before it. So it never happens, and we counted "
            "zero notes. <bookmark mark='d'/> Most languages let you change things, and pay that toll on every "
            "store."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(old), FadeIn(yng))
            vo.wait_until("a")
            self.play(GrowArrow(ar), FadeIn(store), FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1:3]))
            vo.wait_until("c")
            self.play(FadeIn(pts[3]))
            vo.wait_until("d")
            self.play(FadeIn(pts[4]))
        self.wait(0.3)
        self.clear_scene()
