from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.packs()
        self.money()
        self.papers()
        self.mcclatchy()
        self.units()
        self.question()
        self.title()

    def packs(self):
        H = R["hook"]
        a = VGroup(*[draw.cigarette_pack(0.8) for _ in range(8)]).arrange(RIGHT, buff=0.35).move_to([0, 1.3, 0])
        b = VGroup(*[draw.cigarette_pack(0.8) for _ in range(4)]).arrange(RIGHT, buff=0.35).move_to([0, -1.2, 0])
        la = tx(f"2015: {H['ship15']:.0f} billion cigarettes", 20, TOB, bold=True).next_to(a, UP, buff=0.25)
        lb = tx(f"2025: {H['ship25']:.1f} billion", 20, DEAD, bold=True).next_to(b, UP, buff=0.25)
        src = source("Altria Group, Forms 10-K for 2015 and 2025: US cigarette shipment volume", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2015 Altria, the company that sells Marlboro in America, shipped {H['ship15']:.0f} "
             f"billion cigarettes. <bookmark mark='b'/> In 2025 it shipped {H['ship25']:.0f} billion: half as many in ten years, "
             f"and {get('mo60.fall25'):.0f} per cent fewer than the year before. By any measure this is an industry dying.",
             base=[src], steps=[VGroup(la, a), VGroup(lb, b)])

    def money(self):
        H = R["hook"]
        c = stat_cards([(bn(H["op15"], 1), "Altria's operating income, 2015", OLD),
                        (bn(H["op25"], 1), "the same, 2025", LIVE),
                        (bn(H["div15"], 1) + " to " + bn(H["div25"], 1), "dividends paid, 2015 and 2025", CASH)],
                       y=0.6, size=36, span=12.4)
        src = source("SEC company facts (Altria's Forms 10-K): operating income and dividends paid", size=12)
        beat(self,
             "<bookmark mark='a'/> And yet the money went the other way. Altria's profit from its operations was "
             f"{H['op15']:.0f} billion dollars in 2015, <bookmark mark='b'/> and about {H['op25']:.0f} billion in 2025: each "
             "pack earned more as there were fewer of them. <bookmark mark='c'/> And it paid its owners a bigger dividend "
             f"every year, {H['div_sum']:.0f} billion dollars over those eleven years. Half the cigarettes, more of the money.",
             base=[src], steps=list(c))

    def papers(self):
        H = R["hook"]
        N = R["newspapers"]
        ys = sorted(y for y in N["ads"] if y >= 1980)
        ser = {"advertising": ({float(y): N["ads"][y] for y in ys}, DEAD),
               "sales to readers": ({float(y): N["circ_rev"][y] for y in ys if y in N["circ_rev"]}, PAPER)}
        ch = line_chart(ser, x=(1980, ys[-1]), y=(0, 60), xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="US newspapers' revenue, $bn a year (not adjusted for inflation)",
                        width=8.4, height=4.2, center=(-0.9, -0.4), nudge={"sales to readers": 0.17, "advertising": -0.2})
        m = marker(ch.ax, H["ad_peak"], H["ads_peak"], f"{H['ad_peak']}: ${H['ads_peak']:.1f}bn", DEAD, side=UP)
        src = source("Pew Research Center, Newspapers Fact Sheet (Newspaper Association of America; Pew's estimates from filings)", size=12)
        beat(self,
             "<bookmark mark='a'/> Now another dying industry. America's newspapers sold "
             f"{H['ads_peak']:.1f} billion dollars of advertising in {H['ad_peak']}. <bookmark mark='b'/> By "
             f"{H['ads_last_year']}, {H['ads_last']:.1f} billion. Their sales to readers held up; the advertising, which "
             "had paid for most of the newsroom, went to the internet.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["advertising"], ch.labels["advertising"], ch.lines["sales to readers"],
                                                 ch.labels["sales to readers"]), m])

    def mcclatchy(self):
        c = stat_cards([(bn(get("mni60.kr"), 1), "McClatchy's price for Knight Ridder, June 2006, plus $1.9bn of its debt", NEW),
                        (bn(get("mni60.impair07"), 1), "written off the next year", DEAD),
                        (f"{int(get('mni60.ch11'))}", "McClatchy files for chapter 11", DEAD)], y=0.6, size=36, span=12.4)
        src = source("The McClatchy Company, Forms 10-K for 2006 and 2008 and Form 8-K of 13 February 2020", size=12)
        beat(self,
             f"<bookmark mark='a'/> In June 2006 McClatchy paid about {get('mni60.kr'):.1f} billion dollars for Knight Ridder "
             "and its 32 daily papers, and took on 1.9 billion of its debt. <bookmark mark='b'/> The next year it wrote off "
             f"{get('mni60.impair07'):.1f} billion of what it had bought. <bookmark mark='c'/> In February "
             f"{int(get('mni60.ch11'))} it filed for bankruptcy. Two industries in decline: one a fortune, the other a ruin.",
             base=[src], steps=list(c))

    def units(self):
        lines = [("the yardstick: years of cash flow left", NEW),
                 ("how many more years like this one does the business have?", CORE),
                 ("little worth building inside it, so the cash goes out", CASH),
                 ("to the owners, into a successor, or with the business to a buyer", LIVE)]
        lines_beat(self,
                   "<bookmark mark='a'/> How do you value a business like these? Not by its growth: there is none. "
                   "<bookmark mark='b'/> Count instead how many more years like this one it has left, with the later, smaller "
                   "years counted as fractions of this one. That count is this film's yardstick. <bookmark mark='c'/> Then ask "
                   "where the cash should go. A shrinking business has little worth building inside it, so the money goes out. "
                   "<bookmark mark='d'/> To the owners, into a successor product, or, with the business itself, to whoever "
                   "will buy it. In a few minutes you will have to choose between them.",
                   lines, "the film's yardstick")

    def question(self):
        lines = VGroup(tx("what does an industry look like as it dies?", 21, NEW, bold=True),
                       tx("why do the incumbents, who see it coming, so often fail?", 19, DEAD, bold=True),
                       tx("and when is decline a good business, and for whom?", 19, LIVE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("the questions of this part", size=12)
        beat(self,
             "<bookmark mark='a'/> So this film asks what an industry looks like as it dies: newspapers, film, department "
             "stores, video rental, landlines, coal. <bookmark mark='b'/> Why the incumbents, the firms that already own the "
             "market, so often fail even when they see it coming. <bookmark mark='c'/> And when decline is a good business, and for whom.",
             base=[tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part sixty: decline. What does a dying industry look like from the inside, and "
                            "can it be a good business?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
