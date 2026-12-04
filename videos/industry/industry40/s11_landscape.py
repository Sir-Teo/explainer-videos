from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry40.common import *  # noqa: F403

OFFSET = {"Electronic Arts": UP, "Take-Two": DOWN, "Roblox": DOWN, "Logitech": UP, "GameStop": LEFT, "Playtika": DOWN, "Unity": DOWN,
          "Corsair": DOWN, "NetEase (China)": DOWN, "Krafton (Korea)": UP, "CD Projekt (Poland)": UP}
FLOOR = -0.45


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who makes games, who sells them, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: the platforms, the publishers, the tools and the shops, in "
             "America, China, Japan, Korea, Europe and India.", lit=("moat", "change"))
        self.scatter()
        self.giants()
        self.india()
        self.dollars()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-0.75, 1.3], [FLOOR - 0.02, 0.48], x_length=10.0, y_length=4.9,
                           xticks=[lx(0.2), lx(0.5), lx(1), lx(2), lx(5), lx(10)], yticks=[-0.4, -0.2, 0, 0.2, 0.4],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="operating income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year, in dollars (log scale)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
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
        zero = DashedLine(pa.ax.c2p(-0.75, 0), pa.ax.c2p(1.3, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and NetEase's 20-F via SEC company facts; Krafton's IR factsheet; CD Projekt's key financial data; "
                     "converted at 2025's average rates (Federal Reserve H.10 via FRED; ECB for the zloty)", size=11)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        steps = [groups[k] for k in order if k in groups]
        beat(self,
             "Start with the companies whose accounts can be read year after year, in dollars. <bookmark mark='a'/> The "
             f"publishers. China's NetEase, the largest here, kept a median {pc('NetEase (China)'):.0f} cents of each dollar of "
             f"revenue as operating income over five years. Korea's Krafton kept {pc('Krafton (Korea)'):.0f}, and Poland's CD "
             f"Projekt, a fraction of the size, about as much. Electronic Arts kept {pc('Electronic Arts'):.0f}. Take-Two lost "
             "money over the period while it built its next big game. <bookmark mark='b'/> Roblox lost money too. "
             f"<bookmark mark='c'/> A mobile publisher, Playtika, kept {pc('Playtika'):.0f}. <bookmark mark='d'/> Unity, whose "
             "engine many games are built on, lost heavily. <bookmark mark='e'/> GameStop, about break-even. "
             "<bookmark mark='f'/> And the makers of accessories.",
             base=[pa, xl, hd, key, zero, src], steps=steps)

    def giants(self):
        L = R["landscape"]
        G = L["giants"]
        col = {"Tencent (China)": SW, "Sony (Japan)": SW, "Microsoft (US)": SW, "Nintendo (Japan)": SW}
        items = [(n, v, col.get(n, PUB), bn(v, 1)) for n, v, _ in G]
        rows = hbars(items, max_value=36, x0=-1.4, top=2.4, row=0.47, length=6.4, size=14, bar_h=0.3)
        hd = tx("Games revenue in the latest year, $bn", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Tencent's annual results (HKEX); Sony's 20-F; Microsoft's 10-K; Nintendo's results; NetEase's 20-F; EA's, Take-Two's "
                     "and Roblox's 10-Ks; Krafton's factsheet; CD Projekt; at 2025's average exchange rates", size=11)
        T = L["tencent"]
        beat(self,
             "The giants are missing from that picture, because their games are part of something bigger. So measure them by "
             "their games revenue alone, in dollars at 2025's average exchange rates. <bookmark mark='a'/> Four sell more than "
             f"fifteen billion dollars of games a year. China's Tencent is the largest: {(T['domestic'] + T['intl']):.0f} billion "
             f"yuan in 2025, about {G[0][1]:.0f} billion dollars, and its international games grew by a third, on Supercell's "
             "games and PUBG Mobile, by its own account. Then Sony and Microsoft, and Nintendo, whose business is almost all games. "
             "<bookmark mark='b'/> Below them, NetEase, ahead of every American publisher, and then Electronic Arts, Take-Two and "
             "Roblox. <bookmark mark='c'/> Korea's Krafton and Poland's CD Projekt are smaller, and among the most profitable. "
             "Two of the four largest are Japanese, one is Chinese, and only one is American.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:4]), VGroup(*rows[4:8]), VGroup(*rows[8:])])

    def india(self):
        I = R["landscape"]["india"]
        c = stat_cards([(f"INR {I['inr']:.0f}bn", f"India's online gaming revenue in 2024, about {bn(I['usd'], 1)}", STOCK),
                        (f"{I['money']:.0f}%", "of it from games played for money", LOSS),
                        ("banned", "every online money game, of chance or skill: an Act of August 2025, in force from May 2026", LOSS)],
                       y=0.4, size=40, span=12)
        src = source("Press Information Bureau, Government of India, backgrounder of 30 April 2026 (the government's figures); "
                     "rupees at 2024's average rate (FRED)", size=11)
        beat(self,
             "And India, where the money in games looked different. <bookmark mark='a'/> The government puts the country's online "
             f"games market at {I['inr']:.0f} billion rupees in 2024, about {I['usd']:.1f} billion dollars: in revenue, about the "
             "size of Krafton alone. <bookmark mark='b'/> And most of that money, "
             f"{I['money']:.0f} per cent, came from games played for stakes, where the player puts in money hoping to win more. "
             "<bookmark mark='c'/> In August 2025 Parliament banned every online money game, whether of chance or of skill, with "
             "its rules in force from May 2026. What the law leaves, and says it wants to grow, is e-sports and what it calls "
             "social games: games played for fun rather than for stakes. India's games business is being rebuilt from the "
             "smaller part.",
             base=[src], steps=list(c))

    def dollars(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["NetEase (China)", "Electronic Arts", "Krafton (Korea)", "Logitech", "Playtika", "CD Projekt (Poland)", "GameStop", "Corsair",
                 "Unity", "Take-Two", "Roblox"]
        rt = R["landscape"]["rates"]
        P = R["platforms"]
        sony_oi, nin_oi = P["sony"]["op"][2025] / rt["jpy"], P["nintendo"][2026]["op"] / rt["jpy"]
        items = []
        for n in names:
            v = C[n]["rev"] * C[n]["margin"]
            items.append((n, v, GROUP_COL[C[n]["group"]], f"{'-' if v < 0 else ''}${abs(v):.2f}bn"))
        rows = hbars(items, max_value=4.4, x0=-0.4, top=2.5, row=0.44, length=5.6, size=14, bar_h=0.28)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's operating income", 19, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K and 20-F via SEC company facts; Krafton; CD Projekt; our calculation", size=12)
        beat(self,
             "Count it in dollars: revenue times a typical year's margin. <bookmark mark='a'/> NetEase earns about "
             f"{items[0][1]:.0f} billion dollars of operating income in a typical year, <bookmark mark='b'/> about three times "
             "Electronic Arts. <bookmark mark='c'/> Krafton, close to a billion; the accessory makers, a mobile publisher and CD "
             "Projekt, less; GameStop, nothing. <bookmark mark='d'/> Unity, Take-Two and Roblox lose money on that measure. Set that beside the platforms: "
             f"Sony's game business alone earned about {sony_oi:.0f} billion dollars of operating income in its latest year, and "
             f"Nintendo about {nin_oi:.0f}. The listed American publishers are a small part of the industry's profit; much of "
             "the rest is earned inside larger companies, in Japan and China, and by the owners of the phone stores.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:1]), VGroup(*rows[1:2]), VGroup(*rows[2:8]), VGroup(*rows[8:])])

    def map(self):
        cols = [("Platforms", SW, ["Sony PlayStation", "Microsoft Xbox", "Nintendo", "Valve (Steam)", "Apple and Google's stores"]),
                ("Publishers", PUB, ["Tencent", "NetEase", "Electronic Arts", "Take-Two", "Ubisoft, CD Projekt", "Square Enix, Capcom"]),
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
        note = tx("Names only where this film has not measured them: Valve, Ubisoft, Square Enix, Capcom, miHoYo, Nexon, Supercell, "
                  "Minecraft and Epic", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Last, the whole business in one frame. <bookmark mark='a'/> The platforms, including the phone stores. "
             "<bookmark mark='b'/> The publishers, from China's Tencent and NetEase to Poland's CD Projekt. <bookmark mark='c'/> "
             "The mobile and free-to-play makers, many of them in China and Korea. <bookmark mark='d'/> The worlds built by their players. <bookmark mark='e'/> The engines. "
             "<bookmark mark='f'/> And the shops and the makers of controllers and keyboards.",
             base=[head("The map of the business"), note], steps=list(gr))
