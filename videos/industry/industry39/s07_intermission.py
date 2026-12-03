from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.cable()
        self.jobs()
        self.stations()
        self.scale()

    def cable(self):
        T = R["traffic"]
        ch = line_chart({"cable, satellite and live streaming TV": (T["cable"], CABLE), "all consumer prices": (T["cpi"], GREY_B)},
                        x=(2000, 2027), y=(80, 260), xticks=[2000, 2007, 2014, 2021, 2026], yticks=[100, 150, 200, 250],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="price indexes, January 2000 = 100",
                        width=8.6, height=4.3, center=(-1.0, -0.45))
        hd = tx("Intermission: screens in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("BLS, CPI-U for cable, satellite and live streaming television service, and all items (NSA), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "An intermission, and three pictures. <bookmark mark='a'/> Prices in general have about doubled since 2000. "
             f"<bookmark mark='b'/> The price of a pay-television subscription rose faster: {T['cable'][max(T['cable'])] - 100:.0f} "
             "per cent. Year after year the channels raised their fees, the distributors passed them on, and year after year "
             "more households decided the bundle was not worth it. A bundle that grows dearer as it is watched less is a "
             "bundle waiting for an alternative.",
             base=[ch.frame, hd, src], steps=[VGroup(L["all consumer prices"], Lb["all consumer prices"]),
                                              VGroup(L["cable, satellite and live streaming TV"], Lb["cable, satellite and live streaming TV"])])

    def jobs(self):
        J = R["traffic"]["jobs"]
        ch = line_chart({"motion picture and video jobs": ({y: v for y, v in J.items()}, CINEMA)}, x=(1987, 2026), y=(0, 560),
                        xticks=[1990, 2000, 2010, 2020], yticks=[0, 100, 200, 300, 400, 500], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}k", ylabel="employment in US motion picture and video industries, thousands",
                        width=8.6, height=4.3, center=(-1.0, -0.45))
        src = source("BLS, employment in motion picture and video industries (NAICS 5121), via FRED", size=12)
        beat(self,
             "<bookmark mark='a'/> The people who make and show films. Their number grew for three decades, to about "
             f"{J[2018]:.0f} thousand Americans in 2018. It fell in the pandemic, when cinemas closed, recovered, and fell again "
             f"from 2023, to about {J[max(J)]:.0f} thousand. The second fall came with the writers' and actors' strikes of that "
             "year, and with the end of the streaming services' race to outspend one another.",
             base=[ch.frame, src], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])

    def stations(self):
        T = R["traffic"]
        ch = line_chart({"TV stations' prices": (T["tv"], SPORT), "all consumer prices": (T["cpi01"], GREY_B)}, x=(2001, 2027), y=(80, 200),
                        xticks=[2001, 2008, 2015, 2022], yticks=[80, 120, 160, 200], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="price indexes, June 2001 = 100", width=8.6, height=4.3, center=(-1.0, -0.45))
        src = source("BLS, producer price index for television broadcasting stations, and CPI-U, via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> And the local television station, which sells advertising and collects a fee from each "
             "cable company for the right to carry it, a fee the industry calls retransmission consent. Its prices, as the "
             "Bureau of Labor Statistics measures them, are where they were in 2001, <bookmark mark='b'/> while prices in "
             "general nearly doubled. The station's audience shrank with the bundle, and its advertisers had new places to go.",
             base=[ch.frame, src], steps=[VGroup(L["TV stations' prices"], Lb["TV stations' prices"]), VGroup(L["all consumer prices"], Lb["all consumer prices"])])

    def scale(self):
        B = R["cinema"]["box"]
        H = R["netflix"]["hist"]
        items = [("every US and Canadian cinema's tickets, 2024", B[2024], CINEMA, bn(B[2024], 1)), ("Netflix's revenue, 2024", H[2024][0], NFLX, bn(H[2024][0], 1))]
        rows = hbars(items, max_value=42, x0=1.0, top=0.9, row=1.2, length=4.8, size=17, bar_h=0.6)
        hd = tx("One streamer against a continent's cinemas", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Comscore via AMC Entertainment's Form 10-K for 2025; Netflix, Form 10-K for 2024", size=12)
        beat(self,
             f"<bookmark mark='a'/> Last, scale. In 2024 every cinema in America and Canada together sold {B[2024]:.1f} billion "
             f"dollars of tickets. <bookmark mark='b'/> Netflix alone, around the world, took in {H[2024][0] / B[2024]:.1f} "
             "times as much. The audience did not stop watching films; it moved where it watches them.",
             base=[rows.axis, hd, src], steps=list(rows))
