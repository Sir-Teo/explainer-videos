from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, draw_graph, grid_table, load,
                                   mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.dijkstra()
        self.barrier()
        self.flow()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "A teacher has marked a pile of exams. To tell everybody their mark, there's no need to put the pile "
            "in order. <bookmark mark='a'/> Dijkstra's method does it anyway: it finds the places in order, from "
            "the nearest to the farthest. <bookmark mark='b'/> Sorting takes time. <bookmark mark='c'/> So if "
            "nobody asked for the order, could you find all the distances faster? For decades, nobody could."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("exam > p3"), r"everybody gets a mark"),
                B.Panel(picture("steps"), r"this method also sorts"),
                B.Panel(picture("hourglass"), r"and sorting costs time"),
                B.Panel(picture("!steps > ?"), r"could you skip the sorting?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Research results: \ models and dates", r"Was Dijkstra the end of the story?", lit=(2024,), extra=((2022, r"almost-linear max flow"), (2024, r"universal optimality"),
                                                (2025, r"the sorting barrier broken"), (2026, r"improved directed bound")), part=PART, said="Chapter sixteen. Selected research results, with their models and dates.")

    def dijkstra(self):
        head = label(r"Distance vector or distance order?",font_size=34).to_edge(UP,buff=.3)
        graph,_,_=draw_graph({'s':(-5.4,1.4),'a':(-3.6,2.3),'b':(-3.6,1.4),'c':(-3.6,.5)},
                            [('s','a'),('s','b'),('s','c')],directed=True,
                            weights={('s','a'):7,('s','b'):2,('s','c'):5})
        tab=grid_table([r"requested output",r"same distances, different order"],
                       [[r"distance vector",r"a: 7, b: 2, c: 5"],[r"distance ordering",r"b: 2, c: 5, a: 7"]],
                       widths=[2.8,4.5],row_h=.55,font_size=21,mono_cols=(),
                       colors=[[DATA,DATA],[HEAD,HEAD]]).move_to([2.2,1.45,0])
        steps=VGroup(
            label(r"standard Dijkstra also outputs a nondecreasing distance order",font_size=21,color=GREY_A),
            label(r"comparison lower bound: some graph families encode sorting; not every fixed graph",font_size=21,color=GREY_A),
            label(r"2024 universal optimality: fixed graph, worst arc lengths, distance-ordering task",font_size=21,color=YES),
            label(r"requires the specified working-set heap; our Python heap is an ordinary binary heap",font_size=21,color=LAM),
            label(r"distance-only algorithms have a different output requirement",font_size=22,color=HEAD),
        ).arrange(DOWN,buff=.2).move_to([0,-1.65,0])
        if steps.width>12.8:steps.scale_to_fit_width(12.8)
        with self.voiceover(
            "Do you want the distances, or the distances in order? <bookmark mark='a'/> Dijkstra gives you both. "
            "It settles the places from nearest to farthest. <bookmark mark='b'/> If you need the order, you "
            "can't always avoid the cost of sorting. But it depends on the map. <bookmark mark='c'/> In 2024 "
            "Bernhard Haeupler and his colleagues proved something remarkable. If you want the order, Dijkstra is "
            "the best you can do on every single map, for the worst lengths its roads could have. <bookmark "
            "mark='d'/> It has to use a special heap, one that's quick with things it has just seen. Ours isn't "
            "like that. <bookmark mark='e'/> And if you only want the distances? That's a different question, and "
            "it has a different answer.") as vo:
            self.play(FadeIn(head),FadeIn(graph))
            vo.wait_until('a');self.play(FadeIn(tab),FadeIn(steps[0]))
            for mark,line in zip('bcde',steps[1:]):
                vo.wait_until(mark);self.play(FadeIn(line))
        self.wait(.3);self.clear_scene()

    def barrier(self):
        self.ask(r"Directed shortest paths: \\ can anyone beat Dijkstra's $n \log n$ sorting barrier?", [r"no",
                 r"yes, since 2025"], 1,
                 say="Dijkstra's algorithm is stuck at a sorting cost of n log n. Can directed shortest paths go faster?",
                 reveal="Yes. In 2025 Duan and colleagues broke the barrier, without sorting all the distances.")
        head=label(r"Selected directed shortest-path bounds: 2025 and 2026",font_size=32).to_edge(UP,buff=.3)
        model=label(r"nonnegative real weights; deterministic; comparison-addition; distance-only output",
                    font_size=20,color=LAM).set_y(2.55)
        frame25=RoundedRectangle(width=12.4,height=1.05,corner_radius=.12,color=GREY_D,
                                 fill_color=BG,fill_opacity=1).set_y(1.55)
        name25=label(r"2025: Duan, Mao, Mao, Shu and Yin",font_size=21,color=DATA).move_to([-2.7,1.55,0])
        bound25=MathTex(r"O(m\log^{2/3}n)",font_size=34,color=YES).move_to([3.6,1.55,0])
        frame26=RoundedRectangle(width=12.4,height=1.6,corner_radius=.12,color=GREY_D,
                                 fill_color=BG,fill_opacity=1).set_y(-.05)
        name26=label(r"2026: Duan, Mao, Shu and Yin; ICALP",font_size=20,color=HEAD).set_y(.45)
        bound26=MathTex(r"O\!\left(m\sqrt{\log n}+\sqrt{mn\log n\log\log n}\right)",font_size=31,color=YES).set_y(-.05)
        sparse=MathTex(r"m=O(n):\quad O\!\left(m\sqrt{\log n\log\log n}\right)",font_size=27,color=HEAD).set_y(-.55)
        improved=VGroup(frame26,name26,bound26,sparse)
        idea=label(r"frontier reduction: limited relaxations plus selective ordering; research algorithms not implemented here",
                   font_size=19,color=GREY_A).set_y(-1.25)
        negative=VGroup(
            label(r"2022: Bernstein, Nanongkai and Wulff-Nilsen; randomized, integer weights",font_size=20,color=LAM),
            MathTex(r"O(m\log^8 n\log W)\qquad W:\text{ weight-magnitude parameter}",font_size=29,color=YES),
        ).arrange(DOWN,buff=.2).set_y(-2.4)
        with self.voiceover(
            
            "Who finally got past the cost of sorting? <bookmark mark='a'/> In 2025 Ran Duan and four colleagues "
            "did it, for maps with one-way roads and any lengths that aren't negative. <bookmark mark='b'/> The "
            "log n becomes log n to the power of two thirds. <bookmark mark='c'/> In 2026 some of them improved "
            "it again. On a map with few roads, the factor is now about the square root of log n, times a little "
            "more. <bookmark mark='d'/> The idea is to sort only a small frontier, and to handle the rest "
            "roughly. We haven't built either method. <bookmark mark='e'/> Negative lengths are another story. "
            "There's a fast method from 2022, but it flips coins, and the lengths have to be whole numbers.") as vo:
            self.play(FadeIn(head),FadeIn(model),FadeIn(frame25),FadeIn(name25))
            vo.wait_until('a');self.play(Indicate(name25,color=DATA),run_time=.7)
            vo.wait_until('b');self.play(FadeIn(bound25))
            vo.wait_until('c');self.play(FadeIn(improved))
            vo.wait_until('d');self.play(FadeIn(idea))
            vo.wait_until('e');self.play(FadeIn(negative))
        self.wait(.3);self.clear_scene()

    def flow(self):
        head=label(r"An almost-linear flow theorem needs an input model",font_size=33).to_edge(UP,buff=.3)
        tab=grid_table([r"Chen et al., 2022",r"statement scope"],
                       [[r"problem",r"exact directed maximum flow and minimum-cost flow"],
                        [r"input",r"polynomially bounded integral capacities, costs and demands"],
                        [r"asymptotic time",r"$m^{1+o(1)}$ under the stated assumptions"]],
                       widths=[3.1,9.0],row_h=.55,font_size=22,mono_cols=(),
                       colors=[[GREY_A,YES],[GREY_A,HEAD],[GREY_A,YES]]).move_to(UP * 1.5)
        captions=[r"interior-point optimization",r"approximate minimum-ratio cycles",r"dynamic graph structures"]
        boxes=VGroup()
        for i,caption in enumerate(captions):
            frame=RoundedRectangle(width=3.55,height=1.0,corner_radius=.1,color=LAM,fill_color=BG,fill_opacity=1)
            text=label(caption,font_size=20,color=GREY_A)
            if text.width>3.2:text.scale_to_fit_width(3.2)
            boxes.add(VGroup(frame,text).move_to([-4.25+4.25*i,-.7,0]))
        arrows=VGroup(*[Arrow(boxes[i].get_right(),boxes[i+1].get_left(),buff=.08,color=HEAD) for i in range(2)])
        cost=label(r"amortized subpolynomial updates; not constant work for every update",font_size=22,color=LAM).set_y(-1.65)
        scope=VGroup(
            label(r"not an arbitrary-real-input or practical wall-time guarantee",font_size=23,color=HEAD),
            label(r"a cited theorem; this episode implements Edmonds--Karp",font_size=22,color=GREY_A),
        ).arrange(DOWN,buff=.2).set_y(-2.65)
        with self.voiceover(
            "Flows had a breakthrough too. <bookmark mark='a'/> In 2022 Li Chen and colleagues found the maximum "
            "flow, exactly, in a time that grows barely faster than the network itself. The capacities have to be "
            "whole numbers, and not too large. <bookmark mark='b'/> They creep towards the answer by pushing flow "
            "round a cheap loop, again and again. The trick is a structure that finds the next good loop almost "
            "at once. <bookmark mark='c'/> It's a result about growth. It doesn't say that a program built this "
            "way would be quick on your network, and that is still being worked on.") as vo:
            self.play(FadeIn(head),FadeIn(tab))
            vo.wait_until('a');self.play(Indicate(tab,color=YES,scale_factor=1.02),run_time=.7)
            vo.wait_until('b');self.play(FadeIn(boxes),FadeIn(arrows),FadeIn(cost))
            vo.wait_until('c');self.play(FadeIn(scope))
        self.wait(.3);self.clear_scene()

    def open_(self):
        head=label(r"Open questions: specify weights, output and machine model",font_size=32).to_edge(UP,buff=.3)
        texts=[
            r"directed nonnegative-real distance-only SSSP in $O(m+n)$? comparison-addition model",
            r"practical almost-linear exact flow under useful integral-input assumptions?",
            r"general weighted APSP in $O(n^{3-\varepsilon})$ for a fixed $\varepsilon>0$?",
            r"classical general-weight TSP in $O^*((2-\varepsilon)^n)$ for fixed $\varepsilon>0$?",
        ]
        questions=VGroup()
        for i,text in enumerate(texts):
            frame=RoundedRectangle(width=12.6,height=.85,corner_radius=.1,color=GREY_D,fill_color=BG,fill_opacity=1)
            caption=label(text,font_size=22,color=GREY_A)
            if caption.width>12.0:caption.scale_to_fit_width(12.0)
            questions.add(VGroup(frame,caption).move_to([0,1.95-1.1*i,0]))
        star=label(r"$\bigstar$ research exercise: the first question; no sorted output required",font_size=22,color=HEAD).to_edge(DOWN,buff=.45)
        with self.voiceover(
            "What's still open? <bookmark mark='a'/> Can we find all the distances from one place in time "
            "proportional to the map, with one-way roads and any lengths that aren't negative? <bookmark "
            "mark='b'/> Can the new flow methods become fast in practice? <bookmark mark='c'/> Can all pairs of "
            "distances be found in a time truly below V cubed? <bookmark mark='d'/> Can the travelling salesman "
            "be solved in less than two to the n? <bookmark mark='e'/> The last exercise takes the first "
            "question, and asks you to be careful about what exactly you allow.") as vo:
            self.play(FadeIn(head),FadeIn(questions[0]))
            vo.wait_until('a');self.play(Indicate(questions[0],color=HEAD,scale_factor=1.02),run_time=.7)
            for mark,question in zip('bcd',questions[1:]):
                vo.wait_until(mark);self.play(FadeIn(question))
            vo.wait_until('e');self.play(FadeIn(star))
        self.wait(.3);self.clear_scene()
