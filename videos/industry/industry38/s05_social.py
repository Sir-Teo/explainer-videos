from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Social(VoiceoverScene):
    def construct(self):
        card(self, 4, "The feed: selling attention", "How does a feed turn time into money?",
             "Chapter four. The feed. Social apps and video sites do not know what you want to buy; they know who you are and "
             "how long you stay. They sell that.", lit=("unit", "dollar"))
        self.feed()
        self.revenue()
        self.formula()
        self.person()
        self.margins()
        self.history()
        self.youtube()

    def feed(self):
        ph = draw.feed_phone(4.0, posts=6, ad_every=3).move_to([-3.2, -0.2, 0])
        lines = VGroup(tx("the inventory: every few posts, an ad slot", 18, META, bold=True),
                       tx("the auction: run again for every slot, for every viewer", 18, BID, bold=True),
                       tx("the dial: how many slots, as in chapter one", 18, USER, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([2.6, 0.2, 0])
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "A feed is a page that never ends. <bookmark mark='a'/> Every few posts there is a slot for an ad. "
             "<bookmark mark='b'/> Each slot is auctioned as you scroll to it, to advertisers bidding for people like you: your "
             "age, your town, what you have liked and bought. <bookmark mark='c'/> And how often a slot appears is the dial "
             "from chapter one, set against how long you will keep scrolling.",
             base=[ph, tag], steps=list(lines))

    def revenue(self):
        S = R["social"]
        items = [(str(y), v, META, f"${v:.0f}bn") for y, v in S["ads"].items()]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.5, gap=0.9, size=17, max_value=220)
        hd = tx("Meta: advertising revenue", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"third quarter of 2026: {bn(S['q3'], 1)}, up {100 * (S['q3'] / S['q3p'] - 1):.0f}%", 18, META, bold=True).to_edge(DOWN, buff=0.5)
        src = source("Meta Platforms, Forms 10-K for 2025 and 10-Q for the third quarter of 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Meta sold {S['ads'][2023]:.0f} billion dollars of advertising in 2023, <bookmark mark='b'/> "
             f"{S['ads'][2024]:.0f} billion the next year <bookmark mark='c'/> and {S['ads'][2025]:.0f} billion in 2025. "
             f"<bookmark mark='d'/> In the latest quarter it was growing {100 * (S['q3'] / S['q3p'] - 1):.0f} per cent a "
             "year, faster than Google's search.",
             base=[hd, src], steps=[bars[0], bars[1], bars[2], note])

    def formula(self):
        S = R["social"]
        eq = tx("advertising revenue = ads shown x average price per ad", 24, WHITE, bold=True).move_to([0, 1.8, 0])
        c = stat_cards([(f"+{S['impr']}%", "ads shown, 2025", USER), (f"+{S['price']}%", "average price per ad", BID),
                        (f"+{100 * ((1 + S['impr'] / 100) * (1 + S['price'] / 100) - 1):.0f}%", "advertising revenue", META)],
                       y=-0.2, size=44, span=11)
        src = source("Meta Platforms, Form 10-K for 2025", size=12)
        beat(self,
             "Meta tells its shareholders how the growth splits. <bookmark mark='a'/> Revenue is the number of ads shown times "
             f"their average price. <bookmark mark='b'/> Last year it showed {S['impr']} per cent more ads, <bookmark mark='c'/> at "
             f"prices {S['price']} per cent higher, <bookmark mark='d'/> and the two multiply to about "
             f"{100 * ((1 + S['impr'] / 100) * (1 + S['price'] / 100) - 1):.0f} per cent more revenue. In the latest quarter "
             "the mix shifted toward price: ten per cent more ads at fourteen per cent higher prices.",
             base=[src], steps=[eq, c[0], c[1], c[2]])

    def person(self):
        S = R["social"]
        crowd = draw.crowd(12, 0.9, USER, cols=6).move_to([-3.4, -0.3, 0])
        c = VGroup(tx(f"{S['dap']:.2f} billion", 34, USER, bold=True), tx("people on Meta's apps on an average day", 15, GREY_A),
                   tx(f"${S['arpp']:.2f}", 34, META, bold=True), tx("revenue per daily person over 2025, up 15%", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.8, 0.2, 0])
        src = source("Meta Platforms, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Meta counts {S['dap']:.2f} billion daily users. "
             f"<bookmark mark='b'/> Over the year it earned {S['arpp']:.2f} dollars for each of them. The "
             "average hides a wide range, because an advertiser pays far more to reach someone with money to spend than someone "
             "scrolling past with none.",
             base=[src], steps=[crowd, c])

    def margins(self):
        S = R["social"]
        items = [("Family of Apps: operating income", S["foa"], PROFIT, bn(S["foa"], 1)),
                 ("Reality Labs: operating loss", S["rl"], LOSS, bn(S["rl"], 1))]
        rows = hbars(items, max_value=110, x0=0.4, top=0.9, row=1.2, length=5.0, size=17, bar_h=0.6)
        hd = tx("Meta's two businesses, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Meta Platforms, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The apps made {S['foa']:.0f} billion dollars of operating income that year, just over half of each "
             f"dollar of revenue. <bookmark mark='b'/> Reality Labs, the headsets and glasses Meta is betting on next, lost "
             f"{abs(S['rl']):.0f} billion. Advertising pays for the bet.",
             base=[rows.axis, hd, src], steps=list(rows))

    def history(self):
        S = R["social"]
        ch = line_chart({"revenue": (S["meta_hist"], META), "operating income": (S["meta_op"], PROFIT)}, x=(2012, 2025), y=(0, 220),
                        xticks=[2012, 2015, 2018, 2021, 2025], yticks=[0, 50, 100, 150, 200], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.0f}bn", ylabel="Meta (Facebook until 2021), $bn", width=8.4, height=4.2, center=(-1.0, -0.45))
        src = source("Meta Platforms, Forms 10-K via SEC company facts", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> In 2012, the year it listed its shares, Facebook took in {S['meta_hist'][2012]:.0f} billion "
             f"dollars. In 2025, {S['meta_hist'][2025]:.0f} billion. <bookmark mark='b'/> Operating income followed, with a dip in "
             "2022, the year Apple's privacy change, which chapter seven takes up, landed on top of heavy spending.",
             base=[ch.frame, src], steps=[VGroup(L["revenue"], Lb["revenue"]), VGroup(L["operating income"], Lb["operating income"])])

    def youtube(self):
        S = R["social"]
        t = draw.tv(2.6).move_to([-3.6, -0.6, 0])
        c = stat_cards([(bn(S["yt"][2023], 1), "YouTube ads, 2023", GOOG), (bn(S["yt"][2025], 1), "YouTube ads, 2025", GOOG)],
                       y=0.4, size=44, span=7)
        c.shift(RIGHT * 2.6)
        src = source("Alphabet, Form 10-K for 2025", size=12)
        beat(self,
             "Video works the same way. <bookmark mark='a'/> YouTube's advertising brought in "
             f"{S['yt'][2023]:.1f} billion dollars in 2023 <bookmark mark='b'/> and {S['yt'][2025]:.1f} billion two years later. It is the "
             "old business of television, selling viewers to advertisers, through a new door.",
             base=[t, src], steps=list(c))
