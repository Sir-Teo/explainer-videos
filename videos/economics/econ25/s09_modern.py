from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ25.common import *  # noqa: F403


class Modern(VoiceoverScene):
    def construct(self):
        card(self, 8, r"Zimbabwe and Venezuela", r"Do the old lessons still hold?", "Chapter eight. Zimbabwe and "
             "Venezuela.", lit={2008: r"Zimbabwe", 2018: r"Venezuela"}, scale=("nation",), horizon=("a year",))
        self.zimbabwe()
        self.venezuela()
        self.same()

    def zimbabwe(self):
        hk = load("laffer")["table"]
        z = next(r for r in hk if r["key"] == "zimbabwe")
        tag = published_tag(r"Hanke and Krus (2012)", corner=DR, font_size=16)
        with self.voiceover(
            "The twenty-first century has had its own. <bookmark mark='a'/> In Zimbabwe, from 2000, commercial farms "
            "were seized and redistributed, and farm output and exports fell sharply. <bookmark mark='b'/> The "
            "government ran deficits, and its central bank spent heavily on its own account, both paid for by "
            f"printing. <bookmark mark='c'/> By November 2008, prices were rising about {z['monthly_pct'] / 1e9:.0f} "
            "billion percent a month, doubling about once a day. <bookmark mark='d'/> In January 2009 the central "
            "bank issued a note for one hundred trillion Zimbabwe dollars. <bookmark mark='e'/> Weeks later the "
            "country gave up its currency altogether and used American dollars and South African rand. Prices "
            "stopped rising almost at once."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.world_map(7.0, color=GREY_C)), r"the twenty-first century has had its own", E.ACCENT),
                B.Panel(B.row(D.tractor(2.6), B.crossed(D.field(3.4)), buff=1.0), r"from 2000: farms seized, output falls", GREY_A),
                B.Panel(B.row(D.capitol(2.4), D.press(2.4), B.many(lambda k: D.note_bill(1.1), 9, 3, 0.12), buff=0.8), r"deficits paid by printing", PRICE),
                B.Panel(B.row(D.price_tag("1", 1.5), B.arrow(0.8), D.price_tag("2", 1.5), B.arrow(0.8), D.price_tag("4", 1.5), B.arrow(0.8), D.price_tag("8", 1.5), buff=0.25), r"November 2008: doubling about every day", PRICE),
                B.Panel(VGroup(D.note_bill(7.0).set_opacity(0.35), label(r"100{,}000{,}000{,}000{,}000", font_size=62)), r"January 2009: one banknote", MONEY),
                B.Panel(B.row(B.crossed(B.note_(r"Z\$", GREY_B, 70)), B.arrow(), B.note_(r"US\$", MONEY, 70), B.note_(r"rand", CB, 70), buff=0.7), r"a new money, and prices stopped rising", CB),
            ], tag=tag)
        self.clear_scene()

    def venezuela(self):
        tag = published_tag(r"IMF Western Hemisphere Department, \ statements of July and October 2018", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Venezuela followed the same road a decade later. <bookmark mark='a'/> From 2014 the price of oil, almost "
            "all of its exports, collapsed, and output fell year after year. <bookmark mark='b'/> The government's "
            "deficits were financed by the central bank. <bookmark mark='c'/> In July 2018 the IMF projected "
            "inflation of one million percent for the year. <bookmark mark='d'/> That August the government struck "
            "five zeros off the currency, which changes the units but not the printing. <bookmark mark='e'/> What "
            "slowed it was the dollar: by the end of the decade many shops priced and took payment in dollars, and "
            "the bolívar's tax base had nearly vanished."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.pumpjack(3.2), label("?", font_size=150, color=E.ACCENT), buff=0.8), r"Venezuela, a decade later", E.ACCENT),
                B.Panel(B.row(D.barrel(2.4), Arrow(UP * 1.3, DOWN * 1.3, buff=0, stroke_width=16, color=PRICE), buff=1.0), r"2014: the price of its oil collapses", GREY_A),
                B.Panel(B.row(D.capitol(2.6), D.press(2.6), buff=1.0), r"deficits, financed by the central bank", PRICE),
                B.Panel(B.say_(r"1{,}000{,}000\%", PRICE, 190), r"the IMF's projection for 2018", PRICE),
                B.Panel(MathTex(r"1\,000\,000 \;\to\; 10", font_size=140, color=MONEY), r"five zeros gone; the printing went on", MONEY),
                B.Panel(B.row(D.shop(2.8), D.price_tag("US$", 2.6), buff=1.0), r"what slowed it was the dollar", CB),
            ], tag=tag)
        self.clear_scene()

    def same(self):
        fc = point_cards([
            (r"the cause", r"a deficit larger than \\ taxes and loans could cover", PRICE, "capitol"),
            (r"the mechanism", r"printing, \ then flight \\ from money (chapter 6)", MONEY, "note_bill"),
            (r"the paradox", r"printing beyond the \\ Laffer peak", PRICE, "laffer"),
            (r"the end", r"a new fiscal regime, \\ or a new money", CB, "shield_check"),
        ], width=12.0, cols=2, font_size=22, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"the same framework, \ a century apart", font_size=32, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "The framework of the last three chapters fits both. <bookmark mark='a'/> The cause: a deficit larger than "
            "taxes and loans could cover. <bookmark mark='b'/> The mechanism: printing, and then flight from money. "
            "<bookmark mark='c'/> The paradox: printing beyond the point where it raises any more. "
            "<bookmark mark='d'/> And the end: a fiscal regime people believe, or, when no one believes anything, "
            "someone else's money."
        ) as vo:
            self.play(FadeIn(head), FadeIn(fc.cards[0]))
            for mk, c in zip("bcd", fc.cards[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
