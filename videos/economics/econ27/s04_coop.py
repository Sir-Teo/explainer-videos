from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ27.common import *  # noqa: F403


class Coop(VoiceoverScene):
    def construct(self):
        card(self, 3, r"The co-op as a model", r"What sets how much a whole economy produces?", "Chapter three. The "
             "co-op as a model.", lit={1977: r"Sweeney and Sweeney", 1998: r"Krugman"}, scale=("market",),
             horizon=("weeks",))
        self.rules()
        self.curve()
        self.lessons()

    def rules(self):
        c = load("coop_path")
        tag = island_tag(corner=DR, font_size=16)
        with self.voiceover(
            "Here is the co-op as Agora runs it. <bookmark mark='a'/> Each couple wants "
            f"{c['target']:.0f} coupons in reserve. <bookmark mark='b'/> A couple at its reserve wants to go out "
            f"in about {100 * c['p']:.0f} percent of weeks, and less often when it is short. "
            "<bookmark mark='c'/> Below its reserve, it is keen to sit; above it, less and less keen. "
            "<bookmark mark='d'/> An evening needs a couple going out and a couple sitting, so the number of "
            "evenings is set by the shorter queue. <bookmark mark='e'/> And the number of coupons in the co-op "
            "never changes, unless the board prints more. Notice what is not in the model: no couple is lazy, no "
            "sitter is unskilled, and nobody's taste for evenings out ever changes."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.house(2.4), D.ticket(2.6, text="1 EVENING"), D.house(2.4), buff=0.8), r"how the co-op runs", E.ACCENT),
                B.Panel(B.many(lambda k: D.ticket(1.3, text="1"), int(c["target"]), 5, 0.2), r"each couple wants this many in reserve", COUPON),
                B.Panel(B.many(lambda k: Circle(0.45, stroke_width=0, fill_color=SPEND if k < round(10 * c["p"]) else GREY_D, fill_opacity=1), 10, 10, 0.2), r"with a full reserve: out about 3 weeks in 10", SPEND),
                B.Panel(B.plot((lambda x: 0.92 - 0.8 / (1 + 2.72 ** (-14 * (x - 0.5))), SAVE), names=((r"short", 0.15, -0.12, GREY_B), (r"flush", 0.88, -0.12, GREY_B))), r"the shorter of coupons, the keener to sit (schematic)", SAVE),
                B.Panel(B.row(B.people(5, SAVE, 1.5), B.people(2, SPEND, 1.5), buff=1.6), r"evenings are set by the shorter queue", OUTPUT),
                B.Panel(B.row(B.many(lambda k: D.ticket(1.1, text="1"), 12, 4, 0.12), B.pic("lock", 2.0), buff=1.0), r"and the number of coupons never changes", COUPON),
            ], tag=tag)
        self.clear_scene()

    def curve(self):
        c = load("coop_curve")
        ax = plane([0, 24], [0, 0.32], center=LEFT * 1.8 + DOWN * 0.3, x_length=8.4, y_length=4.8,
                   xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[0, 0.1, 0.2, 0.3], xlabel=r"coupons per couple",
                   ylabel=r"per couple per week", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.1f}",
                   font_size=16)
        go = path(ax, c["coupons"], c["goers"], color=SPEND, width=3)
        sit = path(ax, c["coupons"], c["sitters"], color=SAVE, width=3)
        ev = path(ax, c["coupons"], c["evenings"], color=OUTPUT, width=5)
        tgt = seg(ax, c["target"], 0, c["target"], 0.32, color=GREY_B, width=2, dashed=True)
        side = VGroup(
            label(r"want to go out", font_size=20, color=SPEND),
            label(r"willing to sit", font_size=20, color=SAVE),
            label(r"evenings: \ the shorter queue", font_size=21, color=OUTPUT),
            flush(r"left: \ too few coupons, \\ everyone hoards: \ a recession", font_size=20, color=PRICE),
            flush(r"right: \ too many, \\ nobody will sit: \ excess demand", font_size=20, color=HOLD),
            flush(rf"best near {c['best']:.0f} a couple: \\ {c['best_evenings']:.2f} evenings", font_size=20,
                  color=OUTPUT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "Now run the co-op with different amounts of money, from one coupon a couple to twenty-four, and watch "
            "a few years of weeks at each. <bookmark mark='a'/> In blue, the share of couples who want to go out "
            "each week. It rises with the coupons they hold. <bookmark mark='b'/> In violet, the share willing to "
            "sit. It falls as their reserves fill. <bookmark mark='c'/> In green, the evenings that actually "
            "happen: the shorter of the two queues. <bookmark mark='d'/> On the left, with too few coupons, "
            "everyone hoards and the co-op is in recession. More money raises output one for one with the "
            "willingness to spend. <bookmark mark='e'/> On the right, with too many coupons, nobody needs to sit, "
            "and evenings are scarce because sitters are: the co-op's version of an economy running too hot. "
            f"<bookmark mark='f'/> In between, near {c['best']:.0f} coupons a couple, it manages about "
            f"{c['best_evenings']:.2f} evenings a couple a week, as many as its members want. Output is set by "
            "demand on the left, and by capacity on the right."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(tgt), run_time=0.8)
            vo.wait_until("a")
            self.play(Create(go), FadeIn(side[0]), run_time=1.2)
            vo.wait_until("b")
            self.play(Create(sit), FadeIn(side[1]), run_time=1.2)
            vo.wait_until("c")
            self.play(Create(ev), FadeIn(side[2]), run_time=1.5)
            for mk, r_ in zip("def", side[3:]):
                vo.wait_until(mk)
                self.play(FadeIn(r_))
        self.clear_scene()

    def lessons(self):
        with self.voiceover(
            "Three lessons. <bookmark mark='a'/> First, a general glut is possible after all: when people want to "
            "hold more money than there is, they try to sell more than they buy, and everyone fails at once. "
            "<bookmark mark='b'/> Second, output can be set by spending, not by what the economy is able to "
            "produce. <bookmark mark='c'/> Third, the cure need not change anyone's character or skills. More money "
            "will do. <bookmark mark='d'/> The real co-op, by Krugman's account, first tried rules obliging members "
            "to go out, and recovered when more coupons were issued. <bookmark mark='e'/> One difference matters. "
            "The co-op fixed the price of an evening in coupons. In a real economy, prices and wages could fall, "
            "making each coupon worth more. Chapter nine asks why they fall so slowly."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[B.note_(t, COUPON, 90, 1.8) for t in "123"], buff=1.0), r"three lessons", E.ACCENT),
                B.Panel(B.row(B.people(6, SAVE, 1.3, 3), B.arrow(), B.crossed(D.cart(2.6)), buff=0.9), r"1. everyone can fail to sell at once", SAVE),
                B.Panel(B.row(D.factory(2.8), B.bars([(10, "", r"could make", GREY_B), (6, "", r"does make", OUTPUT)], width=1.3, buff=0.9), buff=1.4), r"2. spending can set output (schematic)", OUTPUT),
                B.Panel(B.row(B.crossed(D.wrench(2.2)), B.many(lambda k: D.ticket(1.2, text="1"), 9, 3, 0.15), buff=1.4), r"3. no one need change: more money will do", COUPON),
                B.Panel(B.row(B.crossed(B.note_(r"new rules", GREY_B, 54)), B.arrow(), B.many(lambda k: D.ticket(1.2, text="1"), 6, 3, 0.15), buff=0.8), r"the real co-op: rules failed, coupons worked", COUPON),
                B.Panel(B.row(D.price_tag("$2", 2.2), B.arrow(), D.price_tag("$1", 2.2), D.person(2.2, color=GREY_B), buff=0.7), r"but in life prices could fall. why so slowly?", PRICE),
            ])
        self.clear_scene()
