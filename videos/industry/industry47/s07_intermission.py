from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.counts()
        self.money()
        self.growth()
        self.people()

    def counts(self):
        T = R["traffic"]
        P = T["pf"]
        ser = {"private equity funds": (P["pe_n"], EQUITY), "venture capital funds": (P["vc_n"], VC)}
        ch = line_chart(ser, x=(2023.5, 2025.5), y=(0, 30000), xticks=[2023.5, 2024.5, 2025.5], yticks=[0, 10000, 20000, 30000],
                        xfmt=lambda v: f"{int(v)} Q3", yfmt=lambda v: f"{v:,.0f}", ylabel="funds reported on Form PF", width=8.4, height=4.2,
                        center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: private funds in numbers", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("SEC Division of Investment Management, Private Funds Statistics (Form PF), 2023 Q3 to 2025 Q3", size=12)
        beat(self,
             "An intermission, with the regulator's count. Larger American advisers to private funds report each fund to the SEC. "
             f"<bookmark mark='a'/> In the third quarter of 2025 there were {T['pe_n']:,} private equity funds in its count, up from "
             f"{P['pe_n'][2023.5]:,} two years before, <bookmark mark='b'/> and {T['vc_n']:,} venture capital funds.",
             base=[ch.frame, hd, src], steps=[VGroup(L["private equity funds"], Lb["private equity funds"]),
                                              VGroup(L["venture capital funds"], Lb["venture capital funds"])])

    def money(self):
        T = R["traffic"]
        items = [("private equity funds", T["pe_nav"] / 1000, EQUITY, tn(T["pe_nav"] / 1000, 2)), ("venture capital funds", T["vc_nav"] / 1000, VC, tn(T["vc_nav"] / 1000, 2))]
        rows = hbars(items, max_value=8, x0=0.6, top=1.0, row=1.1, length=5.6, size=19, bar_h=0.6)
        hd = tx("Their investors' money (net asset value), 2025 Q3", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"advisers: {T['pe_adv']:,} to private equity funds, 340 to venture funds", 16, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("SEC, Private Funds Statistics, 2025 Q3", size=12)
        beat(self,
             f"<bookmark mark='a'/> The private equity funds held {T['pe_nav'] / 1000:.1f} trillion dollars of their investors' "
             f"money. <bookmark mark='b'/> The venture funds, for all the attention they get, held {T['vc_nav']:.0f} billion: "
             "about a seventeenth as much.",
             base=[rows.axis, hd, src, note], steps=list(rows))

    def growth(self):
        T = R["traffic"]
        items = [("Ares, a decade earlier", T["ares"][0], CREDIT, bn(T["ares"][0], 0)), ("Ares, end of 2025", T["ares"][1], CREDIT, bn(T["ares"][1], 0)),
                 ("TPG, 2021", T["tpg"][0], EQUITY, bn(T["tpg"][0], 0)), ("TPG, end of 2025", T["tpg"][1], EQUITY, bn(T["tpg"][1], 0))]
        rows = hbars(items, max_value=700, x0=0.4, top=1.6, row=0.85, length=5.6, size=17, bar_h=0.45)
        hd = tx("Assets under management, by the firms' own accounts", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Ares Management and TPG, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The firms have grown fast. Ares managed {T['ares'][0]:.0f} billion dollars a decade ago "
             f"<bookmark mark='b'/> and {T['ares'][1]:.0f} billion at the end of 2025, {get('ar47.credit'):.0f} billion of it in lending. <bookmark mark='c'/> "
             f"TPG went from {T['tpg'][0]:.0f} billion in 2021 <bookmark mark='d'/> to {T['tpg'][1]:.0f} billion.",
             base=[rows.axis, hd, src], steps=list(rows))

    def people(self):
        T = R["traffic"]
        st = T["staff"]
        crowd = draw.crowd(30, h=0.42, color=EQUITY, cols=10).move_to([-3.4, -0.1, 0])
        c = VGroup(*[VGroup(tx(f"{v:,}", 34, EQUITY, bold=True), tx(k, 15, GREY_A)).arrange(DOWN, buff=0.06) for k, v in st.items()]
                   ).arrange(DOWN, buff=0.35).move_to([3.0, 0.1, 0])
        src = source("Blackstone, KKR and Apollo, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> And few people. Blackstone, with more than a trillion dollars, employed about {st['Blackstone']:,} "
             f"people; KKR about {st['KKR']:,}; Apollo's asset management arm about {st['Apollo (asset management)']:,}. "
             "<bookmark mark='b'/> In this series' reading, that is the industry in one ratio: hundreds of millions of dollars "
             "of assets for each employee, and fees on all of them.",
             base=[src], steps=[crowd, c])
