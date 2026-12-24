from videos.lastten.vasa.common import *

class Voyage(StoryScene):
    def construct(self):
        self.chapter("4", "After evensong", "晚祷之后")
        # v1 [S1 S2 S25 S26] ship at the quay, crowd; slate 10 August, between 3 and 4 pm
        with self.voiceover("The tenth of August again, between three and four in the afternoon. The air is calm, with small gusts from the south-south-west. "
                            "<bookmark mark='a'/>There are a hundred and fifty people on board, perhaps two hundred. Some are wives and children, who want to come along for the "
                            "first part of the way.") as vo:
            vo.wait_until("a")
        # v2 [S5 S9 S10] no sails; hauled along the cliffs by a rope; lean of 2-3 degrees and back
        with self.voiceover("At first she is hauled along the shore on ropes. <bookmark mark='a'/>Before a single sail is set, she leans a little. An officer, Erik Jönsson, runs "
                            "down to see if anything is wrong with the guns. Nothing is, and she comes upright. <bookmark mark='b'/>When some people went together to one side, a "
                            "lieutenant remembered, the ship leaned after them.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # v3 [S6 S8] topsails hoisted, mizzen, fore course let fall; salute, smoke drifts to port
        with self.voiceover("Then the sails. Four of them, two high up on the masts, where the wind has the longest lever. <bookmark mark='a'/>And she fires her salute.") as vo:
            vo.wait_until("a")
        # v4 [S11 S13 S14] under sail; 0 to 7 degrees and back in about 10 s; the open ports
        with self.voiceover("She is slow to answer the rudder. A small gust comes, and she throws herself over, and comes back up. <bookmark mark='a'/>Her gunports are open.") as vo:
            vo.wait_until("a")
        # v5 [H34] map: cliffs, wind streaks from SSW, gap at Tegelviken
        with self.voiceover("So far the cliffs of the south shore have been beside her, on the side the wind comes from. <bookmark mark='a'/>Ahead, there is a gap in them, at a "
                            "bay called Tegelviken.") as vo:
            vo.wait_until("a")
