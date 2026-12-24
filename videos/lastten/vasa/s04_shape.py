from videos.lastten.vasa.common import *

class Shape(StoryScene):
    def construct(self):
        self.chapter("2", "By eye", "凭眼力")
        # p1 [B12 B13] shipyard, frames
        with self.voiceover("There was no drawing of the Vasa, and no calculation. <bookmark mark='a'/>A master shipwright was given the main measurements. The rest came from "
                            "proportions he had learned, and from his eye.") as vo:
            vo.wait_until("a")
        # p2 [physics] section from ASTERN; amber arrow down from the weight, green arrow up from the middle of the drowned part; in line
        with self.voiceover("Here is what he had no way to calculate. <bookmark mark='a'/>A ship's weight pulls down as if all of it sat at one point. <bookmark mark='b'/>The "
                            "water pushes up through another, the middle of the part that is under the surface. <bookmark mark='c'/>When she is upright, the two are in line.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            vo.wait_until("c")
        # p3 [physics] 25 degrees; push dot slides; low weight rights her; weight lifted, passes the push, she goes over (schematic)
        with self.voiceover("When she leans, the push moves out towards the low side. <bookmark mark='a'/>As long as it is further out than the weight, it turns her upright again. "
                            "<bookmark mark='b'/>But the higher the weight sits, the further it swings out too. <bookmark mark='c'/>And once the weight is further out than the "
                            "push, the same two forces turn her over.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            vo.wait_until("c")
        # p4 [H19 H20] same section, weight high, thin gap; guns light up as two thin rows; then beams and high sides glow, small body outlined
        with self.voiceover("In the Vasa the weight sat too high, and very little was left to bring her back. <bookmark mark='a'/>All her guns together were only about a twentieth "
                            "of it. <bookmark mark='b'/>The trouble was the ship herself. Above the water, she was too tall and too heavily built. Below it, she was too small.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # k5 [B10] two decks of heavy beams; Hocker named on screen
        with self.voiceover("Why so heavy? Fred Hocker, the archaeologist who led the measuring, has an explanation. <bookmark mark='a'/>The builder had never made a ship with two "
                            "full decks of guns. So he played safe, Hocker thinks, <bookmark mark='b'/>and made those decks heavier than they needed to be.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # p5 [B16 B17 B36 Q26] width dimension opens 42 cm; Äpplet's outline behind her
        with self.voiceover("A wider ship stands more firmly, and the museum that keeps the Vasa today thinks that Hein Jacobsson had his doubts. <bookmark mark='a'/>He built her "
                            "forty-two centimetres wider than the measurements he was given. <bookmark mark='b'/>And he had begun to build the next large ship, the Äpplet, more "
                            "than a metre wider still, before the Vasa had even sailed.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # p6 [-] Vasa afloat, high; a boat of stones
        with self.voiceover("For the Vasa it was too late for that. <bookmark mark='a'/>All that was left was stone.") as vo:
            vo.wait_until("a")
