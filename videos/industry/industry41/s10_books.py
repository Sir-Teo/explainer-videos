from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Books(VoiceoverScene):
    def construct(self):
        card(self, 8, "Books, and the long tail of creators", "How does a publisher make money from books, and how many creators make a living?",
             "Chapter eight. Books, which work like records with paper; and the creators, whose numbers are vast and whose "
             "incomes mostly are not.", lit=("made", "dollar", "change"))
        self.harper()
        self.flat()
        self.wiley()
        self.tail()
        self.counts()
        self.youtube()
        self.lesson()

    def harper(self):
        B = R["books"]
        shelf = draw.bookshelf(4.2, rows=2).move_to([-3.6, 0.4, 0])
        c = VGroup(tx(bn(B["hc"], 2), 40, BOOK, bold=True), tx("HarperCollins' revenue, year to June 2026", 15, GREY_A),
                   tx(f"{100 * B['ebitda'] / B['hc']:.1f}%", 40, PROFIT, bold=True), tx(f"kept as segment EBITDA ({bn(B['ebitda'], 2)})", 15, GREY_A),
                   tx(f"{B['digital']}%", 40, SERVICE, bold=True), tx("of its consumer sales from e-books and audiobooks", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.0, 0.2, 0])
        src = source("News Corp, Form 10-K for fiscal 2026 (Book Publishing segment)", size=12)
        beat(self,
             "A book publisher works like a record label with paper. It pays authors advances against royalties, edits, prints, "
             "markets and hopes for a hit. <bookmark mark='a'/> HarperCollins, one of the largest, took in "
             f"{B['hc']:.2f} billion dollars last year. <bookmark mark='b'/> It kept about {100 * B['ebitda'] / B['hc']:.0f} cents "
             f"of each dollar before interest, tax and depreciation. <bookmark mark='c'/> And {B['digital']} per cent of its sales "
             f"to readers were e-books and audiobooks. Its American arm had {B['nyt']} titles on the New York Times bestseller lists.",
             base=[shelf, src], steps=[c[:2], c[2:4], c[4:]])

    def flat(self):
        B = R["books"]
        c = stat_cards([(bn(B["books02"], 1), "American book publishers' revenue, 2002", BOOK),
                        (bn(B["books_last"], 1), f"in {B['books_y']}", BOOK)], y=0.4, size=46, span=10)
        note = tx("twenty-two years, roughly the same dollars, while all prices more than doubled", 18, GREY_B).to_edge(DOWN, buff=1.1)
        src = source("Census Bureau, Service Annual Survey and Annual Integrated Economic Survey (NAICS 51113), via FRED", size=12)
        beat(self,
             f"The business as a whole has stood still. <bookmark mark='a'/> American book publishers took in {B['books02']:.1f} "
             f"billion dollars in 2002, <bookmark mark='b'/> and {B['books_last']:.1f} billion in {B['books_y']}. "
             "<bookmark mark='c'/> In real terms that is a long, slow decline, through the rise of the e-book and of online "
             "bookselling.",
             base=[src], steps=[c[0], c[1], note])

    def wiley(self):
        B = R["books"]
        c = stat_cards([(f"{B['research']}%", "of Wiley's revenue from research journals and services", BOOK),
                        (f"{B['wmargin']}%", "the research arm's adjusted EBITDA margin", PROFIT),
                        (f"${B['ai_r'] + B['ai_l']:.0f}m", "from licensing its content to AI companies, year to April 2026", SERVICE)],
                       y=0.4, size=40, span=12)
        note = tx(f"research AI licensing: ${B['ai_r']:.1f}m, up from about $11m; learning: ${B['ai_l']:.1f}m, down from about $29m", 16, GREY_B
                  ).to_edge(DOWN, buff=1.0)
        src = source("John Wiley & Sons, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "One corner of publishing is very profitable. <bookmark mark='a'/> Academic publishers sell journals to "
             f"universities; at Wiley, research is {B['research']} per cent of revenue <bookmark mark='b'/> and keeps "
             f"{B['wmargin']:.0f} cents of each dollar. One likely reason: the authors and reviewers are paid by their "
             "universities rather than by the publisher, and libraries cannot easily do without the journals. <bookmark mark='c'/> And a new buyer has arrived: Wiley earned "
             f"{B['ai_r'] + B['ai_l']:.0f} million dollars last year licensing its books and papers to companies that train "
             "artificial intelligence on them. <bookmark mark='d'/> That is the subject of Part 42.",
             base=[src], steps=[c[0], c[1], c[2], note])

    def tail(self):
        B = R["books"]
        cv = B["tail_curve"]
        ranks = [1, 10, 100, 1000, 10000, 100000, 200000]
        pts = {np.log10(k): np.log10(max(v, 1)) for k, v in zip(ranks, cv)}
        ch = line_chart({"a year's payout by rank": (pts, CREATOR)}, x=(0, 5.4), y=(2, 8), xticks=[0, 1, 2, 3, 4, 5],
                        yticks=[2, 3, 4, 5, 6, 7, 8], xfmt=lambda v: f"{10 ** v:,.0f}", yfmt=lambda v: f"${10 ** v:,.0f}",
                        ylabel="what the artist at each rank is paid, $ a year (both scales logarithmic)", width=8.6, height=4.3,
                        center=(-1.0, -0.45))
        tag = estimate_tag(f"the Works: $1bn a year shared among 200,000 artists, the k-th most played getting a share proportional to 1/k", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Now the creators, the musicians and writers and video makers who live on the platforms. Model their incomes on a "
             "pattern found in many measures of popularity, a power law, where a few names take most of the attention. <bookmark mark='a'/> In the Works, a billion dollars a year "
             "is shared among two hundred thousand artists, and the artist at rank k is played in proportion to one over k. "
             f"The top artist earns {cv[0] / 1e6:.0f} million dollars; the hundredth, {cv[2] / 1e3:,.0f} thousand; the "
             f"ten-thousandth, {cv[4]:,.0f} dollars.",
             base=[ch.frame, tag], steps=[VGroup(L["a year's payout by rank"], Lb["a year's payout by rank"])])

    def counts(self):
        B = R["books"]
        T = B["tail"]
        items = [("over $1 million a year", T["over_1000000"], ARTIST, f"{T['over_1000000']:,}"),
                 ("over $100,000", T["over_100000"], STOCK, f"{T['over_100000']:,}"),
                 ("over $10,000", T["over_10000"], CREATOR, f"{T['over_10000']:,}"),
                 ("over $1,000", T["over_1000"], GREY_B, f"{T['over_1000']:,}")]
        rows = hbars(items, max_value=200000, x0=0.4, top=1.6, row=0.95, length=5.0, size=16, bar_h=0.55)
        hd = tx("Of 200,000 artists, how many earn...", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx(f"the top 1% take {100 * T['top1']:.0f}% of the money; the median artist earns ${T['median']:,.0f} a year", 18, LOSS, bold=True
                  ).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"Count them. <bookmark mark='a'/> {T['over_1000000']} artists earn over a million dollars a year. "
             f"<bookmark mark='b'/> {T['over_100000']:,} earn over a hundred thousand. <bookmark mark='c'/> {T['over_10000']:,} earn "
             f"over ten thousand, <bookmark mark='d'/> and {T['over_1000']:,} over a thousand. <bookmark mark='e'/> The top one "
             f"per cent take {100 * T['top1']:.0f} per cent of the money, and the artist in the middle earns {T['median']:,.0f} "
             "dollars a year. A platform that pays millions of creators is not the same as a platform on which millions make a "
             "living.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def youtube(self):
        B = R["books"]
        c = stat_cards([(bn(B["yt"], 1), "YouTube's advertising revenue, 2025", LIVE),
                        (bn(B["yt24"], 1), "in 2024", GREY_B)], y=0.6, size=46, span=10)
        q = tx("'we pay fees to these content providers based on revenues generated, subscriber counts, or a flat fee'", 16, GREY_A
               ).to_edge(DOWN, buff=1.4)
        note = tx("Spotify launched its Partner Program for video podcasters in January 2025, in 19 markets now", 16, SERVICE).to_edge(DOWN, buff=0.9)
        src = source("Alphabet, Form 10-K for 2025; Spotify, Form 20-F for 2025", size=12)
        beat(self,
             f"The biggest of the creator platforms is YouTube. <bookmark mark='a'/> It sold {B['yt']:.1f} billion dollars of "
             f"advertising last year, <bookmark mark='b'/> up from {B['yt24']:.1f} billion. <bookmark mark='c'/> Alphabet's annual "
             "report says it pays the providers of its content from revenue, subscriber counts or flat fees, without saying how "
             "much. <bookmark mark='d'/> And the music services now pay video podcasters too: Spotify started in January 2025.",
             base=[src], steps=[c[0], c[1], q, note])

    def lesson(self):
        lines = [("books work like records: advances, royalties, hits", BOOK),
                 ("the copyable products got cheaper; the gatekeepers kept their share", SERVICE),
                 ("creators' incomes follow a steep power law", CREATOR),
                 ("and a new buyer, AI, has started paying for text", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Books and creators, then. <bookmark mark='a'/> Books work like records, with advances, royalties and a few hits. <bookmark mark='b'/> "
             "The things that can be copied got cheaper, and the companies at the gates kept their share. <bookmark mark='c'/> "
             "Creators' incomes fall away steeply from the top. <bookmark mark='d'/> And a new buyer of words has arrived.",
             base=[head("Books and creators"), tag], steps=list(g))
