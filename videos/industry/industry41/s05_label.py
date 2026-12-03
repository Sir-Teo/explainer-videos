from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Label(VoiceoverScene):
    def construct(self):
        card(self, 4, "The label: a bank for artists", "What does a record company do for its share?",
             "Chapter four. The label. A record company is, among other things, a bank that lends only against future hits.",
             lit=("made", "moat"))
        self.ar()
        self.deal()
        self.recoup()
        self.better()
        self.majors()
        self.lesson()

    def ar(self):
        L = R["label"]
        mic = draw.microphone(1.8).move_to([-6.0, -2.2, 0])
        items = [("Warner Music's revenue, fiscal 2026", L["rev"], LABEL, bn(L["rev"], 2)),
                 ("artist and repertoire costs: royalties, advances, recording", L["ar"], ARTIST, bn(L["ar"], 2)),
                 ("product costs: manufacturing, distribution", L["product"], GREY_B, bn(L["product"], 2))]
        rows = hbars(items, max_value=8, x0=1.6, top=1.2, row=1.1, length=4.2, size=16, bar_h=0.6)
        note = tx(f"artist and repertoire: {100 * L['ar'] / L['rev']:.0f}% of revenue", 19, ARTIST, bold=True).to_edge(DOWN, buff=1.0)
        src = source("Warner Music Group, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Warner Music took in {L['rev']:.1f} billion dollars last year. <bookmark mark='b'/> Its "
             f"biggest cost, {L['ar']:.1f} billion, is what it calls artist and repertoire: the royalties it pays its artists and "
             "songwriters, the advances it gives them before they have earned anything, and the cost of recording. "
             f"<bookmark mark='c'/> Making and shipping physical records cost another {L['product']:.1f} billion. "
             f"<bookmark mark='d'/> Artist and repertoire is about {100 * L['ar'] / L['rev']:.0f} per cent of revenue, year after year.",
             base=[mic, rows.axis, src], steps=list(rows) + [note])

    def deal(self):
        D = R["label"]["deal"]
        lines = VGroup(tx(f"an advance of ${D['advance'] / 1e3:,.0f} thousand to the artist", 20, ARTIST, bold=True),
                       tx(f"${D['recording'] / 1e3:,.0f} thousand to record and promote the album", 20, LABEL, bold=True),
                       tx(f"the artist's royalty: {100 * D['royalty']:.0f}% of what the label receives", 20, ARTIST, bold=True),
                       tx("but the royalty first repays the advance and the costs: recoupment", 20, LOSS, bold=True),
                       tx(f"{D['streams0'] / 1e6:.0f} million plays in year one, {100 * D['decay']:.0f}% fewer each year after", 17, GREY_A)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0.6, 0.0, 0])
        tag = estimate_tag("the Works: an illustrative record deal; every number is this series' assumption", size=12)
        beat(self,
             "Here is a record deal in the Works. <bookmark mark='a'/> The label gives a new artist an advance of "
             f"{D['advance'] / 1e3:,.0f} thousand dollars to live on. <bookmark mark='b'/> It spends "
             f"{D['recording'] / 1e3:,.0f} thousand more to record and promote the album. <bookmark mark='c'/> The artist's "
             f"royalty is {100 * D['royalty']:.0f} per cent of what the label receives. <bookmark mark='d'/> But the royalty is "
             "first used to pay back the advance and the costs; until they are repaid, the artist receives nothing more. "
             f"<bookmark mark='e'/> The album is a modest success: {D['streams0'] / 1e6:.0f} million plays in its first year, "
             "fading after.",
             base=[head("A record deal"), tag], steps=list(lines))

    def recoup(self):
        D = R["label"]["deal"]
        ys = list(range(1, len(D["owed"]) + 1))
        ch = line_chart({"what the artist still owes": ({y: v / 1e3 for y, v in zip(ys, D["owed"])}, LOSS),
                         "the label's money back, net": ({y: v / 1e3 for y, v in zip(ys, D["label_cum"])}, LABEL)},
                        x=(1, len(ys)), y=(0, 1000), xticks=ys, yticks=[0, 250, 500, 750, 1000], xfmt=lambda v: f"year {int(v)}",
                        yfmt=lambda v: f"${v:.0f}k", ylabel="thousands of dollars, cumulative", width=8.6, height=4.3, center=(-1.0, -0.4))
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Follow the money for eight years. <bookmark mark='a'/> The label gets its outlay back in the first year and is "
             f"{D['label_total'] / 1e3:,.0f} thousand dollars ahead by the eighth. <bookmark mark='b'/> The artist's account is "
             f"still {D['owed'][-1] / 1e3:,.0f} thousand dollars in debt, and the artist has received nothing beyond the advance. "
             "Both statements are true at once, because the label is paid from the first dollar and the artist from the last. "
             "Under a typical deal an unrecouped artist owes nothing out of pocket: the advance was the label's risk.",
             base=[ch.frame, tag], steps=[VGroup(L["the label's money back, net"], Lb["the label's money back, net"]),
                                          VGroup(L["what the artist still owes"], Lb["what the artist still owes"])])

    def better(self):
        L = R["label"]
        H = L["deal_hi"]
        D = L["deal"]
        rows = [["the deal", "recouped?", "paid to the artist after the advance", "the label's net, 8 years"],
                [f"a record deal, {100 * D['royalty']:.0f}% royalty", "no", "$0", f"${D['label_total'] / 1e3:,.0f}k"],
                [f"a distribution deal, {100 * span('wk41.royalty')[1]:.0f}% royalty", "yes" if H["recouped"] else "no",
                 f"${H['artist_total'] / 1e3:,.0f}k", f"${H['label_total'] / 1e3:,.0f}k"]]
        cols = [None, [GREY_A, LOSS, LOSS, LABEL], [GREY_A, PROFIT, PROFIT, LABEL]]
        t = table(rows, col_x=[-6.2, -2.0, 0.6, 4.4], top=1.2, row_h=0.95, size=17, colors=cols)
        hd = tx("The same album on better terms", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works: the high royalty is the top of the Register's range for this assumption", size=12)
        beat(self,
             f"<bookmark mark='a'/> On a standard royalty the artist never recoups. <bookmark mark='b'/> An artist with an "
             f"audience already can ask for a distribution deal, keeping half: the same album recoups and pays the artist "
             f"{H['artist_total'] / 1e3:,.0f} thousand dollars, and the label still makes money. So the label's share buys "
             "something specific: the money and the risk before anyone knows whether the album will work.",
             base=[hd, tag, t[0]], steps=[t[1], t[2]])

    def majors(self):
        L = R["label"]
        c = stat_cards([(f"{L['majors']}%", "of label-delivered streams on Spotify licensed from Universal, Sony, Warner and Merlin, 2025", LABEL),
                        (f"{L['top3']}%", "of Warner's recorded-music revenue from Spotify, YouTube and Apple", SERVICE)],
                       y=0.4, size=46, span=11)
        src = source("Spotify, Form 20-F for 2025; Warner Music Group, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "And the labels are few. <bookmark mark='a'/> Spotify says that recordings licensed from the three largest music "
             f"companies, Universal, Sony and Warner, together with Merlin, which licenses for hundreds of independents, made up "
             f"about {L['majors']} per cent of the streams labels delivered to it last year. <bookmark mark='b'/> And the services "
             f"are few too: Spotify, YouTube and Apple brought Warner {L['top3']} per cent of its recorded-music revenue. Each side "
             "needs the other, and the terms between them are a negotiation among a handful of companies.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("a label lends against future hits and recovers first", LABEL),
                 ("many artists never recoup; the label spreads the risk across many", ARTIST),
                 ("an artist with an audience can keep more", PROFIT),
                 ("a few labels and a few services set the terms", SERVICE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "The label, in four lines. <bookmark mark='a'/> A label lends against future hits and is repaid first. <bookmark mark='b'/> Many artists "
             "never recoup, and the label spreads that risk across many. <bookmark mark='c'/> An artist who already has an "
             "audience can keep far more. <bookmark mark='d'/> And a few labels and a few services set the terms for everyone.",
             base=[head("The label"), tag], steps=list(g))
