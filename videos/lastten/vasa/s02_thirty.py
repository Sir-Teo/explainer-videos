from videos.lastten.vasa.common import *

class Thirty(StoryScene):
    def construct(self):
        # t1 [Q20 H23 H11] ship at the quay under the castle, men on deck
        with self.voiceover("Some time before that Sunday, the Vasa lies at the quay below the royal castle, with stone in her hold to steady her. <bookmark mark='a'/>Her captain "
                            "has reported that she is not steady enough.") as vo:
            vo.wait_until("a")
        # t2 [Q20] drawn: the ship from astern, men in a row, running
        with self.voiceover("So thirty men are standing on her deck, and now they run. <bookmark mark='a'/>All together, from one side of the ship to the other, and back again. If "
                            "thirty men can tip her, what will the wind do?") as vo:
            vo.wait_until("a")
        # t3 [Q20] she leans TOWARDS the men; one, two, three planks go under the water line (schematic)
        with self.voiceover("The first time, she heels by one plank. <bookmark mark='a'/>The second time, two planks. <bookmark mark='b'/>The third time, three.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # t4 [Q20 Q22 S37] the admiral raises his hand
        with self.voiceover("An admiral is watching, Klas Fleming, and he tells them to stop. <bookmark mark='a'/>If they had gone on, the ship's master said later, she would have "
                            "capsized right there, at the quay.") as vo:
            vo.wait_until("a")
        # t5 [Q21] the words on screen
        with self.voiceover("And the master remembered what the admiral said then. <bookmark mark='a'/>“If only His Royal Majesty were home.”") as vo:
            vo.wait_until("a")
        # t6 [Q21 S34 S37] empty deck
        with self.voiceover("But the king was away at his war. <bookmark mark='a'/>And the Vasa sailed.") as vo:
            vo.wait_until("a")
