from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Newspapers(VoiceoverScene):
    def construct(self):
        card(self, 4, "Newspapers", "What happened to the money that paid for the news?",
             "Chapter four. Newspapers. The readers left slowly; the advertisers left fast.", lit=("dollar", "change"))
        self.circulation()
        self.real()
        self.mcclatchy()
        self.chains()
        self.times()
        self.lesson_()

    def circulation(self):
        N = R["newspapers"]
        ys = sorted(N["weekday"])
        ser = {"weekday copies": ({float(y): N["weekday"][y] for y in ys}, PAPER)}
        ch = line_chart(ser, x=(1940, ys[-1]), y=(0, 70), xticks=[1940, 1960, 1980, 2000, 2020], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="US daily newspapers sold on a weekday, millions",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        pk = N["circ_peak"]
        m = marker(ch.ax, pk, N["weekday"][pk], f"{pk}: {N['weekday'][pk]:.1f}m", NEW, side=UP)
        src = source("Pew Research Center (Editor & Publisher; Alliance for Audited Media; Pew's estimates from 2015)", size=12)
        news = draw.newspaper(1.2).move_to([5.4, 1.4, 0])
        beat(self,
             f"<bookmark mark='a'/> Americans bought more and more daily newspapers until {pk}, when "
             f"{N['weekday'][pk]:.0f} million were sold on an average weekday. <bookmark mark='b'/> Then the number fell, "
             "slowly at first, then faster, to a third of the peak, and many of those copies are now read on a screen. "
             "Readers left their paper the way people leave a habit: gradually.",
             base=[ch.frame, src, news], steps=[ch.lines["weekday copies"], m])

    def real(self):
        N = R["newspapers"]
        ys = sorted(y for y in N["ads_real"] if y >= 1960)
        ser = {"advertising, $bn of 2025": ({float(y): N["ads_real"][y] for y in ys}, DEAD)}
        ch = line_chart(ser, x=(1960, ys[-1]), y=(0, 100), xticks=[1960, 1980, 2000, 2020], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="US newspapers' advertising revenue, $bn of 2025",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        pk = N["ad_real_peak"]
        m = marker(ch.ax, pk, N["ads_real"][pk], f"{pk}: ${N['ads_real'][pk]:.0f}bn", NEW, side=UP)
        src = source("Pew Research Center, deflated by the CPI (FRED CPIAUCSL); this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> The money tells it faster. In today's dollars, newspaper advertising peaked in "
             f"{pk} at about {N['ads_real'][pk]:.0f} billion dollars a year. <bookmark mark='b'/> Twenty-two years later it "
             "was about a ninth of that. Advertisers did not leave gradually. The small advertisements for jobs, cars and "
             "homes, called classifieds, went to websites that were searchable and cheap, and the big display advertisements "
             "followed readers' attention online. And advertising had paid for most of the newsroom.",
             base=[ch.frame, src], steps=[ch.lines["advertising, $bn of 2025"], m])

    def mcclatchy(self):
        N = R["newspapers"]
        rev = {2005: get("mni60.rev05"), 2007: get("mni60.rev07")}
        rev.update({y: v for y, v in N["mni"].items()})
        items = [(str(y), rev[y], NEW if y <= 2007 else DEAD, bn(rev[y], 2)) for y in (2005, 2007, 2009, 2013, 2017, 2019)]
        rows = hbars(items, max_value=2.5, x0=-0.2, top=1.8, row=0.62, length=5.6, size=17, bar_h=0.38)
        hd = tx("McClatchy's revenue, $bn", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("The McClatchy Company, Form 10-K for 2008 (selected financial data) and SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> Back to McClatchy, from the opening. Buying Knight Ridder in 2006 more than doubled its "
             f"revenue, to {rev[2007]:.1f} billion dollars in 2007. <bookmark mark='b'/> Then the advertising went. By 2019 "
             "its revenue had fallen by more than two-thirds, yet it still owed "
             f"{N['mni_debt'] * 1000:.0f} million dollars of long-term debt, and in February 2020 it went into bankruptcy. "
             "Debt is a fixed cost too: it does not shrink when the sales do. McClatchy had bought at the top of a cliff, "
             "and partly with borrowed money.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:])])

    def chains(self):
        N = R["newspapers"]
        ser = {"Gannett": ({float(y): v for y, v in N["gci"].items() if y >= 2015}, CORE),
               "Lee": ({float(y): v for y, v in N["lee"].items() if y >= 2015}, NEW)}
        ch = line_chart(ser, x=(2015, 2025), y=(0, 4), xticks=[2015, 2017, 2019, 2021, 2023, 2025], yticks=[0, 1, 2, 3, 4],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, $bn a year (Gannett: New Media Investment Group before the 2019 combination)",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m = marker(ch.ax, 2020, N["gci"][2020], "after the 2019 combination", CORE, side=UP)
        src = source("SEC company facts (Gannett's and Lee Enterprises' Forms 10-K); Gannett's Form 10-K for 2019", size=12)
        beat(self,
             "<bookmark mark='a'/> The survivors became consolidators: companies that buy up other papers and share one set "
             "of costs among them. In November 2019 New Media bought Gannett, took its name and ran "
             f"{int(get('gci60.dailies'))} daily papers. <bookmark mark='b'/> Its revenue jumped with the purchase, then fell "
             "every year after it, by about a third in five years. Lee's path has the same shape. Buying rivals cuts costs "
             "once; it does not stop the decline.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["Gannett"], ch.labels["Gannett"], ch.lines["Lee"], ch.labels["Lee"]), m])

    def times(self):
        N = R["newspapers"]
        c = stat_cards([(f"{get('nyt60.subs'):.2f}m", "The New York Times's subscribers, end of 2025", LIVE),
                        (f"{get('nyt60.digital'):.2f}m", "of them digital-only", CORE),
                        (bn(N["nyt"][2025], 2), f"its revenue, 2025 (2009: {bn(N['nyt'][2009], 2)})", NEW)], y=0.6, size=36, span=12.4)
        src = source("The New York Times Company, Form 10-K for 2025; SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> One paper went the other way. The New York Times ended 2025 with "
             f"{get('nyt60.subs'):.2f} million subscribers, <bookmark mark='b'/> {get('nyt60.digital'):.2f} million of them "
             "paying only for digital, for news, games, recipes and product reviews. <bookmark mark='c'/> Its revenue, "
             f"{N['nyt'][2025]:.1f} billion dollars, was above its 2009 level, and it aims at {get('nyt60.aim'):.0f} million "
             "subscribers by the end of 2027. What it sold was a national brand, read across the country and beyond it. A "
             "local paper has far fewer possible readers, and most local papers could not get enough of them to pay.",
             base=[src], steps=list(c))

    def lesson_(self):
        N = R["newspapers"]
        lesson(self, "Newspapers",
               [(f"readers left slowly: {N['weekday'][N['circ_peak']]:.0f}m copies a day in {N['circ_peak']}, "
                 f"{N['weekday'][max(N['weekday'])]:.0f}m in {max(N['weekday'])}", PAPER),
                ("advertisers left fast: nearly nine-tenths of the money gone", DEAD),
                ("buying rivals cut costs once; McClatchy bought at the top", CORE),
                ("one national paper made readers pay; most local ones could not", LIVE)],
               "<bookmark mark='a'/> The readers left slowly, <bookmark mark='b'/> and the advertisers fast, taking "
               "nearly nine-tenths of the money in today's dollars. <bookmark mark='c'/> Consolidation cut costs once, and "
               "McClatchy bought at the top. <bookmark mark='d'/> One national paper made readers pay; most local papers could "
               "not.")
