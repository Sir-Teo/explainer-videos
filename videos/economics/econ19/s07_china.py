from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ19.common import *  # noqa: F403

SHOW = ("GBR", "NLD", "ITA", "CHN", "JPN", "IND")


class China(VoiceoverScene):
    def construct(self):
        card(self, 6, r"Why not China?", r"China led the world in many technologies for centuries. \ Why did the "
             r"escape not begin there?", "Chapter six. Why not China?",
             lit={1954: r"Needham's question", 2000: r"Pomeranz", 2018: r"Broadberry, Guan and Li"},
             scale=("nation", "world"), horizon=("a century",))
        self.needham()
        self.data()
        self.debate()

    def needham(self):
        tag = published_tag(r"Needham, \emph{Science and Civilisation in China} (from 1954)", corner=DR, font_size=16)
        compass = VGroup(Circle(radius=0.8, stroke_width=8, color="#C9A05A", fill_color="#F3EFE2", fill_opacity=1), Polygon([0, 0.62, 0], [0.15, 0, 0], [-0.15, 0, 0], stroke_width=0, fill_color="#E5534B", fill_opacity=1), Polygon([0, -0.62, 0], [0.15, 0, 0], [-0.15, 0, 0], stroke_width=0, fill_color="#4A5160", fill_opacity=1)).rotate(-0.5)
        with self.voiceover(
            "For much of history the obvious place for an escape was China. <bookmark mark='a'/> Printing, paper "
            "money, gunpowder, the compass, cast iron and a civil service chosen by examination were all Chinese long "
            "before they were European. <bookmark mark='b'/> The biochemist Joseph Needham spent his life on the "
            "history of Chinese science, and asked why modern science and industry arose in Europe instead. "
            "<bookmark mark='c'/> Economists ask the same question about incomes: why did the great divergence "
            "between Europe and Asia happen?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.world_map(5.2, color=GREY_C), label(r"China", font_size=120, color=CN), buff=0.8), r"the obvious place for an escape", CN),
                B.Panel(B.row(*[B.named(m, t, CN, 42) for m, t in ((D.book(1.7), r"printing"), (D.note_bill(1.9), r"paper money"), (compass, r"the compass"), (D.flame(1.6), r"cast iron"), (B.pic("exam", 1.6), r"exams"))], buff=0.7), r"all of these were Chinese first", CN),
                B.Panel(B.row(D.person(2.4), D.flask(1.9), label("?", font_size=170, color=E.ACCENT), buff=0.9), r"Joseph Needham: so why did science take off in Europe?", E.ACCENT),
                B.Panel(B.plot((lambda x: 0.15 + 0.05 * x if x < 0.5 else 0.175 + 0.75 * (2 * x - 1) ** 1.8, UK), (lambda x: 0.15 + 0.05 * x, CN), names=((r"Europe", 1.0, 0.9, UK), (r"Asia", 1.0, 0.2, CN))), r"economists: why the great divergence? (schematic)", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def data(self):
        d = load("divergence")
        ax = plane([1000, 1860], [np.log10(600), np.log10(6000)], center=LEFT * 1.4 + DOWN * 0.4, x_length=9.0,
                   y_length=5.2, xticks=[1000, 1200, 1400, 1600, 1800],
                   yticks=[np.log10(v) for v in (700, 1000, 2000, 4000)],
                   ylabel=r"GDP per head, \ 2011 dollars \ (log scale)", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{10 ** v:,.0f}".replace(",", "{,}"), font_size=16)
        curves, tags = {}, {}
        for c in SHOW:
            s = d["series"][c]
            name, col = COUNTRY[c]
            curves[c] = log_axis(ax, s["year"], s["gdppc"], col, width=3.5 if c in ("GBR", "CHN") else 2.5)
            tags[c] = label(name, font_size=18, color=col).next_to(
                ax.ax.c2p(s["year"][-1], np.log10(s["gdppc"][-1])), RIGHT, buff=0.1)
        a = d["at"]
        rows = VGroup(
            label(rf"1000: \ China {a['CHN']['1000']['gdppc']:,.0f}, \ Britain {a['GBR']['1000']['gdppc']:,.0f}"
                  .replace(",", "{,}"), font_size=19, color=GREY_A),
            label(rf"1700: \ China {a['CHN']['1700']['gdppc']:,.0f}, \ Britain {a['GBR']['1700']['gdppc']:,.0f}"
                  .replace(",", "{,}"), font_size=19, color=GREY_A),
            label(rf"1850: \ China {a['CHN']['1850']['gdppc']:,.0f}, \ Britain {a['GBR']['1850']['gdppc']:,.0f}"
                  .replace(",", "{,}"), font_size=19, color=E.ACCENT),
            label(r"the little divergence: \\ Holland and Britain pass Italy", font_size=19, color=NL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        rows.move_to(ax.ax.c2p(1010, np.log10(4500)), aligned_edge=UL)
        for r in rows:
            r.add_background_rectangle(color=BACKGROUND, opacity=0.85, buff=0.04)
        src = data_tag(r"Maddison Project Database 2023 \ (Bolt and van Zanden)", corner=DR, font_size=12)
        g, c = a["GBR"], a["CHN"]
        with self.voiceover(
            "Here is what the Maddison Project's historians estimate, on a log scale, in dollars of 2011. "
            "<bookmark mark='a'/> Around the year 1000, China and England were about equally poor, near twelve "
            "hundred dollars a head. <bookmark mark='b'/> China's estimates rise and fall between about twelve and "
            "fifteen hundred dollars for seven centuries, then sink after 1700, while north-western Europe pulls ahead: first Holland, whose golden age peaks around 1600, then "
            "Britain. Italy, rich in the Middle Ages, stays where it was: the little divergence, inside Europe. "
            f"<bookmark mark='c'/> By 1700 Britain is at about {g['1700']['gdppc']:,.0f} dollars against China's "
            f"{c['1700']['gdppc']:,.0f}. <bookmark mark='d'/> By 1850, about {g['1850']['gdppc']:,.0f} against "
            f"{c['1850']['gdppc']:,.0f}: five to one."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(src))
            vo.wait_until("a")
            self.play(Create(curves["GBR"]), Create(curves["CHN"]), run_time=3)
            self.play(FadeIn(tags["GBR"]), FadeIn(tags["CHN"]), FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(*[Create(curves[k]) for k in ("NLD", "ITA", "JPN", "IND")], run_time=3)
            self.play(*[FadeIn(tags[k]) for k in ("NLD", "ITA", "JPN", "IND")], FadeIn(rows[3]))
            vo.wait_until("c")
            self.play(FadeIn(rows[1]))
            vo.wait_until("d")
            self.play(FadeIn(rows[2]))
        self.clear_scene()

    def debate(self):
        tag = published_tag(r"Pomeranz (2000); \ Broadberry, Guan and Li, JEH 78(4) (2018)", corner=DR, font_size=16)
        coal = VGroup(*[RegularPolygon(n, stroke_width=3, color="#6B7280", fill_color="#2A303B", fill_opacity=1).scale(0.55).move_to(p) for n, p in ((6, [-0.6, 0, 0]), (7, [0.55, 0, 0]), (5, [0, 0.75, 0]))])
        with self.voiceover(
            "How late the divergence came is the heart of the debate. <bookmark mark='a'/> In 2000 Kenneth "
            "Pomeranz argued <bookmark mark='b'/> that as late as 1750 the richest part of China, the Yangzi delta, "
            "lived about as well as England. <bookmark mark='c'/> What set England apart was luck: coal close to its "
            "people, and the land of the New World, which grew the cotton, sugar and timber that England could not. "
            "<bookmark mark='d'/> Stephen Broadberry, Hanhui Guan and David Daokui Li rebuilt China's national "
            "accounts from its own records, back to the year 980, <bookmark mark='e'/> and concluded that the Yangzi "
            "delta fell decisively behind the richest region of Europe around 1700: later than older writers "
            "assumed, but earlier than Pomeranz said. Their estimates are still being argued over. "
            "<bookmark mark='f'/> The debate is over the "
            "date, and with it the cause: a late accident of geography, or a long European lead."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("clock", 2.2), label("?", font_size=170, color=E.ACCENT), buff=1.0), r"how late did they part?", E.ACCENT),
                B.Panel(B.row(D.person(2.3), D.book(1.9), label(r"2000", font_size=130), buff=0.9), r"Kenneth Pomeranz: very late", CN),
                B.Panel(B.row(B.named(D.person(2.2, color=CN), r"the Yangzi delta", CN, 46), label(r"$\approx$", font_size=130), B.named(D.person(2.2, color=UK), r"England", UK, 46), buff=1.2), r"in 1750: much alike", CN),
                B.Panel(B.row(B.named(coal, r"coal, close by", GREY_A, 46), label("+", font_size=110), B.named(D.field(3.0, 3, 5), r"the New World's land", GDP, 46), buff=1.0), r"England was lucky", UK),
                B.Panel(B.row(B.table_(3.0, 2.1), D.magnifier(1.0), label(r"980 $\to$", font_size=120), buff=0.8), r"Broadberry, Guan and Li: a thousand years of accounts", CN),
                B.Panel(B.row(B.named(label(r"1700", font_size=150, color=CN), r"their estimate", GREY_A, 46), label(r"$<$", font_size=110), B.named(label(r"1750", font_size=150, color=GREY_B), r"Pomeranz", GREY_A, 46), buff=1.2), r"earlier than Pomeranz, and still argued over", CN),
                B.Panel(B.row(B.named(B.pic("dice", 1.8), r"a late accident?", GREY_A, 48), label(r"or", font_size=60), B.named(B.pic("hourglass", 1.8), r"a long lead?", UK, 48), buff=1.2), r"the date decides the cause", E.ACCENT),
            ], tag=tag)
        self.clear_scene()
