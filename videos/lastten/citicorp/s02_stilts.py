from videos.lastten.citicorp.common import *


class Stilts(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("1", "On stilts", "踩着高跷", shot=shots.old_corner)
        self.mark("music:doubt")
        self.mark("city:on")
        with self.voiceover("In the early seventies, the bank wanted this whole block. But a church stood on one corner, and the corner was its own. "
                            "<bookmark mark='a'/>In the end they made a bargain. The bank could pull the old church down, if it built a new one, standing free, on the same spot.") as vo:
            vo.wait_until("a")
        self.wait(0.6)
        self.mark("city:off")
        self.film(None, dissolve=0.7)
        self.wait(0.2)

        p = A.Plan(3.9, (-3.1, -0.1))
        with self.voiceover("A tower usually stands on its four corners. <bookmark mark='a'/>Here, one of them was taken. "
                            "<bookmark mark='b'/>So the engineer, William LeMessurier, put the legs in the middle of the sides.") as vo:
            self.play(FadeIn(p.outline), FadeIn(p.core), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(q, scale=1.6) for q in p.corners], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("a")
            p.church.set_z_index(-1)
            w = T("church", "教堂", 32, "#C9B78F", bold=True).next_to(p.church, UP, buff=0.18)
            x = A.cross(0.22).move_to(p.corners[1])
            self.play(FadeIn(p.church), FadeIn(w), run_time=0.5)
            self.play(Create(x), run_time=0.3)
            vo.wait_until("b")
            till(self, vo, when(vo, "put the legs", "把四条腿") - 0.1)
            order = [p.middles[k] for k in (3, 0, 2, 1)]
            self.play(FadeOut(x), *[q.animate.move_to(m) for q, m in zip(p.corners, order)], run_time=1.3)
            t = lines(("legs in the", "腿放在"), ("middle", "四边正中"), size=52, bold=True).move_to([3.7, 0.2, 0])
            self.play(FadeIn(t), run_time=0.4)
        self.wait(1.2)
        self.mark("music:none")
        self.sweep(run_time=0.5)

        self.film(shots.stilts, dissolve=0.9)
        self.mark("music:stilts")
        with self.voiceover("Nine storeys up, the building begins. <bookmark mark='a'/>Its corners hang seventy-two feet out, over the pavement and over the church, with nothing under them.") as vo:
            vo.wait_until("a")
            till(self, vo, when(vo, "seventy-two", "二十二米") - 0.1)
            n = shade(T("72 feet", "22米", 64, bold=True).to_corner(UL, buff=0.7), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(1.3)
        self.sweep(run_time=0.4)
        self.film(shots.rising, dissolve=0.8)
        with self.voiceover("It went up in three years: fifty-nine storeys, nine hundred and fifteen feet, in bright aluminium and mirror glass.") as vo:
            till(self, vo, when(vo, "nine hundred", "二百七十九") - 0.1)
            n = shade(T("915 feet", "279米", 64, bold=True).to_corner(UL, buff=0.7), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
        self.wait(max(1.0, 12.6 - self.film_time()))
        self.sweep(run_time=0.4)

        self.film(shots.bones, dissolve=0.9)
        with self.voiceover("What holds it up cannot be seen. Behind the skin run forty-eight great steel braces, <bookmark mark='a'/>eight to every eight storeys. They bring the weight in to the legs, and they stand against the wind. "
                            "<bookmark mark='b'/>LeMessurier would have liked them to show. The architect would not have it. Never mind, said LeMessurier: they would be seen by God.") as vo:
            till(self, vo, when(vo, "forty-eight", "四十八") - 0.1)
            n = shade(T("48 braces", "48根斜撑", 60, "#FF9A66", bold=True).to_corner(UL, buff=0.7), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
            vo.wait_until("b")
        self.wait(1.2)
        self.sweep(run_time=0.4)

        self.film(shots.damper, dissolve=0.9)
        with self.voiceover("It was a light building for its height, and in a wind it would sway. So at the top they put a block of concrete weighing four hundred tons, floating on a film of oil. "
                            "<bookmark mark='a'/>As the tower swings one way, the block pulls it back. <bookmark mark='b'/>It runs on electricity.") as vo:
            till(self, vo, when(vo, "four hundred", "三百六十") - 0.1)
            n = shade(T("400 tons", "360多吨", 60, bold=True).to_corner(UL, buff=0.7), 0.6, 0.55)
            self.play(FadeIn(n), run_time=0.5)
            vo.wait_until("b")
        self.wait(1.6)
        self.mark("music:none")
        self.sweep()
        self.film(None, dissolve=0.8)
        self.wait(0.6)
