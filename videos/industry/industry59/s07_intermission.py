from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.table_()
        self.read()
        self.firsts()

    def table_(self):
        S = R["space"]
        rows = [["company", "country", "first try", "last try", "reached orbit"]]
        for d in S["new"]:
            rows.append([d["name"], d["country"], str(d["first"]), str(d["last"]), str(d["successes"])])
        t = ctable(rows, col_x=[-5.6, -2.4, -0.4, 1.4, 3.3], top=3.0, row_h=0.29, size=12, colors=[WHITE, GREY_A, NEW, GREY_A, LIVE])
        stopped = {d["name"] for d in S["stopped"]}
        for i, d in enumerate(S["new"], start=1):
            if d["name"] in stopped:
                for cell in t[i]:
                    cell.set_color(DEAD)
            if d["successes"] == 0:
                t[i][4].set_color(DEAD)
        hd = tx("Intermission: new companies that have tried to reach orbit since 2006", 20, WHITE, bold=True).to_edge(UP, buff=0.15)
        src = source(f"GCAT (CC BY 4.0), orbital attempts to 30 November {S['last']}; red: no attempt since {S['last'] - 2}; this series' list", size=12)
        beat(self,
             "An intermission, with the newborns of one industry. <bookmark mark='a'/> These are the new companies that have "
             f"tried to put a rocket into orbit since 2006, from SpaceX to Skyroot, {len(S['new'])} of them, from America, "
             "China, Japan, Korea, Australia, Germany and India. <bookmark mark='b'/> In red, the ones that have not tried "
             f"since {S['last'] - 2}. The rush is on; the shakeout has begun.",
             base=[hd, src, t[0]], steps=[VGroup(*t[1:]), VGroup()])

    def read(self):
        S = R["space"]
        ok = [d for d in S["new"] if d["successes"] > 0]
        none = [d for d in S["new"] if d["successes"] == 0]
        lines = [(f"{len(S['new'])} new companies have tried; {len(ok)} have reached orbit at least once", NEW),
                 (f"{len(none)} have never reached orbit", DEAD),
                 (f"{len(S['stopped'])} have made no attempt in the last two years", DEAD),
                 (f"one, SpaceX, has reached orbit {S['new'][0]['successes']} times", SPX)]
        lines_beat(self,
                   "<bookmark mark='a'/> Most of them have reached orbit at least once. "
                   f"<bookmark mark='b'/> But {len(none)} never have, <bookmark mark='c'/> and {len(S['stopped'])} have not tried "
                   "for two years or more: the first of the shakeout. <bookmark mark='d'/> And one has reached orbit "
                   f"{S['new'][0]['successes']} times"
                   + (", more than all the others together." if S['new'][0]['successes'] > sum(d['successes'] for d in S['new'][1:])
                      else "."),
                   lines, "GCAT; this series' counts")

    def firsts(self):
        S = R["space"]
        n = {d["name"]: d for d in S["new"]}
        rows = [["company", "first try", "first success", "last try"]]
        for nm in ("SpaceX", "Rocket Lab", "LandSpace", "Astra", "Virgin Orbit", "Firefly"):
            d = n[nm]
            rows.append([nm, str(d["first"]), str(d["first_ok"]), str(d["last"])])
        t = ctable(rows, col_x=[-4.6, -1.6, 0.6, 3.0], top=1.8, row_h=0.62, size=18, colors=[WHITE, NEW, LIVE, GREY_A])
        for i, nm in enumerate(("SpaceX", "Rocket Lab", "LandSpace", "Astra", "Virgin Orbit", "Firefly"), start=1):
            if n[nm] in S["stopped"]:
                t[i][3].set_color(DEAD)
        src = source("GCAT (CC BY 4.0): first orbital attempt and first success by organization", size=12)
        beat(self,
             f"<bookmark mark='a'/> Reaching orbit is not the same as surviving. SpaceX first tried in {n['SpaceX']['first']} "
             f"and first succeeded in {n['SpaceX']['first_ok']}; Rocket Lab within a year of its first try. "
             f"<bookmark mark='b'/> Astra and Virgin Orbit both reached orbit in {n['Astra']['first_ok']}, and both stopped "
             "launching within two years. The test of a newborn is not whether its product works once, but whether it can sell "
             "it, again and again, at a price that keeps it alive.",
             base=[t[0], src], steps=[VGroup(t[1], t[2], t[3]), VGroup(t[4], t[5], t[6])])
