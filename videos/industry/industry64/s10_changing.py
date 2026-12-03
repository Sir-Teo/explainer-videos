from __future__ import annotations

from dataclasses import replace

from explainer.industry.works import report as W
from videos.industry.industry64.common import *  # noqa: F403


class Changing(VoiceoverScene):
    def construct(self):
        card(self, 8, "What is changing", "Will more deaths mean more revenue?",
             "Chapter eight. What is changing. Will more deaths mean more revenue?", lit=("unit", "make", "money", "who", "state"))
        self.cremation()
        self.mix_()
        self.race()
        self.past()
        self.answer()
        self.lesson_()

    def cremation(self):
        c = stat_cards([(f"{get('sci64.cremation'):.1f}%", "SCI's comparable cremation rate, 2025 (+0.5 points)", CREM),
                        (f"{get('csv64.cremation'):.1f}%", "Carriage's, 2025 (59.9% in 2024)", CREM)], y=1.0, size=40, span=9.0)
        pics = VGroup(draw.casket(2.2), draw.urn(1.1)).arrange(RIGHT, buff=1.4, aligned_edge=DOWN).move_to([0, -1.8, 0])
        src = source("SCI and Carriage Services, Forms 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> The biggest change is the one already met: cremation. At SCI, "
             f"{get('sci64.cremation'):.1f} per cent of funerals in 2025 were cremations, half a point more than the year "
             "before. <bookmark mark='b'/> At Carriage, a little lower, and up almost a point. The trade "
             "associations publish national rates for their members; the public filings show the same direction.",
             base=[src, pics], steps=list(c))

    def mix_(self):
        h = R["home"]["model"]
        pts = {float(s): 1000 * W.home(replace(h, cremation=s / 100))["per_call"] for s in range(40, 91, 5)}
        ser = {"revenue per funeral": (pts, BURIAL)}
        ch = line_chart(ser, x=(40, 90), y=(4000, 7000), xticks=[40, 50, 60, 70, 80, 90], yticks=[4000, 5000, 6000, 7000],
                        xfmt=lambda v: f"{int(v)}%", yfmt=lambda v: f"${v / 1000:.0f}k", ylabel="the model's revenue per funeral",
                        xlabel="share of funerals that are cremations", width=8.2, height=4.0, center=(-0.8, -0.4))
        now = 100 * h.cremation
        mk = marker(ch.ax, now, 1000 * R["home"]["year"]["per_call"], f"today: ${1000 * R['home']['year']['per_call']:,.0f}", NEW,
                    side=UP)
        tag = estimate_tag("the Works' model funeral home", size=12)
        beat(self,
             "<bookmark mark='a'/> Why it matters: in the model, every point of cremation share takes about "
             f"{-R['home']['mix']:.0f} dollars from the average funeral, <bookmark mark='b'/> from about "
             f"{round(1000 * R['home']['year']['per_call'], -1):,.0f} dollars today. To keep revenue flat, the home needs "
             "almost one per cent more funerals for each point.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["revenue per funeral"], ch.labels["revenue per funeral"]), mk])

    def race(self):
        Dd = R["deaths"]
        drag = 0.5 * R["home"]["volume"]
        h, y = R["home"]["model"], R["home"]["year"]
        more = h.calls * Dd["growth"] / 100
        gain = more * y["per_call"]
        cut = -0.5 * R["home"]["mix"]
        loss = cut * (h.calls + more) / 1000
        items = [("deaths, projected 2024-40", Dd["growth"], OLD, f"{Dd['growth']:+.1f}% a year"),
                 ("cremation, +0.5 points a year", -drag, DEAD, f"{-drag:+.1f}% a year"),
                 ("revenue, at today's prices", Dd["growth"] - drag, LIVE, f"{Dd['growth'] - drag:+.1f}% a year")]
        rows = hbars(items, max_value=1.6, x0=0.6, top=1.2, row=1.0, length=4.6, size=18, bar_h=0.55)
        hd = tx("The race: more deaths against cheaper funerals", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("our arithmetic: Census projection (2023) and the Works' model", size=12)
        beat(self,
             "<bookmark mark='a'/> So the industry's future is a race. Deaths are projected to grow about "
             f"{Dd['growth']:.1f} per cent a year to 2040. <bookmark mark='b'/> If cremation keeps rising half a point a "
             f"year, as it did at SCI in 2025, it takes about {drag:.1f} per cent a year from revenue. <bookmark mark='c'/> "
             f"Net: about {Dd['growth'] - drag:.1f} per cent a year more revenue at today's prices. The deaths win, but "
             "not by much. Make it concrete with the model home. Next year's extra deaths bring it about "
             f"{more:.0f} more funerals, worth some {gain:.0f} thousand dollars. Half a point more cremation takes about "
             f"{cut:.0f} dollars from every funeral it does, some {loss:.0f} thousand in all. What is left is about "
             f"{gain - loss:.0f} thousand dollars more, on a revenue of over a million: growth, but the kind a single bad "
             "year can erase.",
             base=[hd, tag, rows.axis], steps=list(rows))

    def past(self):
        rv = R["revenue"]
        pts = -rv["per_death_rate"] / (-100 * R["home"]["mix"] / (1000 * R["home"]["year"]["per_call"]))
        lines = [(f"2012-19: revenue per death fell {-rv['per_death_rate']:.1f}% a year, at constant funeral prices", DEAD),
                 (f"the model explains that with cremation rising {pts:.1f} points a year", CREM),
                 ("or with simpler funerals of each kind", OLD),
                 ("the public sources cannot tell the two apart", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> But be careful: the past was worse than this. From 2012 to 2019, revenue per death "
                   f"fell {-rv['per_death_rate']:.1f} per cent a year once funeral prices are taken out. "
                   f"<bookmark mark='b'/> The model would need cremation to rise about {pts:.1f} points a year to explain "
                   "that, <bookmark mark='c'/> or families choosing simpler funerals of each kind: fewer viewings, "
                   "cheaper caskets. <bookmark mark='d'/> With public data alone, this report cannot tell the two apart. "
                   "That is a limit to state, not to hide.",
                   lines, "our reading")

    def answer(self):
        q = quote(["'effectively responding to increasing cremation trends by selling complementary",
                   "services and merchandise' ... 'exercising pricing leverage related to our atneed revenue'"],
                  "SCI, Form 10-K for 2025, on its strategy", size=18).move_to([0, 0.6, 0])
        b = VGroup(tx("sell more with each cremation", 19, CREM, bold=True),
                   tx("raise prices where families buy at need", 19, BURIAL, bold=True),
                   tx(f"sell ahead: ${get('sci64.backlog'):.1f}bn already sold", 19, NEW, bold=True)).arrange(DOWN, aligned_edge=LEFT,
                                                                                                          buff=0.3).move_to([0, -1.9, 0])
        beat(self,
             "<bookmark mark='a'/> The largest operator's answer is in its filing: sell more around each cremation, a "
             "memorial service, an urn, a niche; and use its pricing power when families buy at need, in the days after a "
             "death. <bookmark mark='b'/> Add the preneed backlog, which grew by a billion dollars in 2025, and the plan "
             "is clear: more of each funeral sold, "
             "and sold earlier.",
             base=[], steps=[q, b])

    def lesson_(self):
        Dd = R["deaths"]
        drag = 0.5 * R["home"]["volume"]
        lesson(self, "What is changing",
               [(f"cremation: {get('sci64.cremation'):.0f}% at SCI, rising", CREM),
                (f"one point of cremation share: about ${-R['home']['mix']:.0f} a funeral", DEAD),
                (f"deaths {Dd['growth']:+.1f}% a year against cremation's {-drag:+.1f}%", LIVE),
                ("the past fell faster than the model explains", OLD)],
               f"The change, in four lines. <bookmark mark='a'/> Cremation, at {get('sci64.cremation'):.0f} per cent and rising, is the change. "
               f"<bookmark mark='b'/> Each point costs about {-R['home']['mix']:.0f} dollars a funeral. "
               f"<bookmark mark='c'/> Projected deaths should outrun it, by about {Dd['growth'] - drag:.1f} per cent a year. "
               "<bookmark mark='d'/> But revenue per death fell faster in the last decade than cremation alone explains, "
               "and that is the number to watch.")
