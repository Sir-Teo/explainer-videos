from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs33.common import (LAM, NO, PART, YES, grid_table, load, mono, num)


class Tm(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tm()
        self.messages()

    def way_in(self):
        with self.voiceover(
            "Do a hard sum in pencil first. <bookmark mark='a'/> If nobody has changed the numbers by the time "
            "you finish, go over it in ink. <bookmark mark='b'/> If they have, rub it out and start again. "
            "<bookmark mark='c'/> No queue, no key, no asking for permission. Could programs work in pencil, so "
            "that nobody has to write another lock?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'$37 \times 48$', GREY_B, 130)), r"in pencil first"),
                B.Panel(picture("quill > seal"), r"nothing changed? ink it"),
                B.Panel(picture("repeat"), r"changed? rub it out, try again"),
                B.Panel(picture("!lock"), r"no more locks?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Transactional memory, \ channels and actors", r"Can we stop writing locks altogether?", lit=(1973, 1978, 1993), extra=((1973, r"Hewitt: \ actors"), (1978, r"Hoare: \ CSP"),
                                   (1993, r"Herlihy and Moss: \ transactional memory")), part=PART, said="Chapter thirteen. Transactional memory, channels, and actors.")

    def tm(self):
        self.ask(r"Hardware transactional memory, in Intel chips since 2013. \\ Today it is...", [r"everywhere",
                 r"mostly disabled"], 1,
                 say="Intel shipped hardware transactional memory in 2013. How widely is it used today?",
                 reveal="It's mostly switched off, after bugs and side-channel attacks.")
        with self.voiceover(
            
            "What if the hardware could do the pencil part? <bookmark mark='a'/> That's transactional memory, "
            "proposed by Herlihy and Moss in 1993. You mark a block of code. It runs with its writes kept "
            "private, and commits them all at once at the end. <bookmark mark='b'/> If another core touches the "
            "same cache lines in the meantime, the transaction is thrown away and starts again. <bookmark "
            "mark='c'/> This machine has Intel's version. We ran a million tiny transactions, and all but "
            "seventy-three committed. <bookmark mark='d'/> But it has had a hard life. A bug forced Intel to "
            "disable it on its 2014 processors. In 2019 it turned out to leak data, and was switched off by "
            "default. Intel's consumer processors no longer have it. <bookmark mark='e'/> And some transactions "
            "never succeed, say because the data doesn't fit in the cache. So you still need an ordinary lock to "
            "fall back on."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(pix.box("atomic", "#F6C453", 72), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"just say: do this all at once"),
                B.Panel(pix.over(pix.cells(["x", "y", "z"], color="#8B95A7"), pix.cells(["x", "y", "z"], lit=(0, 1, 2), hue="#5BC98C"), buff=0.6), r"work in private, then show it all"),
                B.Panel(B.pair(B.pic("explosion"), B.pic("repeat"), h=2.6, w=3.6, buff=0.7), r"someone touched it? start again"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1{,}000{,}000", "#B79CFF")), r"tried", size=40), B.named(B.pair(B.say_(r"73", "#B79CFF")), r"failed", size=40), buff=0.9), r"on this machine"),
                B.Panel(B.pair(D.chip(1.6), B.crossed(B.pic("shield_check")), h=2.6, w=3.6, buff=0.7), r"bugs, leaks, and switched off"),
                B.Panel(B.then(B.pair(B.pic("repeat")), B.pair(B.pic("lock"))), r"it may never succeed: keep a lock ready"),
            ])
        self.clear_scene()

    def messages(self):
        head = label(r"Share by communicating", font_size=36).to_edge(UP, buff=0.3)
        tab = grid_table([r"model", r"the idea", r"in practice"], [
            [r"CSP \ (Hoare 1978)", r"processes share nothing; \ they meet on \textbf{channels}",
             r"Go's \texttt{chan} and \texttt{select}; \ Occam"],
            [r"actors \ (Hewitt 1973)", r"each actor has a mailbox and handles one message at a time",
             r"Erlang \ (1986): \ telephone switches; \ Akka"],
            [r"async / await", r"one thread, \ many tasks, \ switching only at \texttt{await}",
             r"C\# \ (2012), \ JavaScript, \ Python, \ Rust's tokio"],
        ], widths=[3.2, 5.8, 4.4], row_h=0.7, font_size=19, mono_cols=())
        tab.next_to(head, DOWN, buff=0.5)
        go = VGroup(mono("results := make(chan int)", 19, WHITE),
                    mono("go func() { results <- work() }()", 19, WHITE),
                    mono("x := <-results          // wait for it", 19, YES)).arrange(DOWN, aligned_edge=LEFT,
                                                                                     buff=0.08)
        lines = VGroup(
            label(r"``Do not communicate by sharing memory; \ share memory by communicating'' \ (Go's proverb)",
                  font_size=20, color=WHITE),
            label(r"no shared variables, \ no data races; \ but deadlock is still possible: \ two actors each waiting "
                  r"for the other", font_size=20, color=NO),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.4)
        go.next_to(lines, UP, buff=0.35)
        with self.voiceover(
            "Another answer is to stop sharing memory. <bookmark mark='a'/> In Hoare's communicating sequential "
            "processes, from 1978, processes share nothing and meet only on channels: a send waits for a matching "
            "receive. Go's channels come straight from it. <bookmark mark='b'/> In Hewitt's actors, each actor owns "
            "its state and a mailbox, and handles one message at a time. Erlang, built at Ericsson for telephone "
            "switches, runs millions of them. <bookmark mark='c'/> And async and await interleave many tasks on one "
            "thread, switching only at the points the programmer marks, which makes most races impossible. <bookmark "
            "mark='d'/> Go's proverb puts it well: do not communicate by sharing memory; share memory by "
            "communicating. <bookmark mark='e'/> Data races disappear. Deadlock does not: two actors can each wait for "
            "a message from the other forever."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            for mk, r in zip("abc", tab.cells[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(VGroup(*r)))
            vo.wait_until("d")
            self.play(FadeIn(go), FadeIn(lines[0]))
            vo.wait_until("e")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()
