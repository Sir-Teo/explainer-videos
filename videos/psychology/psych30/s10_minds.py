from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych30.common import *  # noqa: F403


class Minds(VoiceoverScene):
    def construct(self):
        self.card()
        self.maxi()
        self.implicit()
        self.imitation()

    def card(self):
        card = chapter_card(9, r"Other minds", r"When do children know that others can be wrong?",
                            lit={1977: r"Meltzoff \& Moore", 1983: r"Wimmer \& Perner", 2001: r"Wellman et al.",
                                 2005: r"Onishi \& Baillargeon", 2018: r"Kulke et al."},
                            part=PART, scale=("person",), marr=("what",))
        with self.voiceover("Chapter nine. Other minds."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def maxi(self):
        head = heading(r"False belief at four")
        blue = cup(LOOK).move_to([-4.6, -0.6, 0])
        green = cup(NUM).move_to([-2.4, -0.6, 0])
        bl = label(r"where Maxi left it", font_size=16, color=LOOK).next_to(blue, DOWN, buff=0.15)
        gl = label(r"where it is now", font_size=16, color=NUM).next_to(green, DOWN, buff=0.15)
        q = label(r"where will Maxi look?", font_size=22, color=YOU).move_to([-3.5, 1.2, 0])
        rows = rows_of([
            (r"Heinz Wimmer and Josef Perner, \ 1983: \ Maxi puts his chocolate in a cupboard and goes out; \ his "
             r"mother moves it; \ where will Maxi look?", WHITE),
            (r"most three-year-olds say: \ where it is now; \ most children by about four to five say: \ where he "
             r"left it", MIND),
            (r"Henry Wellman, \ David Cross and Julanne Watson, \ 2001: \ a meta-analysis of 178 studies; \ the "
             r"shift is consistent across countries and versions of the task, \ with age the main predictor", NUM),
            (r"a theory of mind: \ knowing that others act on what they believe, \ even when it is false", GOOD),
        ], 5.6, 21, 0.32).move_to([3.4, -0.1, 0])
        tag = published_tag(r"Wimmer \& Perner (1983); \ Wellman, \ Cross \& Watson (2001)")
        with self.voiceover(
            "Infants live among other minds. When do they understand them? <bookmark mark='a'/> In 1983 Heinz "
            "Wimmer and Josef Perner told children a story. Maxi puts his chocolate in a cupboard and goes out to "
            "play. While he's away, his mother moves it. Where will Maxi look for it? <bookmark mark='b'/> Most "
            "three-year-olds say: where it is now. By about four or five, most children say: where he left it. "
            "<bookmark mark='c'/> In 2001 Henry Wellman, David Cross and Julanne Watson pooled a hundred and "
            "seventy-eight studies. The shift is consistent across countries and versions of the task, and age is "
            "the main predictor. <bookmark mark='d'/> This is a theory of mind: knowing that other people act on "
            "what they believe, even when it's false."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(blue), FadeIn(green), FadeIn(bl), FadeIn(gl), FadeIn(q))
            for m, r in zip("abcd", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def implicit(self):
        tag = published_tag(r"Onishi \& Baillargeon (2005); \ Kulke et al.\ (2018)")
        with self.voiceover(
            "Then the instrument of this part seemed to move the age far down. <bookmark mark='a'/> In 2005 "
            "Kristine Onishi and Renée Baillargeon had an actor hide a toy in a green box. While she couldn't see, "
            "it moved to the yellow one. <bookmark mark='b'/> Fifteen-month-olds looked longer when she searched "
            "the yellow box, where the toy really was, as if they expected her to act on her false belief. "
            "<bookmark mark='c'/> Studies of anticipatory looking, where infants look ahead to where an agent will "
            "search, seemed to agree. <bookmark mark='d'/> In 2018 Louisa Kulke, Hannes Rakoczy and colleagues ran a "
            "preregistered replication of four such tasks. One replicated, and not once its confounds were removed. "
            "<bookmark mark='e'/> Other replications of looking-time versions also failed, and multi-laboratory "
            "tests are under way. The claim is contested."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("eye"), B.pic("cradle"), h=2.6, w=3.6, buff=0.7), r"could the age be far younger?"),
                B.Panel(B.then(B.pair(D.carton(1.4, "#4CD98A")), B.pair(D.carton(1.4, "#FFD166"))), r"the toy moves while she can't see"),
                B.Panel(B.then(B.pair(B.pic("cradle"), B.pic("eye")), B.pair(D.carton(1.4, "#FFD166"))), r"babies look longer when she finds it"),
                B.Panel(B.pair(B.pic("eye"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"looking ahead seemed to agree"),
                B.Panel(B.pair(B.people(4, "#FF7A7A", 1.6, lit=range(1)), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"four tasks repeated: one held, and not for long"),
                B.Panel(B.pair(B.pic("two_docs"), D.scales(), B.say_("?", "#48D6C8"), h=2.2, w=3.0, buff=0.6), r"contested"),
            ], tag=tag)
        self.clear_scene()

    def imitation(self):
        tag = published_tag(r"Meltzoff \& Moore (1977); \ Oostenbroek et al.\ (2016)")
        with self.voiceover(
            "One more claim about other people starts at birth. <bookmark mark='a'/> In 1977 Andrew Meltzoff and "
            "Keith Moore reported that infants between twelve and twenty-one days old copied an adult's tongue "
            "protrusion, mouth opening and lip protrusion. <bookmark mark='b'/> If so, there's a link between "
            "seeing and doing, between self and other, from birth. <bookmark mark='c'/> In 2016 Janine Oostenbroek "
            "and colleagues followed a hundred and six infants at one, three, six and nine weeks, with eleven "
            "gestures each. Infants produced each gesture as often after control models as after matching ones. "
            "<bookmark mark='d'/> Meltzoff's reanalysis of their data found tongue protrusion matched. But tongue "
            "protrusion is also what infants do when aroused by anything interesting. Contested."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("cradle"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"do newborns imitate?"),
                B.Panel(B.then(B.pair(D.person(2.4)), B.pair(B.pic("cradle"))), r"1977: they copy a stuck-out tongue"),
                B.Panel(B.then(B.pair(B.pic("eye")), B.pair(B.pic("hand"))), r"a link from seeing to doing, at birth?"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"106", "#B79CFF")), r"infants", size=40), B.named(B.pair(B.say_(r"11", "#B79CFF")), r"gestures", size=40), B.crossed(B.pic("repeat")), buff=0.9), r"2016: matching gestures no more often"),
                B.Panel(B.pair(B.pic("two_docs"), B.pic("cradle"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"tongues come out for anything interesting"),
            ], tag=tag)
        self.clear_scene()
