from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Tech(VoiceoverScene):
    def construct(self):
        card(self, 5, "The technology giants as conglomerates", "Whose profits pay for whose projects?",
             "Chapter five. The technology giants as conglomerates. Read their segment accounts and the old question "
             "returns: one business earning, others spending.", lit=("dollar",))
        self.alphabet()
        self.bets()
        self.microsoft()
        self.alibaba()
        self.sony()
        self.lesson_()

    def alphabet(self):
        T = R["tech"]
        ser = {"Google Services": ({float(y): v for y, v in T["goog"]["Google Services"].items()}, CORE),
               "Google Cloud": ({float(y): v for y, v in T["goog"]["Google Cloud"].items()}, GAIN),
               "Other Bets": ({float(y): v for y, v in T["goog"]["Other Bets"].items()}, LOSS)}
        ch = line_chart(ser, x=(2020, 2025), y=(-20, 150), xticks=[2020, 2021, 2022, 2023, 2024, 2025],
                        yticks=[0, 25, 50, 75, 100, 125, 150], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{'-' if v < 0 else ''}${abs(v):.0f}bn",
                        ylabel="Alphabet's operating income by segment", width=8.2, height=4.4, center=(-1.0, -0.3),
                        nudge={"Google Cloud": 0.15, "Other Bets": -0.15})
        src = source("Alphabet, Forms 10-K for 2022 and 2025 (segment information, inline XBRL)", size=12)
        beat(self,
             "<bookmark mark='a'/> Alphabet first. Google Services, search, YouTube, Android and the rest, earned "
             f"{T['goog']['Google Services'][2025]:.0f} billion dollars of operating income in 2025, the profit from running "
             "the business before interest and tax. <bookmark mark='b'/> Google Cloud lost money every year until 2023, and "
             f"earned {T['goog']['Google Cloud'][2025]:.1f} billion in 2025: a bet that paid. <bookmark mark='c'/> Other Bets, which include Waymo's driverless taxis, lost "
             f"{-T['goog']['Other Bets'][2025]:.1f} billion in 2025.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def bets(self):
        T, H = R["tech"], R["hook"]
        c = stat_cards([(bn(T["bets_cum"], 1), "lost by Alphabet's Other Bets, 2020-2025", LOSS),
                        (bn(H["rl_cum"], 1), "lost by Meta's Reality Labs, 2020-2025", LOSS),
                        (bn(-sum(v for y, v in T["goog"]["Google Cloud"].items() if v < 0), 1), "lost by Google Cloud, 2020-2022, before it paid", GAIN)],
                       y=0.6, size=40, span=12.2)
        src = source("Alphabet's and Meta's Forms 10-K (segment operating income); this series' sums", size=12)
        beat(self,
             "<bookmark mark='a'/> Add up the bets. Alphabet's Other Bets lost about "
             f"{T['bets_cum']:.0f} billion dollars in six years. <bookmark mark='b'/> Meta's Reality Labs, {H['rl_cum']:.0f} "
             "billion. <bookmark mark='c'/> Google Cloud lost about "
             f"{-sum(v for y, v in T['goog']['Google Cloud'].items() if v < 0):.0f} billion in its first three of these years, "
             "and in 2025 alone earned more than that. A head office with one great business can afford to wait for a bet to "
             "pay. The danger is the same freedom seen from the other side: it can wait too long, because nobody outside can "
             "stop it.",
             base=[src], steps=list(c))

    def microsoft(self):
        T = R["tech"]
        items = [(n, v, c, bn(v, 1)) for (n, v), c in zip(T["msft"].items(), (CORE, GAIN, BET))]
        rows = hbars(items, max_value=100, x0=0.6, top=1.4, row=1.0, length=5.0, size=19, bar_h=0.55)
        hd = tx("Microsoft's operating income by segment, fiscal 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Microsoft, Form 10-K for the year to 30 June 2026 (segment information)", size=12)
        beat(self,
             "<bookmark mark='a'/> Microsoft is different: three segments, all profitable. Office and LinkedIn earn the "
             f"most, {T['msft']['Productivity and Business']:.0f} billion dollars of operating income; <bookmark mark='b'/> "
             "Azure and its servers come next; <bookmark mark='c'/> Windows, devices and the Xbox earn the least. More of a "
             "portfolio than a core with bets, though its capital spending, "
             f"about {R['capital']['latest']['MSFT']['capex']:.0f} billion dollars that year, was larger than any segment's "
             "operating income.",
             base=[rows.axis, hd, src], steps=list(rows))

    def alibaba(self):
        T = R["tech"]
        items = [("China e-commerce", T["baba"]["China e-commerce"], CORE), ("cloud", T["baba"]["cloud"], GAIN),
                 ("international commerce", T["baba"]["international commerce"], LOSS), ("all others", T["baba_other"], LOSS)]
        items = [(n, abs(v), c, f"{'-' if v < 0 else ''}RMB {abs(v):.1f}bn") for n, v, c in items]
        rows = hbars(items, max_value=120, x0=0.6, top=1.5, row=0.9, length=5.0, size=18, bar_h=0.5)
        hd = tx("Alibaba's adjusted EBITA by segment, year to March 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Alibaba Group, Form 20-F for the year to 31 March 2026 (segment information; adjusted EBITA is the company's measure)", size=12)
        beat(self,
             "<bookmark mark='a'/> In China, Alibaba's accounts have the same shape. Its Chinese shopping sites, Taobao and "
             f"Tmall, earned {T['baba']['China e-commerce']:.0f} billion yuan of adjusted profit in the year to March 2026. "
             "<bookmark mark='b'/> Its cloud earned a profit too, though a far smaller one. <bookmark mark='c'/> International "
             "commerce lost a little, <bookmark mark='d'/> and everything else together lost "
             f"{-T['baba_other']:.0f} billion: the core pays for the rest, as Meta's apps and Google's search do.",
             base=[rows.axis, hd, src], steps=list(rows))

    def sony(self):
        T = R["tech"]
        cols = (CORE, BET, HEAD, CASH, GAIN)
        items = [(n, v, c, f"{v:,.0f}bn yen") for (n, v), c in zip(sorted(T["sony"].items(), key=lambda kv: -kv[1]), cols)]
        rows = hbars(items, max_value=500, x0=0.8, top=1.7, row=0.8, length=4.8, size=18, bar_h=0.45)
        hd = tx("Sony's operating income by segment, year to March 2026 (billions of yen)", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        fit(hd)
        src = source("Sony Group, Form 20-F for the year to 31 March 2026 (segment information, IFRS)", size=12)
        beat(self,
             "<bookmark mark='a'/> And Sony is the balanced kind. Games, <bookmark mark='b'/> music, <bookmark mark='c'/> image "
             "sensors, <bookmark mark='d'/> televisions and cameras <bookmark mark='e'/> and films: five businesses, all "
             f"profitable, the largest earning less than a third of the total. In October 2025 it partly spun off its financial "
             "business, a subject chapter nine returns to.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson_(self):
        lesson(self, "The technology giants as conglomerates",
               [("Meta, Alphabet, Alibaba: one core funding many bets", CORE),
                ("some bets pay (Google Cloud); some lose for years", GAIN),
                ("Microsoft and Sony: portfolios of profitable businesses", BET),
                ("segment accounts show who funds whom", HEAD)],
               "So: <bookmark mark='a'/> Meta, Alphabet and Alibaba are each one great business funding many bets. "
               "<bookmark mark='b'/> Some bets pay, as Google Cloud did; others lose for years. <bookmark mark='c'/> Microsoft "
               "and Sony are closer to portfolios of profitable businesses. <bookmark mark='d'/> Either way, the segment "
               "accounts in the annual report show who funds whom.")
