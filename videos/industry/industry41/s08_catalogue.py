from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Catalogue(VoiceoverScene):
    def construct(self):
        card(self, 6, "Old songs as bonds", "Why would anyone pay hundreds of millions for songs written decades ago?",
             "Chapter six. Old songs as bonds: why investors buy catalogues of music, and what decides the price.",
             lit=("moat", "change"))
        self.decay()
        self.value()
        self.rates()
        self.buyers()
        self.publishers()
        self.lesson()

    def decay(self):
        C = R["catalogue"]
        fl = {t + 1: v / 1e6 for t, v in enumerate(C["flows"])}
        ch = line_chart({"the catalogue's net revenue": (fl, PUBL)}, x=(1, 20), y=(0, 12), xticks=[1, 5, 10, 15, 20],
                        yticks=[0, 4, 8, 12], xfmt=lambda v: f"year {int(v)}", yfmt=lambda v: f"${v:.0f}m",
                        ylabel="a catalogue earning $10m this year, $m a year", width=8.6, height=4.3, center=(-1.0, -0.45))
        tag = estimate_tag(f"the Works: {100 * (1 - C['floor']):.0f}% of today's revenue fades at {100 * C['decay']:.0f}% a year; "
                           f"the rest is permanent and grows {100 * C['growth']:.0f}% a year with streaming", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "A song earns most when it is new, then settles. <bookmark mark='a'/> Here is a catalogue in the Works earning ten "
             f"million dollars this year. Part of that is recent hits, which fade; the rest, {100 * C['floor']:.0f} per cent, comes "
             "from songs that have already lasted decades and will keep being played, at weddings, in adverts, on every "
             "streaming service, as the market grows. The result is a stream of money that falls at first and then rises "
             "slowly for as long as the copyright lasts.",
             base=[ch.frame, tag], steps=[VGroup(L["the catalogue's net revenue"], Lb["the catalogue's net revenue"])])

    def value(self):
        C = R["catalogue"]
        mu = C["multiples"]
        r = C["rate"]
        c = stat_cards([(f"{mu[r]:.1f}x", f"its value at a {100 * r:.0f}% discount rate, as a multiple of this year's revenue", PUBL),
                        (f"${mu[r] * C['revenue'] / 1e6:,.0f}m", "for $10 million a year", STOCK)], y=0.4, size=46, span=10)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "What is it worth? <bookmark mark='a'/> Discount the next forty years at seven per cent a year and the catalogue is "
             f"worth {mu[r]:.1f} times this year's revenue, <bookmark mark='b'/> {mu[r] * C['revenue'] / 1e6:,.0f} million dollars. "
             "This is how the buyers think about it: not as art but as a bond whose interest is paid by listeners.",
             base=[tag], steps=list(c))

    def rates(self):
        C = R["catalogue"]
        mu = C["multiples"]
        items = [(f"{100 * k:.0f}%", v, PUBL if k <= 0.07 else LOSS, f"{v:.1f}x") for k, v in mu.items()]
        bars = vbars(items, base_y=-2.0, height=3.6, width=0.9, gap=0.45, size=15, max_value=21)
        bars.move_to([0, -0.4, 0])
        hd = tx("A catalogue's value, in multiples of a year's revenue, by the buyer's discount rate", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "And like a bond, its price depends on interest rates. <bookmark mark='a'/> To a buyer who can borrow cheaply and "
             f"discounts at five per cent, the same catalogue is worth {mu[0.05]:.1f} times its revenue; to one who needs eleven "
             f"per cent, {mu[0.11]:.1f} times. So a catalogue is worth most when money is cheap: a fall in interest rates alone "
             "can more than double what a buyer can afford to pay, without a single extra play.",
             base=[hd, tag], steps=[bars])

    def buyers(self):
        C = R["catalogue"]
        c = stat_cards([(f"${C['buy']:.0f}m", "Reservoir Media's purchases of catalogues, year to March 2026", PUBL),
                        (f"${C['intang']:.0f}m", "its catalogues on the balance sheet, net", PUBL),
                        (f"${C['jv']:.2f}bn", "Warner Music and Bain Capital's fund for buying catalogues", LABEL)], y=0.4, size=40, span=12.5)
        src = source("Reservoir Media, Form 10-K for fiscal 2026; Warner Music Group, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "The buyers are still buying. <bookmark mark='a'/> Reservoir Media, a listed owner of songs and recordings, spent "
             f"{C['buy']:.0f} million dollars on catalogues last year, <bookmark mark='b'/> and carries {C['intang']:.0f} million "
             "of them on its balance sheet. <bookmark mark='c'/> And in 2025 Warner Music set up a fund with the investment firm "
             f"Bain Capital to buy up to {C['jv']:.2f} billion dollars of catalogues, using outside money to buy more than it "
             "could alone.",
             base=[src], steps=list(c))

    def publishers(self):
        C = R["catalogue"]
        T = R["traffic"]
        ch = line_chart({"music publishers' revenue": (T["pub"], PUBL)}, x=(2002, 2025), y=(0, 9), xticks=[2002, 2008, 2014, 2020, 2024],
                        yticks=[0, 3, 6, 9], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="revenue of American music publishers, $bn a year", width=8.6, height=4.3, center=(-1.0, -0.45))
        src = source("Census Bureau, Service Annual Survey and Annual Integrated Economic Survey (NAICS 51223), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> The owners of songs have had a good two decades: American music publishers took in "
             f"{C['pub02']:.1f} billion dollars in 2002 and {C['pub24']:.1f} billion in {C['pub_last']}. Every new way to play "
             "music, from ringtones to streaming to short videos, needed a licence for the song.",
             base=[ch.frame, src], steps=[VGroup(L["music publishers' revenue"], Lb["music publishers' revenue"])])

    def lesson(self):
        lines = [("a catalogue is a long, slowly growing stream of royalties", PUBL),
                 ("its price moves with interest rates, like a bond's", STOCK),
                 ("buyers pay the writers today for their songs' future", LABEL)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Old songs, then. <bookmark mark='a'/> A catalogue is a long, slowly growing stream of royalties. <bookmark mark='b'/> Its price "
             "moves with interest rates, like a bond's. <bookmark mark='c'/> And when a songwriter sells, they swap that "
             "uncertain future for money today, at a price set by what the buyer can borrow at.",
             base=[head("Old songs as bonds"), tag], steps=list(g))
