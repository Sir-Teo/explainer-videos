from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych36.common import *  # noqa: F403


class Contact(VoiceoverScene):
    def construct(self):
        self.card()
        self.allport()
        self.evidence()

    def card(self):
        card = chapter_card(8, r"Contact", r"Does meeting the other group reduce prejudice?",
                            lit={1954: r"Allport", 2006: r"Pettigrew \& Tropp", 2019: r"Paluck, \ Green \& Green"},
                            part=PART, scale=("group",), marr=("what",))
        with self.voiceover("Chapter eight. Contact."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def allport(self):
        tag = historical_tag(r"Allport (1954); \ Pettigrew \& Tropp (2006)")
        with self.voiceover(
            "The oldest idea for reducing prejudice is contact. <bookmark mark='a'/> In 1954 Gordon Allport's book "
            "The Nature of Prejudice proposed that contact between groups reduces prejudice under four "
            "conditions: equal status in the situation, common goals, cooperation rather than competition, and "
            "support from authorities, law or custom. <bookmark mark='b'/> Robbers Cave's shared goals fit two of "
            "them. <bookmark mark='c'/> In 2006 Thomas Pettigrew and Linda Tropp pooled more than five hundred "
            "studies. Contact was associated with less prejudice, and Allport's conditions helped without being "
            "necessary. <bookmark mark='d'/> But most of those studies were correlations, and people who are less "
            "prejudiced may be the ones who seek out contact."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("two_crowds"), B.arrow(), B.people(4, "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"the oldest idea: let people meet"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1954", "#FF7A7A")), r"four conditions", size=40), B.pair(D.scales(), h=2.3, w=3.2), buff=0.9), r"equal, together, not rivals, and backed"),
                B.Panel(B.pair(B.people(6, "#FFD166"), D.truck(2.4), h=2.6, w=3.6, buff=0.7), r"the boys' shared jobs fit two of them"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"$500+$", "#B79CFF")), r"studies", size=40), B.pair(B.pic("shield_check"), h=2.3, w=3.2), buff=0.9), r"less prejudice; the conditions help, not needed"),
                B.Panel(B.pair(B.pic("two_paths"), B.say_(r"?", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"or do open people seek others out?"),
            ], tag=tag)
        self.clear_scene()

    def evidence(self):
        head = heading(r"Only the randomized studies")
        funnel = VGroup(
            Polygon([-6.0, 1.6, 0], [-1.4, 1.6, 0], [-2.8, -1.2, 0], [-4.6, -1.2, 0], color=GREY_B, stroke_width=2),
            label(r"more than 500 studies", font_size=17, color=GREY_A).move_to([-3.7, 1.2, 0]),
            label(r"randomized, \ with outcomes", font_size=15, color=CROWD).move_to([-3.7, 0.2, 0]),
            label(r"measured a day or more later", font_size=15, color=CROWD).move_to([-3.7, -0.2, 0]),
            label(r"27", font_size=34, color=GOOD).move_to([-3.7, -1.7, 0]))
        rows = rows_of([
            (r"Paluck, \ Green and Green, \ 2019: \ only 27 contact studies assigned contact at random and measured "
             r"prejudice at least a day later", WHITE),
            (r"they are consistent with contact reducing prejudice, \ on average", GOOD),
            (r"but effects varied, \ and were substantially weaker for ethnic and racial prejudice", AUTH),
            (r"their verdict on contact as a policy tool: \ the jury is still out; \ a famous idea, \ thinly "
             r"tested where it matters most", YOU),
        ], 6.4, 20, 0.36).move_to([3.0, -0.2, 0])
        tag = published_tag(r"Paluck, \ Green \& Green (2019)")
        with self.voiceover(
            "So look only at experiments. <bookmark mark='a'/> In 2019 Elizabeth Levy Paluck, Seth Green and "
            "Donald Green found that only twenty-seven contact studies had assigned contact at random and measured "
            "prejudice at least a day later. <bookmark mark='b'/> Those studies are consistent with contact "
            "reducing prejudice, on average. <bookmark mark='c'/> But the effects varied, and were substantially "
            "weaker for ethnic and racial prejudice. <bookmark mark='d'/> Their verdict on contact as a policy tool: "
            "the jury is still out. It's a famous idea, thinly tested where it matters most."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(funnel[:2]))
            vo.wait_until("a")
            self.play(FadeIn(funnel[2:]), FadeIn(rows[0]))
            for m, r in zip("bcd", rows[1:]):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()
