from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych30.common import *  # noqa: F403


class Attachment(VoiceoverScene):
    def construct(self):
        self.card()
        self.harlow()
        self.strange()
        self.predicts()

    def card(self):
        card = chapter_card(10, r"Attachment", r"What does an infant need from a caregiver?",
                            lit={1958: r"Harlow", 1969: r"Bowlby", 1978: r"Ainsworth et al.",
                                 1988: r"van IJzendoorn \& Kroonenberg", 2010: r"Fearon et al."},
                            part=PART, scale=("person", "group"), marr=("what",))
        with self.voiceover("Chapter ten. Attachment."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def harlow(self):
        head = heading(r"Cloth and wire")
        wire = VGroup(*[Line([-5.4 + 0.15 * i, -1.6, 0], [-5.4 + 0.15 * i, 1.0, 0], color=GREY_B) for i in range(7)])
        bottle = RoundedRectangle(corner_radius=0.08, width=0.3, height=0.6, color=WHITE).move_to([-4.6, 0.5, 0])
        cloth = RoundedRectangle(corner_radius=0.4, width=1.2, height=2.6, color=CARE, fill_color=CARE,
                                 fill_opacity=0.5).move_to([-2.4, -0.3, 0])
        wl = label(r"wire, \ with milk", font_size=17, color=GREY_B).next_to(wire, DOWN, buff=0.15)
        cl = label(r"cloth, \ no milk", font_size=17, color=CARE).next_to(cloth, DOWN, buff=0.15)
        rows = rows_of([
            (r"Harry Harlow, \ 1958: \ infant rhesus monkeys raised with two surrogate mothers, \ one of bare wire, "
             r"\ one covered in cloth; \ for some, \ only the wire one gave milk", WHITE),
            (r"they fed from the wire mother and spent most of the day clinging to the cloth one; \ frightened, \ "
             r"they ran to cloth", CARE),
            (r"against the drive theories of Part 28: \ comfort, \ not food, \ made the bond", GOOD),
            (r"the experiments, \ and Harlow's later isolation studies, \ caused lasting harm, \ and are a reason "
             r"for today's rules on animal research", LOST),
        ], 5.6, 21, 0.32).move_to([3.4, -0.1, 0])
        tag = historical_tag(r"Harlow (1958)")
        with self.voiceover(
            "The infant mind is also a social one, and its first relationship has been studied hard. "
            "<bookmark mark='a'/> In 1958 Harry Harlow raised infant rhesus monkeys with two surrogate mothers, one "
            "of bare wire and one covered in cloth. For some infants, only the wire mother gave milk. "
            "<bookmark mark='b'/> They fed from the wire mother, and spent most of the day clinging to the cloth "
            "one. Frightened, they ran to the cloth. <bookmark mark='c'/> It went against the drive theories of Part "
            "28: comfort, not food, made the bond. <bookmark mark='d'/> These experiments, and Harlow's later "
            "isolation studies, caused lasting harm to the animals, and are one of the reasons for today's rules on "
            "animal research."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), Create(wire), FadeIn(bottle), FadeIn(cloth), FadeIn(wl),
                      FadeIn(cl))
            for m, r in zip("abcd", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def strange(self):
        tag = published_tag(r"Ainsworth et al.\ (1978); \ van IJzendoorn \& Kroonenberg (1988)")
        with self.voiceover(
            "John Bowlby turned bonds like these into a theory. <bookmark mark='a'/> Attachment, for Bowlby, is an "
            "evolved system that keeps an infant near a protector, and gives it a secure base from which to "
            "explore. <bookmark mark='b'/> Mary Ainsworth made it measurable with the Strange Situation, about "
            "twenty minutes of separations and reunions in a playroom. The key moments are the reunions. "
            "<bookmark mark='c'/> A secure infant is upset, is comforted, and goes back to play. An avoidant infant "
            "ignores the parent's return. A resistant infant is upset and hard to comfort. A fourth pattern, "
            "disorganized, was added later by Mary Main and Judith Solomon. <bookmark mark='d'/> In 1988 Marinus van "
            "IJzendoorn and Pieter Kroonenberg pooled thirty-two samples from eight countries, nearly two thousand "
            "infants. Secure was the most common pattern everywhere, and variation within countries was larger than "
            "variation between them."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.people(2, "#FFD166"), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"a bond, turned into a theory"),
                B.Panel(B.pair(D.house(2.2), B.pic("shield_check"), B.pic("compass"), h=2.2, w=3.0, buff=0.6), r"a safe base to explore from"),
                B.Panel(B.pair(B.pic("door"), D.person(1.2), B.pic("clock"), h=2.2, w=3.0, buff=0.6), r"twenty minutes: leave, then return"),
                B.Panel(B.row(B.named(B.pair(B.pic("heart")), r"comforted", size=40), B.named(B.pair(B.pic("eye_crossed")), r"ignores", size=40), B.named(B.pair(B.pic("cloud_head")), r"can't settle", size=40), buff=0.9), r"the reunion tells them apart"),
                B.Panel(B.row(B.pair(B.pic("world"), h=2.3, w=3.2), B.named(B.pair(B.say_(r"32", "#FF9F43")), r"samples, 8 countries", size=40), buff=0.9), r"secure was the commonest everywhere"),
            ], tag=tag)
        self.clear_scene()

    def predicts(self):
        tag = published_tag(r"Fearon et al.\ (2010)")
        with self.voiceover(
            "What does it predict? <bookmark mark='a'/> Popular accounts say the first year sets a child's "
            "relationships for life. <bookmark mark='b'/> In 2010 Pasco Fearon and colleagues pooled sixty-nine "
            "samples, nearly six thousand children. Insecure attachment went with later behaviour problems, with a "
            "d of 0.31. <bookmark mark='c'/> That is real, and modest. Most insecurely attached infants do not "
            "develop problems, and attachment can change as circumstances change. <bookmark mark='d'/> And the "
            "measure is a short observation of one relationship at one age, so Part 3's limits on reliability "
            "apply."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.then(B.pair(B.pic("heart")), B.pair(B.say_("?", "#5AC8FA"))), r"what does it predict?"),
                B.Panel(B.then(B.pair(B.pic("calendar")), B.pair(B.pic("chain_break"))), r"popular: year one sets you for life"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"69", "#4CD98A")), r"samples", size=40), B.named(B.pair(B.say_(r"${\sim}\,6{,}000$", "#4CD98A")), r"children", size=40), B.named(B.pair(B.say_(r"0.31", "#4CD98A")), r"$d$", size=40), buff=0.9), r"insecure goes with later problems"),
                B.Panel(B.people(10, "#4CD98A", 1.1, cols=5, lit=range(7)), r"real, and modest: most do well"),
                B.Panel(B.pair(B.pic("clock"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"one short look at one relationship"),
            ], tag=tag)
        self.clear_scene()
