from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ6.common import *  # noqa: F403


def voucher_glyph(scale: float = 1.0, color=GIFF, text: str | None = None, font_size=30, sub: str | None = None) -> VGroup:
    """A grain voucher with a perforated edge: the part's emblem."""
    w, h = 3.2 * scale, 1.5 * scale
    body = RoundedRectangle(width=w, height=h, corner_radius=0.12 * scale, stroke_color=color, stroke_width=4,
                            fill_color=color, fill_opacity=0.08)
    perf = DashedLine(body.get_corner(UL) + RIGHT * 0.75 * scale + DOWN * 0.08 * scale,
                      body.get_corner(DL) + RIGHT * 0.75 * scale + UP * 0.08 * scale, color=color, stroke_width=2.5,
                      dash_length=0.08 * scale)
    stub = Text("¥", font_size=40 * scale, color=color, weight=BOLD).move_to(body.get_left() + RIGHT * 0.38 * scale)
    g = VGroup(body, perf, stub)
    if text is not None:
        t = VGroup(label(text, font_size=font_size * scale, color=WHITE))
        if sub:
            t.add(label(sub, font_size=0.62 * font_size * scale, color=GREY_A))
        t.arrange(DOWN, buff=0.08 * scale).move_to(body.get_center() + RIGHT * 0.38 * scale)
        g.add(t)
    g.body, g.perf, g.stub = body, perf, stub
    return g


class Hook(VoiceoverScene):
    def construct(self):
        self.vouchers()
        self.result()
        self.rumour()
        self.slutsky()
        self.question()
        self.title()

    def vouchers(self):
        t = tables.JENSEN_MILLER_2008.data["design"]
        head = label(r"Hunan and Gansu, \ China, \ 2006", font_size=36, color=GIFF).to_edge(UP, buff=0.5)
        cards = VGroup(*[voucher_glyph(1.0, text=rf"{c:.2f} yuan off", sub=r"each jin of the staple", font_size=30)
                         for c in t["cuts_yuan_per_jin"]]).arrange(DOWN, buff=0.35).to_edge(LEFT, buff=0.7).shift(
            DOWN * 0.35)
        facts = VGroup(
            label(rf"{t['households']:,} of the poorest urban households".replace(",", "{,}"), font_size=32),
            flush(rf"in {t['counties']} county towns: \\ {t['per_province']} in Hunan (rice), \ {t['per_province']} "
                  r"in Gansu (wheat flour)", font_size=27, color=GREY_A),
            flush(rf"rice cost {t['rice_price_hunan']:.2f} yuan a jin (500 g): \\ the vouchers cut it by up to a "
                  r"quarter", font_size=29, color=COCO),
            flush(r"a control group got none; \ each household's voucher \\ was drawn at random, \ June to October",
                  font_size=27, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).next_to(cards, RIGHT, buff=0.7)
        tag = published_tag(r"Jensen and Miller, AER (2008)", corner=DR, font_size=15)
        with self.voiceover(
            "In the spring of 2006, two economists, Robert Jensen and Nolan Miller, went looking for some of the "
            "poorest households in China. <bookmark mark='a'/> They found thirteen hundred of them, on the lists of "
            "the urban poor in eleven county towns, half in Hunan in the south, where people live on rice, and half "
            "in Gansu in the north, where they live on wheat. <bookmark mark='b'/> For five months, some of those "
            "households received vouchers, drawn at random, worth ten, twenty or thirty fen off every jin of their "
            "staple, half a kilogram. Rice cost one yuan twenty a jin, so the biggest voucher cut its price by a "
            "quarter. <bookmark mark='c'/> A control group got nothing. It's a clean experiment: the price of one "
            "food falls, for some households and not others, and nothing else changes."
        ) as vo:
            B.meanwhile(self, vo, "a", B.pair(D.magnifier(), D.house(), B.pic("piggy"), h=2.5, w=3.0),
                        r"among the poorest households in China", COCO, also=(FadeIn(head, shift=DOWN * 0.2), FadeIn(tag),))
            self.play(FadeIn(facts[0]), FadeIn(facts[1]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cards], lag_ratio=0.3), FadeIn(facts[2]))
            vo.wait_until("c")
            self.play(FadeIn(facts[3]))
        self.clear_scene()

    def result(self):
        h = tables.JENSEN_MILLER_2008.data["hunan"]
        tag = published_tag(r"Jensen and Miller, AER (2008), table 3", corner=DR, font_size=16)
        with self.voiceover(
            "So: when rice got cheaper, did they eat more rice? <bookmark mark='a'/> Every textbook says yes. "
            "That's the law of demand, the most basic prediction in economics. <bookmark mark='b'/> In Hunan, among "
            "households that were poor but not the very poorest, the answer was no. They ate less rice while they "
            "held the vouchers, and more again when the vouchers ran out. <bookmark mark='c'/> On their numbers, a "
            "one percent rise in the price of rice raised those households' rice consumption by about 0.45 "
            "percent. Demand sloped up."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.price_tag("RICE", 2.4), B.arrow(1.8, GIFF).rotate(-PI / 2), D.wheat(2.0), label("?", font_size=170, color=E.ACCENT), buff=0.8), r"rice got cheaper: did they eat more?", E.ACCENT),
                B.Panel(B.row(D.book(2.6), B.plot((lambda x: 0.85 - 0.7 * x, BUDGET), w=3.8, h=2.4), buff=1.0), r"every textbook: yes. the law of demand", BUDGET),
                B.Panel(B.row(*[B.named(m, t, c, 46) for m, t, c in ((D.wheat(1.9), r"before", GREY_A), (B.row(D.certificate(1.9, title="VOUCHER"), D.wheat(1.3), buff=0.3), r"with vouchers: less", GIFF), (D.wheat(1.9), r"after: more again", GREY_A))], buff=1.0), r"Hunan, the poor but not the poorest: no (schematic)", GIFF),
                B.Panel(B.row(B.named(B.say_(r"$+1\%$", GREY_A, 140), r"the price", GREY_A, 48), B.arrow(), B.named(B.say_(r"$+0.45\%$", GIFF, 140), r"rice eaten", GIFF, 48), buff=0.9), r"demand sloped up", GIFF),
            ], tag=tag)
        self.clear_scene()

    def rumour(self):
        t = tables.JENSEN_MILLER_2008.data
        m = quote_card(t["marshall_1895"], r"Alfred Marshall, \emph{Principles of Economics}, 3rd edition (1895), "
                                           r"p.\ 208", width=11.4, font_size=25, color=GIFF).to_edge(UP, buff=0.4)
        s = quote_card(t["stigler_1987"], r"George Stigler, \emph{The Theory of Price} (1987), p.\ 23, on the law "
                                          r"of demand", width=10.0, font_size=25, color=E.ACCENT)
        s.next_to(m, DOWN, buff=0.4)
        tag = published_tag(r"both as quoted by Jensen and Miller (2008)", corner=DR, font_size=14)
        head = label(r"a century-old rumour", font_size=34, color=GIFF).to_edge(UP, buff=0.35)
        m.next_to(head, DOWN, buff=0.3)
        s.next_to(m, DOWN, buff=0.35)
        with self.voiceover(
            "This was not supposed to happen, or rather, it was supposed to be a rumour. <bookmark mark='a'/> In "
            "1895 Alfred Marshall added a sentence to the third edition of his Principles. A rise in the price of "
            "bread, he wrote, citing Robert Giffen, drains the poorer labouring families so badly that they must "
            "give up meat, and since bread is still the cheapest food, they consume more of it, and not less. "
            "<bookmark mark='b'/> For a hundred years economists taught the idea and looked for the thing. Nobody "
            "found it. George Stigler, Nobel laureate and sceptic, said that an economist who could show the law of "
            "demand failing in a real market would be assured of immortality, and rapid promotion while still alive."
        ) as vo:
            self.play(FadeIn(tag), FadeIn(head, shift=DOWN * 0.2))
            vo.wait_until("a")
            self.play(FadeIn(m, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(FadeIn(s, shift=UP * 0.2))
        self.clear_scene()

    def slutsky(self):
        t = tables.SLUTSKY_1915.data
        c1 = history_card(r"1915", r"Eugen Slutsky, Kiev: \ ``On the theory of the budget of the consumer''",
                          r"in Italian, in the \emph{Giornale degli Economisti}, July 1915, in the middle of a war",
                          color=SUB, width=5.6, font_size=22, pic="quill")
        c2 = history_card(r"1934--36", r"Hicks and Allen; \ then Schultz and Allen find Slutsky",
                          r"the same equation, reached again in London; Hicks later named it the fundamental "
                          r"equation of value theory", color=INC, width=5.6, font_size=22, pic="book")
        VGroup(c1, c2).arrange(RIGHT, buff=0.5, aligned_edge=UP).move_to(UP * 0.5)
        eq = MathTex(r"\underbrace{\frac{\partial x}{\partial p}}_{\text{what you see}} \;=\; "
                     r"\underbrace{\frac{\partial h}{\partial p}}_{\text{cheaper relative to}} \;-\; "
                     r"\underbrace{x\,\frac{\partial x}{\partial m}}_{\text{richer or poorer}}",
                     font_size=40).next_to(VGroup(c1, c2), DOWN, buff=0.5)
        tag = published_tag(r"Chipman and Lenfant, HOPE 34(3) (2002)", corner=DR, font_size=14)
        with self.voiceover(
            "The equation that explains Hunan was written down in 1915, <bookmark mark='a'/> by Eugen Slutsky, a "
            "statistician in Kiev, in an Italian journal, in the middle of a world war. Almost nobody read it. "
            "<bookmark mark='b'/> Twenty years later John Hicks and Roy Allen, in London, found the same result "
            "for themselves, and only then did Henry Schultz and Allen bring Slutsky's paper to light. "
            "<bookmark mark='c'/> It says that every price change does two things at once. It makes the good "
            "cheaper or dearer relative to everything else, and it makes the buyer richer or poorer. This part is "
            "about those two things, and about what they're worth in dollars."
        ) as vo:
            self.play(FadeIn(tag), FadeIn(c1, shift=UP * 0.2))
            vo.wait_until("a")
            self.play(Indicate(c1, color=SUB, scale_factor=1.02))
            vo.wait_until("b")
            self.play(FadeIn(c2, shift=UP * 0.2))
            vo.wait_until("c")
            self.play(Write(eq), run_time=2.0)
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks: when a price changes, what happens to what people buy, and to how well off they "
            "are? <bookmark mark='a'/> How does a single price change split into two effects? "
            "<bookmark mark='b'/> When can demand slope up, and for whom? <bookmark mark='c'/> And what is a price "
            "change worth in dollars: to one household, and to the cost of living of a whole country?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.price_tag("$", 2.4), B.arrow(), D.cart(2.4), D.person(2.2), label("?", font_size=160, color=E.ACCENT), buff=0.7), r"a price changes: what do people buy, and how do they feel?", E.ACCENT),
                B.Panel(B.row(D.price_tag("$", 2.2), B.pic("two_paths", 2.6), VGroup(B.note_(r"swap", SUB, 60, 3.0), B.note_(r"poorer", INC, 60, 3.0)).arrange(DOWN, buff=0.4), buff=0.7), r"how does it split in two?", SUB),
                B.Panel(B.row(B.plot((lambda x: 0.12 + 0.72 * x, GIFF), names=((r"quantity", 0.5, -0.13, GREY_A), (r"price", -0.12, 0.6, GREY_A))), buff=1), r"when can demand slope up, and for whom?", GIFF),
                B.Panel(B.row(D.person(2.2), B.say_(r"\$ ?", E.ACCENT, 170), D.house(2.0), B.people(6, GREY_B, 0.9, 3), buff=0.8), r"what is it worth, to one home and to a country?", HICKS),
            ])
        self.clear_scene()

    def title(self):
        logo = voucher_glyph(0.9)
        t = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 6 \ $\cdot$ \ Demand", font_size=34, color=E.ACCENT)
        g = VGroup(logo, t, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part six: demand."):
            self.play(Create(logo.body), Create(logo.perf), FadeIn(logo.stub), run_time=1.4)
            self.play(Write(t), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
