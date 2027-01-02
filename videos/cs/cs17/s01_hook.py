from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, big, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.cloakroom()
        self.flood()
        self.ledger()
        self.title(PART)

    def cloakroom(self):
        with self.voiceover(
            "Leave your coat at a theatre, and you get a ticket with a number. <bookmark mark='a'/> Two hours "
            "later you hand it back, and your coat is there in seconds. Nobody searched. Nobody walked along the "
            "rail, looking. <bookmark mark='b'/> The number says where to go. <bookmark mark='c'/> A computer "
            "does the same with words. It turns the letters of a word into a number, and goes straight to that "
            "hook. <bookmark mark='d'/> It is as quick with ten million words as with ten. How can finding "
            "something take no longer when there is more to look through?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("tshirt > ticket"), r"leave a coat, get a number"),
                B.Panel(picture("ticket > tshirt"), r"nobody had to search"),
                B.Panel(picture("rail"), r"the number says which hook"),
                B.Panel(B.row(B.say_(r'whale', '#5AC8FA', 110), B.arrow(), pix.box(r'hash', HEAD, 60), B.arrow(), B.say_(r'42', '#4CD98A', 130), buff=0.5), r"from a word to a place"),
                B.Panel(B.row(B.say_(r'10', '#FFD166', 120), B.say_(r'or'), B.say_(r'10{,}000{,}000', '#4CD98A', 120), buff=0.6), r"how can more take no longer?"),
            ])
        self.clear_scene()

    def flood(self):
        with self.voiceover(
            "It has a weak spot. In December 2011 two researchers showed that one message, eight megabytes long, "
            "could keep a web server's processor busy for nearly five hours. <bookmark mark='a'/> It was full of "
            "words, each chosen so that the recipe gave it the same number. <bookmark mark='b'/> Every coat went "
            "on the same hook, and the server was back to searching through the pile."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(picture("envelope > server_rack > hourglass"), r"one message, nearly five hours"),
                B.Panel(B.row(B.pair(*[B.say_(w, '#5AC8FA', 80) for w in (r'word', r'word', r'word')]), B.arrow(), B.say_(r'42', '#FF7A7A', 150), buff=0.6), r"every word, the same number"),
                B.Panel(picture("tshirt*6 > hanger"), r"every coat on one hook"),
            ])
        self.clear_scene()

    def ledger(self):
        d = load("hook")
        led = d["ledger"]
        head = label(r"Row 7 projection: \ sort, \ then count", font_size=36).to_edge(UP, buff=0.35)
        rows = led + [{"part": 17, "label": r"a hash table"}]
        tab = ledger_table(rows, shown=len(led), highlight=(len(led) - 1,), font_size=29, row_h=0.5, bar_width=5.0,
                           label_width=5.4).move_to(DOWN * 0.1)
        cap = label(rf"{human_time(d['v1_seconds'])} \ projected on one core: \ {big(d['v1_cmp'])} comparisons of words",
                    font_size=32, color=COST).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "How do you find one word among fifty-eight thousand, without looking through the others? <bookmark "
            "mark='a'/> Part 16 sorted the words first and then counted them, and brought the Job to about five "
            "seconds on one core. That's a projection, from full-corpus counts and a fitted model of the machine. "
            "<bookmark mark='b'/> It still cost just under a hundred million comparisons of words. But the Job "
            "never needed the words in order. It only needed to find each word's count."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis), FadeIn(tab.rows))
            vo.wait_until("a")
            self.play(Indicate(tab.rows[len(led) - 1], color=COST))
            vo.wait_until("b")
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()
