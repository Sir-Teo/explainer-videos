from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403

OFFSET = {"Electronic Arts": UP, "Take-Two": DOWN, "Roblox": DOWN, "Logitech": UP, "GameStop": LEFT, "Playtika": UP, "Unity": DOWN,
          "Corsair": DOWN}
FLOOR = -0.45


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who makes games, who sells them, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: the platforms, the publishers, the tools and the shops.",
             lit=("moat", "change"))
        self.scatter()
        self.platforms()
        self.dollars()
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([0.0, 1.05], [FLOOR - 0.02, 0.3], x_length=10.0, y_length=4.9,
                           xticks=[lx(1), lx(2), lx(5), lx(10)], yticks=[-0.4, -0.2, 0, 0.2],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="operating income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.06 + 0.03 * np.sqrt(c["rev"])
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=min(r, 0.3), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["publisher", "platform", "mobile", "tools", "retail", "hardware"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Games: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(0.0, 0), pa.ax.c2p(1.05, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K via SEC company facts (fiscal years as each company keeps them)", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        steps = [groups[k] for k in order if k in groups]
        beat(self,
             "The listed side of the industry in one picture. <bookmark mark='a'/> The publishers: Electronic Arts kept a median "
             f"{pc('Electronic Arts'):.0f} cents of each dollar over five years; Take-Two, at {pc('Take-Two'):.0f}, lost money over "
             f"the period while it built its next big game. <bookmark mark='b'/> Roblox, at {pc('Roblox'):.0f}. "
             f"<bookmark mark='c'/> A mobile publisher, Playtika, at {pc('Playtika'):.0f}. <bookmark mark='d'/> Unity, whose "
             f"engine many games are built on, at {pc('Unity'):.0f}. <bookmark mark='e'/> GameStop, about break-even. "
             "<bookmark mark='f'/> And the makers of accessories.",
             base=[pa, xl, hd, key, zero, src], steps=steps)

    def platforms(self):
        P = R["platforms"]
        L = R["landscape"]
        c = stat_cards([(f"¥{P['sony']['sales'] / 1e3:.2f}tn", "Sony's game sales, year to March 2026", SW),
                        (bn(L["xbox"], 1), "Microsoft's XBOX revenue, fiscal 2026", HW)], y=0.4, size=44, span=10)
        note = tx("the largest players are divisions of bigger companies, or private: Nintendo, Tencent, Valve, Epic", 17, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("Sony Group, Form 20-F; Microsoft, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> The picture leaves out the giants, because they are parts of bigger companies. Sony's games "
             f"sold {P['sony']['sales'] / 1e3:.1f} trillion yen in its latest year, <bookmark mark='b'/> Microsoft's "
             f"{L['xbox']:.0f} billion dollars. <bookmark mark='c'/> Others report outside America or not at all: Nintendo, "
             "Tencent, Valve, whose Steam store sells computer games, and Epic.",
             base=[src], steps=[c[0], c[1], note])

    def dollars(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["Electronic Arts", "Logitech", "Playtika", "GameStop", "Corsair", "Unity", "Take-Two", "Roblox"]
        items = []
        for n in names:
            v = C[n]["rev"] * C[n]["margin"]
            items.append((n, v, GROUP_COL[C[n]["group"]], f"{'-' if v < 0 else ''}${abs(v):.2f}bn"))
        rows = hbars(items, max_value=1.6, x0=-0.4, top=2.2, row=0.6, length=5.4, size=15, bar_h=0.36)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's operating income", 19, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K via SEC company facts; this series' calculation", size=12)
        beat(self,
             "Count it in dollars. <bookmark mark='a'/> On a typical year's margin, Electronic Arts earns about "
             f"{items[0][1]:.1f} billion dollars of operating income. <bookmark mark='b'/> The accessory makers and a mobile "
             "publisher, a few hundred million each. <bookmark mark='c'/> Unity, Take-Two and Roblox lose money on that measure. "
             "In this series' reading, the listed companies are a small part of the industry's profit: most of it is earned by "
             "Sony, Microsoft, Nintendo, Tencent, Apple and Google, inside larger companies.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:1]), VGroup(*rows[1:5]), VGroup(*rows[5:])])

    def map(self):
        cols = [("Platforms", SW, ["Sony PlayStation", "Microsoft Xbox", "Nintendo", "Valve (Steam)", "Apple and Google's stores"]),
                ("Publishers", PUB, ["Tencent", "NetEase", "Electronic Arts", "Take-Two", "Ubisoft", "Square Enix, Capcom"]),
                ("Mobile and free", DEV, ["miHoYo", "Krafton", "Nexon", "Playtika", "Supercell"]),
                ("User-made", PLAYER, ["Roblox", "Epic (Fortnite)", "Minecraft"]),
                ("Tools", NET, ["Unity", "Epic (Unreal)"]),
                ("Shops and kit", STORE, ["GameStop", "Logitech", "Corsair"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Nintendo, Valve, Tencent, NetEase, Ubisoft, Square Enix, Capcom, "
                  "miHoYo, Krafton, Nexon, Supercell and Epic", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "And the map. <bookmark mark='a'/> The platforms, including the phone stores. <bookmark mark='b'/> The publishers, "
             "including China's Tencent and NetEase. <bookmark mark='c'/> The mobile and free-to-play makers of China, "
             "Korea and Finland. <bookmark mark='d'/> The worlds built by their players. <bookmark mark='e'/> The engines. "
             "<bookmark mark='f'/> And the shops and the makers of controllers and keyboards.",
             base=[head("The map of the business"), note], steps=list(gr))
