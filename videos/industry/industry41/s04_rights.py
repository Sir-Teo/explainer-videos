from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Rights(VoiceoverScene):
    def construct(self):
        card(self, 3, "Two copyrights in every track", "Who owns a song, and who owns the recording of it?",
             "Chapter three. Two copyrights in every track: the song, and the recording of the song.", lit=("sold", "moat"))
        self.two()
        self.warner()
        self.publishing()
        self.board()
        self.sony()
        self.lesson()

    def two(self):
        rec = VGroup(draw.vinyl(1.1, label=LABEL), tx("the recording (the master)", 20, LABEL, bold=True),
                     tx("owned by a label, or by the artist", 15, GREY_A), tx("paid: the label, then the artist's royalty", 15, GREY_A)
                     ).arrange(DOWN, buff=0.18).move_to([-3.4, 0.0, 0])
        song = VGroup(VGroup(*[Line([-1.0, y, 0], [1.0, y, 0], stroke_color=GREY_B, stroke_width=1.5) for y in np.linspace(-0.3, 0.3, 5)],
                             draw.note_glyph(0.7, PUBL).move_to([0, 0, 0])),
                      tx("the song (the composition)", 20, PUBL, bold=True), tx("owned by a music publisher and its writers", 15, GREY_A),
                      tx("paid: the publisher, then the songwriters", 15, GREY_A)).arrange(DOWN, buff=0.18).move_to([3.4, 0.0, 0])
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Every track carries two copyrights. <bookmark mark='a'/> One is in the recording, the sound captured in a studio, "
             "usually owned by a record label that paid for it. <bookmark mark='b'/> The other is in the song itself, the "
             "melody and the words, usually owned by a music publisher on behalf of the people who wrote it. A cover version "
             "makes a new recording of the same song: it pays the song's owners, and none of the original singer's.",
             base=[tag], steps=[rec, song])

    def warner(self):
        Rr = R["rights"]
        items = [("streaming and downloads", Rr["digital"], LABEL, bn(Rr["digital"], 2)),
                 ("vinyl, CDs and other physical", Rr["physical"], LABEL, bn(Rr["physical"], 2)),
                 ("artist services: merchandise, concerts, brands", Rr["services"], ARTIST, bn(Rr["services"], 2)),
                 ("licensing: films, adverts, games", Rr["licensing"], STOCK, bn(Rr["licensing"], 2))]
        rows = hbars(items, max_value=4.5, x0=1.4, top=1.6, row=0.9, length=4.6, size=16, bar_h=0.5)
        hd = tx(f"Warner Music's recordings: {bn(Rr['rec'], 2)} of revenue, fiscal 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Warner Music Group, Form 10-K for fiscal 2026 (year to September)", size=12)
        beat(self,
             "Here is the recording side of the third-largest music company. <bookmark mark='a'/> Warner Music's recordings "
             f"earned {Rr['rec']:.1f} billion dollars in its latest year, {Rr['digital']:.1f} billion of it from streaming and "
             f"downloads. <bookmark mark='b'/> Physical records, mostly vinyl now, still brought in {1000 * Rr['physical']:.0f} "
             f"million. <bookmark mark='c'/> Merchandise, concert shares and brand deals, {1000 * Rr['services']:.0f} million. "
             f"<bookmark mark='d'/> And licences for films, adverts and games, {1000 * Rr['licensing']:.0f} million.",
             base=[rows.axis, hd, src], steps=list(rows))

    def publishing(self):
        Rr = R["rights"]
        items = [("digital: streaming services", Rr["pubdigital"], PUBL, f"${1000 * Rr['pubdigital']:.0f}m"),
                 ("performance: radio, venues, shops", Rr["perf"], PUBL, f"${1000 * Rr['perf']:.0f}m"),
                 ("synchronization: songs in films and adverts", Rr["sync"], STOCK, f"${1000 * Rr['sync']:.0f}m"),
                 ("mechanical: copies on discs", Rr["mech"], GREY_B, f"${1000 * Rr['mech']:.0f}m")]
        rows = hbars(items, max_value=1.0, x0=1.4, top=1.6, row=0.9, length=4.6, size=16, bar_h=0.5)
        hd = tx(f"Warner Music's songs (Warner Chappell): {bn(Rr['pub'], 2)}, fiscal 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"operating income: recordings {bn(Rr['recoi'], 2)}; songs {bn(Rr['puboi'], 2)}", 18, PROFIT, bold=True).to_edge(DOWN, buff=1.0)
        src = source("Warner Music Group, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"The song side is smaller: {Rr['pub']:.2f} billion dollars. <bookmark mark='a'/> Most of it now comes from streaming "
             f"services, {1000 * Rr['pubdigital']:.0f} million. <bookmark mark='b'/> Then from public performance, radio and venues "
             f"and shops, <bookmark mark='c'/> and from placing songs in films and adverts, <bookmark mark='d'/> and a little "
             f"from copies on discs. <bookmark mark='e'/> Recordings earned the company {Rr['recoi']:.2f} billion dollars of "
             f"operating income, songs {1000 * Rr['puboi']:.0f} million.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def board(self):
        Rr = R["rights"]
        cr = Rr["crb"]
        items = [(str(y), v, PUBL, f"{v:.2f}%") for y, v in cr.items()]
        bars = vbars(items, base_y=-2.0, height=3.6, width=1.1, gap=0.6, size=17, max_value=16)
        bars.move_to([0, -0.3, 0])
        hd = tx("The share of a streaming service's US revenue owed for songs", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Copyright Royalty Judges, Phonorecords IV, 87 Fed. Reg. 80448 (30 December 2022), 37 CFR 385.21", size=12)
        beat(self,
             "In the United States, what a service pays for songs is set in public. <bookmark mark='a'/> Every five years, three "
             "Copyright Royalty Judges fix a percentage of a service's revenue for the next five. For 2023 it was "
             f"{cr[2023]} per cent, rising each year to {cr[2027]} per cent in 2027. A label negotiates its rate in private; a "
             "songwriter's rate is set by a court-like board, because American law lets anyone record a published song "
             "as long as they pay the rate the board sets: a compulsory licence.",
             base=[hd, src], steps=[bars])

    def sony(self):
        S = R["rights"]["sony"]
        c = stat_cards([(f"¥{S['stream23']:,.0f}bn", "Sony's streaming revenue from recordings, year to March 2024", LABEL),
                        (f"¥{S['stream']:,.0f}bn", "year to March 2026", LABEL),
                        (f"¥{S['pub']:,.0f}bn", "Sony's music publishing, year to March 2026", PUBL)], y=0.4, size=38, span=12)
        note = tx(f"Sony's music segment: ¥{S['sales'] / 1e3:.2f} trillion of sales and ¥{S['op']:,.0f}bn of operating income", 17, GREY_B
                  ).to_edge(DOWN, buff=1.0)
        src = source("Sony Group, Form 20-F for the year to March 2026", size=12)
        beat(self,
             "Another of the three largest music companies tells the same story in yen. <bookmark mark='a'/> Sony earned "
             f"{S['stream23']:,.0f} billion yen from streaming its recordings two years ago, <bookmark mark='b'/> "
             f"{S['stream']:,.0f} billion in its latest year, <bookmark mark='c'/> and another {S['pub']:,.0f} billion from its "
             "songs. <bookmark mark='d'/> Its music segment as a whole, "
             f"with its anime films and mobile games, earned {S['op']:,.0f} billion yen of operating income.",
             base=[src], steps=[c[0], c[1], c[2], note])

    def lesson(self):
        lines = [("two owners in every track: the recording and the song", LABEL),
                 ("recordings earn more; songs earn steadily, from many uses", PUBL),
                 ("in America, the price of a song is set by judges", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> every track has two owners, the recording's and the song's. <bookmark mark='b'/> The "
             "recordings earn more; the songs earn steadily, from every use of them. <bookmark mark='c'/> And in America the "
             "price of a song on a streaming service is set by judges.",
             base=[head("Two copyrights"), tag], steps=list(g))
