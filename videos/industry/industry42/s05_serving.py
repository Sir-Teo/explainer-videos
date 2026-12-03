from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Serving(VoiceoverScene):
    def construct(self):
        card(self, 4, "Serving a model", "Once a model is made, what does each answer cost, and who is asking?",
             "Chapter four. Serving a model: the cost of every answer, and how fast the questions are growing.",
             lit=("sold", "make", "change"))
        self.two()
        self.day()
        self.per_token()
        self.night()
        self.demand()
        self.lesson()

    def two(self):
        big = Rectangle(width=2.2, height=3.4, stroke_width=0, fill_color=LOSS, fill_opacity=0.85).move_to([-4.2, -0.4, 0])
        big.grow = DOWN
        bl = VGroup(tx("training", 20, LOSS, bold=True), tx("paid once, before the first customer", 15, GREY_A)
                    ).arrange(DOWN, buff=0.06).next_to(big, UP, buff=0.15)
        small = VGroup(*[Rectangle(width=0.22, height=0.25 + 0.05 * k, stroke_width=0, fill_color=CLOUD, fill_opacity=0.85)
                         for k in range(24)]).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        small.move_to([2.2, -1.2, 0]).align_to(big, DOWN)
        sl = VGroup(tx("serving, or inference", 20, CLOUD, bold=True), tx("paid again for every question, every day", 15, GREY_A)
                    ).arrange(DOWN, buff=0.06).next_to(small, UP, buff=0.25)
        tag = estimate_tag("an illustration of the two kinds of cost", size=12)
        beat(self,
             "A finished model earns nothing until someone asks it something. <bookmark mark='a'/> Training was paid once, "
             "before the first customer arrived. <bookmark mark='b'/> Answering, which engineers call inference and the "
             "industry calls serving, is paid again with every question: every token read and every token written takes "
             "the chips' time. Training is a fixed cost; serving is a cost per token. And as people use a model more, the "
             "second grows while the first stays where it was.",
             base=[tag], steps=[VGroup(big, bl), VGroup(small, sl)])

    def day(self):
        S = R["serving"]
        racks = draw.rack_row(6, 1.4)
        racks.scale_to_fit_width(4.0).move_to([-4.3, 0.6, 0])
        rl = tx(f"on average {S['nodes']:.0f} machines of eight Nvidia H800s", 15, CHIP, bold=True).next_to(racks, DOWN, buff=0.2)
        c = stat_cards([(f"${S['cost'] / 1e3:.0f}k", "the day's chip time, at $2 an accelerator-hour", LOSS),
                        (f"{S['tin'] / 1e9:.0f}bn", "tokens read in", CLOUD),
                        (f"{S['tout'] / 1e9:.0f}bn", "tokens written out", LAB)], y=1.0, size=36, span=8.4)
        c.shift(RIGHT * 2.6)
        cache = VGroup(tx(f"{100 * S['cache'] / S['tin']:.0f}% of what it read had been read before,", 16, GREY_A),
                       tx("and was taken from a cache instead of being worked out again", 16, GREY_A)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.06).move_to([2.6, -1.4, 0])
        src = source("DeepSeek, 'DeepSeek-V3/R1 Inference System Overview', 1 March 2025 (noon 27 to noon 28 February, Beijing time)", size=12)
        beat(self,
             "Few companies publish what serving costs. One did. In March 2025 China's DeepSeek published a day of its own "
             "operations. <bookmark mark='a'/> Over twenty-four hours in February, an average of about two hundred and "
             "twenty-seven machines, each with eight Nvidia chips, answered everyone using its app, its website and its "
             "programming interface. <bookmark mark='b'/> Counting each chip at two dollars an hour, the day cost about "
             "eighty-seven thousand dollars. <bookmark mark='c'/> The machines read six hundred billion tokens <bookmark mark='d'/> "
             "and wrote about a hundred and seventy billion. <bookmark mark='e'/> And more than half of what they read was "
             "taken from a cache, a store of recent work, because the same long passages, such as the earlier turns of a "
             "conversation, come back again and again.",
             base=[src, racks, rl], steps=[c[0], c[1], c[2], cache])

    def per_token(self):
        S = R["serving"]
        items = [("cost of a million tokens, read or written", S["per_m"], CLOUD, f"${S['per_m']:.2f}"),
                 ("cost of a million, if writing bore it all", S["per_m_out"], LOSS, f"${S['per_m_out']:.2f}"),
                 ("R1's price for a million written", S["r1_out"], LAB, f"${S['r1_out']:.2f}")]
        rows = hbars(items, max_value=2.6, x0=1.2, top=1.4, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx("One day at DeepSeek: cost against price, US$ per million tokens", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"billed at R1's prices, the day would have brought in ${S['rev'] / 1e3:.0f}k: but the app and website were free",
                  16, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("DeepSeek, 1 March 2025; this film's division of its cost by its tokens", size=12)
        beat(self,
             "Divide one by the other. <bookmark mark='a'/> The chips' time came to about eleven cents for every million "
             "tokens. <bookmark mark='b'/> Even if all of it is charged to the tokens written, the slow part, it is about "
             "fifty cents. <bookmark mark='c'/> DeepSeek's price for its reasoning model was more than two dollars for a "
             "million written. <bookmark mark='d'/> Had every token been paid for at that price, the company said, the day "
             "would have brought in six times its cost. It was quick to add that its real revenue was far lower: the app and "
             "the website were free, its other model was cheaper, and prices were cut at night. Serving can be very "
             "profitable per token. The question is how many of the tokens anyone pays for.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], note])

    def night(self):
        S = R["serving"]
        sun, moon = draw.sun(0.45).move_to([-4.6, 1.9, 0]), draw.moon(0.4).move_to([-4.6, -0.9, 0])
        d1 = VGroup(tx("by day: every machine serving", 18, CLOUD, bold=True),
                    draw.rack_row(6, 0.9, lit=0.9)).arrange(DOWN, buff=0.15).move_to([-0.2, 1.9, 0])
        d2 = VGroup(tx("by night: fewer serving; the rest do research and training", 18, LAB, bold=True),
                    draw.rack_row(6, 0.9, lit=0.35)).arrange(DOWN, buff=0.15).move_to([0.6, -0.9, 0])
        c = stat_cards([(f"{S['train_days']:.0f} days", "of serving at February's pace cost as much as V3's final training run", STOCK)],
                       y=-2.9, size=30, span=7.0)
        c.shift(RIGHT * 2.6)
        src = source("DeepSeek, 1 March 2025; DeepSeek-V3 Technical Report; this film's division", size=12)
        beat(self,
             "The same chips do both jobs, and the split between them moves. <bookmark mark='a'/> In the daytime, DeepSeek "
             "said, every machine was answering questions. <bookmark mark='b'/> At night, when fewer people were asking, it "
             "took machines away from serving and gave them to research and training. <bookmark mark='c'/> And over a "
             "model's life, serving overtakes training. The final run that trained DeepSeek's model cost about as much as two "
             "months of serving it at February's pace. The more a model is used, the more of a lab's computing goes to "
             "answering, rather than learning.",
             base=[src, sun, moon], steps=[d1, d2, c[0]])

    def demand(self):
        S = R["serving"]
        pts = {k: v / 1e9 for k, v in S["tpm"].items()}
        ch = line_chart({"tokens a minute, billions": (pts, CLOUD)}, x=(2025.6, 2026.9), y=(0, 36),
                        xticks=[2025.75, 2026.0, 2026.25, 2026.5, 2026.75], yticks=[0, 10, 20, 30],
                        xfmt=lambda v: {2025.75: "Q3 2025", 2026.0: "Q4", 2026.25: "Q1 2026", 2026.5: "Q2", 2026.75: "Q3"}.get(round(v, 2), ""),
                        yfmt=lambda v: f"{v:.0f}bn", ylabel="tokens a minute through Google's programming interface",
                        width=7.6, height=4.0, center=(-1.8, -0.5))
        ph = VGroup(draw.phone(1.6), tx(f"the Gemini app: {S['app'] / 1e9:.0f} billion users", 17, APP, bold=True),
                    tx(f"{S['app_p'] / 1e6:.0f} million monthly a year before", 14, GREY_A)).arrange(DOWN, buff=0.12).move_to([4.9, 0.0, 0])
        src = source("Alphabet, Forms 8-K, exhibit 99.1, October 2025 to October 2026", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Who is asking? Alphabet, Google's parent, reports a count every quarter. <bookmark mark='a'/> "
             "Through its programming interface, the API, the way a business plugs a model into its own software, Google's "
             "models processed seven billion tokens a minute in the autumn of 2025, and nearly thirty-two billion a year "
             "later: more than four times as many, or about forty-six trillion a day. <bookmark mark='b'/> And there is a "
             "second way to sell: the app, sold by subscription or given away. Its Gemini app reached a billion users. The "
             "two channels are a choice every lab makes: sell tokens to other companies, who own the customer, or own the "
             "customer itself.",
             base=[ch.frame, src], steps=[VGroup(L["tokens a minute, billions"], Lb["tokens a minute, billions"]), ph])

    def lesson(self):
        lines = [("training is paid once; serving is paid per token", LOSS),
                 ("one published day: cents of chip time per million tokens", CLOUD),
                 ("the split between serving and training moves by the hour", LAB),
                 ("the tokens asked for grew fourfold in a year at Google", APP)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "What this chapter adds. <bookmark mark='a'/> Training is paid once, serving every time. <bookmark mark='b'/> In "
             "the one day a lab has published, the chips' time cost cents per million tokens, far below the price. "
             "<bookmark mark='c'/> The same machines move between serving and training as demand rises and falls. "
             "<bookmark mark='d'/> And demand is growing fast: Google's count of tokens asked for quadrupled in a year.",
             base=[head("Serving a model")], steps=list(g))
