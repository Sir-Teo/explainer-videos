from videos.lastten.vasa.common import *

class Stone(StoryScene):
    def construct(self):
        self.chapter("3", "God grant", "愿上帝保佑")
        # g1 [H11 Q19 H10] inside the hold, a lantern, Matsson
        with self.voiceover("Stone in the bottom of a ship brings that point of weight lower. A hundred and twenty tons of it went into the Vasa. <bookmark mark='a'/>The crew did "
                            "not believe that so much would fit. So her master, Jöran Matsson, went down with a light and packed it in himself.") as vo:
            vo.wait_until("a")
        # g2 [Q23 H8] admiral and master; section sinks as stones go in, weight dot goes down; bracket about 1 metre to the port; a moment of tilt to show the port touch (schematic)
        with self.voiceover("The admiral, Matsson said later, told him it was too much. The gunports would come too close to the water. <bookmark mark='a'/>The lowest were only "
                            "about a metre above it. Every stone brought her weight lower, and her gunports with it.") as vo:
            vo.wait_until("a")
        # g3 [Q23] words on screen
        with self.voiceover("Matsson answered: <bookmark mark='a'/>“God grant that it will still stand upright on the keel.”") as vo:
            vo.wait_until("a")
        # g4 [Q23] -
        with self.voiceover("The admiral told him not to worry. The shipwright had built good ships before.") as vo:
            pass
        # g5 [B29 Q20 S37] king's letters arriving on the admiral's table; nothing goes back
        with self.voiceover("She was already a year late, and the king had written to the admiral several times, urging him to get her away. <bookmark mark='a'/>The admiral had "
                            "seen what thirty men could do to her. He did not, the museum says, tell the king.") as vo:
            vo.wait_until("a")
