from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.two()
        self.cumulative()
        self.shape()
        self.many()
        self.question()
        self.title()

    def two(self):
        H = R["hook"]
        ser = {"Family of Apps": ({float(y): v for y, v in H["foa"].items()}, CORE),
               "Reality Labs": ({float(y): v for y, v in H["rl"].items()}, LOSS)}
        ch = line_chart(ser, x=(2020, 2025), y=(-30, 110), xticks=[2020, 2021, 2022, 2023, 2024, 2025], yticks=[-25, 0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{'-' if v < 0 else ''}${abs(v):.0f}bn", ylabel="Meta's operating income by segment",
                        width=8.2, height=4.4, center=(-1.0, -0.3))
        m = marker(ch.ax, 2025, H["rl25"], bn(H["rl25"], 1), LOSS, side=DOWN)
        src = source("Meta Platforms, Forms 10-K for 2022 and 2025 (segment information, inline XBRL)", size=12)
        beat(self,
             "Open Instagram or WhatsApp and you are inside one of the most profitable businesses ever built. Put on a Meta "
             "headset and you are inside one of the most expensive bets. <bookmark mark='a'/> Here is one company, read "
             "as two. Meta's apps, Facebook, Instagram, WhatsApp and Messenger, "
             f"earned {H['foa25']:.0f} billion dollars of operating income in 2025. <bookmark mark='b'/> In the same year its "
             f"other business, Reality Labs, the headsets and glasses, lost {-H['rl25']:.1f} billion, <bookmark mark='c'/> on "
             f"sales of only {H['rl_rev25']:.1f} billion.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["Family of Apps"], ch.labels["Family of Apps"]),
                                          VGroup(ch.lines["Reality Labs"], ch.labels["Reality Labs"]), m])

    def cumulative(self):
        H = R["hook"]
        c = stat_cards([(bn(H["foa_cum"]), "earned by Meta's apps, 2020-2025", CORE),
                        (bn(H["rl_cum"], 1), "lost by Reality Labs, 2020-2025", LOSS)], y=0.6, size=46, span=10.0)
        src = source("Meta Platforms, Forms 10-K (segment operating income); this series' sums", size=12)
        beat(self,
             f"<bookmark mark='a'/> Add up six years. The apps earned about {H['foa_cum']:.0f} billion dollars. "
             f"<bookmark mark='b'/> Reality Labs lost {H['rl_cum']:.1f} billion. No outside investor was asked to fund those "
             "losses; nobody had to be. The money came from the other half of the company, decided by the people who run "
             "it. That is what a giant company is, among other things: an investor that does not have to ask anyone.",
             base=[src], steps=list(c))

    def shape(self):
        g = draw.org_chart(5, w=9.0, labels=["division", "division", "division", "division", "division"]).move_to([0, 0.3, 0])
        tag = estimate_tag("this series' sketch: the multidivisional firm", size=12)
        beat(self,
             "<bookmark mark='a'/> Most giant companies share a shape: a head office above divisions. <bookmark mark='b'/> "
             "Each division runs a business. <bookmark mark='c'/> The head office does two things a market could also do: it "
             "decides who runs each division, and it decides which division gets the money.",
             base=[tag], steps=[g[0], VGroup(g[1], g[2]), VGroup()])

    def many(self):
        rows = [["group", "its reported segments (latest annual report)"],
                ["Alphabet", "Google Services; Google Cloud; Other Bets (Waymo and others)"],
                ["Amazon", "North America; International; Amazon Web Services"],
                ["Berkshire Hathaway", "insurance; BNSF railroad; energy; manufacturing; retailing; McLane; Pilot"],
                ["Sony", "games; music; pictures; TVs, cameras and phones; image sensors"],
                ["Alibaba", "China e-commerce; cloud; international commerce; all others"]]
        t = ctable(rows, col_x=[-6.2, -3.1], top=2.3, row_h=0.72, size=16, colors=[HEAD, WHITE])
        src = source("Forms 10-K and 20-F (segment notes): Alphabet, Amazon, Berkshire Hathaway 2025; Sony and Alibaba to March 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> And many of the largest companies on earth each span several of the industries earlier "
             "parts have filmed. "
             "<bookmark mark='b'/> Alphabet sells search ads, rents out cloud computers and runs driverless taxis. "
             "<bookmark mark='c'/> Amazon is a shop and a cloud computing business. <bookmark mark='d'/> Berkshire Hathaway insures, "
             "runs a railroad and owns power companies and factories. <bookmark mark='e'/> Sony makes games, music, films and "
             "image sensors, <bookmark mark='f'/> and Alibaba sells goods and cloud computing in China and abroad.",
             base=[t[0], src], steps=list(t[1:]) + [VGroup()])

    def question(self):
        lines = VGroup(tx("why do companies own many businesses?", 21, HEAD, bold=True),
                       tx("when does one head office allocate money better than the market?", 19, CORE, bold=True),
                       tx("and why are so many giants now breaking themselves up?", 19, LOSS, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("the questions of this part", size=12)
        beat(self,
             "<bookmark mark='a'/> So this part asks why companies own many businesses at once. <bookmark mark='b'/> When does a "
             "head office allocate money better than the stock market would? <bookmark mark='c'/> And why, if it ever does, "
             "are so many of the old giants breaking themselves up?",
             base=[tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-eight: the giants. Why are some companies in twenty industries at once, "
                            "and is that ever a good idea?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
