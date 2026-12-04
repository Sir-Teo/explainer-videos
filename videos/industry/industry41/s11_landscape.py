from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry41.common import *  # noqa: F403

OFFSET = {"Live Nation": UP, "Spotify": DOWN, "SiriusXM": UP, "Warner Music": UP, "iHeartMedia": DOWN, "B&N Education": DOWN,
          "Wiley": UP, "Scholastic": LEFT, "Sphere": DOWN, "MSG Entertainment": UP, "Eventbrite": DOWN, "Reservoir": UP,
          "Tencent Music (China)": UP, "Pearson (UK)": DOWN}
FLOOR = -0.32


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who owns the rights, who sells access, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: the services, the rights owners, live music, radio and books, "
             "in America, Europe, China, Japan and Korea.",
             lit=("moat", "change"))
        self.scatter()
        self.private()
        self.dollars()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-1.0, 1.5], [FLOOR - 0.02, 0.3], x_length=10.0, y_length=4.9,
                           xticks=[lx(0.1), lx(0.3), lx(1), lx(3), lx(10), lx(30)], yticks=[-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="operating income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest fiscal year, $bn (log scale; euros, yuan and pounds converted)", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.06 + 0.03 * np.sqrt(c["rev"])
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=min(r, 0.3), color=col, fill_opacity=0.85)
            lab = tx(c["name"], 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.05)
            groups.setdefault(c["group"], VGroup()).add(VGroup(d, lab))
        order = ["streaming", "label", "live", "radio", "books"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("Music, live and books: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-1.0, 0), pa.ax.c2p(1.5, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and 20-F via SEC company facts; Tencent Music's 20-F for 2025; yuan and pounds at FRED's 2025 averages", size=12)
        g = {c["name"]: c for c in C}
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        steps = [groups[k] for k in order if k in groups]
        beat(self,
             "Start with the companies whose accounts can be read year after year. <bookmark mark='a'/> Spotify, the biggest "
             f"service here, kept a median {pc('Spotify'):.0f} cent of each euro over five years, losing money in two of them. "
             f"China's Tencent Music, a quarter of the size, kept {pc('Tencent Music (China)'):.0f}, and more in its latest "
             "year, when its online music revenue grew by more than a fifth on subscriptions. <bookmark mark='b'/> The owners "
             f"of rights did better: Warner Music {pc('Warner Music'):.0f}, Reservoir {pc('Reservoir'):.0f}. <bookmark mark='c'/> "
             f"Live Nation, the largest by revenue, {pc('Live Nation'):.0f}; Madison Square Garden's venues "
             f"{pc('MSG Entertainment'):.0f}; Sphere, which runs a new kind of immersive venue, deep in loss. <bookmark mark='d'/> "
             f"Satellite radio, SiriusXM, {pc('SiriusXM'):.0f}, and broadcast radio about nothing. <bookmark mark='e'/> And the "
             f"book publishers between, from Britain's Pearson, an education publisher, at {pc('Pearson (UK)'):.0f}, "
             "to booksellers about break-even.",
             base=[pa, xl, hd, key, zero, src], steps=steps)

    def private(self):
        L = R["landscape"]
        c = stat_cards([(bn(L["hc"], 2), f"HarperCollins, inside News Corp ({100 * L['hc_m']:.0f}% segment EBITDA)", BOOK),
                        (f"¥{L['sony'] / 1e3:.2f}tn", "Sony's music segment, inside Sony", LABEL)], y=0.4, size=44, span=11)
        note = tx("Universal Music and Penguin Random House do not file accounts with the SEC: named, not measured", 16, GREY_B
                  ).to_edge(DOWN, buff=1.0)
        src = source("News Corp, Form 10-K for fiscal 2026; Sony Group, Form 20-F for the year to March 2026", size=12)
        beat(self,
             "Much of the business sits inside larger companies. <bookmark mark='a'/> HarperCollins is part of News Corp. "
             f"<bookmark mark='b'/> Sony's music, {L['sony'] / 1e3:.2f} trillion yen of sales, is part of Sony. "
             "<bookmark mark='c'/> And two of the biggest names, Universal Music and the book publisher Penguin Random House, "
             "do not file accounts with America's regulator, so this film names them without measuring them.",
             base=[src], steps=[c[0], c[1], note])

    def dollars(self):
        C = {c["name"]: c for c in R["landscape"]["companies"]}
        names = ["SiriusXM", "Live Nation", "Tencent Music (China)", "Warner Music", "Pearson (UK)", "Spotify", "Wiley",
                 "MSG Entertainment", "Reservoir", "Scholastic", "iHeartMedia", "Eventbrite", "Sphere"]
        items = []
        for n in names:
            if n not in C:
                continue
            v = C[n]["rev"] * C[n]["margin"]
            items.append((n, v, GROUP_COL[C[n]["group"]], f"{'-' if v < 0 else ''}${abs(v):.2f}bn"))
        rows = hbars(items, max_value=1.8, x0=-0.4, top=2.5, row=0.43, length=5.2, size=14, bar_h=0.28)
        hd = tx("Revenue times its five-year median margin, $bn: a typical year's operating income", 19, WHITE, bold=True).to_edge(UP, buff=0.35)
        src = source("Forms 10-K and 20-F via SEC company facts; Tencent Music's 20-F; our calculation", size=12)
        beat(self,
             "Now count it in dollars: revenue times a typical year's margin. <bookmark mark='a'/> SiriusXM and Live Nation each "
             "earn more than a billion dollars of operating income. <bookmark mark='b'/> Tencent Music and Warner Music, about a "
             "billion each, and Pearson more than half that. <bookmark mark='c'/> Spotify, on its five-year median, far less, "
             "though its latest year was much better. <bookmark mark='d'/> The rest earn tens of millions, and the new arena "
             "loses hundreds.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:2]), VGroup(*rows[2:5]), VGroup(*rows[5:6]), VGroup(*rows[6:])])

    def map(self):
        cols = [("Services", SERVICE, ["Spotify", "Apple Music", "YouTube", "Amazon Music", "Tencent Music"]),
                ("Recordings and songs", LABEL, ["Universal Music", "Sony Music", "Warner Music", "Reservoir", "HYBE"]),
                ("Live", LIVE, ["Live Nation", "CTS Eventim", "MSG Entertainment", "Sphere", "Eventbrite"]),
                ("Radio", WRITER, ["SiriusXM", "iHeartMedia"]),
                ("Books", BOOK, ["Penguin Random House", "HarperCollins", "Hachette", "Pearson", "Scholastic, Wiley", "Amazon"]),
                ("Creators", CREATOR, ["YouTube", "Patreon", "Substack", "TikTok"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.3, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Apple, Amazon, Universal, HYBE, CTS Eventim, "
                  "Penguin Random House, Hachette, Patreon, Substack and TikTok", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Last, the whole business in one frame. <bookmark mark='a'/> The services, from Spotify to China's Tencent Music. <bookmark mark='b'/> The "
             "owners of recordings and songs, including Korea's HYBE. <bookmark mark='c'/> The promoters, ticket sellers and "
             "halls. <bookmark mark='d'/> Radio, which still pays for music. <bookmark mark='e'/> The book publishers, and the "
             "bookshop that is also a publisher. <bookmark mark='f'/> And the platforms where creators sell to their fans directly.",
             base=[head("The map of the business"), note], steps=list(gr))
