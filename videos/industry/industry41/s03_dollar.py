from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403

PART_COL = {"the service": SERVICE, "the label": LABEL, "the artist": ARTIST, "the publisher": PUBL, "the songwriters": WRITER}


class Dollar(VoiceoverScene):
    def construct(self):
        card(self, 2, "A subscription's dollar", "Where do eleven dollars a month go?",
             "Chapter two. A subscription's dollar: where the money goes after it leaves a subscriber's account.", lit=("dollar",))
        self.split()
        self.margin()
        self.stream()
        self.million()
        self.lesson()

    def split(self):
        D = R["dollar"]
        sp = D["split"]
        bar = viz.bar_split([(n, v, PART_COL[n]) for n, v in sp], D["price"], width=11.5, height=0.8).move_to([0, 0.9, 0])
        labs = VGroup(*[VGroup(tx(n, 15, PART_COL[n], bold=True), tx(f"${v:.2f}", 20, PART_COL[n], bold=True)).arrange(DOWN, buff=0.08)
                        for n, v in sp]).arrange(RIGHT, buff=0.55).next_to(bar, DOWN, buff=0.4)
        hd = tx(f"Where ${D['price']:.0f} a month goes", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag(f"this series' reading: Spotify's 2025 gross margin ({D['gm25']}%), the Copyright Royalty Board's {D['rate26']}% "
                           f"for songs in 2026, an artist's royalty of {100 * D['royalty']:.0f}% and a writer's half (assumptions)", size=11)
        beat(self,
             f"Take {D['price']:.0f} dollars. <bookmark mark='a'/> The service keeps about {D['gm25']} per cent, which is "
             f"Spotify's gross margin: {sp[0][1]:.2f} dollars to pay for its staff, its marketing and its profit. "
             "<bookmark mark='b'/> The owners of the songs, the publishers and their writers, get the rate the United States' "
             f"Copyright Royalty Board sets, {D['rate26']} per cent this year. <bookmark mark='c'/> The rest, about half, goes "
             "to the owners of the recordings, the record labels. <bookmark mark='d'/> The label then pays its artist a royalty, "
             f"which in our example is {100 * D['royalty']:.0f} per cent of what it receives: {sp[2][1]:.2f} dollars. "
             f"And the publisher typically shares its money with the songwriters.",
             base=[hd, tag], steps=[VGroup(bar[0], labs[0]), VGroup(bar[3], bar[4], labs[3], labs[4]), VGroup(bar[1], labs[1]),
                                    VGroup(bar[2], labs[2])])

    def margin(self):
        D = R["dollar"]
        gm = {y: 100 * v for y, v in D["gm"].items()}
        ch = line_chart({"Spotify's gross margin": (gm, SERVICE)}, x=(2016, 2025), y=(0, 40), xticks=list(range(2016, 2026, 3)),
                        yticks=[0, 10, 20, 30, 40], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="revenue less the cost of revenue (mostly royalties), as a share of revenue", width=8.4, height=4.2, center=(-0.8, -0.5))
        a = marker(ch.ax, 2016, gm[2016], f"2016: {gm[2016]:.0f}%", LOSS, side=RIGHT)
        b = marker(ch.ax, 2025, gm[2025], f"2025: {gm[2025]:.0f}%", PROFIT, side=UP)
        src = source("Spotify, Forms 20-F via SEC company facts", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "That share has moved. <bookmark mark='a'/> In 2016, after paying the rights holders, Spotify kept "
             f"{gm[2016]:.0f} cents of each euro. <bookmark mark='b'/> It stayed near a quarter for years, while the labels "
             f"argued for more and the service for less. <bookmark mark='c'/> By 2025 it kept {gm[2025]:.0f} cents, helped by "
             "revenue growing faster than royalty costs, and, its annual report says, by voluntary marketplace programs, "
             "through which artists and labels can ask for their recordings to be recommended, some of them at a discounted "
             "royalty rate.",
             base=[ch.frame, src], steps=[a, VGroup(L["Spotify's gross margin"], Lb["Spotify's gross margin"]), b])

    def stream(self):
        D = R["dollar"]
        items = [("a month of a casual listener's plays", D["streams_month"], SERVICE, f"about {D['streams_month']:,.0f} plays"),
                 ("what a play is worth to the rights holders", 100 * D["per_stream"], LABEL, f"{100 * D['per_stream']:.2f} cents"),
                 ("what reaches the artist", 100 * D["artist_per_stream"], ARTIST, f"{100 * D['artist_per_stream']:.3f} cents")]
        c = stat_cards([(f"{100 * D['per_stream']:.2f}¢", "to rights holders, per play", LABEL),
                        (f"{100 * D['artist_per_stream']:.3f}¢", "of it to the artist, per play", ARTIST)], y=0.6, size=44, span=10)
        note = tx("the pot divided by all the plays: more listening per subscriber means less per play", 17, GREY_B).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("the Works", size=12)
        _ = items
        beat(self,
             f"Per play, in the Works' month: <bookmark mark='a'/> the rights holders get {100 * D['per_stream']:.2f} cents, "
             f"<bookmark mark='b'/> and the artist about {100 * D['artist_per_stream']:.2f} cents. <bookmark mark='c'/> That "
             "number is not set by anyone. It is the pot divided by the plays, so it falls whenever people listen more for the "
             "same subscription. Ask what a stream pays and the honest answer is: it depends on everyone else's listening.",
             base=[tag], steps=[c[0], c[1], note])

    def million(self):
        D = R["dollar"]
        a = D["artist_per_stream"] * 1e6
        rows = [["plays", "to the rights holders", "to the artist, at a 20% royalty"],
                ["one thousand", f"${D['per_stream'] * 1e3:,.2f}", f"${a / 1e3:,.2f}"],
                ["one million", f"${D['per_stream'] * 1e6:,.0f}", f"${a:,.0f}"],
                ["one hundred million", f"${D['per_stream'] * 1e8:,.0f}", f"${a * 100:,.0f}"]]
        cols = [None] + [[GREY_A, LABEL, ARTIST]] * 3
        t = table(rows, col_x=[-5.6, -1.4, 2.4], top=1.4, row_h=0.9, size=19, colors=cols)
        hd = tx("What plays add up to, at the Works' rate", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Add them up. <bookmark mark='a'/> A thousand plays bring the artist pennies. <bookmark mark='b'/> A million plays, "
             f"about {a:,.0f} dollars before the label has recovered anything it advanced. <bookmark mark='c'/> A hundred million "
             f"plays, about {a * 100 / 1e3:,.0f} thousand. A living from recordings alone needs a hit, which is why most "
             "musicians earn most of their money on stage.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3]])

    def lesson(self):
        lines = [("the service keeps about a third; the rights holders get the rest", SERVICE),
                 ("songs get a rate set by a board; recordings get what labels negotiate", PUBL),
                 ("the artist is paid by the label, out of the label's share", ARTIST),
                 ("a play's value is the pot divided by all the plays", LABEL)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four lines on the subscription's dollar. <bookmark mark='a'/> The service keeps about a third and the rights holders "
             "get the rest. "
             "<bookmark mark='b'/> In America the songs get a rate set by a board of judges; the recordings get whatever the "
             "labels negotiate. <bookmark mark='c'/> The artist is paid by the label, out of the label's share. "
             "<bookmark mark='d'/> And a play is worth the pot divided by all the plays.",
             base=[head("A subscription's dollar"), tag], steps=list(g))
