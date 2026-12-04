from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Did Google end the third-party cookie, and will search keep growing as AI answers questions?",
             "Chapter ten. Called it? A company's own promise about the web's tracking, scored against what it did; and our call "
             "on the business that chatbots were supposed to kill.", lit=("change",))
        self.plan()
        self.after()
        self.ours()
        self.watch()

    def plan(self):
        q = quote(["'we plan to phase out support for third-party cookies in Chrome.",
                   "Our intention is to do this within two years.'"],
                  "Justin Schuh, director of Chrome engineering, Google, Chromium Blog, 14 January 2020", size=22).move_to([0, 1.0, 0])
        note = tx("third-party cookies: files that let ad firms recognise a browser across different websites", 17, GREY_B).move_to([0, -1.2, 0])
        src = source("Chromium Blog, 'Building a more private web', 14 January 2020", size=12)
        beat(self,
             "First, a company's own words. <bookmark mark='a'/> In January 2020 Google announced that its Chrome browser "
             "would stop supporting third-party cookies within two years. <bookmark mark='b'/> These are the small files that let advertising firms recognise the same browser as it "
             "moves from site to site: the plumbing of targeting on the open web.",
             base=[src], steps=[q, note])

    def after(self):
        rows = [["when", "what Google said"],
                ["January 2020", "phase out third-party cookies 'within two years'"],
                ["April 2025", "'maintain our current approach' of user choice; no new prompt"],
                ["October 2025", "retire most Privacy Sandbox technologies, 'in light of their low levels of adoption'"]]
        cols = [None, [GREY_A, STOCK], [GREY_A, LOSS], [GREY_A, LOSS]]
        t = table(rows, col_x=[-5.8, -2.8], top=1.6, row_h=0.9, size=18, colors=cols)
        verdict = tx("scored: nearly seven years on, Chrome still supports third-party cookies", 20, LOSS, bold=True).to_edge(DOWN, buff=0.8)
        src = source("Google: Chromium Blog (14 January 2020); Privacy Sandbox announcements (22 April and 17 October 2025)", size=12)
        beat(self,
             "<bookmark mark='a'/> The deadline slipped, again and again; in Google's own words, publishers, developers, "
             "regulators and the ads industry held 'divergent perspectives' on the change. <bookmark mark='b'/> In April "
             "2025 Google said it would keep its current approach and leave the choice to users. <bookmark mark='c'/> In "
             "October 2025 it retired most of the replacement technologies, citing low adoption. <bookmark mark='d'/> Nearly "
             "seven years after the promise, Chrome still supports third-party cookies. The plumbing "
             "of the open web's advertising proved harder to replace than to condemn.",
             base=[src, t[0]], steps=[t[1], t[2], t[3], verdict])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, GOOG, bold=True),
                       tx(f"Alphabet's Google Search & other revenue for 2027 will be at least ${C['target']:.0f} billion.", 22, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 22, GOOG, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([0, 1.7, 0])
        why = bullets([f"for: {bn(R['search']['rev'][2025], 1)} in 2025, up {100 * C['g25']:.0f}%; up {100 * C['g_ytd']:.0f}% in the first nine months of 2026",
                       f"2026 should come to about {bn(C['est26'], 0)}, so 2027 needs about {100 * C['need']:.0f}% more",
                       f"against: growth slowed to {100 * C['g_q3']:.0f}% in the third quarter; AI answers may take searches and clicks"],
                      size=17).move_to([0, -0.8, 0])
        rule = tx(f"scored on Alphabet's Form 10-K for 2027: Google Search & other revenues as reported; true if ${C['target']:.0f}bn or more",
                  15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py; the 2026 estimate is this series' arithmetic", size=12)
        beat(self,
             f"Our own forecast is about the business the chatbots were meant to kill. <bookmark mark='a'/> Google's search "
             f"revenue, we think, will reach at least {C['target']:.0f} billion dollars in 2027; we put the chance at "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> It grew {100 * C['g25']:.0f} per cent last year and "
             "faster in the first nine months of this one, which puts this year near "
             f"{C['est26']:.0f} billion; 2027 then needs about {100 * C['need']:.0f} per cent. Against it: growth slowed to "
             f"{100 * C['g_q3']:.0f} per cent in the latest quarter, and answers written by AI may take some of the searches "
             "and clicks the business is built on. <bookmark mark='c'/> The answer will be in Alphabet's annual report for that year.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("search: paid clicks and cost per click, as AI answers spread", 18, GOOG),
                   tx("measurement: who can prove an ad worked, inside their own walls", 18, STOCK),
                   tx("the courts: remedies for the ad-technology monopoly", 18, LOSS)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> Search: whether paid clicks and their price keep rising as AI answers "
             "spread. <bookmark mark='b'/> Measurement: whose data can prove an ad worked, which decides where budgets go. "
             "<bookmark mark='c'/> And the courts: what remedy follows the finding that Google monopolized the open web's "
             "advertising technology.",
             base=[tag], steps=[g[:2], g[2], g[3]])
