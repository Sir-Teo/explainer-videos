from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.bookshop()
        self.profit()
        self.today()
        self.race()
        self.title()

    def bookshop(self):
        shed = draw.warehouse(3.4, docks=5, trucks=2).move_to([-3.6, -0.4, 0])
        racks = draw.rack_row(4, 1.5, lit=0.3).move_to([3.4, -0.2, 0])
        q = quote(["'a simple web services interface for storing and retrieving data from anywhere on the web'",
                   "'a scalable up and down virtual computing environment'"],
                  "Amazon.com, Form 10-K for 2006, describing S3 and EC2", size=18).move_to([0, 2.3, 0])
        src = source("Amazon.com, Form 10-K for 2006", size=12)
        beat(self,
             "In 2006 an online bookshop that had grown into a general store told its shareholders about two odd new "
             "products. <bookmark mark='a'/> It had built warehouses, and it had built computers to run its website; like the "
             "warehouses, a shop's computers have to be big enough for its busiest week. <bookmark mark='b'/> Now it would rent "
             "computers out to anyone. One service stored anyone's files, as its annual report put it, 'from anywhere on the web'. The other "
             "rented 'a scalable up and down virtual computing environment': a computer by the hour, switched on and off "
             "over the internet.",
             base=[src], steps=[VGroup(shed, racks), q])

    def profit(self):
        H = R["hook"]
        aws15, op15, seg15 = H["aws"][2015], H["awsop"][2015], H["seg15"]
        items = [("AWS", op15, AWS, bn(op15, 2)), ("all of Amazon's other segments", seg15 - op15, STOCK, bn(seg15 - op15, 2))]
        rows = hbars(items, max_value=3.2, x0=0.4, top=0.9, row=1.1, length=5.6, size=18, bar_h=0.6)
        hd = tx("Amazon's segment operating income, 2015", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"AWS: {100 * aws15 / H['amzn15']:.0f}% of Amazon's sales; {100 * op15 / seg15:.0f}% of its segment profit", 19, AWS,
                  bold=True).to_edge(DOWN, buff=1.0)
        src = source("Amazon.com, Form 10-K for 2015", size=12)
        beat(self,
             "For years nobody outside knew whether it made money. Amazon reported the business, Amazon Web Services, as a "
             f"segment of its own from 2015. That year AWS sold {aws15:.1f} billion dollars of computing, "
             f"{100 * aws15 / H['amzn15']:.0f} per cent of Amazon's sales. <bookmark mark='a'/> Its operating income was {op15:.2f} billion. <bookmark mark='b'/> "
             f"Every other part of Amazon put together made {seg15 - op15:.2f} billion. <bookmark mark='c'/> The sideline "
             f"made {100 * op15 / seg15:.0f} per cent of the segments' profit.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def today(self):
        H = R["hook"]
        c = stat_cards([(bn(H["aws"][2025], 0), f"AWS sales, 2025; operating income {bn(H['awsop'][2025], 0)}", AWS),
                        (f"{100 * H['awsop'][2025] / H['op25']:.0f}%", "of all of Amazon's operating income", STOCK),
                        (bn(H["cloud25"], 0), "Google Cloud's revenue, 2025", GCP),
                        (bn(H["ms_cloud"], 0), "Microsoft Cloud, fiscal 2026, Azure up 41%", AZURE)], y=0.4, size=34, span=12.6)
        src = source("Amazon.com and Alphabet, Forms 10-K for 2025; Microsoft, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Ten years on, AWS sold {H['aws'][2025]:.0f} billion dollars of computing in 2025 and kept "
             f"{H['awsop'][2025]:.0f} billion as operating income: {100 * H['awsop'][2025] / H['aws'][2025]:.0f} cents of every dollar. "
             f"<bookmark mark='b'/> That was {100 * H['awsop'][2025] / H['op25']:.0f} per cent of all of Amazon's operating "
             f"income, from a business that is {100 * H['aws'][2025] / H['amzn25']:.0f} per cent of its sales. <bookmark mark='c'/> Google sold "
             f"{H['cloud25']:.0f} billion of cloud computing and software. <bookmark mark='d'/> And Microsoft's cloud, which counts "
             f"its office software too, took in {H['ms_cloud']:.0f} billion, with its rented computing, Azure, growing 41 per cent.",
             base=[src], steps=list(c))

    def race(self):
        T = R["capex"]["total"]
        items = [(str(y), T[y], STOCK if y < 2025 else LOSS, f"${T[y]:.0f}bn") for y in range(2015, 2026)]
        bars = vbars(items, base_y=-2.6, height=4.2, width=0.62, gap=0.28, size=14, max_value=400)
        hd = tx("Capital spending of Amazon, Microsoft, Alphabet, Meta and Oracle, by fiscal year", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Forms 10-K via SEC company facts (purchases of property and equipment; fiscal years as each company keeps them)", size=12)
        beat(self,
             "And they keep building. <bookmark mark='a'/> In 2015, Amazon, Microsoft, Alphabet, Meta and Oracle together "
             f"spent {T[2015]:.0f} billion dollars on buildings and equipment, most of it computers and the halls to put them in. "
             f"<bookmark mark='b'/> By 2020 it was {T[2020]:.0f} billion. <bookmark mark='c'/> In their latest full years, "
             f"{T[2025]:.0f} billion, {T[2025] / T[2015]:.0f} times as much as a decade before. Not all of it is for renting "
             "out: Meta builds for its own apps. But all of it is a bet that computing, bought by the hour, keeps paying.",
             base=[hd, src], steps=[VGroup(*bars[:1]), VGroup(*bars[1:6]), VGroup(*bars[6:])])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part thirty-seven: cloud and data centres. How did renting out computers become "
                            "one of the most profitable businesses ever built, and what does it run on?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
