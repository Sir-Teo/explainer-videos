from videos.lastten.vasa.common import *


def when(vo, en: str, zh: str) -> float:
    """Seconds into the line at which a few of its words are said, in the language being filmed."""
    if not ZH:
        return vo.mark_time(en)
    first = "".join(w.text for w in vo.utt.words).find(zh)
    if first < 0:
        raise ValueError(f"the line does not say {zh!r}")
    k = 0
    for w in vo.utt.words:                                                    # the start of the word in which the phrase begins
        k += len(w.text)
        if k > first:
            return w.start
    return vo.duration


def shade(m, by: float = 0.9, dark: float = 0.5) -> VGroup:
    """Soft dark ground behind words that stand on a moving picture: a few plates, each fainter and wider than the one inside it."""
    from manim import RoundedRectangle
    n, sum_ = 14, 0.0
    plates = VGroup()
    for k in range(n, -1, -1):
        out = by * (k / n) ** 1.3
        want = dark * (0.5 + 0.5 * np.cos(np.pi * k / n))                       # how dark it is to be out there, all plates together
        o = 1 - (1 - want) / (1 - sum_)
        sum_ = want
        plates.add(RoundedRectangle(corner_radius=0.2 + 0.75 * out, width=m.width + 0.3 + 2 * out, height=m.height + 0.2 + 1.5 * out, fill_color="#070B12", fill_opacity=max(0.0, o),
                                    stroke_width=0).move_to(m))
    return VGroup(plates, m)


def passing(scene, m, hold: float, rise: float = 0.6):
    """Put something on the screen that comes and goes by itself, whatever else is played."""
    life = [0.0]
    parts = [(q, q.get_fill_opacity(), q.get_stroke_opacity()) for q in m.family_members_with_points()]

    def upd(_, dt):
        life[0] += dt
        k = max(0.0, min(1.0, life[0] / rise, (hold + rise - life[0]) / rise))
        for q, f, o in parts:
            q.set_fill(opacity=f * k)
            q.set_stroke(opacity=o * k)
    upd(m, 0)
    m.add_updater(upd)
    scene.add(m)
    return m


def hoisted(n: int = 4, of: int = 10) -> VGroup:
    """Her ten sails as ten small ones in a row, ``n`` of them set."""
    row = VGroup()
    for k in range(of):
        on = k < n
        x = 0.46 * k
        cloth = D.smooth_path([(x - 0.17, -0.24), (x - 0.13, 0.24), (x + 0.13, 0.24), (x + 0.17, -0.24), (x, -0.16)], closed=True)
        cloth.set_fill(A.LINEN, 1 if on else 0.10).set_stroke(A.LINEN, 2.4, 1 if on else 0.6)
        row.add(VGroup(cloth, Line([x - 0.19, 0.27, 0], [x + 0.19, 0.27, 0], color="#B98552", stroke_width=4, stroke_opacity=1 if on else 0.6)))
    return row


class Hook(StoryScene):
    def till(self, vo, t: float):
        dt = t - vo.elapsed()
        if dt > 1 / 60:
            self.wait(dt)

    def construct(self):
        # h1 [S1 S3 S38] the quay, crowd, castle; the ship beyond
        self.film(shots.quay_crowd, speed=1.3, dissolve=0)
        self.mark("music:harbour")
        self.mark("water:on")
        self.mark("crowd:on")
        self.slate("Stockholm", "斯德哥尔摩", "Sunday 10 August 1628", "1628年8月10日，星期日", hold=4.4).to_corner(DR, buff=0.5)     # over the water, the crowd is on the left
        note = T("The moving pictures are a reconstruction.", "片中的动态画面均为复原。", 24, "#D5D9E0").to_corner(DR, buff=0.6)
        self.wait(1.1)
        with self.voiceover("Stockholm, the tenth of August, sixteen twenty-eight. It is Sunday afternoon, and much of the city has come down to the water to see a ship.") as vo:
            self.till(vo, 4.2)
            passing(self, shade(note, 0.35, 0.6), 3.6)
            self.till(vo, vo.duration - 0.1)

        # h2 [H1 B27 B31 B1] along the hull with its guns, the carvings, the lion, and the king's arms on the stern
        self.film(shots.along_hull, start=0.6, speed=1.2, dissolve=0.6)
        self.mark("crowd:off")
        self.mark("rig:on")
        self.wait(0.2)
        with self.voiceover("The Vasa carries sixty-four guns, <bookmark mark='a'/>some seven hundred carvings, <bookmark mark='b'/>and a lion three metres long at the bow. The "
                            "king wants her in his war, and today she sails for the first time.") as vo:
            vo.wait_until("a")
            vo.wait_until("b")
            self.film(shots.lion, dissolve=0.3)
            self.till(vo, when(vo, "The king wants", "国王等着") - 0.35)
            self.film(shots.royal_arms, dissolve=0.6)
            self.till(vo, vo.duration - 0.1)

        # h3 [S6 S2 S12 S14] from the south cliff: a dark patch of wind runs away from us to her; she leans and comes back; then again, and no return
        lead = 0.5
        with_wind = {True: 8.05, False: 6.35}[ZH]                                # when she lies furthest over, by the words of the line
        speed = min(1.0, 8.3 / (lead + with_wind))
        self.film(shots.cliff_first, start=max(0.0, 8.3 - speed * (lead + with_wind)), speed=speed, dissolve=0.7)
        self.wait(lead)
        with self.voiceover("She sets four of her ten sails. There is hardly any wind. <bookmark mark='a'/>A small gust reaches her, and she leans over. She comes back. "
                            "<bookmark mark='b'/>Then a little more wind. <bookmark mark='c'/>And this time she does not come back.") as vo:
            sails = hoisted()
            words = T("4 of 10 sails", "十面帆，升起四面", 40, bold=True)
            count = shade(VGroup(sails, words).arrange(DOWN, buff=0.24, aligned_edge=LEFT).to_corner(DL, buff=0.75), 0.5, 0.45)
            self.till(vo, when(vo, "four of her", "升起了") - 0.15)
            self.play(FadeIn(count, shift=UP * 0.12), run_time=0.5)
            self.till(vo, with_wind - 2.5)
            self.mark("hit:gust")
            vo.wait_until("a")
            self.play(FadeOut(count), run_time=0.5)
            self.till(vo, vo.mark_time("b") - 0.45)
            self.mark("music:none")
            self.mark("hit:gust")
            self.till(vo, vo.mark_time("b") - 0.25)
            self.film(shots.cliff_last, start=0.0 if ZH else 0.55, dissolve=0.7)            # a soft change: she lies in the same place in both views
            vo.wait_until("b")
            vo.wait_until("c")
            self.till(vo, vo.duration - 0.1)
        self.wait(1.0)
        self.mark("hit:timber")
        self.wait(3.7 if ZH else 4.5)

        # h4 [S22 S21] flags going under, quiet
        self.film(shots.flags_under, dissolve=1.0)
        self.mark("rig:off")
        self.wait(1.1)
        twenty = VGroup(T("20", None, 120, bold=True), T("minutes", "分钟", 48, bold=True)).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        twenty = shade(twenty.move_to([4.0, -2.55, 0]), 0.7, 0.42)
        with self.voiceover("She has been under sail for about twenty minutes.") as vo:
            self.till(vo, when(vo, "about twenty", "大约二十"))
            self.play(FadeIn(twenty), run_time=0.7)
        self.wait(0.6)

        # h5 still water, the mast tops, the two questions; the title
        self.film(shots.still_water, dissolve=1.2)                              # the castle and the city stand behind her
        self.play(FadeOut(twenty), run_time=0.6)
        self.wait(0.7)
        with self.voiceover("How does a brand-new warship fall over in a light wind, within sight of the yard that built her? <bookmark mark='a'/>And how many people already knew "
                            "that she might?") as vo:
            self.till(vo, vo.mark_time("a") - 0.35)
            self.film(shots.masts_left, speed=1.2, dissolve=0.7)
            vo.wait_until("a")
        self.wait(0.5)
        self.dim(0.30, 1.4)
        self.wait(0.6)
        self.mark("hit:bell")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 34 if not ZH else 44, AMBER, bold=True)
        ttl = T("THE VASA", "瓦萨号", 120, bold=True)
        g = VGroup(name, ttl).arrange(DOWN, buff=0.4)
        rule = Line(LEFT * 1.4, RIGHT * 1.4, color=RED, stroke_width=4).next_to(g, DOWN, buff=0.5)
        year = T("1628", None, 44, "#D5D9E0").next_to(rule, DOWN, buff=0.38)
        VGroup(g, rule, year).move_to([-2.05, 0.1, 0])                      # beside the wreck, not over it
        self.play(FadeIn(name, shift=UP * 0.2), run_time=0.9)
        self.play(FadeIn(ttl, scale=1.06), Create(rule), run_time=1.4)
        self.play(FadeIn(year), run_time=0.6)
        self.wait(1.7)
        self.mark("water:off")
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.9)
        self.wait(0.2)
