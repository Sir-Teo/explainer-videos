from videos.lastten.vasa.common import *

class Inquest(StoryScene):
    def construct(self):
        self.chapter("6", "God must know", "上帝一定知道")
        # q1 [Q3 Q4 Q5 Q6] captain before the Council
        with self.voiceover("The next day the captain, Söfring Hansson, stood before the Council. <bookmark mark='a'/>If a single gun had been loose, he said, they could hack him "
                            "into a thousand pieces. <bookmark mark='b'/>He swore that the whole crew had been sober. <bookmark mark='c'/>The fault was in the ship. She was too "
                            "unsteady to carry her own masts.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            vo.wait_until("c")
        # q2 [Q12 Q17 Q24 Q20 Q35] witness by witness; an empty chair for the admiral
        with self.voiceover("In September, seventeen commissioners sat in the castle. <bookmark mark='a'/>The lieutenant said he would never have thought a ship could capsize in "
                            "such light weather. <bookmark mark='b'/>The master said she was narrow in the bottom, and had no belly. <bookmark mark='c'/>Then he told them about "
                            "the thirty men. <bookmark mark='d'/>The admiral was abroad, and he was never questioned.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            vo.wait_until("c")
            vo.wait_until("d")
        # q3 [Q26 Q28 Q29] Jacobsson, de Groote, the prosecutor
        with self.voiceover("The shipwright, Hein Jacobsson, said he had followed the measurements he was given, and the king's command. <bookmark mark='a'/>The dead builder's "
                            "partner, Arendt de Groote, said that no shipwright would find fault with her. <bookmark mark='b'/>Then why, asked the prosecutor, did she capsize?") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # q4 [Q29 Q30] the words; then the measurements passed up to a crown
        with self.voiceover("They answered that they did not know. <bookmark mark='a'/>“God must know.” <bookmark mark='b'/>And de Groote said that he had told the king how long "
                            "and how wide she was. The king had been satisfied, and wanted it so.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # q5 [Q31] the page: a line struck out, a margin note
        with self.voiceover("The prosecutor said that even though the king wanted it so, the men who understood these things better should have told him what could happen. "
                            "<bookmark mark='a'/>On the page, the end of that sentence has been struck out. <bookmark mark='b'/>In the margin, in another hand, it says that they "
                            "should have told the king correctly.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
        # q6 [Q33 Q35] the text stops; empty page
        with self.voiceover("Soon after that, the record breaks off. <bookmark mark='a'/>No verdict is known, and nobody was punished. <bookmark mark='b'/>The king had approved "
                            "her size himself, and to convict the builders, the museum says, might have blackened his name too.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
