from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Making(VoiceoverScene):
    def construct(self):
        card(self, 3, "Making a model", "What does it take to make a model, and why does the bill keep growing?",
             "Chapter three. Making a model: what a token is, how a model learns, and what the learning costs.",
             lit=("make", "sold"))
        self.token()
        self.learn()
        self.compute()
        self.deepseek()
        self.people()
        self.lesson()

    def token(self):
        M = R["making"]
        parts = ["Tok", "ens", " are", " pieces", " of", " words", "."]
        cols = [LAB, LAB, CLOUD, APP, CHIP, POWER, RIVAL]
        chips = VGroup()
        for p_, c in zip(parts, cols):
            t = tx(p_.strip() or p_, 30, c, bold=True)
            box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.3, height=0.72, stroke_color=c, stroke_width=2,
                                   fill_color=c, fill_opacity=0.15)
            chips.add(VGroup(box, t.move_to(box)))
        chips.arrange(RIGHT, buff=0.12).move_to([0, 2.0, 0])
        cap = tx("one sentence, cut into seven tokens", 16, GREY_A).next_to(chips, DOWN, buff=0.2)
        bk = VGroup(*[draw.book(0.55, c, title=False) for c in (LAB, CLOUD, APP, CHIP, POWER)]).arrange(RIGHT, buff=0.06)
        bk.move_to([-3.6, -1.4, 0])
        c = stat_cards([(f"{M['words_per_m'] / 1e3:,.0f}k", "words in a million tokens, about", APP),
                        (f"{M['pages']:,}", "pages of a book, as OpenAI put it", LAB)], y=-1.4, size=40, span=7.0)
        c.shift(RIGHT * 2.6)
        meter = tx("sold by the million: tokens read in, tokens written out", 18, STOCK, bold=True).to_edge(DOWN, buff=0.55)
        tag = estimate_tag("an illustration: each model cuts text in its own way", size=12)
        src = source("OpenAI Help Center, 'What are tokens'; OpenAI, 18 July 2024", size=12)
        beat(self,
             "Everything in this business is counted in tokens, so start there. <bookmark mark='a'/> A token is a piece of "
             "text: a short word, or a part of a longer one, or a mark of punctuation. It is the unit a model reads and the "
             "unit it writes. <bookmark mark='b'/> In English a token is about three quarters of a word, so a million tokens "
             "come to about seven hundred and fifty thousand words: a shelf of novels. <bookmark mark='c'/> And that is how "
             "the labs sell their models, by the million tokens, read in and written out, the way a power company sells by "
             "the kilowatt-hour.",
             base=[tag, src], steps=[VGroup(chips, cap), VGroup(bk, c), meter])

    def learn(self):
        f = flow(["gather text: trillions of tokens", "pre-train: guess the next token", "fine-tune: people rank answers",
                  "test, then serve"], colors=[APP, CHIP, LAB, CLOUD], width=12.6, h=0.9, size=15, y=1.2)
        boards = VGroup(*[draw.gpu_board(1.1) for _ in range(4)]).arrange(RIGHT, buff=0.12).move_to([-1.6, -1.2, 0])
        net = draw.neural_net(2.2, (3, 5, 5, 3), LAB).move_to([3.4, -1.3, 0])
        note = tx("pre-training is the costly step: thousands of accelerators, for weeks or months", 16, GREY_B).to_edge(DOWN, buff=0.6)
        tag = estimate_tag("this film's sketch of the process", size=12)
        beat(self,
             "How is a model made? A model is a very large set of numbers, and making one means setting them. "
             "<bookmark mark='a'/> First, text: a lab gathers trillions of tokens, from the web, from books, from code. "
             "<bookmark mark='b'/> Then pre-training. The model reads the text and, at every point, tries to guess the next "
             "token. Each miss nudges its numbers a little, and after trillions of guesses it has learned grammar, facts and a "
             "good deal of reasoning. This is the costly step: thousands of accelerators, running together for weeks or "
             "months. <bookmark mark='c'/> Then people teach it to be useful, by writing good answers and ranking the model's "
             "own. <bookmark mark='d'/> And then it is tested and put to work, which is the next chapter.",
             base=[tag, note], steps=[f[0], VGroup(f[1], boards), VGroup(f[2], net), f[3]])

    def compute(self):
        M = R["making"]
        lg = lambda v: np.log10(v) - 18  # noqa: E731
        items = [("the Transformer, 2017", lg(M["tf_flops"]), RIVAL, "1"),
                 ("GPT-3, 2020", lg(M["g3_flops"]), CLOUD, f"{M['g3_flops'] / M['tf_flops']:,.0f} times"),
                 ("Llama 3, 405 billion numbers, 2024", lg(M["l3_flops"]), LAB, f"{M['since17'] / 1e6:.1f} million times")]
        bars = vbars(items, base_y=-2.3, height=4.0, width=1.7, gap=1.5, size=16, max_value=8.0)
        bars.move_to([-1.4, -0.3, 0])
        side = VGroup(tx("tokens read in training", 16, GREY_A),
                      tx(f"GPT-3: {M['g3_tokens'] / 1e9:.0f} billion", 18, CLOUD, bold=True),
                      tx(f"Llama 3: about {M['l3_tokens'] / 1e12:.0f} trillion", 18, LAB, bold=True)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([4.6, 0.6, 0])
        hd = tx("Computing used to train one model, against 2017's (log scale)", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Vaswani and others (2017), table 2; Brown and others (2020), table D.1; Llama Team (2024); Llama 3.1 model card", size=12)
        beat(self,
             "The bill has grown by orders of magnitude. <bookmark mark='a'/> In 2017 Google researchers trained the "
             "Transformer, the design almost every model now uses, on one machine with eight graphics chips, in three and a "
             "half days. <bookmark mark='b'/> In 2020 OpenAI's GPT-3 took about fourteen thousand times as much computing. "
             "<bookmark mark='c'/> In 2024 Meta's largest Llama 3 took more than a hundred times GPT-3's: more than one and a "
             "half million times the Transformer of seven years before. <bookmark mark='d'/> It read fifty times as many tokens. "
             "Each step up bought a model that could do things the last one could not, and so the next step was taken.",
             base=[hd, src], steps=[bars[0], bars[1], bars[2], side])

    def deepseek(self):
        M = R["making"]
        items = [("Llama 3.1, 405 billion numbers (2024)", M["l3_hours"] / 1e6, LAB, f"{M['l3_hours'] / 1e6:.1f} million"),
                 ("DeepSeek-V3, final run (2024)", M["v3_hours"] / 1e6, RIVAL, f"{M['v3_hours'] / 1e6:.1f} million")]
        rows = hbars(items, max_value=34, x0=0.4, top=1.3, row=1.4, length=5.6, size=17, bar_h=0.62)
        hd = tx("Hours of accelerator time to train one model", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        c = stat_cards([(f"${M['v3_cost'] / 1e6:.1f}m", "DeepSeek's final run, at $2 an accelerator-hour", RIVAL),
                        ("not counted", "the research, the failed runs, the staff, the chips themselves", LOSS)],
                       y=-1.7, size=34, span=10)
        src = source("Llama 3.1 model card; DeepSeek-AI, DeepSeek-V3 Technical Report (December 2024)", size=12)
        beat(self,
             "Hours of chip time tell the same story. <bookmark mark='a'/> Meta's largest Llama took about thirty-one "
             "million hours of Nvidia's H100s. <bookmark mark='b'/> At the end of that year, China's DeepSeek "
             "reported training a model that beat it on most of its tests, in under three million hours of Nvidia's H800s. <bookmark mark='c'/> At two dollars an hour, it said, that was five and a half million dollars. "
             "<bookmark mark='d'/> But read the footnote: the figure is the final run only. The research before it, the experiments "
             "that failed and the people who ran them are not in it. A lab's real bill is many runs, not "
             "one, and that is why its spending is counted in billions.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], c[0], c[1]])

    def people(self):
        M = R["making"]
        team = draw.crowd(12, 0.42, CHIP, cols=6).move_to([-4.6, 1.0, 0])
        many = draw.crowd(40, 0.22, APP, cols=10).move_to([-4.6, -1.7, 0])
        a = VGroup(tx(f"Nvidia: about {M['staff'] / 1e3:.0f},000 people", 20, CHIP, bold=True),
                   tx(f"{M['staff_rd'] / 1e3:.0f},000 of them in research and development", 16, GREY_A),
                   tx(f"about ${M['nv_per'] / 1e6:.0f} million of sales for each person", 16, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([1.6, 1.6, 0])
        b = VGroup(tx(f"a team of about {M['labelers']} contractors", 20, LAB, bold=True),
                   tx("wrote and ranked the answers that taught OpenAI's model in 2022", 16, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([1.6, 0.0, 0])
        c = VGroup(tx(f"Infosys, India: {M['infy_staff']:,} people", 20, APP, bold=True),
                   tx(f"about ${M['infy_per'] / 1e3:.0f} thousand of sales for each person", 16, GREY_A),
                   tx("'reduce demand for labor-based delivery models', its annual report warns", 16, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([1.6, -1.7, 0])
        for g in (a, b, c):
            g.align_to(a, LEFT)
        src = source("NVIDIA, Form 10-K for fiscal 2026; Ouyang and others (2022); Infosys, Form 20-F for fiscal 2026", size=12)
        beat(self,
             "And who does the work? <bookmark mark='a'/> Remarkably few people, at the centre. Nvidia employs about "
             "forty-two thousand, three quarters of them in research, and sells about five million dollars' worth of chips "
             "for each of them. <bookmark mark='b'/> "
             "Around them are people the accounts rarely show: the contractors who write and rank answers. OpenAI's 2022 "
             "paper on teaching a model to follow instructions used a team of about forty, and a small model they taught was "
             "preferred to one a hundred times larger. <bookmark mark='c'/> And at the edge are the people whose work AI may "
             "do. India's Infosys employs more than three hundred thousand people writing and running software for "
             "companies, and its annual report warns that AI may reduce demand for work priced by the number of people it takes.",
             base=[src], steps=[VGroup(team, a), b, VGroup(many, c)])

    def lesson(self):
        lines = [("a token is a piece of a word, and the unit of sale", APP),
                 ("pre-training is the costly step, and its bill grows a hundredfold in a few years", CHIP),
                 ("a published training cost is one run, not a lab's spending", RIVAL),
                 ("few people at the centre; many at the edges", LAB)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "Four things to carry forward. <bookmark mark='a'/> A token is a piece of a word, and it is what the industry "
             "sells. <bookmark mark='b'/> Making a model is mostly pre-training, and the computing it takes has grown a "
             "hundredfold every few years. <bookmark mark='c'/> A training cost that makes headlines is one run, not a lab's "
             "spending. <bookmark mark='d'/> And the work is done by few people at the centre, with many more at the edges.",
             base=[head("Making a model")], steps=list(g))
