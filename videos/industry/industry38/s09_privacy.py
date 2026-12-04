from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Privacy(VoiceoverScene):
    def construct(self):
        card(self, 7, "Privacy and targeting", "What is knowing who is looking worth, and who loses when the knowing stops?",
             "Chapter seven. Privacy and targeting. The feed's advantage is knowing who is looking. Phones, browsers and "
             "governments have started to take some of that knowledge away.", lit=("change", "moat"))
        self.match()
        self.works()
        self.split()
        self.apple()
        self.lesson()

    def _diagram(self, pairs, col, title, x):
        ads_ = VGroup(*[RoundedRectangle(corner_radius=0.06, width=1.1, height=0.42, stroke_width=0, fill_color=c, fill_opacity=0.85)
                        for c in (AMZN, META, GOOG, PROFIT)]).arrange(DOWN, buff=0.3).move_to([x - 1.6, -0.3, 0])
        al = VGroup(*[tx(t, 12, "#10141C", bold=True).move_to(a) for t, a in zip(("trainers", "prams", "flights", "guitars"), ads_)])
        ppl = VGroup(*[draw.person(0.5, c) for c in (GOOG, AMZN, PROFIT, META)]).arrange(DOWN, buff=0.22).move_to([x + 1.4, -0.3, 0])
        pl = VGroup(*[tx(t, 11, GREY_A).next_to(p, RIGHT, buff=0.1) for t, p in zip(("traveller", "runner", "musician", "new parent"), ppl)])
        ln = VGroup(*[Line(ads_[i].get_right(), ppl[j].get_left(), color=col, stroke_width=2.5) for i, j in pairs])
        hd = tx(title, 18, col, bold=True).move_to([x, 1.9, 0])
        return VGroup(hd, ads_, al, ppl, pl, ln)

    def match(self):
        a = self._diagram(((0, 1), (1, 3), (2, 0), (3, 2)), PROFIT, "with targeting", -3.4)
        b = self._diagram(((0, 0), (1, 1), (2, 2), (3, 3)), LOSS, "without", 3.2)
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Four ads and four viewers. <bookmark mark='a'/> With targeting, each ad finds the person it is worth most to: the "
             "trainers to the runner, the prams to the new parent. <bookmark mark='b'/> Without it, the ads land wherever they "
             "land, and most of them on someone who does not care.",
             base=[tag], steps=[a, b])

    def works(self):
        P = R["privacy"]
        items = [("value to advertisers, with targeting", 1000 * P["on"]["value"], PROFIT, f"${1000 * P['on']['value']:.0f}"),
                 ("value to advertisers, without", 1000 * P["off"]["value"], LOSS, f"${1000 * P['off']['value']:.0f}"),
                 ("the publisher's revenue, with targeting", 1000 * P["on"]["revenue"], META, f"${1000 * P['on']['revenue']:.0f}"),
                 ("the publisher's revenue, without", 1000 * P["off"]["revenue"], META, f"${1000 * P['off']['revenue']:.0f}")]
        rows = hbars(items, max_value=230, x0=0.6, top=1.6, row=0.95, length=4.8, size=16, bar_h=0.55)
        hd = tx("Per 1,000 pages with three slots, in the Works", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works: without targeting, every advertiser bids what an average viewer is worth to it", size=12)
        beat(self,
             "Run the Works' auctions both ways. <bookmark mark='a'/> With targeting, a thousand pages create "
             f"{1000 * P['on']['value']:.0f} dollars of value for the advertisers who win them. <bookmark mark='b'/> Without it, "
             f"{1000 * P['off']['value']:.0f}: {100 * abs(P['value']):.0f} per cent less, because the ads reach the wrong people. "
             f"<bookmark mark='c'/> The publisher's revenue was {1000 * P['on']['revenue']:.0f} dollars <bookmark mark='d'/> and "
             f"falls only {100 * abs(P['rev']):.0f} per cent, to {1000 * P['off']['revenue']:.0f}.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def split(self):
        P = R["privacy"]
        c = stat_cards([(f"${1000 * P['adv_on']:.0f}", "advertisers' gain per 1,000 pages, with targeting", PROFIT),
                        (f"${1000 * P['adv_off']:.0f}", "without", LOSS)], y=0.4, size=44, span=10)
        note = tx("in the Works, targeting's value goes mostly to the advertisers who use it", 18, GREY_B).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "So who gains from targeting? <bookmark mark='a'/> In the Works, advertisers keep "
             f"{1000 * P['adv_on']:.0f} dollars of value per thousand pages after paying for them, <bookmark mark='b'/> and only "
             f"{1000 * P['adv_off']:.0f} without targeting: their gain halves. <bookmark mark='c'/> The platform loses less at "
             "first. But advertisers who gain less will, in time, spend less, and that is what the platforms told their "
             "shareholders happened.",
             base=[tag], steps=[c[0], c[1], note])

    def apple(self):
        q = quote(["'in 2021, Apple made certain changes to its products and data use policies in connection with changes",
                   "to its iOS operating system that reduce our and other iOS developers' ability to target and measure",
                   "advertising, which has negatively impacted, and we expect will continue to negatively impact,",
                   "the size of the budgets marketers are willing to commit to us and other advertising platforms'"],
                  "Meta Platforms, Form 10-K for 2025", size=18).move_to([0, 1.2, 0])
        ph = draw.phone(1.8).move_to([0, -1.9, 0])
        src = source("Meta Platforms, Form 10-K for 2025", size=12)
        beat(self,
             "In 2021 Apple changed the iPhone's rules on tracking people across other companies' apps and websites. "
             "<bookmark mark='a'/> Meta still lists the change among its risks: it cut its "
             "ability both to target ads and to measure whether they worked, <bookmark mark='b'/> and so the budgets "
             "advertisers were willing to commit. Measurement, as the last chapter showed, is what budgets follow.",
             base=[src], steps=[q, ph])

    def lesson(self):
        lines = [("targeting sorts ads to the people they are worth most to", PROFIT),
                 ("taking it away destroys value, mostly the advertisers'", LOSS),
                 ("and weakens the measurement that justifies the spending", STOCK),
                 ("those with their own logged-in users lose least", META)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three effects, and one winner. <bookmark mark='a'/> Targeting sorts ads to the people they are worth most to. <bookmark mark='b'/> Taking it "
             "away destroys value, mostly the advertisers'. <bookmark mark='c'/> It also weakens the measurement that justifies "
             "the spending. <bookmark mark='d'/> And the companies likely to lose least are those whose "
             "users log in and buy on their own sites: Google, Meta and, above all, Amazon, which is the next chapter.",
             base=[head("Privacy: what changes"), tag], steps=list(g))
