from __future__ import annotations

from videos.industry.industry30.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.revenue()
        self.margins()
        self.prices()
        self.title()

    def revenue(self):
        H = R["hook"]
        three = {y: v for y, v in H["carriers3"].items()}
        ch = line_chart({"Verizon, AT&T and T-Mobile": (three, WIRELESS), "Alphabet, Meta and Netflix": (H["over"], OVER)},
                        x=(2015, 2025), y=(0, 700), xticks=[2015, 2017, 2019, 2021, 2023, 2025], yticks=[0, 200, 400, 600],
                        yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, $bn a year", width=8.8, height=4.4, center=(-1.3, -0.45))
        phones = VGroup(*[draw.phone(0.7, screen=c) for c in (WIRELESS, OVER, CABLE)]).arrange(RIGHT, buff=0.25).to_corner(UR, buff=0.5)
        src = source("Forms 10-K via SEC company facts", size=12)
        a, b = three, H["over"]
        beat(self,
             "Tonight a great many people will watch something on a phone: a match, a series, a stranger's video of a "
             "cat. Almost all of it will reach them over a network built and paid for by a telephone company. "
             "<bookmark mark='a'/> America's three national wireless carriers, Verizon, AT&T and T-Mobile, took in "
             f"{a[2025]:.0f} billion dollars in 2025, only {100 * (a[2025] / a[2015] - 1):.0f} per cent more than ten "
             "years before, and that with a merger along the way. <bookmark mark='b'/> Three companies whose services "
             "travel over those networks, Alphabet, which owns Google and YouTube, Meta, which owns Facebook and "
             f"Instagram, and Netflix, took in {b[2025]:.0f} billion, {b[2025] / b[2015]:.1f} times what they took in ten "
             "years before. The pipe is essential, and yet it is the services flowing through it that have grown. Why "
             "has the money flowed past the pipe?",
             base=[ch.frame, phones, src], steps=[VGroup(ch.lines["Verizon, AT&T and T-Mobile"], ch.labels["Verizon, AT&T and T-Mobile"]),
                                                  VGroup(ch.lines["Alphabet, Meta and Netflix"], ch.labels["Alphabet, Meta and Netflix"])])

    def margins(self):
        M = R["hook"]["margins"]
        items = [(k, M[k], OVER if k in ("Alphabet", "Meta", "Netflix") else WIRELESS, f"{M[k]:.0f}%")
                 for k in ("Meta", "Alphabet", "Netflix", "Verizon", "T-Mobile", "AT&T")]
        rows = hbars(items, max_value=45, x0=0.2, top=1.9, row=0.72, length=5.6, size=17, bar_h=0.4)
        lab = tx("operating profit per dollar of revenue, 2025", 17, GREY_A).to_edge(UP, buff=0.7)
        src = source("Forms 10-K via SEC company facts", size=12)
        beat(self,
             "And they keep more of each dollar. The measure here is operating profit: what is left of a dollar of "
             "sales after paying for everything it takes to run the business, before interest on debt and before tax. "
             f"<bookmark mark='a'/> Meta kept {M['Meta']:.0f} cents of operating profit per dollar in 2025, Alphabet "
             f"{M['Alphabet']:.0f}, Netflix {M['Netflix']:.0f}. <bookmark mark='b'/> The carriers kept about a fifth: "
             f"Verizon {M['Verizon']:.0f} cents, T-Mobile and AT&T a little less. And then they spent much of it "
             "building the next network.",
             base=[rows.axis, lab, src], steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def prices(self):
        H = R["hook"]
        ch = line_chart({"telephone services after inflation": (H["real"], WIRELESS)}, x=(1998, 2025), y=(0.3, 1.1),
                        xticks=[1998, 2004, 2010, 2016, 2022], yticks=[0.4, 0.6, 0.8, 1.0], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"x{v:.1f}", ylabel="CPI for telephone services divided by the CPI for all items, 1998 = 1",
                        width=9.2, height=4.4, center=(-0.6, -0.45), label_end=False)
        m = marker(ch.ax, 2025, H["real"][2025], f"2025: x{H['real'][2025]:.2f}", WIRELESS, side=LEFT)
        src = source("BLS, CPI-U for telephone services and all items, annual averages, via FRED", size=12)
        beat(self,
             "And the price of the service? <bookmark mark='a'/> By the consumer price index, the government's measure "
             "of what a fixed basket of purchases costs, telephone service cost a little less in plain dollars in 2025 "
             "than in 1998, while prices in general roughly doubled. <bookmark mark='b'/> After inflation, it is about "
             f"{100 * (1 - H['real'][2025]):.0f} per cent cheaper, for a service that now carries video, maps and money "
             "instead of voice. More traffic, lower prices, and slow-growing revenue: hold those three together and the "
             "question of this film is already on the table.",
             base=[ch.frame, src], steps=[ch.lines["telephone services after inflation"], m])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part thirty: telecoms. Why do the companies that carry everything capture so "
                            "little of what it is worth?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
