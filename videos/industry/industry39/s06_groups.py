from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Groups(VoiceoverScene):
    def construct(self):
        card(self, 5, "The old groups in the new business", "What happened to the companies that owned the channels?",
             "Chapter five. The old groups. The companies that owned the channels and the studios had to build streaming "
             "services of their own, while the bundle that paid for them shrank.", lit=("change", "dollar"))
        self.disney()
        self.parks()
        self.profit()
        self.comcast()
        self.paramount()
        self.lesson()

    def disney(self):
        O = R["others"]["dis"]
        items = [("Entertainment: studios, channels, streaming", O["ent"], DIS, bn(O["ent"], 1)),
                 ("Sports: ESPN", O["sports"], SPORT, bn(O["sports"], 1)),
                 ("Experiences: parks, cruises, toys", O["exp"], STOCK, bn(O["exp"], 1))]
        rows = hbars(items, max_value=50, x0=0.8, top=1.2, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx(f"Disney's revenue, fiscal 2026: {bn(O['rev'], 1)}", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("The Walt Disney Company, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"The biggest of them is Disney, with {O['rev']:.0f} billion dollars of revenue in the year to September 2026. "
             f"<bookmark mark='a'/> {O['ent']:.0f} billion from its studios, channels and streaming services. "
             f"<bookmark mark='b'/> {O['sports']:.0f} billion from ESPN. <bookmark mark='c'/> And {O['exp']:.0f} billion from its parks, "
             "cruises and merchandise.",
             base=[rows.axis, hd, src], steps=list(rows))

    def parks(self):
        O = R["others"]["dis"]
        cast = draw.ferris_wheel(2.4).move_to([-3.6, -0.6, 0])
        t = draw.tv(2.2).move_to([3.2, -0.8, 0])
        note = tx("the films make the characters; the parks and toys sell them for decades", 19, STOCK, bold=True).to_edge(DOWN, buff=0.8)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading, that last line is Disney's answer to the hit business. <bookmark mark='a'/> A film's "
             "revenue is uncertain and fades within years. <bookmark mark='b'/> A character people love can be sold in parks, "
             f"on ships and on shelves for generations. Experiences brought in {O['exp']:.0f} billion dollars, close to everything "
             "the studios and screens did. <bookmark mark='c'/> The hit pays once; the character keeps paying.",
             base=[tag], steps=[cast, t, note])

    def profit(self):
        O = R["others"]["dis"]
        c = stat_cards([(bn(O["segop25"], 1), "Disney's segment operating income, fiscal 2025", DIS),
                        (bn(O["segop"], 1), "fiscal 2026", PROFIT)], y=0.4, size=44, span=10)
        src = source("The Walt Disney Company, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Disney's segments earned {O['segop25']:.1f} billion dollars of operating income in fiscal 2025 "
             f"<bookmark mark='b'/> and {O['segop']:.1f} billion in fiscal 2026, {100 * (O['segop'] / O['segop25'] - 1):.0f} per cent "
             "more. In this series' reading, the question for every old group is whether streaming's profits arrive before the "
             "channels' cash runs down; Disney, with its parks and characters, has had the longest runway.",
             base=[src], steps=list(c))

    def comcast(self):
        O = R["others"]
        c = stat_cards([(bn(O["media"], 1), "Comcast's Media segment revenue, 2025: NBC, its channels, Peacock", DIS),
                        (f"{100 * (O['media'] / O['media24'] - 1):+.1f}%", "against 2024", LOSS)], y=0.4, size=44, span=10)
        src = source("Comcast, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Comcast owns NBC, Universal and the Peacock streaming service; its Media segment took in "
             f"{O['media']:.1f} billion dollars in 2025, <bookmark mark='b'/> {100 * (1 - O['media'] / O['media24']):.1f} per cent less than "
             "the year before. In this "
             "series' reading, the old channels' decline is still larger than the new services' growth.",
             base=[src], steps=list(c))

    def paramount(self):
        O = R["others"]
        c = stat_cards([(f"{O['paramount']}m", "Paramount+ subscribers, end of 2025", DIS),
                        (f"{R['hook']['mem'][2024]:.0f}m", "Netflix's paid members at the end of 2024, its last count", NFLX)],
                       y=0.4, size=44, span=10)
        src = source("Paramount Skydance, Form 10-K for 2025; Netflix, Form 10-K for 2024", size=12)
        beat(self,
             f"<bookmark mark='a'/> Paramount's streaming service had {O['paramount']} million subscribers at the end of 2025. "
             f"<bookmark mark='b'/> Netflix had {R['hook']['mem'][2024]:.0f} million members a year earlier. Against a library "
             "that costs the same whether ten or three hundred million people watch, that gap is the difference between a "
             "business that pays and one that does not.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("the old groups must pay for streaming from a shrinking bundle", CABLE),
                 ("those with parks and characters have a second business", STOCK),
                 ("those without have to merge, or be bought", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading: <bookmark mark='a'/> the old groups must pay for their streaming services out of a "
             "shrinking bundle. <bookmark mark='b'/> Those with parks and characters have a second business to lean on. "
             "<bookmark mark='c'/> Those without have to merge or be bought, which is what 2026 brought.",
             base=[head("The old groups: what is left"), tag], steps=list(g))
