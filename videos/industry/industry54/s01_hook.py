from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.exports()
        self.firms()
        self.night()
        self.title()

    def exports(self):
        H = R["hook"]
        ser = {"India's exports of computer services": ({float(y): v for y, v in H["india"].items()}, OFFSHORE)}
        ch = line_chart(ser, x=(2000, 2025), y=(0, 220), xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 50, 100, 150, 200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="US$ billion a year",
                        width=8.0, height=4.2, center=(-1.6, -0.4))
        m0 = marker(ch.ax, 2005, H["ind05"], f"2005: ${H['ind05']:.0f}bn", OFFSHORE, side=UP)
        m1 = marker(ch.ax, 2025, H["ind25"], f"2025: ${H['ind25']:.0f}bn", STOCK, side=LEFT)
        L, Lb = ch.lines, ch.labels
        src = source("IMF balance-of-payments statistics via the World Bank (ICT service exports, current US$)", size=12)
        beat(self,
             "When a bank in New York changes how its customers log in, the code may well be written, tested and run by "
             "engineers in Bengaluru or Pune. "
             f"<bookmark mark='a'/> In 2000, India sold the rest of the world about {H['ind00']:.0f} billion dollars of computer "
             f"services. <bookmark mark='b'/> By 2005, {H['ind05']:.0f} billion. <bookmark mark='c'/> In 2025, "
             f"{H['ind25']:.0f} billion dollars: programming, testing and running other companies' systems, done in India for "
             "clients mostly in America and Europe.",
             base=[ch.frame, src], steps=[VGroup(L["India's exports of computer services"], Lb["India's exports of computer services"]),
                                          m0, m1])

    def firms(self):
        H = R["hook"]
        c = stat_cards([(f"{H['people']:,.0f}", "Infosys's people, March 2026", OFFSHORE),
                        (bn(H["revenue"]), "its revenue, fiscal 2026", CLIENT),
                        (f"{H['ct_india']:,.0f}", f"of Cognizant's {H['ct_people']:,.0f} people, in India", ONSITE)], y=0.6, size=36,
                       span=12.4)
        src = source("Infosys, Form 20-F for fiscal 2026; Cognizant, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The firms that sell it are among the largest employers on earth. Infosys had "
             f"{H['people']:,.0f} people in March 2026 <bookmark mark='b'/> and billed {H['revenue']:.1f} billion dollars. "
             f"<bookmark mark='c'/> Cognizant, an American company, employed {H['ct_people']:,.0f}, and {H['ct_india']:,.0f} of them "
             "worked in India.",
             base=[src], steps=list(c))

    def night(self):
        dish = draw.satellite_dish(1.8).move_to([-4.6, 0.4, 0])
        lines = VGroup(tx("what is sold: a person's hours", 19, OFFSHORE, bold=True),
                       tx("where it is made: wherever the hours are cheapest, and good enough", 19, ONSITE, bold=True),
                       tx("what carries it: a network link and a time difference", 19, CLIENT, bold=True),
                       tx("what limits it: visas, trust, and work that needs a person in the room", 19, MARKET, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.3, 0.1, 0])
        for m in lines:
            fit(m, 9.4)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> What is being sold is people's hours. <bookmark mark='b'/> They are made where hours are "
             "cheapest and good enough. <bookmark mark='c'/> A network link carries them, and the time difference turns a "
             "client's night into someone else's working day. <bookmark mark='d'/> What limits the trade is visas, trust, and "
             "work that still needs a person in the room.",
             base=[dish, tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-four: outsourcing and staffing. How did selling other people's hours "
                            "across a border become a two-hundred-billion-dollar export?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
