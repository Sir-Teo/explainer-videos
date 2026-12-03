from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.prices()
        self.list_()

    def prices(self):
        p = R["prices"]
        ser = {"funeral expenses": ({float(y): v for y, v in p["funeral"].items()}, BURIAL),
               "all items": ({float(y): v for y, v in p["all"].items()}, OLD)}
        ch = line_chart(ser, x=(p["base"], p["last"]), y=(0, 400), xticks=[1987, 1995, 2005, 2015, 2025], yticks=[0, 100, 200, 300, 400],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel=f"index, {p['base']} = 100", width=8.2,
                        height=4.2, center=(-1.2, -0.4))
        hd = tx("Intermission: the price of a funeral", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("US Bureau of Labor Statistics, CPI-U: funeral expenses (CUUR0000SEGD02) and all items, annual averages", size=12)
        beat(self,
             "An intermission, for one picture: the price of a funeral. <bookmark mark='a'/> Since the Bureau of Labor "
             f"Statistics began pricing funeral expenses in {p['base']}, prices in general have nearly tripled. "
             "<bookmark mark='b'/> Funerals have risen almost fourfold. The gap is almost a point a year, for nearly "
             "forty years.",
             base=[hd, src, ch.frame], steps=[VGroup(ch.lines["all items"], ch.labels["all items"]),
                                              VGroup(ch.lines["funeral expenses"], ch.labels["funeral expenses"])])

    def list_(self):
        rows = [["item, priced separately", "required by"],
                ["the basic services of the funeral director and staff", "16 CFR 453.2"],
                ["transfer of the remains; embalming; other preparation", "16 CFR 453.2"],
                ["use of facilities and staff for a viewing or a ceremony", "16 CFR 453.2"],
                ["hearse; limousine; caskets; outer burial containers", "16 CFR 453.2"],
                ["direct cremation; immediate burial", "16 CFR 453.2"],
                ["prices given by telephone when asked", "16 CFR 453.2"]]
        t = ctable(rows, col_x=[-6.0, 2.6], top=2.0, row_h=0.62, size=16, colors=[WHITE, CHECK])
        src = source("FTC Funeral Rule, 16 CFR Part 453 (eCFR, current text)", size=12)
        beat(self,
             "<bookmark mark='a'/> Why do funeral prices rise faster? This report cannot say for certain. One candidate, "
             "not tested here: a funeral is mostly people's time and a building, and services made of time tend to grow "
             "dearer than goods, whose makers keep finding cheaper ways to make them. Economists call it Baumol's cost "
             "disease. Testing it would need a funeral home's costs over decades, which no public source gives. What the "
             "report can say is how prices are shown. The Federal Trade Commission's Funeral Rule, in its present form since 1994, requires a "
             "general price list, with each item priced on its own: <bookmark mark='b'/> the funeral "
             "director's basic services, the transfer, embalming, the viewing, the hearse, the caskets, and the simplest "
             "options, direct cremation and immediate burial. <bookmark mark='c'/> And prices must be given on the "
             "telephone to anyone who asks. Not, so far, on a website.",
             base=[src, t[0]], steps=[VGroup(t[1], t[2], t[3]), VGroup(t[4], t[5]), t[6]])
