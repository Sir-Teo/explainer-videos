from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Data(VoiceoverScene):
    def construct(self):
        card(self, 12, "Data and borders", "Who gets paid for the words a model learns from, and who may buy the chips?",
             "Chapter twelve. Data and borders: paying for what models learn from, and governments deciding who may buy the chips.",
             lit=("moat", "change"))
        self.licensing()
        self.wiley()
        self.h20()
        self.licences()
        self.cheap()
        self.lesson()

    def licensing(self):
        Dd = R["data"]
        items = [("2023", Dd["rd23"], RIVAL, f"${Dd['rd23']:.0f}m"), ("2025", Dd["rd"], APP, f"${Dd['rd']:.0f}m")]
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.8, gap=1.4, size=18, max_value=160)
        bars.move_to([-2.4, -0.4, 0])
        note = tx("Reddit's 'other revenue': content licensing and products sold to users", 16, GREY_A).move_to([3.2, 0.6, 0])
        hd = tx("Selling the conversation", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Reddit, Form 10-K for 2025", size=12)
        beat(self,
             "Models learn from text, and text has owners. <bookmark mark='a'/> Reddit, the forum site, earned "
             f"{Dd['rd23']:.0f} million dollars of what it calls other revenue in 2023, <bookmark mark='b'/> and {Dd['rd']:.0f} "
             "million in 2025, most of it, its annual report says, from licensing its content. That is small beside its "
             "advertising, but it is a price on something that used to be taken for free.",
             base=[hd, src, note], steps=[bars[0], bars[1]])

    def wiley(self):
        Dd = R["data"]
        c = stat_cards([(f"${Dd['wy']:.0f}m", "Wiley's AI licensing revenue, year to April 2026 (from Part 41)", APP)], y=0.4, size=48, span=6)
        bk = draw.bookshelf(4.0, rows=2).move_to([0, -2.0, 0])
        src = source("John Wiley & Sons, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Publishers are selling too: Wiley earned "
             f"{Dd['wy']:.0f} million dollars last year licensing its books and journals for training. The market and the "
             "courts are setting a price for training data at the same time, and the next chapter turns to the courts.",
             base=[src], steps=[VGroup(c[0], bk)])

    def h20(self):
        Cn = R["china"]
        pk = draw.chip_package(2.4).move_to([-4.0, 0.3, 0])
        c = VGroup(tx(bn(Cn["h20"], 1), 44, LOSS, bold=True), tx("Nvidia's charge when exports of its China chip needed a licence, April 2025", 15, GREY_A),
                   tx(f"${Cn['h20rev']}m", 44, STOCK, bold=True), tx("its sales of that chip under the licences granted later", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([2.0, 0.3, 0])
        src = source("NVIDIA, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "Then the borders. <bookmark mark='a'/> In April 2025 the American government told Nvidia it needed a licence to "
             "sell China even the H20, a chip it had been selling there. Nvidia wrote off "
             f"{Cn['h20']:.1f} billion dollars of stock and orders. <bookmark mark='b'/> Licences followed in August, with officials "
             f"expecting a share of the revenue for the government; Nvidia sold about {Cn['h20rev']} million dollars' worth.",
             base=[pk, src], steps=[c[:2], c[2:]])

    def licences(self):
        q = quote(["'NVIDIA is not assuming any Data Center compute revenue from China in its outlook.'"],
                  "NVIDIA, outlook for the quarter to January 2027, 17 November 2026", size=22).move_to([0, 0.6, 0])
        note = tx("the world's second-largest economy, left out of the largest chip maker's forecast", 18, LOSS, bold=True).move_to([0, -1.5, 0])
        src = source("NVIDIA, press release of 17 November 2026; Alibaba Group, Form 20-F for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Its latest outlook assumes it will sell China no data-centre chips at all. "
             "<bookmark mark='b'/> Export controls have split the market in two: one built on American chips, and one in "
             "China built increasingly on its own. Alibaba's annual report says its own chip-design arm now has a graphics "
             "processor in production at scale.",
             base=[src], steps=[q, note])

    def cheap(self):
        Cn = R["china"]
        items = [("OpenAI's flagship, output", Cn["flag_out"], LAB, f"${Cn['flag_out']:.0f}"),
                 ("DeepSeek-V4-Pro, output, peak hours", Cn["ds_out"], RIVAL, f"${Cn['ds_out']:.2f}")]
        rows = hbars(items, max_value=45, x0=0.6, top=0.9, row=1.3, length=5.0, size=17, bar_h=0.62)
        hd = tx("A million output tokens, November 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Price lists of OpenAI and DeepSeek, retrieved 29 November 2026", size=12)
        beat(self,
             "And the Chinese side competes on price. <bookmark mark='a'/> OpenAI's flagship charges "
             f"{Cn['flag_out']:.0f} dollars for a million tokens of output; <bookmark mark='b'/> DeepSeek's best model, "
             f"{Cn['ds_out']:.2f}, a tenth as much. In the Works' terms of chapter one, it is the cheap rival that caps what the "
             "leader can charge.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("the text models learn from is getting a price", APP),
                 ("governments decide who may buy the best chips", LOSS),
                 ("China builds its own chips and sells models cheaply", RIVAL)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things, then. <bookmark mark='a'/> The text models learn from is getting a price. <bookmark mark='b'/> "
             "Governments decide who may buy the best chips. <bookmark mark='c'/> And the market cut off from them is building "
             "its own, and selling its models cheaply to the world.",
             base=[head("Data and borders"), tag], steps=list(g))
