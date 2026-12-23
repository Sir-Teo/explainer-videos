from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ16.common import *  # noqa: F403

NAMES = ("ana", "bo", "dara", "friday")


class Ads(VoiceoverScene):
    def construct(self):
        card(self, 11, r"The auction behind every search", r"Three slots beside a search, \ many advertisers: \ who "
             r"gets which, \ and what do they pay?", "Chapter eleven. The auction behind every search.",
             lit={1998: r"GoTo.com", 2002: r"Google's AdWords", 2007: r"Edelman, Ostrovsky and Schwarz; \ Varian"},
             scale=("firm", "market"), horizon=("a day",))
        self.history()
        self.board()
        self.vcg()
        self.practice()

    def history(self):
        tag = published_tag(r"Edelman, Ostrovsky and Schwarz, AER 97(1) (2007)", corner=DR, font_size=16)
        with self.voiceover(
            "Every advertisement beside a search result is placed by an auction, run while the page loads. "
            "<bookmark mark='a'/> The idea began in 1998 with a company called GoTo.com, which sold the places "
            "beside its results to the highest bidders, who paid per click. <bookmark mark='b'/> Each paid its own "
            "bid, and that made the bidding unstable. An advertiser would top a rival by a cent, then drop back to "
            "just above the one below, and the rival would do the same. <bookmark mark='c'/> With software doing the "
            "bidding, prices cycled in a sawtooth, many times an hour. <bookmark mark='d'/> In 2002 Google changed "
            "the rule: each advertiser pays, per click, the bid of the advertiser one place below. "
            "<bookmark mark='e'/> It is called the generalized second-price auction, and it became the industry's "
            "standard. It sounds like Vickrey's auction. It isn't."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(D.search_page(3.4), r"every search runs an auction", E.ACCENT),
                B.Panel(B.row(label(r"1998", font_size=110, color=E.ACCENT), B.many(lambda k: B.note_((r"1st place", r"2nd place", r"3rd place")[k], (FIRST, GREY_B, GREY_B)[k], 38, 3.2), 3, 1, 0.2), buff=1.4), r"places for sale, paid by the click", FIRST),
                B.Panel(B.row(D.person(2.4, color=FIRST), B.note_(r"$+$1 cent", FIRST, 50), D.person(2.4, color=SECOND), buff=0.7), r"pay your own bid, so top the rival by a cent", FIRST),
                B.Panel(VGroup(B.frame_(8.4, 3.4), VMobject(stroke_color=HOLD, stroke_width=9).set_points_as_corners([[0.2 + 8.0 * (k // 2 + (k % 2) * 0.98) / 4, 0.6 + 2.5 * (k % 2), 0] for k in range(8)])), r"prices in a sawtooth, all day (schematic)", HOLD),
                B.Panel(B.many(lambda k: B.row(B.note_((r"1st pays", r"2nd pays")[k], SECOND, 40, 2.8), B.arrow(1.0), B.note_((r"the 2nd's bid", r"the 3rd's bid")[k], GREY_B, 40, 3.6), buff=0.4), 2, 1, 0.5), r"2002, Google: pay the bid below yours", SECOND),
                B.Panel(B.row(B.named(B.note_(r"next bid", SECOND, 50), r"Google", SECOND, 40), label(r"$\neq$", font_size=120, color=HOLD), B.named(B.note_(r"harm done", E.ACCENT, 50), r"Vickrey", E.ACCENT, 40), buff=1.0), r"it sounds like Vickrey's; it isn't", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def slots(self, g, center):
        ctrs = g["ctrs"]
        boxes = VGroup()
        for k, c in enumerate(ctrs):
            h = 0.55 + 0.6 * c / ctrs[0]
            r = RoundedRectangle(width=3.6, height=h + 0.15, corner_radius=0.08, stroke_color=GREY_B, stroke_width=2)
            t = label(rf"slot {k + 1}: \ {c:.0f} clicks", font_size=23, color=GREY_A).move_to(r)
            boxes.add(VGroup(r, t))
        boxes.arrange(DOWN, buff=0.18).move_to(center)
        return boxes

    def board(self):
        g = load("gsp")
        head = label(r"the island's notice board: \ three slots, \ four advertisers", font_size=28,
                     color=E.ACCENT).to_edge(UP, buff=0.4)
        boxes = self.slots(g, LEFT * 3.6 + DOWN * 0.2)
        who = VGroup(*[VGroup(islander(k, 0.6), label(rf"{v:.0f} a click", font_size=20,
                                                      color=island.CAST[k].color)).arrange(DOWN, buff=0.06)
                       for k, v in zip(NAMES, g["values"])]).arrange(RIGHT, buff=0.5)
        who.next_to(head, DOWN, buff=0.35).shift(RIGHT * 2.6)
        v = g["values"]
        c = g["ctrs"]
        side = VGroup(
            label(r"if all bid their values: \ Ana gets slot 1, \ and pays Bo's bid, \ 8 a click", font_size=21),
            label(rf"Ana's profit: \ {c[0]:.0f} $\times$ ({v[0]:.0f} $-$ {v[1]:.0f}) $=$ "
                  rf"{g['deviation_profits_top'][0]:.0f}", font_size=22, color=ANA),
            label(r"if Ana bids under 8 instead, \ she drops to slot 2, \ and pays Dara's 6", font_size=21),
            label(rf"profit: \ {c[1]:.0f} $\times$ ({v[0]:.0f} $-$ {v[2]:.0f}) $=$ "
                  rf"{g['deviation_profits_top'][1]:.0f}", font_size=22, color=HOLD),
            label(r"bidding your value is not best here: \ this is not Vickrey's auction", font_size=23,
                  color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(who, DOWN, buff=0.4).to_edge(RIGHT, buff=0.35)
        tag = island_tag(corner=DR, font_size=15)
        with self.voiceover(
            "The island's notice board has three slots. The top one is seen most: it gets two hundred clicks a day, "
            "the second a hundred and twenty, the third sixty. <bookmark mark='a'/> Four advertisers want them. A "
            "click is worth ten shells to Ana, eight to Bo, six to Dara and four to Friday. "
            "<bookmark mark='b'/> Suppose everyone bids their value. Ana gets the top slot and pays Bo's bid, eight a "
            "click. <bookmark mark='c'/> Her profit is two hundred clicks times two: four hundred. "
            "<bookmark mark='d'/> But if Ana bids a little under eight, she falls to the second slot, and pays "
            "Dara's six. <bookmark mark='e'/> A hundred and twenty clicks times four is four hundred and eighty: "
            "more. <bookmark mark='f'/> So bidding your value is not the best thing to do. In Vickrey's auction it "
            "always is."
        ) as vo:
            self.play(FadeIn(head), FadeIn(boxes), FadeIn(tag))
            vo.wait_until("a")
            self.play(FadeIn(who))
            for mk, r in zip("bcdef", side):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
        self.clear_scene()

    def vcg(self):
        g = load("gsp")
        tag = agora_tag(corner=DR, font_size=16)
        with self.voiceover(
            "What would Vickrey's rule be here? Each advertiser should pay the harm its presence does to the others. "
            "<bookmark mark='a'/> Ana, in the top slot, pushes Bo down from two hundred clicks to a hundred and "
            "twenty, Dara from a hundred and twenty to sixty, and Friday off the board. At their values, that costs "
            "them twelve hundred and forty shells: six point two a click. <bookmark mark='b'/> Here are Vickrey's "
            "prices for all three slots, beside what everyone would pay if all bid their values in the "
            "second-price auction for slots. <bookmark mark='c'/> In 2007 Benjamin Edelman, Michael Ostrovsky and "
            "Michael Schwarz, and separately Hal Varian, showed that the second-price auction for slots has an "
            "equilibrium in which bidders shade, <bookmark mark='d'/> and each ends up paying exactly Vickrey's "
            "price. <bookmark mark='e'/> The same revenue as Vickrey's auction, by a different road: chapter five's "
            "theorem, at work in the largest auction market in the world."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.note_(r"your slot", E.ACCENT, 48), B.arrow(), B.people(3, HOLD, 1.5), buff=0.8), r"Vickrey for slots: pay the harm you do", E.ACCENT),
                B.Panel(B.bars([(640, r"640", r"Bo", BO), (360, r"360", r"Dara", DARA), (240, r"240", r"Friday", FRIDAY)], width=1.5, buff=1.6), r"Ana's harm: 1,240 shells, or 6.2 a click", SECOND),
                B.Panel(B.row(*[B.bars([(a, f"{a:.1f}".rstrip("0").rstrip("."), "", FIRST), (b, f"{b:.1f}".rstrip("0").rstrip("."), n, SECOND)], height=3 * a / 8, width=1.0, buff=0.2) for a, b, n in ((8, g["vcg_total"][0] / g["ctrs"][0], r"slot 1"), (6, g["vcg_total"][1] / g["ctrs"][1], r"slot 2"), (4, g["vcg_total"][2] / g["ctrs"][2], r"slot 3"))], buff=1.5, edge=DOWN), r"amber: pay the next bid; blue: Vickrey's price", GREY_A),
                B.Panel(B.row(B.people(3, FIRST, 1.8), B.arrow(), B.note_(r"shade the bid", FIRST, 50), buff=0.8), r"so bidders shade", FIRST),
                B.Panel(B.row(B.note_(r"next bid, shaded", FIRST, 46), label("=", font_size=110), B.note_(r"Vickrey's price", SECOND, 46), buff=0.7), r"and end up paying Vickrey's price", E.ACCENT),
                B.Panel(B.row(D.search_page(2.8), B.coins(6, 2.8), buff=1.4), r"the same revenue, by another road", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def practice(self):
        rows = point_cards([
            (r"quality", r"bids weighted by \\ the chance of a click", SECOND, "cursor"),
            (r"reserves", r"a floor on every \\ keyword: \ chapter thirteen", RESERVE, "floor_line"),
            (r"billions a day", r"each search \\ its own auction", PRICE, "search_page"),
            (r"display ads", r"moved to pay-your-bid \\ in 2019: \ chapter fifteen", FIRST, "web_page"),
        ], width=12.0, cols=2, font_size=23, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"the real thing", font_size=32, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "The real auctions add more. <bookmark mark='a'/> Bids are weighted by the predicted chance that the "
            "advertisement is clicked, so that a slot goes to whoever is expected to pay the most for it, not just "
            "whoever bids the most per click. Every keyword has a reserve price, which chapter thirteen measures. "
            "There are billions of these auctions a day, one for each search. <bookmark mark='b'/> And the "
            "auctions for display advertisements on other websites moved from second price to pay-your-bid in 2019, "
            "for reasons chapter fifteen explains."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows.cards[0], shift=UP * 0.1))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in rows.cards[1:3]], lag_ratio=0.8), run_time=5)
            vo.wait_until("b")
            self.play(FadeIn(rows.cards[3], shift=UP * 0.1))
        self.clear_scene()
