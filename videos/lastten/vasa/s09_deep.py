from videos.lastten.vasa.common import *

class Deep(StoryScene):
    def construct(self):
        self.chapter("7", "Upright on the keel", "立在龙骨上")
        # d1 [A4 A16] under water, dark, the hull; a bell
        with self.voiceover("In the sixteen sixties, divers working from a bell brought up almost all of her guns. <bookmark mark='a'/>The ship stayed where she was, thirty-two "
                            "metres down. The worm that eats wooden ships cannot live in the brackish water of the Baltic.") as vo:
            vo.wait_until("a")
        # d2 [A18 A20 A22] corer; a diver's lamp, openings by touch
        with self.voiceover("In August nineteen fifty-six an engineer, Anders Franzén, who had been searching the harbour for two years, pulled up a plug of black oak. "
                            "<bookmark mark='a'/>Ten days later a diver, Per Edvin Fälting, went down. It was almost completely dark. With his hands he found a wooden wall, and in "
                            "it a row of square openings. <bookmark mark='b'/>He climbed. There was a second row.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # d3 [A31 A32] the hull breaks the surface
        with self.voiceover("On the twenty-fourth of April, nineteen sixty-one, she came up. <bookmark mark='a'/>Ten days later, pumped out, she was towed to a dock and let go, "
                            "and she floated in. <bookmark mark='b'/>Upright, on her keel.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # d4 [A35 A37 A36] quiet; a ladder in the dark
        with self.voiceover("In her, and in the mud where she had lain, were the remains of at least fifteen people. <bookmark mark='a'/>One of them, a woman the museum calls "
                            "Gertrud, was found at the foot of a ladder.") as vo:
            vo.wait_until("a")
        # d5 [B16 Q20 Q23 Q21 S37] four faces return, one by one, then the crown with nothing reaching it
        with self.voiceover("So how many people knew that she might fall? <bookmark mark='a'/>The builder had made her wider. <bookmark mark='b'/>The captain had reported that she "
                            "was unsteady, and the master had asked God to keep her upright. <bookmark mark='c'/>The admiral had stopped the test, and wished that the king were "
                            "home. <bookmark mark='d'/>And as far as the record shows, nobody told the king.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            vo.wait_until("c")
            vo.wait_until("d")
        # d6 [Q20] the thirty men, the planks; end on three
        with self.voiceover("And thirty men had felt her lean under their feet. <bookmark mark='a'/>One plank. <bookmark mark='b'/>Two planks. <bookmark mark='c'/>Three.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            vo.wait_until("c")
