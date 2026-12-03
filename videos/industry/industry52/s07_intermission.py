from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.enrolment()
        self.institutions()

    def enrolment(self):
        T = R["traffic"]
        ser = {"all students": ({float(y): v for y, v in T["total"].items()}, STUDENT),
               "public colleges": ({float(y): v for y, v in T["public"].items()}, COLLEGE),
               "private colleges": ({float(y): v for y, v in T["private"].items()}, FAMILY)}
        ch = line_chart(ser, x=(1947, 2023), y=(0, 25), xticks=[1950, 1970, 1990, 2010], yticks=[0, 5, 10, 15, 20, 25],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="fall enrolment, degree-granting institutions",
                        width=8.4, height=4.2, center=(-1.2, -0.45))
        pk = marker(ch.ax, 2010, T["total"][2010], f"2010: {T['total'][2010]:.1f}m", OUT, side=UP)
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: seventy-six years of students", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("NCES, Digest of Education Statistics 2024, Table 303.10", size=12)
        beat(self,
             "An intermission, with three-quarters of a century of American students. <bookmark mark='a'/> "
             f"{T['total'][1947]:.1f} million in 1947, as veterans came home; then the baby boom, and the opening of public "
             "colleges across the country. <bookmark mark='b'/> Most of the growth was public. <bookmark mark='c'/> Private "
             "colleges grew more slowly: at first about half of all students were at public colleges, and by 2023 "
             f"{100 * T['public'][2023] / T['total'][2023]:.0f} per cent were. <bookmark mark='d'/> Enrolment peaked in 2010 "
             "and has drifted down since.",
             base=[ch.frame, hd, src], steps=[VGroup(L["all students"], Lb["all students"]), VGroup(L["public colleges"], Lb["public colleges"]),
                                              VGroup(L["private colleges"], Lb["private colleges"]), pk])

    def institutions(self):
        T = R["traffic"]
        ser = {"degree-granting institutions": ({float(y): v for y, v in T["inst"].items()}, COLLEGE),
               "public": ({float(y): v for y, v in T["inst_public"].items()}, STATE),
               "private": ({float(y): v for y, v in T["inst_private"].items()}, FAMILY)}
        ch = line_chart(ser, x=(1975, 2023), y=(0, 5000), xticks=[1975, 1985, 1995, 2005, 2015, 2023], yticks=[0, 1000, 2000, 3000, 4000, 5000],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f}", ylabel="institutions, including branch campuses",
                        width=8.2, height=4.0, center=(-1.4, -0.45))
        i = T["inst"]
        pk = max(i, key=i.get)
        m = marker(ch.ax, pk, i[pk], f"{pk - 1}-{str(pk)[2:]}: {i[pk]:,.0f}", OUT, side=UP)
        L, Lb = ch.lines, ch.labels
        src = source("NCES, Digest of Education Statistics 2023, Table 317.10", size=12)
        beat(self,
             f"<bookmark mark='a'/> The number of colleges rose for decades, <bookmark mark='b'/> to a peak of {i[pk]:,.0f} in "
             f"{pk - 1}-{str(pk)[2:]}, and has fallen by about {i[pk] - i[max(i)]:,.0f} since. <bookmark mark='c'/> Split "
             "them: public colleges barely changed in number. <bookmark mark='d'/> Almost the whole fall was private, as "
             "small private colleges, many of them for-profit, merged or closed.",
             base=[ch.frame, src], steps=[VGroup(L["degree-granting institutions"], Lb["degree-granting institutions"]), m,
                                         VGroup(L["public"], Lb["public"]), VGroup(L["private"], Lb["private"])])
