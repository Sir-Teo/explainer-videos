from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.then()
        self.now()
        self.since2000()
        self.index()
        self.paths()
        self.title()

    def then(self):
        H = R["hook"]
        cap = draw.mortarboard(2.4).move_to([-4.0, 0.6, 0])
        c = stat_cards([(usd(H["pub64"]), "a year's tuition at a public college, 1963-64", COLLEGE),
                        (usd(H["pub64_real"]), "the same, in 2023-24 dollars", MARKET)], y=0.6, size=44, span=7.6).shift(RIGHT * 2.0)
        src = source("NCES, Digest of Education Statistics 2024, Table 330.10", size=12)
        beat(self,
             "Picture a student arriving at a state university in the autumn of 1963. "
             f"<bookmark mark='a'/> A year's tuition and fees at an American public college then averaged {H['pub64']:.0f} dollars. "
             f"<bookmark mark='b'/> In today's money, about {H['pub64_real']:,.0f}. <bookmark mark='c'/> To the student, a degree "
             "was cheap.",
             base=[src], steps=[cap, c[0], c[1]])

    def now(self):
        H = R["hook"]
        c = stat_cards([(usd(H["pub24"]), "public, 2023-24", COLLEGE), (usd(H["np24"]), "private non-profit, 2023-24", FAMILY),
                        (usd(H["cost_np24"]), "private non-profit with room and board", OUT)], y=0.5, size=40, span=12.4)
        note = tx(f"public tuition, after inflation: {H['pub24_real'] / H['pub64_real']:.1f} times its 1963-64 level", 20, STOCK, bold=True
                  ).move_to([0, -1.5, 0])
        src = source("NCES, Digest of Education Statistics 2024, Table 330.10 (average undergraduate tuition and fees)", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2023-24 the average public college charged {H['pub24']:,.0f} dollars a year. "
             "<bookmark mark='b'/> Private non-profit colleges charged nearly five times as much, <bookmark mark='c'/> and "
             "more again with a room and meals. <bookmark mark='d'/> After inflation, public tuition is "
             f"{H['pub24_real'] / H['pub64_real']:.1f} times what our student paid.",
             base=[src], steps=list(c) + [note])

    def since2000(self):
        H = R["hook"]
        c = stat_cards([(usd(H["np00"]), "private non-profit tuition, 1999-2000", FAMILY),
                        (usd(H["np00_real"]), "the same, in 2023-24 dollars", MARKET),
                        (usd(H["np24"]), "private non-profit tuition, 2023-24", OUT)], y=0.9, size=38, span=12.4)
        c2 = stat_cards([(usd(H["pub4_24"]), "public four-year tuition, 2023-24", COLLEGE),
                         (usd(H["cost_pub24"]), "public, with room and board", STATE)], y=-1.3, size=34, span=9)
        src = source("NCES, Digest of Education Statistics 2024, Table 330.10", size=12)
        beat(self,
             "<bookmark mark='a'/> Nor has the rise slowed this century. In 1999-2000 private non-profit tuition averaged "
             f"{H['np00']:,.0f} dollars, <bookmark mark='b'/> about {H['np00_real']:,.0f} in today's money. "
             f"<bookmark mark='c'/> Now it is {H['np24']:,.0f}, {100 * (H['np24'] / H['np00_real'] - 1):.0f} per cent more "
             "after inflation, in under twenty-five years. <bookmark mark='d'/> Public four-year colleges charge far less, "
             "<bookmark mark='e'/> though a room and meals more than double their bill.",
             base=[src], steps=list(c) + list(c2))

    def index(self):
        H = R["hook"]
        c = stat_cards([(f"{H['tu_ratio']:.1f}x", f"tuition, school fees and childcare prices since {int(H['k0'])}", OUT),
                        (f"{H['cpi_ratio']:.1f}x", "all consumer prices", MARKET)], y=0.6, size=46, span=9)
        src = source("BLS consumer price indexes via FRED: tuition, other school fees and childcare; all items", size=12)
        beat(self,
             f"<bookmark mark='a'/> The government's price index for tuition and school fees has risen about {H['tu_ratio']:.0f} times "
             f"since {int(H['k0'])}. <bookmark mark='b'/> All consumer prices rose about {H['cpi_ratio']:.1f} times. Few things you can "
             "buy have grown dearer so steadily for so long.",
             base=[src], steps=list(c))

    def paths(self):
        H = R["hook"]
        pub = {float(y): v / 1000 for y, v in H["real_path"].items()}
        npf = {float(y): v / 1000 for y, v in H["np_real_path"].items()}
        ch = line_chart({"public": (pub, COLLEGE), "private non-profit": (npf, FAMILY)}, x=(1964, 2024), y=(0, 45),
                        xticks=[1964, 1980, 2000, 2024], yticks=[0, 10, 20, 30, 40], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.0f}k", ylabel="tuition and fees a year, 2023-24 dollars", width=8.4, height=4.0,
                        center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("NCES, Digest of Education Statistics 2024, Table 330.10 (constant 2023-24 dollars)", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is the public price after inflation: flat until about 1980, then climbing for forty years, "
             "and slipping since 2020 as general inflation outran it. <bookmark mark='b'/> The private price, nearly five times "
             "higher, followed the same shape. Why does a degree get dearer when almost everything made gets cheaper?",
             base=[ch.frame, src], steps=[VGroup(L["public"], Lb["public"]), VGroup(L["private non-profit"], Lb["private non-profit"])])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-two: education. Why does the price of a degree rise faster than almost "
                            "anything else?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
