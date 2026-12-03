from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Stores(VoiceoverScene):
    def construct(self):
        card(self, 6, "Stores, rental shops and landlines", "What happens to the places a dying product was sold from?",
             "Chapter six. Stores, rental shops and landlines. When a product dies, so do the places that sold it.",
             lit=("dollar", "change"))
        self.sears()
        self.department()
        self.blockbuster()
        self.landlines()
        self.lesson_()

    def sears(self):
        c = stat_cards([(f"{get('shld60.stores07'):,.0f}", "Sears and Kmart stores in the United States, February 2008", CORE),
                        (f"{get('shld60.stores17'):,.0f}", "February 2018", DEAD),
                        (f"{int(get('shld60.ch11'))}", "Sears Holdings files for chapter 11, 15 October", DEAD)],
                       y=0.6, size=36, span=12.4)
        src = source("Sears Holdings, Forms 10-K for the years to February 2008 and February 2018; Form 8-K of 15 October 2018", size=12)
        beat(self,
             "<bookmark mark='a'/> In February 2008 Sears Holdings, the company that owned both Sears and Kmart, ran "
             f"{get('shld60.stores07'):,.0f} stores in the United States. <bookmark mark='b'/> Ten years later it ran fewer "
             "than a third as many. <bookmark mark='c'/> In October 2018 it filed for bankruptcy. It had shrunk store by "
             "store, until what was left could no longer carry its debts.",
             base=[src], steps=list(c))

    def department(self):
        St = R["stores"]
        ser = {"Macy's": ({float(y): v for y, v in St["macy"].items()}, CORE),
               "Kohl's": ({float(y): v for y, v in St["kss"].items()}, NEW),
               "J.C. Penney": ({float(y): v for y, v in St["jcp"].items()}, OLD),
               "Sears Holdings": ({float(y): v for y, v in St["shld"].items()}, DEAD)}
        ch = line_chart(ser, x=(2009, 2025), y=(0, 50), xticks=[2009, 2013, 2017, 2021, 2025], yticks=[0, 10, 20, 30, 40, 50],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue by fiscal year, $bn",
                        width=8.2, height=4.2, center=(-1.0, -0.4), nudge={"Kohl's": -0.1, "J.C. Penney": -0.2})
        src = source("SEC company facts (Forms 10-K); fiscal years end around 1 February of the next year", size=12)
        beat(self,
             "<bookmark mark='a'/> Sears Holdings' revenue fell by almost two-thirds before it failed. J.C. Penney's fell "
             f"by about two-fifths before its own bankruptcy, in May {int(get('jcp60.ch11'))}. <bookmark mark='b'/> Macy's "
             "and Kohl's held their sales roughly level in dollars, which is a fall once prices are counted. The squeezed "
             "middle does not all die. Some of it shrinks, and carries on.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["Sears Holdings"], ch.labels["Sears Holdings"], ch.lines["J.C. Penney"],
                                                 ch.labels["J.C. Penney"]),
                                          VGroup(ch.lines["Macy's"], ch.labels["Macy's"], ch.lines["Kohl's"], ch.labels["Kohl's"])])

    def blockbuster(self):
        items = [("stores, end of 2004", get("bb60.stores04"), NEW, f"{get('bb60.stores04'):,.0f}"),
                 ("stores, January 2010", get("bb60.stores09"), DEAD, f"{get('bb60.stores09'):,.0f}")]
        rows = hbars(items, max_value=10000, x0=0.4, top=1.3, row=1.0, length=5.0, size=19, bar_h=0.55)
        c = stat_cards([(bn(get("bb60.rev04"), 2), "revenue, 2004", NEW), (bn(get("bb60.rev09"), 2), "revenue, 2009", DEAD)],
                       y=-1.6, size=30, span=7.0)
        tape = draw.vhs(1.3).move_to([-4.8, 1.0, 0])
        hd = tx("Blockbuster", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Blockbuster Inc., Forms 10-K for 2004 and 2009", size=12)
        beat(self,
             f"<bookmark mark='a'/> Blockbuster rented films from about {get('bb60.stores04'):,.0f} stores at the end of 2004, "
             f"and took {get('bb60.rev04'):.0f} billion dollars that year. <bookmark mark='b'/> Five years later it had lost "
             "a third of its revenue and was losing money. Rivals mailed films to people's homes, then streamed them, and "
             "put rental machines in supermarkets, and the shop lost its customers one at a time. Blockbuster filed for "
             "bankruptcy on the twenty-third of September 2010. Chapter ten scores the warning it gave first.",
             base=[hd, src, tape, rows.axis], steps=[VGroup(rows[0], c[0]), VGroup(rows[1], c[1])])

    def landlines(self):
        items = [("lived with only mobile phones, late 2022", get("cdc60.wless22"), CORE, f"{get('cdc60.wless22'):.1f}%"),
                 ("lived with only mobile phones, late 2024", get("cdc60.wless24"), CORE, f"{get('cdc60.wless24'):.1f}%"),
                 ("had a landline at home, late 2022", get("cdc60.land22"), OLD, f"{get('cdc60.land22'):.1f}%"),
                 ("had a landline at home, late 2024", get("cdc60.land24"), DEAD, f"{get('cdc60.land24'):.1f}%")]
        rows = hbars(items, max_value=100, x0=1.0, top=1.6, row=0.85, length=5.0, size=17, bar_h=0.5)
        phone = draw.desk_phone(1.4).move_to([-5.2, 2.2, 0])
        hd = tx("American adults", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("NCHS, National Health Interview Survey early release on wireless substitution, July-December 2024, Table 1", size=12)
        beat(self,
             "<bookmark mark='a'/> And the wire. By the second half of 2024, almost four American adults in five lived in "
             "homes with only mobile phones. <bookmark mark='b'/> Only about one in five still lived with a landline at "
             "all, down from more than a quarter two years before. The government's health survey keeps count because "
             "people without landlines were once hard to reach by telephone survey: a dying product can break the tools "
             "that measure everything else.",
             base=[hd, src, phone, rows.axis], steps=[VGroup(rows[0], rows[1]), VGroup(rows[2], rows[3])])

    def lesson_(self):
        lesson(self, "Stores, rental shops and landlines",
               [(f"Sears and Kmart: {get('shld60.stores07'):,.0f} stores to {get('shld60.stores17'):,.0f}, then bankruptcy", DEAD),
                ("the squeezed middle shrinks into its best locations", CORE),
                ("Blockbuster said so in its annual report six months before it failed", NEW),
                (f"only {get('cdc60.land24'):.0f}% of American adults still have a landline at home", OLD)],
               "<bookmark mark='a'/> When a product dies, the shops that sold it go too: Sears and Kmart lost more than "
               "two-thirds of their stores, then went bankrupt. "
               "<bookmark mark='b'/> The survivors shrink into their best locations. <bookmark mark='c'/> Blockbuster warned "
               "its investors six months before it failed. <bookmark mark='d'/> And only about a fifth of American adults "
               "still have a landline at home.")
