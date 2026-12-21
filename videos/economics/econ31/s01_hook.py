from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ31.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.sentence()
        self.yields()
        self.question()
        self.title()

    def sentence(self):
        S = load("spreads")
        head = VGroup(label(r"London, \ 26 July 2012", font_size=30, color=E.ACCENT),
                      label(r"Spain's 10-year yield this month: \ " + rf"{S['jul12']['ES']:.1f}\%; \ Italy's "
                            rf"{S['jul12']['IT']:.1f}\%; \ Germany's {S['jul12']['DE']:.1f}\%", font_size=23,
                            color=GREY_A)).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.7)
        q = quote_card(r"Within our mandate, \ the ECB is ready to do whatever it takes to preserve the euro. \ "
                       r"And believe me, \ it will be enough.", r"Mario Draghi, \ President of the European Central "
                       r"Bank", width=10.4, font_size=30, color=CB).next_to(head, DOWN, buff=0.6)
        foot = label(r"the programme he announced in September was never used", font_size=24, color=PRICE).next_to(
            q, DOWN, buff=0.55)
        bars = VGroup()
        for c, name in (("ES", r"Spain"), ("IT", r"Italy"), ("DE", r"Germany")):
            v = S["jul12"][c]
            b = Rectangle(width=0.9 * v, height=0.55, fill_color=COUNTRY[c], fill_opacity=0.85, stroke_width=0)
            nm = label(name, font_size=22, color=COUNTRY[c])
            val = label(rf"{v:.1f}\%", font_size=22, color=COUNTRY[c])
            bars.add(VGroup(nm, b, val))
        for g in bars:
            g[0].move_to(LEFT * 4.2, aligned_edge=RIGHT)
            g[1].next_to(g[0], RIGHT, buff=0.3)
            g[2].next_to(g[1], RIGHT, buff=0.2)
        bars.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 0.4)
        bcap = label(r"10-year government bond yields, \ July 2012", font_size=20, color=GREY_B).next_to(
            bars, UP, buff=0.4)
        tag = published_tag(r"Draghi, \ speech at the Global Investment Conference, \ London, \ 26 July 2012; \ OECD "
                            r"bond yields via FRED", corner=DR, font_size=12)
        with self.voiceover(
            "On the twenty-sixth of July 2012, the euro looked as if it might break apart. Spain was paying "
            f"{S['jul12']['ES']:.1f} percent to borrow for ten years, Italy {S['jul12']['IT']:.1f}, while Germany paid "
            f"{S['jul12']['DE']:.1f}. Investors were pricing the chance that a country would leave the currency, "
            "or default. <bookmark mark='a'/> That day the president of the European Central Bank, Mario Draghi, "
            "told an investment conference in London: within our mandate, the ECB is ready to do whatever it takes "
            "to preserve the euro. And believe me, it will be enough. <bookmark mark='b'/> In September the bank "
            "announced the programme behind the sentence: it would buy a country's short-term bonds without limit, "
            "on conditions. It never bought a single one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(bcap))
            self.play(LaggedStart(*[GrowFromEdge(g, LEFT) for g in bars], lag_ratio=0.4), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeOut(bars), FadeOut(bcap), run_time=0.5)
            self.play(FadeIn(q, shift=UP * 0.2), run_time=1.0)
            vo.wait_until("b")
            self.play(FadeIn(foot, shift=UP * 0.1))
        self.clear_scene()

    def yields(self):
        S = load("spreads")
        t = np.array(S["t"])
        ax = plane([2007, 2017], [0, 8], center=LEFT * 1.6 + DOWN * 0.3, x_length=8.8, y_length=4.8,
                   xticks=[2008, 2010, 2012, 2014, 2016], yticks=[0, 2, 4, 6, 8],
                   ylabel=r"10-year government bond yield, \ \%", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.0f}", font_size=15)
        lines = {c: path(ax, t, S[c], COUNTRY[c], 3 if c in ("IT", "ES") else 2.4, smooth=False)
                 for c in ("DE", "GB", "IT", "ES")}
        jul = vline(ax, 2012.54, 0, 8, E.ACCENT, 2.5)
        jtag = label(r"26 July 2012", font_size=16, color=E.ACCENT).next_to(ax.ax.c2p(2012.54, 8), UP, buff=0.08)
        side = VGroup(
            label(r"grey: \ Germany", font_size=18, color=COUNTRY["DE"]),
            label(r"blue: \ Britain, \ outside the euro", font_size=18, color=COUNTRY["GB"]),
            label(r"green: \ Italy; \ gold: \ Spain", font_size=18, color=COUNTRY["IT"]),
            label(rf"two years later: \ Spain {S['jul14']['ES']:.1f}\%, \\ Italy {S['jul14']['IT']:.1f}\%",
                  font_size=19,
                  color=E.ACCENT),
            label(r"a sentence, \ and a promise \\ that was never tested", font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).to_edge(RIGHT, buff=0.3)
        tag = data_tag(r"OECD, \ long-term government bond yields, \ monthly, \ via FRED", corner=DR, font_size=12)
        with self.voiceover(
            "Here are the yields, month by month. <bookmark mark='a'/> Germany's in grey, and Britain's in blue: "
            "Britain is outside the euro and borrows in a currency its own central bank issues. "
            "<bookmark mark='b'/> Italy in green and Spain in gold climb away from them from 2010. "
            "<bookmark mark='c'/> Then the sentence. <bookmark mark='d'/> Two years later Spain paid "
            f"{S['jul14']['ES']:.1f} percent and Italy {S['jul14']['IT']:.1f}, about what Britain paid. "
            "<bookmark mark='e'/> Their debts had not shrunk in those two years; they had grown. What "
            "changed was a promise by a central bank, which never had to be kept. This part asks how a central bank "
            "can do that, and how anyone can tell what it achieves."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), run_time=0.8)
            vo.wait_until("a")
            self.play(Create(lines["DE"]), Create(lines["GB"]), FadeIn(side[0]), FadeIn(side[1]), run_time=1.6)
            vo.wait_until("b")
            self.play(Create(lines["IT"]), Create(lines["ES"]), FadeIn(side[2]), run_time=2.0)
            vo.wait_until("c")
            self.play(Create(jul), FadeIn(jtag))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "This part's question: what does a central bank actually do, and how do we know what it achieves? "
            "<bookmark mark='a'/> What it does, day to day, to set an interest rate. <bookmark mark='b'/> How anyone "
            "can measure the effects of its decisions, when it makes them because of what it sees coming. "
            "<bookmark mark='c'/> And what it can do when its rate is already at zero, or when a country's debt is "
            "under attack."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.bank_building(3.0), D.magnifier(1.2), buff=1.0), r"what does a central bank do, and how do we know?", E.ACCENT),
                B.Panel(B.row(D.bank_building(2.4), B.arrow(), B.say_(r"\%", RATE, 190), buff=1.0), r"how does it set a rate, day to day?", CB),
                B.Panel(B.row(D.bank_building(2.0), VGroup(B.arrow(2.2), B.arrow(2.2).flip()).arrange(DOWN, buff=0.4), D.factory(2.2), label("?", font_size=160, color=E.ACCENT), buff=0.8), r"how to measure it, when it acts on what it sees coming?", OUTPUT),
                B.Panel(B.row(B.say_(r"0\%", RATE, 170), D.capitol(2.2), D.flame(1.7), buff=1.0), r"and what if it's at zero, or a country is under attack?", HOLD),
            ])
        self.clear_scene()

    def title(self):
        F = load("film")
        mini = plane([1954, 2027], [0, 20], x_length=4.2, y_length=1.4)
        logo = path(mini, F["t"], F["ff"], RATE, 2.6, smooth=False)
        tt = label(r"Economics, Built", font_size=60)
        sub = label(r"Part 31 \ $\cdot$ \ The Central Bank", font_size=34, color=E.ACCENT)
        VGroup(logo, tt, sub).arrange(DOWN, buff=0.45)
        with self.voiceover("Economics, Built. Part thirty-one: the central bank."):
            self.play(Create(logo), run_time=1.6)
            self.play(Write(tt), run_time=1.2)
            self.play(FadeIn(sub, shift=UP * 0.15))
        self.wait(1.0)
        self.clear_scene()
