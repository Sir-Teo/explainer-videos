from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403

STAGE_COL = {"agency": AGENCY, "buying platform": ADTECH, "data and verification": OUTDOOR, "exchange": GOOG, "publisher": PROFIT}


class Openweb(VoiceoverScene):
    def construct(self):
        card(self, 5, "The open web and its middlemen", "When an ad appears on a news site, who gets the advertiser's dollar?",
             "Chapter five. The open web. Outside the walled gardens, the platforms such as Google's search and Meta's apps that keep their users, "
             "their data and their auctions to themselves, ads on millions of "
             "websites are bought through a chain of middlemen, and each takes a cut.", lit=("dollar", "moat"))
        self.chain()
        self.ttd()
        self.network()
        self.adtech()
        self.applovin()
        self.gardens()

    def chain(self):
        Ch = R["openweb"]["chain"]
        bar = viz.bar_split([(n, v, STAGE_COL[n]) for n, v in Ch], total=1.0, width=12.0, height=0.9).move_to([0, -0.2, 0])
        labs = VGroup()
        for k, (n, v) in enumerate(Ch):
            lab = VGroup(tx(f"{100 * v:.0f}¢", 22, STAGE_COL[n], bold=True), tx(n, 13, GREY_A)).arrange(DOWN, buff=0.05)
            lab.next_to(bar[k], DOWN if k % 2 == 0 else UP, buff=0.2)
            labs.add(lab)
        hd = tx("An advertiser's dollar on its way to a website", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("this series' reading: The Trade Desk's take (its 10-K), the court's 20% for Google's exchange, an assumed 5% agency fee and 5% for data", size=12)
        steps = [VGroup(bar[k], labs[k]) for k in range(len(Ch))]
        beat(self,
             "Follow a dollar from a brand to a news site. Most of the open web's ads are bought by software, in auctions "
             "held in the fraction of a second while a page loads; the trade calls it programmatic buying. <bookmark mark='a'/> Its agency takes a fee, say five cents. "
             f"<bookmark mark='b'/> A buying platform, which bids in millions of auctions on the brand's behalf, and which the "
             f"trade calls a demand-side platform, takes about "
             f"{100 * Ch[1][1]:.0f} cents. <bookmark mark='c'/> Data, verification and measurement firms, a few cents more. "
             f"<bookmark mark='d'/> The exchange that runs the auction for the website, its agent on the selling side, about "
             f"{100 * Ch[3][1]:.0f}. "
             f"<bookmark mark='e'/> The website keeps about {100 * Ch[4][1]:.0f} cents. On these numbers, close to half "
             "of the money spent on the open web never reaches the people who made the page.",
             base=[hd, tag], steps=steps)

    def ttd(self):
        O = R["openweb"]
        c = stat_cards([(bn(O["gross"], 1), "advertisers' spending through The Trade Desk, 2025", ADTECH),
                        (bn(O["ttd_rev"], 2), f"its revenue: {100 * O['take']:.1f}% of that", ADTECH),
                        ("-0.5%", "revenue growth, third quarter of 2026", LOSS)], y=0.4, size=38, span=12)
        src = source("The Trade Desk, Forms 10-K for 2025 and 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "The best-known independent buying platform is The Trade Desk. <bookmark mark='a'/> In 2025 advertisers spent "
             f"{O['gross']:.1f} billion dollars through it. <bookmark mark='b'/> It kept {O['ttd_rev']:.1f} billion, about "
             f"{100 * O['take']:.0f} cents in the dollar. <bookmark mark='c'/> But in the third quarter of this year its revenue was "
             "slightly lower than a year before, a sign that the walled gardens are taking more of the "
             "budget, and the open web less.",
             base=[src], steps=list(c))

    def network(self):
        O = R["openweb"]
        c = stat_cards([(bn(O["net"][2023], 1), "Google Network revenue, 2023", GOOG), (bn(O["net"][2025], 1), "2025", GOOG),
                        (f"{O['impr']}%", "ads shown on partners' sites, 2025", LOSS)], y=0.4, size=40, span=11)
        src = source("Alphabet, Form 10-K for 2025", size=12)
        beat(self,
             "Google itself shows the same drift. <bookmark mark='a'/> The ads it places on other companies' websites and "
             f"apps, its Network, brought in {O['net'][2023]:.1f} billion dollars in 2023 <bookmark mark='b'/> and "
             f"{O['net'][2025]:.1f} billion two years later, while its own search and YouTube grew. <bookmark mark='c'/> It showed seven "
             "per cent fewer ads on partners' sites in 2025 than the year before.",
             base=[src], steps=list(c))

    def adtech(self):
        O = R["openweb"]
        c = stat_cards([(f"{O['adx']}%", "AdX's take rate, 'durable ... for well over a decade'", GOOG),
                        (f"{O['dfp']}%", "Google's share of publisher ad servers, 2022 (by impressions)", GOOG)], y=1.3, size=42, span=10)
        q = quote(["'Google has willfully engaged in a series of anticompetitive acts to acquire and maintain",
                   "monopoly power in the publisher ad server and ad exchange markets for open-web display advertising.'"],
                  "Judge Leonie M. Brinkema, United States v. Google LLC (E.D. Va.), 17 April 2025", size=17).move_to([0, -1.3, 0])
        src = source("United States v. Google LLC (E.D. Va.), Memorandum Opinion, 17 April 2025", size=12)
        beat(self,
             "In the middle of that chain Google sat on both sides. <bookmark mark='a'/> Its exchange, AdX, charged about twenty "
             "per cent, which a federal court in Virginia called a durable take rate for well over a decade. "
             "<bookmark mark='b'/> Its ad server, which websites use to decide which ad to show, handled 91 per cent of "
             "impressions in 2022. <bookmark mark='c'/> In April 2025 the court ruled that Google had illegally kept monopolies "
             "in both, through a series of anticompetitive acts, among them tying the exchange to the ad server.",
             base=[src], steps=[c[0], c[1], q])

    def applovin(self):
        O = R["openweb"]
        ph = draw.phone(2.6)
        ph.move_to([-4.0, -0.2, 0])
        c = VGroup(tx(bn(O["app_rev"], 2), 34, ADTECH, bold=True), tx("AppLovin's revenue, 2025", 15, GREY_A),
                   tx(bn(O["app_op"], 2), 34, PROFIT, bold=True), tx(f"its operating income: {100 * O['app_op'] / O['app_rev']:.0f} cents a dollar", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.2, 0.2, 0])
        note = tx("it sold its own games business in June 2025 to become an ad platform only", 16, GREY_B).to_edge(DOWN, buff=0.8)
        src = source("AppLovin, Form 10-K for 2025; SEC company facts", size=12)
        beat(self,
             "Not every middleman is squeezed. <bookmark mark='a'/> AppLovin places ads inside mobile apps, and picks them "
             f"with its own models. In 2025 it took in {O['app_rev']:.1f} billion dollars "
             f"and kept {100 * O['app_op'] / O['app_rev']:.0f} cents of every dollar as operating income, a larger share than "
             "Meta or Google keeps. <bookmark mark='b'/> It sold the games it used to make, to be an advertising business alone.",
             base=[ph, src], steps=[c, note])

    def gardens(self):
        lines = [("walled gardens: own the users, the data and the auction", META),
                 ("the open web: many owners, many middlemen, a smaller share for the page", PUB),
                 ("the money follows the data that proves an ad worked", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Put the chapter together and the industry has split in two. <bookmark mark='a'/> The walled gardens, Google's search, "
             "Meta's apps, YouTube, Amazon, own their users, their data and their auctions. <bookmark mark='b'/> The open web "
             "has many owners and many middlemen, and less reaches the page. <bookmark mark='c'/> Budgets flow to whoever can "
             "best prove an ad worked, which is the subject of the next chapter.",
             base=[head("Two kinds of advertising"), tag], steps=list(g))
