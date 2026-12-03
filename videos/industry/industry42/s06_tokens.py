from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Tokens(VoiceoverScene):
    def construct(self):
        card(self, 5, "The price of a token", "How fast is AI getting cheaper, and for whom?",
             "Chapter five. The price of a token, from the labs' own announcements and price lists.", lit=("dollar", "change"))
        self.frontier()
        self.level()
        self.menu()
        self.output()
        self.lesson()

    def _chart(self, ser, label, col):
        pts = {k: {x: np.log10(v) for x, v in d.items()} for k, d in ser.items()}
        return line_chart({k: (v, col) for k, v in pts.items()}, x=(2023, 2027), y=(-1.5, 1.6),
                          xticks=[2023, 2024, 2025, 2026], yticks=[-1, 0, 1, np.log10(30)], xfmt=lambda v: f"{int(v)}",
                          yfmt=lambda v: f"${10 ** v:,.2f}" if v < 0 else f"${10 ** v:,.0f}", ylabel=label, width=8.6, height=4.3,
                          center=(-1.0, -0.45))

    def frontier(self):
        P = R["prices"]
        ch = self._chart({"the newest flagship model": P["frontier"]}, "price of a million input tokens, OpenAI (log scale)", LAB)
        pts = VGroup(marker(ch.ax, 2023.2, np.log10(P["gpt4_in"]), f"GPT-4, Mar 2023: ${P['gpt4_in']:.0f}", LAB, side=UP),
                     marker(ch.ax, 2023.85, np.log10(P["turbo_in"]), f"GPT-4 Turbo, Nov 2023: ${P['turbo_in']:.0f}", LAB, side=DOWN),
                     marker(ch.ax, 2026.9, np.log10(P["flag_in"]), f"flagship, Nov 2026: ${P['flag_in']:.0f}", LAB, side=UP))
        src = source("OpenAI, announcements of 1 March and 6 November 2023; API price list, 29 November 2026", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Start with the best model money can buy. <bookmark mark='a'/> In March 2023, OpenAI's GPT-4 cost "
             f"{P['gpt4_in']:.0f} dollars for a million tokens of input. <bookmark mark='b'/> By November that year its improved "
             f"version cost {P['turbo_in']:.0f}. <bookmark mark='c'/> Today OpenAI's flagship lists at {P['flag_in']:.0f} "
             "dollars. The price of the frontier has fallen, but by a factor of about four in three and a half years, not by "
             "orders of magnitude.",
             base=[ch.frame, src], steps=[pts[0], pts[1], VGroup(ch.lines["the newest flagship model"], ch.labels["the newest flagship model"], pts[2])])

    def level(self):
        P = R["prices"]
        ch = self._chart({"GPT-4-level ability, cheapest offer": P["gpt4level"]}, "price of a million input tokens, OpenAI (log scale)", CHIP)
        pts = VGroup(marker(ch.ax, 2023.2, np.log10(P["gpt4_in"]), f"GPT-4: ${P['gpt4_in']:.0f}", LAB, side=UP),
                     marker(ch.ax, 2024.55, np.log10(P["mini_in"]), f"GPT-4o mini, Jul 2024: ${P['mini_in']:.2f}", CHIP, side=DOWN),
                     marker(ch.ax, 2026.9, np.log10(P["luna_in"]), f"cheapest model, Nov 2026: ${P['luna_in']:.2f}", CHIP, side=UP))
        src = source("OpenAI, announcements of 6 November 2023 and 18 July 2024; API price list, 29 November 2026", size=12)
        beat(self,
             "Now hold the ability fixed instead. <bookmark mark='a'/> GPT-4's level, at "
             f"{P['gpt4_in']:.0f} dollars in 2023. <bookmark mark='b'/> In July 2024 OpenAI released a small model that, it said, "
             f"outperformed GPT-4 on users' chat preferences, at {100 * P['mini_in']:.0f} cents. <bookmark mark='c'/> Its "
             f"cheapest model today costs {100 * P['luna_in']:.0f} cents: hundreds of times cheaper. Yesterday's frontier "
             "becomes a commodity, sold near the cost of serving it, while the frontier itself keeps its price.",
             base=[ch.frame, src], steps=[pts[0], VGroup(ch.lines["GPT-4-level ability, cheapest offer"],
                                                          ch.labels["GPT-4-level ability, cheapest offer"], pts[1]), pts[2]])

    def menu(self):
        P = R["prices"]
        rows = [["model, November 2026", "input", "output"],
                ["OpenAI's flagship", f"${P['flag_in']:.2f}", f"${P['flag_out']:.2f}"],
                ["Anthropic's Claude Opus 5.5", f"${P['opus_in']:.2f}", f"${5 * P['opus_in']:.2f}"],
                ["Anthropic's Claude Opus 4 (older, still listed)", f"${P['opus4_in']:.2f}", f"${5 * P['opus4_in']:.2f}"],
                ["DeepSeek-V4-Pro, peak hours", f"${P['ds_in']:.2f}", f"${P['ds_out']:.2f}"],
                ["Anthropic's Claude Haiku 5.5", f"${P['haiku_in']:.2f}", f"${5 * P['haiku_in']:.2f}"]]
        cols = [None, [LAB, GREY_A, GREY_A], [LAB, GREY_A, GREY_A], [RIVAL, GREY_A, GREY_A], [LOSS, GREY_A, GREY_A], [CHIP, GREY_A, GREY_A]]
        t = table(rows, col_x=[-6.0, 1.4, 3.8], top=1.9, row_h=0.72, size=18, colors=cols)
        hd = tx("The price list: dollars per million tokens", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Price lists of OpenAI, Anthropic and DeepSeek, retrieved 29 November 2026", size=12)
        beat(self,
             "Here is today's menu. <bookmark mark='a'/> The two leading American labs charge a few dollars for a million "
             "tokens in, and five times that for a million out, for their top models. <bookmark mark='b'/> An older "
             "Anthropic model, Claude Opus 4, still lists at nearly four times the newest Opus. <bookmark mark='c'/> Prices "
             "are set at launch, and an old model keeps its old price for the customers who built on it. "
             "<bookmark mark='d'/> China's DeepSeek charges a little over a dollar at peak hours, and half that at night, "
             "when demand is low. <bookmark mark='e'/> And the small, fast models cost pennies.",
             base=[hd, src, t[0]], steps=[t[1], t[2], t[3], t[4], t[5]])

    def output(self):
        P = R["prices"]
        items = [("reading a million tokens (input)", P["flag_in"], CLOUD, f"${P['flag_in']:.0f}"),
                 ("writing a million tokens (output)", P["flag_out"], LAB, f"${P['flag_out']:.0f}")]
        rows = hbars(items, max_value=45, x0=0.6, top=0.9, row=1.3, length=5.0, size=17, bar_h=0.62)
        hd = tx("OpenAI's flagship: why writing costs five times reading", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx("reading is done in parallel; writing is done one token at a time", 18, GREY_B).to_edge(DOWN, buff=1.1)
        src = source("OpenAI, API price list, 29 November 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Reading a million tokens costs {P['flag_in']:.0f} dollars; <bookmark mark='b'/> writing "
             f"them costs {P['flag_out']:.0f}. <bookmark mark='c'/> The difference is the machine's time, as the last chapter "
             "showed: a model reads a whole prompt at once, but writes its answer one token at a time, each needing a pass "
             "through the whole network. And a model that reasons before it answers writes many tokens nobody reads, all of "
             "them billed.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def lesson(self):
        lines = [("the frontier's price falls slowly", LAB),
                 ("yesterday's frontier becomes a commodity within a year or two", CHIP),
                 ("cheap rivals, some from China, set the floor", RIVAL),
                 ("writing costs more than reading: the meter runs on output", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "The pattern, then. <bookmark mark='a'/> The price of the frontier falls slowly. <bookmark mark='b'/> "
             "Yesterday's frontier becomes a commodity within a year or two. <bookmark mark='c'/> Cheap rivals set the floor. "
             "<bookmark mark='d'/> And the meter runs mostly on what the model writes.",
             base=[head("The price of a token"), tag], steps=list(g))
