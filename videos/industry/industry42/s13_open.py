from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Open(VoiceoverScene):
    def construct(self):
        card(self, 11, "Open weights", "Why would a company give away a model that cost millions to make?",
             "Chapter eleven. Open weights: models given away, and why the givers do it.", lit=("moat", "dollar"))
        self.what()
        self.who()
        self.meta()
        self.distil()
        self.floor()
        self.lesson()

    def what(self):
        lock = RoundedRectangle(corner_radius=0.15, width=3.4, height=2.6, stroke_color=LAB, stroke_width=3).move_to([-3.6, 0.5, 0])
        n1 = draw.neural_net(2.4, (3, 4, 4, 2), LAB).move_to(lock)
        l1 = VGroup(tx("closed", 22, LAB, bold=True), tx("used only through the maker's app or API,", 15, GREY_A),
                    tx("and paid for by the token", 15, GREY_A)).arrange(DOWN, buff=0.06).next_to(lock, DOWN, buff=0.2)
        n2 = draw.neural_net(2.4, (3, 4, 4, 2), CHIP).move_to([3.6, 1.3, 0])
        copies = VGroup(draw.laptop(1.0), draw.server_rack(1.1), draw.laptop(1.0)).arrange(RIGHT, buff=0.5).move_to([3.6, -0.6, 0])
        arrows = VGroup(*[Arrow(n2.get_bottom(), c.get_top(), buff=0.1, color=CHIP, stroke_width=2.5) for c in copies])
        l2 = VGroup(tx("open weights", 22, CHIP, bold=True), tx("downloaded, run and changed by anyone,", 15, GREY_A),
                    tx("on their own machines, within its licence", 15, GREY_A)).arrange(DOWN, buff=0.06).next_to(copies, DOWN, buff=0.2)
        beat(self,
             "A model, remember, is a very large set of numbers. The industry calls them weights. <bookmark mark='a'/> A "
             "closed model's weights never leave its maker: you reach it through the maker's app or its programming "
             "interface, and pay by the token. <bookmark mark='b'/> An open-weight model's numbers are published. Anyone may "
             "download them, run the model on their own machines, and change it, within the terms of its licence. Once "
             "published, they cannot be taken back.",
             base=[], steps=[VGroup(lock, n1, l1), VGroup(n2, copies, arrows, l2)])

    def who(self):
        O = R["open"]
        spec = [("July 2024", "Meta's Llama 3.1", LAB, ("free to use, unless you have", f"{O['mau'] / 1e6:.0f} million users a month")),
                ("January 2025", "DeepSeek-R1", RIVAL, ("MIT licence: 'distill and", "commercialize freely'")),
                ("August 2025", "OpenAI's gpt-oss", CLOUD, ("Apache 2.0: its first open", "language model since GPT-2"))]
        cards = VGroup()
        for date, name, col, lines in spec:
            panel = RoundedRectangle(corner_radius=0.15, width=3.9, height=4.7, stroke_color=col, stroke_width=2.5,
                                     fill_color=PANEL, fill_opacity=1)
            d = tx(date, 20, col, bold=True).move_to(panel.get_top() + DOWN * 0.45)
            net = draw.neural_net(2.2, (3, 4, 4, 2), col).next_to(d, DOWN, buff=0.3)
            dl = VGroup(Arrow(UP * 0.3, DOWN * 0.3, color=col, stroke_width=4, buff=0), draw.laptop(0.8)).arrange(RIGHT, buff=0.2)
            dl.next_to(net, DOWN, buff=0.15)
            nm = tx(name, 19, WHITE, bold=True).next_to(dl, DOWN, buff=0.2)
            lic = VGroup(*[tx(t, 15, GREY_A) for t in lines]).arrange(DOWN, buff=0.05).next_to(nm, DOWN, buff=0.12)
            cards.add(VGroup(panel, d, net, dl, nm, lic))
        cards.arrange(RIGHT, buff=0.35).move_to([0, -0.2, 0])
        hd = tx("Given away: three open-weight releases", 22, WHITE, bold=True).to_edge(UP, buff=0.55)
        src = source("Meta, Llama 3.1 licence; DeepSeek, release note of 20 January 2025; OpenAI, 'Introducing gpt-oss', 5 August 2025", size=12)
        beat(self,
             "And some of the best models are open. <bookmark mark='a'/> Meta published its Llama models free to use, "
             f"except for the very largest companies: one with more than {O['mau'] / 1e6:.0f} million users a month must ask "
             "Meta for a licence. <bookmark mark='b'/> In January 2025 DeepSeek released its reasoning model, which it said "
             "was on a par with OpenAI's, under a licence that lets anyone use it, change it and sell it. <bookmark mark='c'/> And that "
             "August even OpenAI published two open-weight models, the larger able to run on a single accelerator.",
             base=[hd, src], steps=list(cards))

    def meta(self):
        O = R["open"]
        pg = pictogram(round(100 * O["share"]), total=100, cols=20, cell=0.26, color=LAB).move_to([-3.4, 0.0, 0])
        pl = tx(f"advertising: {100 * O['share']:.0f} of every 100 dollars Meta took in, 2025", 17, LAB, bold=True).next_to(pg, DOWN, buff=0.25)
        q = quote(["'We have a history of open-sourcing in AI, including releasing our Llama foundation models...'",
                   "'...and expect to continue training a combination of open and closed models going forward.'"],
                  "Meta Platforms, Form 10-K for 2025", size=16, width=6.2).move_to([3.4, 0.6, 0])
        note = tx("Meta's product is advertising; models are an input", 18, STOCK, bold=True).move_to([3.4, -1.6, 0])
        src = source("Meta Platforms, Form 10-K for 2025", size=12)
        beat(self,
             "Why give it away? Start with Meta. <bookmark mark='a'/> Almost all of its money, ninety-eight dollars in every "
             "hundred last year, came from advertising. <bookmark mark='b'/> It uses models inside its own apps, to rank what "
             "people see and to serve its advertisers. <bookmark mark='c'/> The economist's explanation: for Meta, a free model costs "
             "little in lost sales. It makes cheap the thing its "
             "business needs, and makes it harder for a rival to charge a toll on it. Economists call this commoditizing a "
             "complement. Meta's annual report also says it will keep some models closed: openness is a strategy, not a "
             "creed.",
             base=[src], steps=[VGroup(pg, pl), q, note])

    def distil(self):
        big = draw.neural_net(3.0, (4, 6, 6, 3), RIVAL).move_to([-4.2, 0.6, 0])
        bl = tx("DeepSeek-R1: the teacher", 17, RIVAL, bold=True).next_to(big, DOWN, buff=0.2)
        smalls = VGroup(*[draw.neural_net(1.0, (2, 3, 3, 2), c) for c in (CLOUD, CLOUD, CLOUD, CLOUD, LAB, LAB)]
                        ).arrange_in_grid(rows=2, cols=3, buff=0.35).move_to([3.4, 0.6, 0])
        arr = Arrow(big.get_right(), smalls.get_left(), buff=0.3, color=STOCK, stroke_width=4)
        al = tx("its answers, used as lessons", 15, STOCK).next_to(arr, UP, buff=0.08)
        sl = VGroup(tx("six small students", 17, CLOUD, bold=True),
                    tx("built on Alibaba's open Qwen and Meta's open Llama", 15, GREY_A)).arrange(DOWN, buff=0.06).next_to(smalls, DOWN, buff=0.2)
        note = tx("one open model becomes the raw material of the next", 18, GREY_B).to_edge(DOWN, buff=0.7)
        src = source("DeepSeek-R1 model card and release note, January 2025", size=12)
        beat(self,
             "Open models also breed. <bookmark mark='a'/> When DeepSeek released its reasoning model, <bookmark mark='b'/> it "
             "also used the model's answers to teach smaller models, a technique called distillation: a small student "
             "learns from a large teacher's work rather than from raw text. <bookmark mark='c'/> It published six such "
             "students, built on Alibaba's open Qwen models and Meta's open Llama. <bookmark mark='d'/> Each open release "
             "becomes raw material for the next, made by someone else.",
             base=[src], steps=[VGroup(big, bl), VGroup(arr, al), VGroup(smalls, sl), note])

    def floor(self):
        P = R["prices"]
        S = R["serving"]
        items = [("a closed flagship: OpenAI's, written tokens", P["flag_out"], LAB, f"${P['flag_out']:.0f}"),
                 ("an open model, as its maker sold it: DeepSeek-R1, 2025", S["r1_out"], RIVAL, f"${S['r1_out']:.2f}"),
                 ("serving it yourself: chips' time, DeepSeek's day", S["per_m_out"], CHIP, f"${S['per_m_out']:.2f}")]
        rows = hbars(items, max_value=44, x0=1.4, top=1.2, row=1.15, length=4.6, size=16, bar_h=0.6)
        hd = tx("A million written tokens: the closed price, the open price, the floor", 21, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("OpenAI, price list, 29 November 2026; DeepSeek, 1 March 2025 (R1's price then, and its day of serving)", size=12)
        beat(self,
             "Here is why this matters to the labs that do not give their models away. <bookmark mark='a'/> A closed "
             "flagship can charge forty dollars for a million written tokens, because nothing else does quite what it does. "
             "<bookmark mark='b'/> DeepSeek sold its open reasoning model for about two dollars, <bookmark mark='c'/> because anyone with chips "
             "can serve the same model, and the price falls towards the cost of the chips' time. That is the cheap rival of "
             "chapter one. An open model does not have to be the best; it has to be good enough, and free to copy.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("open weights: the model's numbers, published for anyone to run", CHIP),
                 ("Meta gives models away because it sells advertising", LAB),
                 ("China's labs publish to spread their models, and others build on them", RIVAL),
                 ("an open model sets a floor near the cost of serving", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "So the open models are not charity. <bookmark mark='a'/> Their makers publish the numbers <bookmark mark='b'/> "
             "because they sell something else, as Meta sells advertising, <bookmark mark='c'/> or because a model that "
             "everyone builds on spreads its maker's name and standards. <bookmark mark='d'/> And for everyone else, they "
             "put a floor under the price of a token, close to the cost of serving it.",
             base=[head("Open weights")], steps=list(g))
