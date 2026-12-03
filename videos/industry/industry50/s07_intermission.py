from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.share()
        self.jobs()
        self.prices()
        self.payers()

    def share(self):
        T = R["traffic"]
        ser = {"national health spending": (T["share"], PAYER)}
        ch = line_chart(ser, x=(1960, 2024), y=(0, 20), xticks=[1960, 1970, 1980, 1990, 2000, 2010, 2020], yticks=[0, 5, 10, 15, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of GDP", width=8.6, height=4.2, center=(-1.0, -0.45))
        m = marker(ch.ax, 2020, T["share"][2020], f"{T['share'][2020]:.1f}% in 2020", OUT, side=UP)
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: sixty-five years of health spending", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("CMS, National Health Expenditure Accounts, 1960-2024; this series' ratio", size=12)
        beat(self,
             "An intermission, with the national accounts of health. <bookmark mark='a'/> In 1960 Americans spent "
             f"{T['share'][1960]:.0f} per cent of GDP on health. It rose almost every decade since, to {T['share'][2024]:.0f} per cent "
             "in 2024. <bookmark mark='b'/> The peak came in 2020, when spending held up while the economy shrank.",
             base=[ch.frame, hd, src], steps=[VGroup(L["national health spending"], Lb["national health spending"]), m])

    def jobs(self):
        T = R["traffic"]
        ser = {"ambulatory care: doctors' offices, clinics": (T["amb"], IN), "hospitals": (T["jobs"], HOSP)}
        ch = line_chart(ser, x=(1990, 2027), y=(0, 10), xticks=[1990, 2000, 2010, 2020], yticks=[0, 2, 4, 6, 8, 10],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="people employed, millions", width=8.6, height=4.2,
                        center=(-1.0, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("BLS, Current Employment Statistics, via FRED", size=12)
        j, a = T["jobs"], T["amb"]
        beat(self,
             f"<bookmark mark='a'/> Health care is also America's great employer. Clinics and doctors' offices employed "
             f"{a[min(a)]:.1f} million people in 1990 and {a[max(a)]:.1f} million now. <bookmark mark='b'/> Hospitals, "
             f"{j[min(j)]:.1f} million then and {j[max(j)]:.1f} million now. Care has been moving out of the hospital and into the "
             "clinic.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def prices(self):
        T = R["traffic"]
        c = stat_cards([(f"{T['hosp_price_ratio']:.0f}x", f"hospital prices since {int(T['k0'])}", OUT),
                        (f"{T['all_price_ratio']:.1f}x", "all consumer prices", MARKET),
                        (f"{T['hosp_price_ratio'] / T['all_price_ratio']:.1f}x", "hospital prices, after inflation", STOCK)], y=0.4, size=44, span=12.4)
        src = source("BLS consumer price indexes (hospital and related services; all items), via FRED; this series' ratios", size=12)
        beat(self,
             f"<bookmark mark='a'/> And prices. Since {int(T['k0'])} the government's index of hospital prices has risen about "
             f"{T['hosp_price_ratio']:.0f} times over; <bookmark mark='b'/> all consumer prices, about {T['all_price_ratio']:.1f} "
             f"times. <bookmark mark='c'/> After inflation, a hospital stay costs about {T['hosp_price_ratio'] / T['all_price_ratio']:.1f} "
             "times what it did, by this measure.",
             base=[src], steps=list(c))

    def payers(self):
        T = R["traffic"]
        two = T["two"]
        ser = {"consumer index": (two["cpi"], OUT), "producer index": (two["ppi"], MEDICARE)}
        ch = line_chart(ser, x=(1993, 2027), y=(0, 600), xticks=[1995, 2005, 2015, 2025], yticks=[0, 100, 200, 300, 400, 500, 600],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="hospital prices, December 1992 = 100", width=8.2,
                        height=4.0, center=(-1.3, -0.55))
        L, Lb = ch.lines, ch.labels
        notes = VGroup(tx("consumer index: patients, private insurers, Medicare Parts B to D; not Medicaid or Medicare Part A", 16, OUT),
                       tx("producer index: every payer, Medicare and Medicaid included", 16, MEDICARE)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        notes.to_edge(UP, buff=0.5)
        tag = estimate_tag("this series' reading of the gap", size=12).to_corner(DR, buff=0.3)
        src = source("BLS CPI, hospital and related services, and PPI, hospitals, via FRED; BLS, Measuring Price Change in the CPI: Medical care", size=12)
        c, p = two["cpi"][max(two["cpi"])] / 100, two["ppi"][max(two["ppi"])] / 100
        beat(self,
             "<bookmark mark='a'/> One more pair of lines, and they come apart. Both are government indexes of hospital prices since "
             "1992, and both try to follow what is actually paid rather than the list. The consumer index follows patients and those "
             "who pay for them, private insurers above all; Medicaid and traditional Medicare's hospital payments are outside it. "
             f"<bookmark mark='b'/> It has risen about {c:.1f} times. <bookmark mark='c'/> The producer index counts every payer, "
             f"Medicare and Medicaid included. It has risen about {p:.1f} times. Some of the gap is how the indexes are built; the rest, "
             "on this series' reading, is the payer mix in one picture: the public payers' prices rose slowly and the private ones fast.",
             base=[ch.frame, src], steps=[notes, VGroup(L["consumer index"], Lb["consumer index"]), VGroup(L["producer index"], Lb["producer index"], tag)])
