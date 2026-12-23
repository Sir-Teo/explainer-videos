from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ26.common import *  # noqa: F403


class Cures(VoiceoverScene):
    def construct(self):
        card(self, 5, r"Suspension and deposit insurance", r"How do you remove the bad equilibrium?",
             "Chapter five. Suspension and deposit insurance.", lit={1933: r"the FDIC", 1983: r"Diamond and Dybvig"},
             scale=("nation",), horizon=("a year",))
        self.suspend()
        self.insure()
        self.history()

    def suspend(self):
        r = load("run")
        tag = island_tag(corner=DR, font_size=16)
        with self.voiceover(
            "Diamond and Dybvig also showed how to remove the bad equilibrium. <bookmark mark='a'/> The first cure "
            "is to suspend convertibility: announce that once a quarter of the depositors have withdrawn, the share "
            "who are truly impatient, the bank will pay nothing more until the loans come due. "
            "<bookmark mark='b'/> Then a patient depositor who waits "
            f"is sure of {r['c2_guaranteed']:.2f}, more than the {r['run_pays']:.2f} that running brings. "
            "<bookmark mark='c'/> So nobody runs, and the suspension never has to be used. "
            "<bookmark mark='d'/> But it works only if the bank knows how many people genuinely need their money. "
            "If that number is uncertain, suspending can lock out people who need cash, which is what happened in "
            "the American panics of the nineteenth century."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(D.bank_building(3.6), r"cure 1: suspend payments", E.ACCENT),
                B.Panel(B.row(*[person(2.0, color=RUN) for _ in range(1)], D.rating_stamp("STOP", 3.0, HOLD), *[person(2.0, color=STAY) for _ in range(3)], buff=0.45), r"pay the first quarter, then stop", HOLD),
                B.Panel(B.bars([(r["run_pays"], f"{r['run_pays']:.2f}", r"run", RUN), (r["c2_guaranteed"], f"{r['c2_guaranteed']:.2f}", r"wait", STAY)], width=1.6, buff=2.0), r"waiting is now the better deal", STAY),
                B.Panel(B.row(D.bank_building(2.6, color=STAY), B.many(lambda k: person(1.2, color=STAY), 8, 4, 0.3), buff=1.2), r"so nobody runs, and it is never used", STAY),
                B.Panel(B.row(person(2.4, color=RUN), D.rating_stamp("CLOSED", 3.4, RUN), D.hospital(2.6), buff=0.8), r"unless someone truly needs the money", HOLD),
            ], tag=tag)
        self.clear_scene()

    def insure(self):
        with self.voiceover(
            "The second cure is deposit insurance. <bookmark mark='a'/> The government promises every insured "
            "depositor full payment, whatever happens to the bank. <bookmark mark='b'/> Then no depositor has any "
            "reason to run, so the bank is never run. <bookmark mark='c'/> And here is the remarkable part: in the "
            "model, insurance against runs is never paid out, so it costs nothing. The promise alone removes the bad "
            "equilibrium. <bookmark mark='d'/> As long as people believe it, which requires a government that could "
            "raise the money if it ever had to."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(D.umbrella(3.6, color=CB), r"cure 2: deposit insurance", E.ACCENT),
                B.Panel(B.then(D.capitol(3.0), B.coins(5, 2.2), person(2.2, color=DEPOSIT)), r"you are paid whatever happens", CB),
                B.Panel(B.row(D.bank_building(2.8, color=STAY), B.many(lambda k: person(1.2, color=STAY), 8, 4, 0.3), buff=1.2), r"no reason to run, so no run", STAY),
                B.Panel(B.say_(r"\$0", STAY, 210), r"in the model, the promise costs nothing", STAY),
                B.Panel(B.row(D.capitol(3.2), B.many(lambda k: B.coins(4, 1.3), 6, 3, 0.25)), r"as long as people believe it", HOLD),
            ])
        self.clear_scene()

    def history(self):
        s = load("suspensions")
        ax = plane([1920.5, 1941.5], [0, 4200], center=LEFT * 1.8 + DOWN * 0.3, x_length=8.4, y_length=4.8,
                   xticks=[1922, 1926, 1930, 1934, 1938], yticks=[0, 1000, 2000, 3000, 4000],
                   ylabel=r"US commercial banks suspended, \ a year", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: commas(v), font_size=16)
        bars = VGroup()
        for y, v in zip(s["years"], s["annual"]):
            lo, hi = ax.ax.c2p(y, 0), ax.ax.c2p(y, max(v, 8))
            bars.add(Rectangle(width=0.32, height=hi[1] - lo[1], fill_color=RUN if y < 1934 else CB,
                               fill_opacity=0.8, stroke_width=0).move_to((lo + hi) / 2))
        side = VGroup(
            label(rf"1930--1933: \ {commas(s['sum_30_33'])} banks", font_size=21, color=RUN),
            label(rf"1933: \ {commas(s['y1933'])}", font_size=21, color=RUN),
            flush(r"1 January 1934: \\ federal deposit insurance begins", font_size=20, color=CB),
            label(rf"1934: \ {s['y1934']}", font_size=24, color=CB),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.35)
        tag = data_tag(r"Federal Reserve, \ \emph{Banking and Monetary Statistics}: \ suspensions of incorporated "
                       r"commercial banks, \ via FRED", corner=DR, font_size=12)
        with self.voiceover(
            "The cure has been tried. Here are American commercial banks suspended each year from 1921 to 1941. "
            f"<bookmark mark='a'/> From 1930 to 1933, about {s['sum_30_33']:,} banks failed or closed their doors. "
            f"<bookmark mark='b'/> In 1933 alone, {s['y1933']:,}. <bookmark mark='c'/> Federal deposit insurance "
            "began on the first of January 1934. <bookmark mark='d'/> That year, "
            f"{s['y1934']} banks were suspended. Other things changed in 1933 too, from the banking holiday to the "
            "end of the gold standard, but bank runs largely disappeared from America for the next seventy years."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.05),
                      run_time=2.5)
            for mk, r_ in zip("abcd", side):
                vo.wait_until(mk)
                self.play(FadeIn(r_))
        self.clear_scene()
