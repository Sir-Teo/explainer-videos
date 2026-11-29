from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Search(VoiceoverScene):
    def construct(self):
        card(self, 3, "Search: selling intent", "Why is an ad beside a search worth so much, and what does Google pay to be asked?",
             "Chapter three. Search. Someone who types 'running shoes' has told you what they want. No other advertising knows "
             "that much, and in this series' reading it is the most valuable advertising there is.", lit=("moat", "dollar"))
        self.revenue()
        self.quarter()
        self.tac()
        self.apple()
        self.cost()
        self.court()
        self.remedy()

    def revenue(self):
        S = R["search"]
        items = [(str(y), v, GOOG, f"${v:.0f}bn") for y, v in S["rev"].items()]
        bars = vbars(items, base_y=-2.4, height=4.0, width=1.5, gap=0.9, size=17, max_value=240)
        hd = tx("Google Search & other: revenue", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Alphabet, Form 10-K for 2025", size=12)
        beat(self,
             "Intent is what search sells: the advertiser reaches someone at the moment they are looking. "
             f"<bookmark mark='a'/> Google's search advertising, with a few smaller lines, brought in {S['rev'][2023]:.0f} billion "
             f"dollars in 2023, <bookmark mark='b'/> {S['rev'][2024]:.0f} billion in 2024 <bookmark mark='c'/> and "
             f"{S['rev'][2025]:.0f} billion in 2025, growing far faster than the economy.",
             base=[hd, src], steps=list(bars))

    def quarter(self):
        S = R["search"]
        c = stat_cards([(f"+{100 * (S['q3'] / S['q3p'] - 1):.0f}%", f"third quarter of 2026: {bn(S['q3'], 1)}", GOOG),
                        (f"+{100 * (S['ytd'] / S['ytdp'] - 1):.0f}%", f"first nine months of 2026: {bn(S['ytd'], 0)}", GOOG)],
                       y=0.4, size=44, span=10)
        src = source("Alphabet, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "And this year? <bookmark mark='a'/> In the third quarter of 2026, search revenue was "
             f"{100 * (S['q3'] / S['q3p'] - 1):.0f} per cent higher than a year before. <bookmark mark='b'/> Over the first nine "
             f"months, {100 * (S['ytd'] / S['ytdp'] - 1):.0f} per cent. Whether answers written by AI will eat into the business "
             "is the question chapter ten bets on.",
             base=[src], steps=list(c))

    def tac(self):
        S = R["search"]
        bar = viz.bar_split([("partners", S["tacrate"], LOSS), ("Google", 100 - S["tacrate"], GOOG)], total=100, width=10.0,
                            height=0.8).move_to([0, 0.3, 0])
        l1 = tx(f"{S['tacrate']}% to partners", 17, LOSS, bold=True).next_to(bar[0], DOWN, buff=0.2)
        l2 = tx(f"{100 - S['tacrate']:.1f}% kept", 17, GOOG, bold=True).next_to(bar[1], DOWN, buff=0.2)
        hd = tx(f"Traffic acquisition costs: {bn(S['tac'], 1)} in 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx("paid to the browsers, phone makers and websites that send Google its searches and show its ads", 17, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Alphabet, Form 10-K for 2025", size=12)
        beat(self,
             "But Google does not own most of the doors people search through. <bookmark mark='a'/> In 2025 it paid "
             f"{S['tac']:.0f} billion dollars to the browsers, phone makers and websites that send it searches or show its ads: "
             f"its traffic acquisition costs. <bookmark mark='b'/> That is {S['tacrate']} per cent of its advertising revenue. "
             "<bookmark mark='c'/> The rest it keeps. Distribution is the price of the monopoly on intent.",
             base=[hd, src], steps=[VGroup(bar[0], l1), VGroup(bar[1], l2), note])

    def apple(self):
        S = R["search"]
        c = stat_cards([(f"${S['tac21']:.1f}bn", "paid for default placement in 2021: browsers, phone makers, carriers", LOSS),
                        (f"about ${S['apple']:.0f}bn", "the estimated payment to Apple in 2022", STOCK),
                        (f"{S['share']}%", "Google's share of general search queries (94.9% on phones)", GOOG)], y=0.4, size=38, span=12.4)
        src = source("United States v. Google LLC (D.D.C.), Memorandum Opinion, 5 August 2024", size=12)
        beat(self,
             "How much the doors cost came out in court. <bookmark mark='a'/> In 2021 Google paid 26.3 billion dollars to be "
             "the default search engine on browsers and phones. <bookmark mark='b'/> The largest payment, an estimated twenty "
             "billion dollars in 2022, went to Apple, for being the search engine on the iPhone. <bookmark mark='c'/> The court "
             f"found that Google handled {S['share']} per cent of general search queries in America, and nearly 95 per cent on "
             "phones.",
             base=[src], steps=list(c))

    def cost(self):
        S = R["search"]
        items = [("revenue share paid for defaults (traffic acquisition)", S["tacx"], LOSS, f"${S['tac21']:.1f}bn"),
                 ("all other search costs, research and development included", 1.0, GOOG, f"about a quarter of that")]
        rows = hbars(items, max_value=4.4, x0=1.2, top=0.9, row=1.2, length=4.4, size=16, bar_h=0.6)
        hd = tx("Google's search costs, 2021, as the court found them", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx("the doors cost four times as much as the engine", 19, STOCK, bold=True).to_edge(DOWN, buff=0.9)
        src = source("United States v. Google LLC (D.D.C.), Memorandum Opinion, 5 August 2024", size=12)
        beat(self,
             "Put that payment beside the cost of the search engine itself. <bookmark mark='a'/> The 26.3 billion dollars "
             "Google paid for default placement in 2021 <bookmark mark='b'/> was, the court found, four times everything else "
             "it spent on search that year, research and development included. <bookmark mark='c'/> The engine is the cheap "
             "part. What Google pays for is being the first door people find, and the court's question was whether paying "
             "for every door left room for anyone else to be found at all.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def court(self):
        q = quote(["'Google is a monopolist, and it has acted as one to maintain its monopoly.",
                   "It has violated Section 2 of the Sherman Act.'"],
                  "Judge Amit P. Mehta, United States v. Google LLC (D.D.C.), 5 August 2024", size=22).move_to([0, 0.8, 0])
        note = tx("the defaults, the court found, were the means: people rarely change them", 18, GREY_B).move_to([0, -1.4, 0])
        src = source("United States v. Google LLC (D.D.C.), Memorandum Opinion, 5 August 2024", size=12)
        beat(self,
             "<bookmark mark='a'/> In August 2024 a federal judge in Washington ruled that Google was a monopolist in general "
             "search and in the text ads beside it, and that it had broken the Sherman Act to keep its monopoly. "
             "<bookmark mark='b'/> The exclusive default deals were the means: being the default is enough, because few people "
             "ever change it.",
             base=[src], steps=[q, note])

    def remedy(self):
        lines = [("not required: selling Chrome or Android", PROFIT),
                 ("barred: exclusive contracts for Search, Chrome, Assistant and Gemini", LOSS),
                 ("still allowed: paying partners for placement", STOCK)]
        g = VGroup(*[tx(t, 21, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, -0.1, 0])
        src = source("United States v. Google LLC (D.D.C.), Memorandum Opinion on remedies, 2 September 2025", size=12)
        beat(self,
             "The remedy came a year later. <bookmark mark='a'/> The government had asked for Google to be made to sell its "
             "Chrome browser; the judge refused. <bookmark mark='b'/> Exclusive contracts were barred. <bookmark mark='c'/> But "
             "Google may keep paying for placement, because, the judge wrote, cutting off the payments would harm the partners "
             "who depend on them. The doors stay paid for; they just may no longer be locked.",
             base=[head("The remedy, September 2025"), src], steps=list(g))
