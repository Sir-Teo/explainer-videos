from videos.lastten.vasa.common import *

class King(StoryScene):
    def construct(self):
        self.chapter("1", "The king's order", "国王的订单")
        # k1 [B34] map of the Baltic, two crowns
        with self.voiceover("Gustav Adolf of Sweden was at war with his own cousin, the king of Poland, who also claimed the Swedish crown. <bookmark mark='a'/>His army was on the "
                            "far side of the Baltic, and he needed ships.") as vo:
            vo.wait_until("a")
        # k2 [B1 B3] contract; four hulls; Hybertsson and de Groote named on screen
        with self.voiceover("In January sixteen twenty-five he signed for four of them, <bookmark mark='a'/>two large and two small, with a Dutch master shipwright, Henrik "
                            "Hybertsson, and his business partner.") as vo:
            vo.wait_until("a")
        # k3 [B4 B6] storm: ten small ships struck out one by one; then a keel on the slip in snow
        with self.voiceover("That September, ten of the navy's ships were wrecked in a single storm. <bookmark mark='a'/>Before the winter was over, the keel of the first large "
                            "ship was laid. <bookmark mark='b'/>She would be the Vasa.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # k4 [B7 B8 B9] hull made of laser points; the myth struck through
        with self.voiceover("You may have heard that the king had her made longer halfway through, and added a second deck of guns. <bookmark mark='a'/>Archaeologists have since "
                            "measured the timbers of the ship, piece by piece. They found no sign of it.") as vo:
            vo.wait_until("a")
        # k6 [B15] two men in the yard, the measurements handed over; an empty chair
        with self.voiceover("What did change was the man in charge. <bookmark mark='a'/>Hybertsson was already ill when the keel was laid, and by the summer he had handed the work "
                            "to his assistant, Hein Jacobsson. <bookmark mark='b'/>The next spring he died.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
