from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.jobs()
        self.revenue()

    def jobs(self):
        T = R["traffic"]
        cols = {"computer systems design": ASSOC, "management consulting": PARTNER, "architecture and engineering": AUDIT,
                "legal services": CLIENT, "accounting and tax": TAX}
        ser = {k: ({float(y): v / 1000 for y, v in T["ann"][k].items()}, cols[k]) for k in cols}
        ch = line_chart(ser, x=(2000, 2025), y=(0, 2.6), xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}m", ylabel="people employed (annual average)",
                        width=8.0, height=4.2, center=(-1.6, -0.45),
                        nudge={"legal services": 0.12, "accounting and tax": -0.12, "management consulting": 0.0})
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: a quarter-century of professional jobs", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("BLS Current Employment Statistics via FRED (CES6054110001, 54120001, 54130001, 54150001, 54160001)", size=12)
        a = T["ann"]
        beat(self,
             "An intermission, with twenty-five years of America's professional jobs. <bookmark mark='a'/> Computer systems "
             f"design grew from {a['computer systems design'][2000] / 1000:.1f} to {a['computer systems design'][2025] / 1000:.1f} "
             "million people. <bookmark mark='b'/> Management consulting grew the fastest, from "
             f"{a['management consulting'][2000] / 1000:.1f} to {a['management consulting'][2025] / 1000:.1f} million. "
             "<bookmark mark='c'/> Architects and engineers grew steadily. <bookmark mark='d'/> Legal services, "
             f"{a['legal services'][2025] / 1000:.2f} million, <bookmark mark='e'/> and accounting and tax, "
             f"{a['accounting and tax'][2025] / 1000:.2f} million, grew more slowly. Together the professional and technical "
             f"services employ {T['total_last']:.1f} million Americans.",
             base=[ch.frame, hd, src], steps=[VGroup(L[k], Lb[k]) for k in cols])

    def revenue(self):
        T = R["traffic"]
        items = [(k, v, CLIENT if "lawyer" in k else ASSOC, f"${v:,.0f}bn  ({T['rev98'][k]:,.0f} in 1998)")
                 for k, v in sorted(T["rev22"].items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=700, x0=-0.4, top=1.9, row=0.66, length=5.4, size=16, bar_h=0.42)
        hd = tx("Revenue in 2022, US$ billion (and in 1998)", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Census Bureau, Services Annual Survey, via FRED (offices of lawyers: all establishments; others: taxable "
                     "firms)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Their revenue, in 2022, the last year of this survey: computer systems design "
             f"{T['rev22']['computer systems design']:,.0f} billion dollars, <bookmark mark='b'/> lawyers' offices "
             f"{T['rev22']['offices of lawyers']:,.0f} billion, consultants and engineers about three hundred billion each, "
             f"accountants {T['rev22']['accountants (CPAs)']:,.0f} billion. Every one at least doubled since 1998.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1:]])
