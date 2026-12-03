from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403

COL = {"Omnicom": AGENCY, "Interpublic": OUTDOOR, "Alphabet": GOOG, "Meta": META}


class Agencies(VoiceoverScene):
    def construct(self):
        card(self, 8, "Agencies and the shop as an ad network", "What is left for the agencies, and why does a shop sell ads?",
             "Chapter eight. Agencies and the shop as an ad network. The middlemen who bought advertising for a century, and "
             "the newest sellers of it: the shops themselves.", lit=("moat", "change"))
        self.model()
        self.disciplines()
        self.versus()
        self.merger()
        self.shop()
        self.amazon()

    def model(self):
        brand = VGroup(RoundedRectangle(corner_radius=0.1, width=2.0, height=0.9, stroke_width=0, fill_color=AMZN, fill_opacity=0.85),
                       tx("brand", 18, "#10141C", bold=True)).move_to([-4.6, 0.3, 0])
        brand[1].move_to(brand[0])
        ag = VGroup(RoundedRectangle(corner_radius=0.1, width=2.0, height=0.9, stroke_width=0, fill_color=AGENCY, fill_opacity=0.85),
                    tx("agency", 18, "#10141C", bold=True)).move_to([0, 0.3, 0])
        ag[1].move_to(ag[0])
        media = VGroup(draw.newspaper(0.7), draw.tv(1.0), draw.feed_phone(1.2)).arrange(RIGHT, buff=0.25).move_to([4.6, 0.3, 0])
        a1 = Arrow(brand.get_right(), ag.get_left(), color=GREY_B, buff=0.1)
        a2 = Arrow(ag.get_right(), media.get_left(), color=GREY_B, buff=0.1)
        q = quote(["fees include 'commissions based on a percentage of purchased media from third parties'"],
                  "Omnicom Group, Form 10-K for 2025", size=18).to_edge(DOWN, buff=1.0)
        src = source("Omnicom Group, Form 10-K for 2025", size=12)
        beat(self,
             "In this series' reading, for most of the twentieth century a brand did not buy its own advertising. <bookmark mark='a'/> It hired an "
             "agency, which made the ads and planned where to put them, <bookmark mark='b'/> and bought the space and time from "
             "newspapers, broadcasters and, now, platforms. <bookmark mark='c'/> Agencies are still paid partly that way, by "
             "a share of the media they buy, and partly by fees for their people's time.",
             base=[src], steps=[VGroup(brand, a1, ag), VGroup(a2, media), q])

    def disciplines(self):
        A = R["agencies"]
        items = [("media and advertising", A["media"], AGENCY, bn(A["media"], 1)),
                 ("everything else: data and direct marketing, public relations, health, branding, events", A["omc"] - A["media"], OUTDOOR,
                  bn(A["omc"] - A["media"], 1))]
        rows = hbars(items, max_value=11, x0=1.6, top=0.9, row=1.2, length=4.4, size=15, bar_h=0.6)
        hd = tx(f"Omnicom's revenue, 2025: {bn(A['omc'], 1)}", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"operating income: {bn(A['omc_op'], 2)}, after the costs of its merger and of cutting staff", 17, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Omnicom Group, Form 10-K for 2025; SEC company facts", size=12)
        beat(self,
             f"Omnicom took in {A['omc']:.1f} billion dollars in 2025. <bookmark mark='a'/> {A['media']:.1f} billion came from "
             "planning and buying media and making advertising. <bookmark mark='b'/> The rest from everything around it: data "
             "and direct marketing, public relations, health-care marketing, branding and events. <bookmark mark='c'/> Its "
             f"operating income was only {A['omc_op']:.2f} billion dollars that year, weighed down by the costs of merging and "
             "of cutting staff.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def versus(self):
        Rv = R["agencies"]["rev"]
        ch = line_chart({k: (v, COL[k]) for k, v in Rv.items()}, x=(2010, 2025), y=(0, 420), xticks=[2010, 2013, 2016, 2019, 2022, 2025],
                        yticks=[0, 100, 200, 300, 400], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="revenue, $bn", width=8.4, height=4.3, center=(-1.0, -0.45), nudge={"Omnicom": 0.15, "Interpublic": -0.15})
        src = source(f"Forms 10-K via SEC company facts (Alphabet from {min(Rv['Alphabet'])}; Interpublic until {max(Rv['Interpublic'])})", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> In 2012 the two big American agency groups, Omnicom and Interpublic, together took in "
             f"about {Rv['Omnicom'][2012] + Rv['Interpublic'][2012]:.0f} billion dollars; Facebook, {Rv['Meta'][2012]:.0f}. "
             f"<bookmark mark='b'/> By 2025 Meta's revenue was {Rv['Meta'][2025]:.0f} billion and Alphabet's "
             f"{Rv['Alphabet'][2025]:.0f}, while the agencies had barely grown. In this series' reading, brands now buy much of "
             "their advertising directly, through the platforms' own tools.",
             base=[ch.frame, src], steps=[VGroup(L["Omnicom"], Lb["Omnicom"], L["Interpublic"], Lb["Interpublic"]),
                                          VGroup(L["Meta"], Lb["Meta"], L["Alphabet"], Lb["Alphabet"])])

    def merger(self):
        A = R["agencies"]
        c = stat_cards([("26 Nov 2025", "Omnicom completes its merger with Interpublic", AGENCY),
                        (f"{A['people'] / 1e3:.0f}k", "people at the combined group", AGENCY),
                        (f"£{A['wpp']:.1f}bn", "WPP's revenue, 2025, in pounds", OUTDOOR)], y=0.4, size=36, span=12)
        src = source("Omnicom Group, Form 10-K for 2025; WPP, Form 20-F for 2025 via SEC company facts", size=12)
        beat(self,
             "The agencies' answer has been to combine. <bookmark mark='a'/> On 26 November 2025 Omnicom completed its merger "
             f"with Interpublic. <bookmark mark='b'/> The combined group employs about {A['people'] / 1e3:.0f} thousand people. "
             f"<bookmark mark='c'/> Britain's WPP took in {A['wpp']:.1f} billion pounds. In this series' reading, the agencies' "
             "future is less in buying space than in what the platforms cannot do for a brand: strategy, creative work, and "
             "making sense of every platform's data at once.",
             base=[src], steps=list(c))

    def shop(self):
        page = draw.web_page(5.2, cols=4, rows=2, sponsored=(0, 1, 5), accent=AMZN).move_to([-2.0, -0.2, 0])
        lines = VGroup(tx("sponsored products: the brand pays to be first", 16, AMZN, bold=True),
                       tx("the shop knows who bought", 16, PROFIT, bold=True),
                       tx("so it can prove the ad worked", 16, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([4.0, 0.2, 0])
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "And the newest seller of advertising is the shop itself. <bookmark mark='a'/> On a marketplace's results page, "
             "brands pay to have their products shown first. <bookmark mark='b'/> The shop knows who then bought, "
             "<bookmark mark='c'/> so it can show the brand, in its own data, whether the ad worked: the measurement problem of "
             "chapter six, solved at the till.",
             base=[page, tag], steps=list(lines))

    def amazon(self):
        A = R["agencies"]["amazon"]
        c = stat_cards([(bn(A[2023], 1), "Amazon's advertising services, 2023", AMZN), (bn(A[2025], 1), "2025", AMZN)], y=0.4, size=44, span=10)
        note = tx("more than Omnicom's and WPP's revenue combined", 18, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("Amazon.com, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Amazon sold {A[2023]:.1f} billion dollars of advertising in 2023 <bookmark mark='b'/> and "
             f"{A[2025]:.1f} billion in 2025. <bookmark mark='c'/> That is more than the revenue of Omnicom and WPP put "
             "together. Part 32 met Amazon as a shop; here it is the third-largest seller of advertising in this film.",
             base=[src], steps=[c[0], c[1], note])
