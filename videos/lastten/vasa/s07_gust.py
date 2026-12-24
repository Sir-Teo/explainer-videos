from videos.lastten.vasa.common import *

class Gust(StoryScene):
    def construct(self):
        self.chapter("5", "Tegelviken", "泰格尔湾")
        # u1 [S12] dark patch of ripples from the gap; 0 to 11, back to 6, 12, back to 9; camera level
        with self.voiceover("A little more wind comes into the sails. <bookmark mark='a'/>She goes over hard to port, away from the wind. <bookmark mark='b'/>Once, perhaps twice, "
                            "she comes part of the way back.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # u2 [S16 S33] sheet slack at its post, men feeding rope out by hand
        with self.voiceover("The ropes that hold the corners of the sails are let go, to spill the wind. <bookmark mark='a'/>But the wind is too weak to pull them out. The men "
                            "have to push them.") as vo:
            vo.wait_until("a")
        # u3 [S15 S19 B28] gun deck at 12 degrees; port guns; men hauling uphill; guns stay lashed
        with self.voiceover("Others are ordered to haul in the guns. Each of the big ones weighs more than a ton, and the deck is now a slope. <bookmark mark='a'/>They do not get "
                            "a single one in.") as vo:
            vo.wait_until("a")
        # u4 [S13 S17] from a small boat's height on her PORT side: one port touches, then its neighbours; water slides in, no splash
        with self.voiceover("Then, off an islet called Beckholmen, the lower gunports go under, and the water pours in. Now nothing can bring her back. <bookmark mark='a'/>Erik "
                            "Jönsson is below again. It rises so fast that the ladder comes loose, and he has to drag himself up by a rail.") as vo:
            vo.wait_until("a")
        # u5 [S13] on her side, 20 to 70 degrees, then settles, sails on the water, flags trail; camera level
        with self.voiceover("She went down slowly, the Council wrote to the king, <bookmark mark='a'/>with her sails up, and her flags, and all.") as vo:
            vo.wait_until("a")
        # u6 [S23 S24 S28 S27] two slanting mast tops, small boats
        with self.voiceover("The shore is a hundred and twenty metres away. Small boats that had followed her out pick up the people they can reach. <bookmark mark='a'/>About "
                            "thirty people die, or perhaps as many as fifty. They are sailors, and wives and children who had wanted to come along.") as vo:
            vo.wait_until("a")
