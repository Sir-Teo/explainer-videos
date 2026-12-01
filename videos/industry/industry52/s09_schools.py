from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Schools(VoiceoverScene):
    def construct(self):
        card(self, 7, "Schools, apps and tutors", "Where else does education money go, and what can technology and governments do to it?",
             "Chapter seven. Schools, apps and tutors: the public schools, the learning apps, and a market abolished overnight.",
             lit=("make", "change"))
        self.schools()
        self.apps()
        self.chegg()
        self.china()
        self.lesson()

    def schools(self):
        S = R["schools"]
        sch = draw.schoolhouse(2.6).move_to([-4.0, 0.4, 0])
        c = stat_cards([(bn(S["k12_total"], 0), f"public schools' spending, {S['k12_year'] - 1}-{str(S['k12_year'])[2:]}", STATE),
                        (f"{S['k12_enrol']:.1f}m", "pupils", STUDENT),
                        (usd(S["per_pupil"]), "current spending per pupil", COLLEGE)], y=0.4, size=34, span=8.8).shift(RIGHT * 1.8)
        note = tx(f"{100 * S['k12_instr'] / S['k12_current']:.0f}% of current spending is instruction", 18, GREY_A).move_to([1.8, -1.6, 0])
        src = source("NCES, Digest of Education Statistics, Tables 236.10 (2023) and 203.10 (2024); this series' ratio", size=12)
        beat(self,
             f"<bookmark mark='a'/> The largest part of the industry is not a market at all. America's public schools spent "
             f"{S['k12_total']:.0f} billion dollars in {S['k12_year'] - 1}-{str(S['k12_year'])[2:]}, <bookmark mark='b'/> on "
             f"{S['k12_enrol']:.0f} million pupils, <bookmark mark='c'/> about {S['per_pupil']:,.0f} dollars each a year in running "
             f"costs, <bookmark mark='d'/> {100 * S['k12_instr'] / S['k12_current']:.0f} per cent of it on teaching. Around them "
             "are markets for textbooks, tests, buses and software.",
             base=[src, sch], steps=list(c) + [note])

    def apps(self):
        S = R["schools"]
        d = {float(y): v for y, v in S["duol"].items()}
        ch = line_chart({"Duolingo's revenue": (d, IN)}, x=(2020, 2025), y=(0, 1.2), xticks=[2020, 2021, 2022, 2023, 2024, 2025],
                        yticks=[0, 0.4, 0.8, 1.2], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.1f}bn", ylabel="US$ billion",
                        width=6.4, height=3.6, center=(-2.8, -0.6))
        L, Lb = ch.lines, ch.labels
        c = VGroup(tx(f"{S['dau']} million daily users, 2025 ({S['dau24']} million in 2024)", 16, IN, bold=True),
                   tx(f"{S['subs']} million paying subscribers", 16, IN, bold=True),
                   tx(f"Coursera: about {S['learners']} million learners", 16, STUDENT, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.9, -1.2, 0])
        src = source("SEC company facts; Duolingo and Coursera, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Learning apps sell to individuals. Duolingo's revenue went from {S['duol'][2020]:.2f} billion dollars "
             f"in 2020 to {S['duol'][2025]:.2f} billion in 2025. <bookmark mark='b'/> It had {S['dau']} million daily users and "
             f"{S['subs']} million paying subscribers. Coursera served about {S['learners']} million learners, but has yet to make a "
             "steady profit.",
             base=[ch.frame, src], steps=[VGroup(L["Duolingo's revenue"], Lb["Duolingo's revenue"]), c])

    def chegg(self):
        S = R["schools"]
        d = {float(y): v for y, v in S["chegg"].items()}
        ch = line_chart({"Chegg's revenue": (d, OUT)}, x=(2020, 2025), y=(0, 1.0), xticks=[2020, 2021, 2022, 2023, 2024, 2025],
                        yticks=[0, 0.25, 0.5, 0.75, 1.0], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.2f}bn", ylabel="US$ billion",
                        width=6.4, height=3.6, center=(-2.8, -0.6))
        L, Lb = ch.lines, ch.labels
        q = quote(["'Google's AI Overviews search experience,", "and continued increase in adoption of free and paid", "generative AI services by students, have created ...",
                   "a reduction in traffic to our website and", "customers subscribing to our services'"], "Chegg, Form 10-K for 2025", size=15, width=6.0
                  ).move_to([3.4, 0.4, 0])
        src = source("SEC company facts; Chegg, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Technology also destroys. Chegg sold homework help to students: {S['chegg'][2021]:.2f} billion dollars "
             f"of revenue in 2021, {S['chegg'][2025]:.2f} billion in 2025. <bookmark mark='b'/> Its own explanation: Google's AI answers "
             "and students using generative AI took its traffic and its subscribers.",
             base=[ch.frame, src], steps=[VGroup(L["Chegg's revenue"], Lb["Chegg's revenue"]), q])

    def china(self):
        S = R["schools"]
        e = {float(y): v for y, v in S["edu"].items()}
        t = {float(y): v for y, v in S["tal"].items()}
        ch = line_chart({"New Oriental": (e, FAMILY), "TAL Education": (t, COLLEGE)}, x=(2018, 2026), y=(0, 6), xticks=[2018, 2020, 2022, 2024, 2026],
                        yticks=[0, 2, 4, 6], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, fiscal years",
                        width=6.6, height=3.6, center=(-2.6, -0.6))
        L, Lb = ch.lines, ch.labels
        c = VGroup(tx("24 July 2021: China bans for-profit tutoring", 16, OUT, bold=True),
                   tx("in school subjects for children in compulsory education", 16, OUT),
                   tx(f"New Oriental's staff: {S['emp21']:,} (May 2021) to {S['emp22']:,} (May 2022)", 16, WHITE, bold=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.7, -1.6, 0])
        for m in c:
            fit(m, 6.2)
        src = source("SEC company facts (Forms 20-F); New Oriental, Form 20-F for the year to May 2022", size=12)
        beat(self,
             "<bookmark mark='a'/> And governments can abolish a market. On 24 July 2021 China's leadership barred companies from "
             "for-profit tutoring in school subjects for children in compulsory education. New Oriental shut that "
             f"business by the end of the year; its staff fell from {S['emp21']:,} to {S['emp22']:,}. <bookmark mark='b'/> Its revenue "
             f"fell from {S['edu'][2021]:.1f} billion dollars to {S['edu'][2022]:.1f} billion, then rebuilt on other courses to "
             f"{S['edu'][2026]:.1f} billion.",
             base=[ch.frame, src], steps=[VGroup(L["New Oriental"], Lb["New Oriental"], L["TAL Education"], Lb["TAL Education"]), c])

    def lesson(self):
        lines = [("most education is public schools, paid by taxes", STATE),
                 ("apps can reach tens of millions at almost no cost per user", IN),
                 ("AI can take a business's customers in two years", OUT),
                 ("and a government can close a market overnight", FAMILY)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> most education is public schools, paid by taxes. <bookmark mark='b'/> Apps can reach tens of "
             "millions at almost no cost per user. <bookmark mark='c'/> Artificial intelligence can take a business's customers in "
             "two years, <bookmark mark='d'/> and a government can close a market overnight.",
             base=[head("Schools, apps and tutors"), tag], steps=list(g))
