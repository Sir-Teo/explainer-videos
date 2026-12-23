from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych30.common import *  # noqa: F403


class Objects(VoiceoverScene):
    def construct(self):
        self.card()
        self.drawbridge()
        self.critique()
        self.core()

    def card(self):
        card = chapter_card(5, r"Objects", r"Do young infants know that hidden things still exist?",
                            lit={1985: r"Baillargeon et al.", 1987: r"Baillargeon", 2000: r"Bogartz et al.",
                                 2007: r"Spelke \& Kinzler"}, part=PART, scale=("person",), marr=("what",))
        with self.voiceover("Chapter five. Objects."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def drawbridge(self):
        head = heading(r"The drawbridge")
        floor = Line([-6.2, -1.6, 0], [-1.0, -1.6, 0], color=GREY_B)
        pivot = np.array([-3.6, -1.6, 0])
        screen = Rectangle(width=0.12, height=1.8, color=LOOK, fill_color=LOOK, fill_opacity=0.7).move_to(
            pivot + np.array([0, 0.9, 0]))
        box = Square(0.8, color=OBJ, fill_color=OBJ, fill_opacity=0.7).move_to([-2.2, -1.2, 0])
        arc = Arc(radius=1.4, start_angle=PI / 2, angle=-PI / 2, arc_center=pivot, color=GREY_B, stroke_width=2)
        rows = rows_of([
            (r"Ren\'ee Baillargeon, \ Elizabeth Spelke and Stanley Wasserman, \ 1985: \ infants are habituated to a "
             r"screen rotating through 180 degrees, \ like a drawbridge", WHITE),
            (r"then a box is placed behind it: \ the screen stops where it meets the box \ (possible), \ or rotates "
             r"the full 180 degrees, \ through the space the box occupies \ (impossible)", OBJ),
            (r"5-month-olds looked longer at the impossible event; \ in 1987, \ 4.5-month-olds, \ and 3.5-month-olds "
             r"who habituated quickly, \ did too", LOOK),
            (r"read as: \ young infants know the box still exists behind the screen, \ and that solid things do "
             r"not pass through each other", GOOD),
        ], 5.6, 21, 0.3).move_to([3.4, -0.1, 0])
        tag = published_tag(r"Baillargeon, \ Spelke \& Wasserman (1985); \ Baillargeon (1987)")
        with self.voiceover(
            "If Piaget was right, a young infant shouldn't know that a hidden object still exists. "
            "<bookmark mark='a'/> In 1985 Renée Baillargeon, Elizabeth Spelke and Stanley Wasserman habituated "
            "infants to a screen rotating through a hundred and eighty degrees, like a drawbridge. "
            "<bookmark mark='b'/> Then a box was placed behind it. In the possible event, the screen stopped where "
            "it would meet the box. In the impossible event, it rotated the full hundred and eighty degrees, through "
            "the space the box occupied. <bookmark mark='c'/> Five-month-olds looked longer at the impossible event. "
            "In 1987 Baillargeon found the same in four-and-a-half-month-olds, and in three-and-a-half-month-olds "
            "who habituated quickly. <bookmark mark='d'/> The reading: young infants know the box still exists "
            "behind the screen, and that solid objects don't pass through each other. Months before Piaget's "
            "infants searched for hidden toys."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), Create(floor), FadeIn(screen))
            vo.wait_until("a")
            self.play(Rotate(screen, -PI, about_point=pivot), FadeIn(rows[0]), run_time=2.0)
            self.play(Rotate(screen, PI, about_point=pivot), run_time=1.0)
            vo.wait_until("b")
            self.play(FadeIn(box), Create(arc), FadeIn(rows[1]))
            # the possible event: the screen stops where its face meets the box's top corner
            self.play(Rotate(screen, -np.arctan2(1.0, 0.8), about_point=pivot), run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def critique(self):
        tag = published_tag(r"Bogartz, \ Shinskey \& Schilling (2000)")
        with self.voiceover(
            "Then the lean readings arrived. <bookmark mark='a'/> The impossible event has more motion in it: the "
            "screen sweeps a hundred and eighty degrees, instead of stopping short. <bookmark mark='b'/> And infants "
            "had just been habituated to a hundred-and-eighty-degree sweep, so a longer look at it could be a "
            "preference for the familiar, not surprise. <bookmark mark='c'/> In 2000 Richard Bogartz, Jeanne "
            "Shinskey and Thomas Schilling ran the design with five-and-a-half-month-olds, and found that the number "
            "of familiarization trials changed which event infants preferred. They concluded that the study did not "
            "show object permanence. <bookmark mark='d'/> Baillargeon and others went on to use many controls, and "
            "found infants reasoning about hidden objects in other designs. The looking pattern replicates; its "
            "meaning is still argued."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("two_chairs"), B.pic("cradle"), h=2.6, w=3.6, buff=0.7), r"then the lean readings arrived"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"$180^\circ$", "#FF7A7A")), r"impossible", size=40), B.named(B.pair(B.say_(r"$112^\circ$", "#FF7A7A")), r"possible", size=40), buff=0.9), r"the impossible event moves more"),
                B.Panel(B.then(B.pair(B.pic("repeat"), B.pic("eye")), B.pair(B.pic("heart"))), r"or a liking for what is familiar"),
                B.Panel(B.then(B.pair(D.sun(0.6), B.pic("repeat")), B.pair(B.pic("shuffle"))), r"more familiarization changed the winner"),
                B.Panel(B.then(B.pair(B.pic("target"), B.pic("eye")), B.pair(B.say_("?", "#FF9F43"))), r"the pattern repeats; its meaning is argued"),
            ], tag=tag)
        self.clear_scene()

    def core(self):
        tag = published_tag(r"Spelke \& Kinzler (2007)")
        with self.voiceover(
            "Elizabeth Spelke turned results like these into a theory. <bookmark mark='a'/> For objects she "
            "proposed three principles. Cohesion: objects move as connected, bounded wholes. Continuity: they move "
            "on connected paths, and don't pass through each other. Contact: they don't act on each other at a "
            "distance. <bookmark mark='b'/> Infants start, on this view, with a few systems of core knowledge, for "
            "objects, number, agents and places, each with a few principles, and shared with other animals. "
            "<bookmark mark='c'/> Learning builds on them; it doesn't have to create them from sensation alone. "
            "<bookmark mark='d'/> The alternative is that the principles are learned very fast, from early "
            "experience. The next chapters weigh both."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.carton(2.0), B.say_(r"3", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"three rules an object keeps"),
                B.Panel(B.row(B.named(B.pair(D.carton(1.8)), r"in one piece", size=40), B.named(B.pair(B.pic("pin")), r"no jumps", size=40), B.named(B.pair(B.pic("links")), r"by touch", size=40), buff=0.9), r"whole, continuous, and moved by contact"),
                B.Panel(B.pair(B.pic("brain"), B.pic("blocks_tower"), B.say_(r"123", "#4CD98A"), B.pic("world"), h=1.9, w=2.4), r"born with a few such systems?"),
                B.Panel(B.pair(B.pic("key"), B.pic("puzzle"), h=2.6, w=3.6, buff=0.7), r"learning would build on them"),
                B.Panel(B.pair(B.pic("clock"), B.pic("hourglass"), B.say_(r"?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"or learned, very fast?"),
            ], tag=tag)
        self.clear_scene()
