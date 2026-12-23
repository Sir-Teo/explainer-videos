from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych50.common import *  # noqa: F403
from explainer.chapter_art import title_art


def pile(flags, pos, cols=10, cell=0.24, gap=0.05):
    """Squares stacked from the bottom: gold for a positive trial, grey for the rest."""
    g = VGroup()
    for i, f in enumerate(flags):
        r, c = divmod(i, cols)
        sq = Square(cell, stroke_width=0, fill_color=THRESH if f else "#4A505A", fill_opacity=1)
        sq.move_to([pos[0] + (c - (cols - 1) / 2) * (cell + gap), pos[1] + r * (cell + gap), 0])
        g.add(sq)
    return g


class Hook(VoiceoverScene):
    def construct(self):
        self.turner()
        self.simulated()
        self.question()
        self.part()

    def turner(self):
        tag = published_tag(r"Turner et al.\ (2008)")
        with self.voiceover(
            "In 2008 Erick Turner and colleagues put two piles side by side. <bookmark mark='a'/> In one, the "
            "seventy-four antidepressant trials registered with the US regulator. In the other, what the journals "
            "printed. <bookmark mark='b'/> By the regulator's reading, about half the trials were positive. "
            "<bookmark mark='c'/> Nearly all of those were published. Most of the others were not published at all, "
            "or were written up as if they were positive. <bookmark mark='d'/> So in the journals, almost every trial "
            "looked positive, and the average effect looked about a third larger than it was. <bookmark mark='e'/> "
            "The drugs weren't useless. The literature was filtered."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("two_docs"), D.pill_bottle(2.2), h=2.6, w=3.6, buff=0.7), r"2008: two piles of trials"),
                B.Panel(B.row(B.named(B.pair(D.capitol(2.4)), r"registered: 74", size=40), B.named(B.pair(D.newspaper(2.4)), r"printed", size=40), buff=0.9), r"the same drugs"),
                B.Panel(B.donut(0.51, "#4CD98A"), r"by the regulator's reading, half were positive"),
                B.Panel(B.then(B.pair(B.pic("funnel")), B.pair(D.newspaper(2.4))), r"the wins were printed; the rest vanished, or were spun"),
                B.Panel(B.bars([(1, r"1.0", r"all the trials", "#FF9F43"), (1.32, r"1.32", r"in the journals", "#48D6C8")], width=1.5, buff=1.6, size=48), r"the average effect grew by a third"),
                B.Panel(B.pair(D.pill_bottle(2.2), B.pic("shield_check"), B.pic("funnel"), h=2.2, w=3.0, buff=0.6), r"not useless drugs: a filtered literature"),
            ], tag=tag)
        self.clear_scene()

    def simulated(self):
        d = load("piles")
        head = heading(r"The filter, \ simulated")
        sig = np.asarray(d["sig"], bool)
        pub = np.asarray(d["pub"], bool)
        order = np.argsort(~sig)
        left = pile(sig[order], [-3.6, -2.2])
        right = pile(sig[pub][np.argsort(~sig[pub])], [3.6, -2.2])
        ll = label(rf"all {d['k']} registered trials: \ {d['k_sig']} positive", font_size=20, color=WHITE)
        ll.next_to(left, UP, buff=0.3)
        rl = label(rf"the {d['k_pub']} published: \ {d['k_pub_sig']} positive", font_size=20, color=WHITE)
        rl.next_to(right, UP, buff=0.3)
        rows = rows_of([
            (rf"Psyche: \ 74 trials of a drug with a real, \ modest effect (d = 0.3); \ every positive trial is "
             rf"published, \ about a third of the others", WHITE),
            (rf"pool all 74 and the effect comes out at {d['all_mu']:.2f}; \ pool the published {d['k_pub']}, \ "
             rf"{d['pub_mu']:.2f}", AUTH),
        ], 12.4, 20, 0.26).move_to([0, 2.1, 0])
        tag = psyche_tag(r"\texttt{meta.literature}, \ \texttt{random\_effects}")
        with self.voiceover(
            "Psyche can build the same two piles. <bookmark mark='a'/> Seventy-four trials of a drug with a real, "
            "modest effect. Every positive trial is published, and about a third of the others. "
            "<bookmark mark='b'/> On the left, all seventy-four, about half of them positive. On the right, the "
            "fifty-one that were published, three in four of them positive. <bookmark mark='c'/> Pool all the trials, "
            "and the effect comes out at about zero point three one. Pool only the published ones, and it's about "
            "zero point three seven. Nothing was faked. The filter alone did it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(ll), LaggedStart(*[FadeIn(s) for s in left], lag_ratio=0.01), run_time=1.5)
            self.play(FadeIn(rl), LaggedStart(*[FadeIn(s) for s in right], lag_ratio=0.01), run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(rows[1]))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks what a whole literature says, and whether it can be trusted to say it. "
            "<bookmark mark='a'/> Combining studies, and the moderators they hide. <bookmark mark='b'/> Seeing the "
            "filter, and correcting for it. <bookmark mark='c'/> Designs that remove the filter, and forensics that "
            "catch numbers that can't be. <bookmark mark='d'/> Many analysts, weak theories, and the series' own "
            "Ledger, audited with its own tools."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.bookshelf(3.0), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"what does a whole literature say?"),
                B.Panel(B.pair(B.pic("forest"), B.pic("puzzle"), h=2.6, w=3.6, buff=0.7), r"combine the studies"),
                B.Panel(B.pair(B.pic("funnel"), B.pic("lever"), h=2.6, w=3.6, buff=0.7), r"see the filter, and correct for it"),
                B.Panel(B.pair(B.crossed(B.pic("funnel")), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"remove it, and catch impossible numbers"),
                B.Panel(B.pair(B.pic("two_paths"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"many analysts, weak theories, and an audit"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 50", font_size=34, color=GREY_B), label(r"The Weight of Evidence", font_size=56))
        title_art("psych50", head, 0.25)
        with self.voiceover(
            "This is Part 50 of Psychology, Built: the weight of evidence."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
