from videos.lastten.peigneur.common import *


class Lake(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("5", "The lake", "湖", shots.turning, start=0.0)
        self.mark("water:on")
        self.wait(0.3)
        with self.voiceover("Out on the water that morning, Leonce Viator is fishing with a nephew, Timmy Dore. <bookmark mark='a'/>And the lake has begun to turn.") as vo:
            vo.wait_until("a")
            self.mark("roar:on")
            self.mark("music:whirl")
        self.wait(1.0)
        with self.voiceover("“I thought it was the world coming to an end,” said Viator. <bookmark mark='a'/>They reached the bank. Behind them, a tree went into the swirling water.") as vo:
            q = VGroup(lines(("“I thought it was the world", "“我还以为，"), ("coming to an end.”", "世界末日到了。”"), size=44, buff=0.14), T("Leonce Viator", "利昂斯·维亚托", 26, "#D5D9E0")).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            q = shade(q.to_corner(UR, buff=0.7), 0.5, 0.6)
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("a")
        self.wait(0.7)
        self.sweep(run_time=0.4)
        self.mark("water:off")

        self.film(shots.whirl, start=0.5, dissolve=1.0)
        self.wait(0.6)
        with self.voiceover("The whirlpool grows until it is a quarter of a mile across.") as vo:
            t = shade(T("¼ mile", "400米", 64, bold=True).to_corner(DL, buff=0.8), 0.5, 0.5)
            till(self, vo, when(vo, "a quarter", "四百米") - 0.1)
            self.play(FadeIn(t), run_time=0.4)
        self.wait(1.0)
        self.film(shots.barges, dissolve=0.8)
        self.sweep(run_time=0.4)
        self.mark("hit:groan")
        with self.voiceover("At about half past ten, the drilling platform goes in. <bookmark mark='a'/>By noon it has been followed by a string of barges, loaded with drill pipe, and by the crew's trailer.") as vo:
            c = clock("10:30")
            self.play(FadeIn(c), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeOut(c), run_time=0.3)
        self.wait(1.6)

        self.film(shots.shore_goes, dissolve=0.8)
        self.wait(0.4)
        with self.voiceover("Then the shore begins to go. <bookmark mark='a'/>Sixty-five acres of it slide down below the level of the lake: oaks, greenhouses, gardens, <bookmark mark='b'/>and the home of the family who owned them.") as vo:
            self.mark("hit:slide")
            vo.wait_until("a")
            t = shade(T("65 acres", "26公顷", 56, bold=True).to_corner(UL, buff=0.7), 0.5, 0.5)
            self.play(FadeIn(t), run_time=0.4)
        self.wait(max(0.8, 13.5 - self.film_time()))
        self.sweep(run_time=0.4)

        self.film(shots.drains, dissolve=0.9)
        self.wait(0.5)
        with self.voiceover("It takes about three hours. <bookmark mark='a'/>And then there is no lake.") as vo:
            till(self, vo, vo.mark_time("a") - 0.2)
            self._film.now[1] = max(self._film.now[1], 6.0)
            vo.wait_until("a")
        self.mark("music:none")
        self.wait(max(0.5, 13.2 - self.film_time()))
        self.mark("roar:off")
        self.film(shots.empty, dissolve=1.4)
        self.wait(5.0)

        self.film(shots.air_shaft, dissolve=0.7)
        self.play(FadeIn(clock(tr("about 13:00", "约13:00"))), run_time=0.3)
        self.mark("hit:geyser")
        with self.voiceover("The water going in pushes the air out. <bookmark mark='a'/>At about one o'clock, the mine's air shaft throws mud and water into the sky.") as vo:
            vo.wait_until("a")
        self.wait(2.0)
        self.sweep(run_time=0.4)

        self.mark("music:salt")
        self.canal_map()
        self.film(shots.canal, dissolve=0.8)
        self.sweep(run_time=0.5)
        self.mark("roar:on")
        with self.voiceover("Now it runs the other way. About thirty shrimp boats are left lying on the bottom.") as vo:
            pass
        self.wait(1.3)
        self.film(shots.waterfall, dissolve=0.8)
        with self.voiceover("At the edge of the crater, the canal has become a waterfall. <bookmark mark='a'/>For two days, the sea runs in from the Gulf of Mexico.") as vo:
            vo.wait_until("a")
            t = shade(T("2 days", "两天", 60, bold=True).to_corner(DR, buff=0.8), 0.5, 0.5)
            self.play(FadeIn(t), run_time=0.4)
        self.wait(2.0)
        self.sweep(run_time=0.4)
        self.mark("roar:off")
        self.mark("water:on")
        self.film(shots.refill, dissolve=1.2)
        with self.voiceover("The lake fills up again. <bookmark mark='a'/>And one after another, some of the barges come back.") as vo:
            vo.wait_until("a")
            self.mark("hit:plunge")
        self.wait(max(1.0, 12.5 - self.film_time()))
        self.mark("water:off")
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.7)

    def canal_map(self):
        """The lake, the canal and the Gulf (schematic): which way the water went, and which way it goes now."""
        self.film(None, dissolve=0.6)
        land = Rectangle(width=16, height=9, fill_color="#2E3526", fill_opacity=1, stroke_width=0)
        gulf = D.smooth_path([(-8, -2.0), (-5.2, -2.35), (-2.6, -1.9), (0.4, -2.5), (3.4, -2.05), (8, -2.5)]).set_stroke("#6FA9CE", 4)
        gulf.add_line_to(np.array([8, -5, 0], float)).add_line_to(np.array([-8, -5, 0], float)).set_fill("#23506B", 1)
        path = D.smooth_path([(1.9, 1.0), (1.1, 0.35), (0.5, -0.55), (-0.9, -1.0), (-1.5, -2.2)]).set_fill(opacity=0).set_stroke("#3E86B8", 13)
        lake = Circle(1.12, fill_color="#3E86B8", fill_opacity=1, stroke_width=0).move_to([2.6, 1.75, 0])
        hole = Circle(0.32, fill_color="#15110D", fill_opacity=1, stroke_color="#8A6136", stroke_width=5).move_to([2.85, 1.45, 0])
        names = VGroup(T("Lake Peigneur", "佩尼尔湖", 32, INK, bold=True).move_to([5.45, 1.75, 0]), T("Delcambre Canal", "德尔坎布尔运河", 32, INK, bold=True).move_to([-1.7, 0.45, 0]),
                       T("Gulf of Mexico", "墨西哥湾", 36, "#BFE0F5", bold=True).move_to([-3.4, -3.25, 0]))
        sch = T("schematic", "示意图", 22, SOFT).to_corner(DR, buff=0.35)
        flow = VGroup(*[Dot(radius=0.085, color="#DDF1FF") for _ in range(11)])
        flow.dir, flow.u = 1.0, 0.0

        def run(m, dt):
            m.u += 0.10 * dt * m.dir
            for k, d in enumerate(m):
                d.move_to(path.point_from_proportion((k / 11 + m.u) % 1.0))
        flow.add_updater(run)
        with self.voiceover("The lake used to drain through a canal, down towards the Gulf of Mexico.") as vo:
            self.play(FadeIn(VGroup(land, gulf, path, lake, names, sch)), FadeIn(flow), run_time=0.6)
        self.wait(0.3)
        self.play(lake.animate.set_fill("#5A4632"), FadeIn(hole), run_time=0.7)
        flow.dir = -1.6
        self.wait(1.0)
