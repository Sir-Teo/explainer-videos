from videos.lastten.vasa.common import *

class Hook(StoryScene):
    def construct(self):
        # h1 [S1 S3 S38] the quay, crowd, castle; the ship beyond
        with self.voiceover("Stockholm, the tenth of August, sixteen twenty-eight. It is Sunday afternoon, and much of the city has come down to the water to see a ship.") as vo:
            pass
        # h2 [H1 B27 B31 B1] along the hull to the stern, then the lion
        with self.voiceover("The Vasa carries sixty-four guns, <bookmark mark='a'/>some seven hundred carvings, <bookmark mark='b'/>and a lion three metres long at the bow. The "
                            "king wants her in his war, and today she sails for the first time.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # h3 [S6 S2 S12 S14] from the south cliff: dark patch of wind runs AWAY from us to her; 7 degrees and back; then again and no return
        with self.voiceover("She sets four of her ten sails. There is hardly any wind. <bookmark mark='a'/>A small gust reaches her, and she leans over. She comes back. "
                            "<bookmark mark='b'/>Then a little more wind. <bookmark mark='c'/>And this time she does not come back.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            vo.wait_until("c")
        # h4 [S22 S21] flags going under, quiet
        with self.voiceover("She has been under sail for about twenty minutes.") as vo:
            pass
        # h5 [-] still water with two mast tops; title
        with self.voiceover("How does a brand-new warship fall over in a light wind, within sight of the yard that built her? <bookmark mark='a'/>And how many people already knew "
                            "that she might?") as vo:
            vo.wait_until("a")
