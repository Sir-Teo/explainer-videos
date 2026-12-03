from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.growth()
        self.days()
        self.bagehot()
        self.title()

    def growth(self):
        H = R["hook"]
        items = [(str(y), v, DEP, bn(v, 0)) for y, v in H["svb_hist"].items()]
        bars = vbars(items, base_y=-2.0, height=3.6, width=0.9, gap=0.45, size=15, max_value=220)
        bars.move_to([0.6, -0.4, 0])
        bk = draw.bank_building(2.0, sign="SVB").move_to([-5.2, -1.4, 0])
        hd = tx("Silicon Valley Bank's total assets, year-end, $bn", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("SVB Financial Group, Forms 10-K via SEC company facts; Federal Reserve review of 28 April 2023", size=12)
        beat(self,
             f"On Thursday the ninth of March 2023, the depositors of one American bank pulled more than "
             f"{get('fr43.outflow'):.0f} billion dollars out of it in a single day. By the next day it had been closed. "
             "It was Silicon Valley Bank, the bank of the technology industry. To see how a bank gets there, go back a few "
             "years. <bookmark mark='a'/> For years it grew steadily. "
             "<bookmark mark='b'/> Then, between 2019 and 2021, as start-ups raised money faster than ever and parked it there, it "
             f"tripled in size, to about {H['assets']} billion dollars, and stayed there.",
             base=[hd, bk, src], steps=[VGroup(*bars[:5]), VGroup(*bars[5:])])

    def days(self):
        H = R["hook"]
        rows = [["day", "what happened"],
                ["Wednesday 8 March 2023", f"it says it has sold ${H['sale']}bn of bonds at a loss and must raise capital"],
                ["Thursday 9 March", f"customers ask for over ${H['outflow']}bn of their deposits in one day"],
                ["that night", f"management expects ${H['expected']}bn more the next morning"],
                ["Friday 10 March", "California's regulator closes the bank"]]
        cols = [None, [GREY_A, STOCK], [GREY_A, LOSS], [GREY_A, LOSS], [GREY_A, LOSS]]
        t = table(rows, col_x=[-6.2, -2.4], top=1.8, row_h=0.85, size=17, colors=cols)
        src = source("Board of Governors of the Federal Reserve System, Review of the supervision and regulation of Silicon Valley Bank, "
                     "28 April 2023", size=12)
        beat(self,
             "<bookmark mark='a'/> On Wednesday the 8th of March 2023, it announced that it had sold bonds at a loss and needed "
             f"to raise money. <bookmark mark='b'/> On Thursday its customers asked for more than {H['outflow']} billion dollars "
             f"of their deposits. <bookmark mark='c'/> That night its managers expected {H['expected']} billion more in the "
             "morning. <bookmark mark='d'/> On Friday it was closed. A bank that had reported a profit for the year before was "
             "gone in two days.",
             base=[src, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def bagehot(self):
        q = quote(["'There never was so much borrowed money collected in the world", "as is now collected in London.'"],
                  "Walter Bagehot, Lombard Street, 1873", size=24).move_to([0, 0.6, 0])
        note = tx("a bank is a business built on other people's money, lent for longer than they have promised to leave it", 18, STOCK,
                  bold=True).move_to([0, -1.6, 0])
        src = source("Walter Bagehot, Lombard Street: A Description of the Money Market (1873)", size=12)
        beat(self,
             "A hundred and fifty years ago an English editor, Walter Bagehot, wrote the first guide to this business. "
             "<bookmark mark='a'/> He marvelled at how much borrowed money was gathered in the banks of London, and at how "
             "delicate the arrangement was. <bookmark mark='b'/> A bank lends other people's money for longer than they have "
             "promised to leave it. Most days that is a fine business. This film is about how it works, and about the days when "
             "it does not.",
             base=[src], steps=[q, note])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-three: banks. What does a bank sell, and why can one that was profitable "
                            "on Wednesday be gone by Friday?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
