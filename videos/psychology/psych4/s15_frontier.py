from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from videos.psychology.psych4.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.audit()
        self.open_questions()

    def card(self):
        card = chapter_card(14, r"Frontier: \ have the reforms worked?", r"What is known about the repairs, and "
                            r"what is not?", lit={2018: r"Nature and Science, replicated"}, part=PART,
                            scale=("group", "culture"), marr=("what",))
        with self.voiceover(
            "Chapter fourteen. The frontier: have the reforms worked?"
        ):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def audit(self):
        c, dr, pz = archive.CAMERER_2018.data, archive.DREBER_2015.data, archive.PROTZKO_2023.data
        tag = published_tag(rf"{archive.CAMERER_2018.cite}; \ {archive.DREBER_2015.cite}; \ " rf"{archive.SCHEEL_2021.cite}; \ {archive.PROTZKO_2023.cite}")
        with self.voiceover(
            "So did it work? This is the frontier, and the answer isn't in yet. Here's what is. "
            f"<bookmark mark='a'/> The problem wasn't confined to obscure journals. When {c['studies']} "
            "experiments from Nature and Science were run again, with samples about five times the size, "
            f"{c['replicated']} held, and again at about half the size. <bookmark mark='b'/> The field can "
            "price its own findings: betting markets predicted which replications would succeed. And those "
            "markets carry a sobering number. They put the chance that a typical tested hypothesis was true, "
            f"before anyone ran the study, at around {100 * dr['median_prior']:.0f} per cent. Psychologists "
            "test bold ideas, and most bold ideas are wrong. <bookmark mark='c'/> Committing in advance does "
            "change what gets printed, as you saw. <bookmark mark='d'/> But the question that matters is "
            "whether findings made under the new rules are more often true. In 2023 a study reported that they "
            "are: that with the reformed practices, high replicability is achievable. In 2024 it was "
            "retracted. Analyses in it hadn't been preregistered in the way the paper said they had. A paper "
            "about the benefits of preregistration, withdrawn over its preregistration. Its authors agreed to "
            "the retraction. That doesn't show the reforms fail. It shows that the question is still open, and "
            "that the rules bind reformers too."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.magnifier(), B.pic("two_docs")), r"did the reforms work?"),
                B.Panel(B.pair(D.trophy(), B.pic("shrink")), r"the best journals too: some fell, all shrank"),
                B.Panel(B.pair(B.pic("coins_up"), D.book()), r"bettors knew which would hold"),
                B.Panel(B.pair(B.pic("lock"), B.pic("clipboard")), r"plans fixed in advance change what is printed"),
                B.Panel(B.pair(B.pic("reject"), B.pic("two_docs")), r"``high replicability'' (2023), retracted in 2024"),
            ], tag=tag)
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "Four questions that nobody has closed. <bookmark mark='a'/> One. Are preregistered findings more "
            "often true, or just more often null? A registered report that finds nothing is honest, but a "
            "literature of honest nothings isn't the goal. And nobody has yet run the experiment in which the "
            "practice itself is assigned at random. <bookmark mark='b'/> Two. When a replication fails, was the "
            "original false, or was it true of a narrower group than it claimed? That's the question from Part "
            "2 about who the participants were, and it has no general answer yet. <bookmark mark='c'/> Three. "
            "Meehl's problem is untouched by all of this. Cleaner statistics give you more trustworthy answers "
            "to a weak question. Stronger theories, ones that predict a number, are a different job, and most "
            "of this series is about how that job has been attempted. <bookmark mark='d'/> Four. The incentives "
            "have moved less than the methods have. <bookmark mark='e'/> And this part's research problem. "
            "Design a study that could show whether registered reports give truer findings, and not merely "
            "fewer positive ones. You'll have to say what truer means, and what you'd compare."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.say_(r"?", size=320), r"four questions nobody has closed"),
                B.Panel(B.crossed(B.pair(D.trophy(), B.pic("lock"))), r"more often true, or just more often null?"),
                B.Panel(B.pair(B.people(8, h=1.0, cols=4), D.person()), r"false, or true of a narrower group?"),
                B.Panel(B.pair(B.pic("bulb"), B.pic("ruler")), r"better statistics do not make a stronger theory"),
                B.Panel(B.pair(B.pic("coins_up"), B.pic("hourglass")), r"the incentives have moved less"),
                B.Panel(B.pair(D.flask(), B.pic("two_paths")), r"how would you test for ``truer''?"),
            ])
        self.clear_scene()
