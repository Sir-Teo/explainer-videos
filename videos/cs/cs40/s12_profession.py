from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs40.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table)


class Profession(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.licenses()
        self.failures()
        self.obligations()

    def way_in(self):
        with self.voiceover(
            "A surgeon needs a licence. So does a pilot, and in many countries whoever rewires your house. "
            "<bookmark mark='a'/> But the program inside the operating theatre, or the cockpit? In most places, "
            "nobody who writes it has to hold one. <bookmark mark='b'/> The harm it can do is just as real. "
            "<bookmark mark='c'/> So what does someone who writes programs owe to the people who depend on them?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("stethoscope + plane + plug"), r"these need a licence"),
                B.Panel(picture("code_page > ?"), r"and the program inside?"),
                B.Panel(picture("hospital + code_page"), r"the harm is just as real"),
                B.Panel(B.row(D.person(2.3), B.arrow(), B.people(10, '#5AC8FA', 1.8, 5, None), buff=0.8), r"what do they owe us?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"The profession", r"What do software engineers owe, \ and to whom?", lit=(1985, 2018), extra=((1989, r"the GNU GPL"), (1992, r"the ACM Code of Ethics"),
                                                     (2018, r"the GDPR")), part=PART, said="Chapter eleven. The profession.")

    def licenses(self):
        head = label(r"Licenses and open source", font_size=36).to_edge(UP, buff=0.3)
        rows = [[r"permissive", r"MIT, \ BSD, \ Apache 2.0", r"use, \ change, \ sell; \ keep the notice \ (Apache: "
                 r"also a patent grant)"],
                [r"weak copyleft", r"LGPL, \ MPL", r"changes to \textit{that code} must stay open"],
                [r"copyleft", r"GPL", r"distribute a derived program, \ distribute its source under the GPL"],
                [r"network copyleft", r"AGPL", r"running it as a service counts as distributing"]]
        tab = grid_table([r"kind", r"examples", r"the obligation"], rows, widths=[2.6, 3.0, 7.0], row_h=0.58,
                         font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        for i, c in zip(range(1, 5), (YES, HEAD, NO, NO)):
            tab.cells[i][0].set_color(c)
        lines = VGroup(
            wrapped_label(r"almost every program today is mostly other people's code: \ dependency licenses are "
                          r"legal obligations, \ checked in the build \ (Part 41)", 12.4, font_size=21, color=WHITE),
            wrapped_label(r"the economics: \ a few volunteers maintain code that much of industry relies on; \ the "
                          r"2014 Heartbleed bug sat in OpenSSL, \ then kept up by a handful of people", 12.4,
                          font_size=21, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Almost every program today is mostly other people's code, and that code comes with conditions. "
            "<bookmark mark='a'/> Some licences, like MIT and Apache, let you use, change and sell it, as long as "
            "you keep the notice. Others ask for something back. With the LGPL, your changes to the library "
            "itself must stay open. With Richard Stallman's GPL, if you hand out a program built on the code, you "
            "must share its source on the same terms. And the AGPL says the same even if people only use your "
            "program over the internet. <bookmark mark='b'/> These are legal obligations, and a build can check "
            "them. <bookmark mark='c'/> And here's an oddity. Code that much of industry depends on is often kept "
            "up by a few volunteers. When the Heartbleed bug was found in 2014, in the library that secured a "
            "large part of the web, a handful of people were looking after it."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()

    def obligations(self):
        with self.voiceover(
            
            
            "So here are some obligations beyond the code. <bookmark mark='a'/> Privacy: collect only the data "
            "you need, use it only for that, and delete it when you're done. The European Union made that law in "
            "2018. <bookmark mark='b'/> Accessibility: make software that works with a screen reader, with a "
            "keyboard alone, and with captions. Many countries require it, and everyone benefits. <bookmark "
            "mark='c'/> Safety: in the nineteen eighties, a radiation machine called the Therac-25 gave patients "
            "massive overdoses. Earlier models had hardware to prevent that. In this one, software had taken over "
            "the job, and it had a race condition. Nancy Leveson's investigation is still required reading. "
            "<bookmark mark='d'/> The ACM's Code of Ethics asks computing professionals to avoid harm, be honest, "
            "respect privacy, and examine the risks of their systems thoroughly. None of this is separate from "
            "engineering. The safest systems come from people who assume that their own code, like all code, "
            "contains bugs."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("code_page", 2.4), B.arrow(), B.people(6, DATA, h=1.3, cols=3), buff=0.8), r"obligations beyond the code", HEAD),
                B.Panel(B.row(pix.cells((r"name", "", "", ""), colors=[HEAD, GREY_D, GREY_D, GREY_D], side=1.5, size=44), B.pic("lock", 2.0), buff=0.8), r"privacy: take only what you need, then delete it", HEAD),
                B.Panel(B.row(*[B.named(B.pic(n, 1.8), t, YES, 48) for n, t in (("eye_crossed", r"unseen"), ("speech", r"captioned"))], pix.box(r"Tab", YES, 64, w=2.0, h=1.6), buff=1.2), r"accessibility: it works for everyone", YES),
                B.Panel(B.row(B.pic("shock", 2.4), B.named(label(r"Therac-25", font_size=90, color=NO), r"1985--87", GREY_A, 56), buff=1.0), r"safety: a race condition, and massive overdoses", NO),
                B.Panel(B.row(D.book(2.1, LAM), pix.over(*[label(t, font_size=56, color=LAM) for t in (r"avoid harm", r"be honest", r"respect privacy")], buff=0.25, align=LEFT), buff=0.9), r"the ACM's Code of Ethics", LAM),
            ])
        self.clear_scene()

    def failures(self):
        self.ask(r"Horizon showed shortfalls at post office counters. \\ The cause was...", [r"theft",
                 r"bugs in the software"], 1,
                 say="The Post Office's Horizon system showed money missing at branch counters, and hundreds were prosecuted. What was the cause?",
                 reveal="Bugs in the software, which the Post Office insisted were impossible.")
        with self.voiceover(
            
            "This is about real people. <bookmark mark='a'/> From 1999, an accounting system called Horizon "
            "showed money missing at the counters of British post offices. More than nine hundred sub-postmasters "
            "were prosecuted for theft and false accounting, most of them by the Post Office itself. Courts "
            "presumed that the computer was right. <bookmark mark='b'/> In 2019 a High Court judgment found that "
            "Horizon had bugs, errors and defects that could cause such shortfalls. Convictions have since been "
            "overturned, some after the people convicted had died. <bookmark mark='c'/> In 2018 and 2019 two "
            "Boeing 737 MAX aircraft crashed, and three hundred and forty-six people were killed. The "
            "flight-control software had acted on a single faulty sensor, and pilots had been told too little "
            "about it. <bookmark mark='d'/> So ask for evidence, be honest about the risks, and never let "
            "everything rest on one point, whether it's a sensor or a presumption."
        ) as vo:
            B.storyboard(self, vo, ["a", "More than nine hundred", "In 2019 a", "c", "d"], [
                B.Panel(B.pair(D.person(2.2), D.laptop(2.4), h=2.6, w=3.6, buff=0.7), r"people pay when software is wrong"),
                B.Panel(B.pair(D.shop(2.0), D.laptop(2.4), D.gavel(), h=2.2, w=3.0, buff=0.6), r"the computer said money was missing"),
                B.Panel(B.named(B.pair(B.say_(r"$900+$", "#4CD98A"), h=2.9, w=5.0), r"prosecuted", size=40), r"from 1999: the Post Office's Horizon"),
                B.Panel(B.pair(D.gavel(), D.laptop(2.4), h=2.6, w=3.6, buff=0.7), r"2019: the court finds the bugs"),
                B.Panel(B.row(D.plane(3.0), D.plane(3.0), B.named(B.pair(B.say_(r"346", "#FF9F43")), r"people", size=40), buff=0.9), r"two crashes, one faulty sensor"),
                B.Panel(B.row(D.magnifier(), B.named(B.pair(B.crossed(B.say_(r"1", "#48D6C8"))), r"sensor", size=40), buff=0.9), r"evidence, honest reviews, never one point of failure"),
            ])
        self.clear_scene()


_ = (DATA, KERN)
