from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.cards()
        self.growth()
        self.quarter()
        self.title()

    def cards(self):
        H = R["hook"]
        boards = VGroup(draw.gpu_board(1.9), draw.gpu_board(1.9)).arrange(RIGHT, buff=0.4).move_to([-3.6, 0.6, 0])
        net = draw.neural_net(3.0).move_to([3.2, 0.6, 0])
        c = stat_cards([(f"{H['err']}%", "the winning network's top-5 error, ImageNet 2012", CHIP),
                        (f"{H['err2']}%", "the next-best entry's", RIVAL)], y=-2.1, size=36, span=9)
        q = tx("'our results can be improved simply by waiting for faster GPUs and bigger datasets'", 16, GREY_A).to_edge(DOWN, buff=0.75)
        src = source("Krizhevsky, Sutskever and Hinton, NeurIPS 2012", size=12)
        beat(self,
             "In 2012 three researchers in Toronto entered a contest to label photographs. <bookmark mark='a'/> They trained a "
             f"neural network for five to six days on two graphics cards made for video games. <bookmark mark='b'/> It got the "
             f"answer wrong {H['err']} per cent of the time; the next-best entry, {H['err2']} per cent. <bookmark mark='c'/> And "
             "they wrote that their results could be improved simply by waiting for faster graphics chips and more data.",
             base=[src], steps=[VGroup(boards, net), c, q])

    def growth(self):
        H = R["hook"]
        items = [(f"FY{y}", v, CHIP, bn(v, 1)) for y, v in H["dc"].items()]
        bars = vbars(items, base_y=-2.0, height=3.8, width=0.95, gap=0.45, size=15, max_value=200)
        bars.move_to([-0.5, -0.4, 0])
        hd = tx("Nvidia's data-centre revenue, fiscal years to January, $bn", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("NVIDIA, Forms 10-K for fiscal 2023 and 2026", size=12)
        d = H["dc"]
        beat(self,
             "The company that made those cards took the hint. <bookmark mark='a'/> Nvidia's sales of chips for data centres "
             f"were {d[2021]:.1f} billion dollars in the year to January 2021 <bookmark mark='b'/> and {d[2026]:.0f} billion in "
             "the year to January 2026, almost thirty times as much in five years.",
             base=[hd, src], steps=[VGroup(*bars[:3]), VGroup(*bars[3:])])

    def quarter(self):
        H = R["hook"]
        c = stat_cards([(bn(H["q3dc"], 1), "Nvidia's data-centre revenue in one quarter, to October 2026", CHIP),
                        (bn(H["dc"][2023], 1), "in the whole year to January 2023", RIVAL)], y=0.4, size=46, span=11)
        src = source("NVIDIA, press release of 17 November 2026; Form 10-K for fiscal 2023", size=12)
        beat(self,
             f"<bookmark mark='a'/> In the three months to October it sold {H['q3dc']:.1f} billion dollars of them, "
             f"<bookmark mark='b'/> seven times what it sold in the whole year to January 2023. The buyers are a handful of "
             "companies racing to build the machines that train and run artificial intelligence. This film asks whether, and "
             "how, that money comes back.",
             base=[src], steps=list(c))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-two: artificial intelligence. An industry spending hundreds of billions a "
                            "year on machines: who is earning it back?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
