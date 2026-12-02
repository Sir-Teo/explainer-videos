from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.year()
        self.members()
        self.people()
        self.title()

    def year(self):
        H = R["hook"]
        bc = draw.briefcase(2.2).move_to([-4.3, 0.5, 0])
        c = stat_cards([(gbp(H["revenue"]), "revenue, year to April 2025", CLIENT),
                        (gbp(H["pbt"]), "profit for the members to share", PROFIT)], y=0.6, size=44, span=7.6).shift(RIGHT * 1.8)
        lab = tx("Clifford Chance LLP, a London law firm", 20, WHITE, bold=True).move_to([1.8, 2.2, 0])
        src = source("Clifford Chance LLP, financial statements for the year ended 30 April 2025 (Companies House)", size=12)
        beat(self,
             "Every year, in a London law firm, the partners find out what their year was worth. "
             "<bookmark mark='a'/> The firm is Clifford Chance, one of the largest law firms in the world. Its accounts are "
             "public, because "
             "it is a limited liability partnership registered in England. <bookmark mark='b'/> In the year to April 2025 it "
             f"billed {H['revenue']:,.0f} million pounds. <bookmark mark='c'/> And after paying everyone else, {H['pbt']:,.0f} "
             "million pounds, before tax, was left for its owners to share.",
             base=[src], steps=[VGroup(bc, lab), c[0], c[1]])

    def members(self):
        H = R["hook"]
        c = stat_cards([(f"{H['members']:.0f}", "members of the partnership, on average", PARTNER),
                        (f"£{H['per_member']:.2f}m", "each, on average, before tax", PROFIT),
                        (f"£{H['top']:.2f}m", "the member with the largest share", STOCK)], y=0.6, size=40, span=12.4)
        note = tx(f"profit to share: {H['margin']:.0f} pence of every pound billed", 20, GREY_A).move_to([0, -1.4, 0])
        src = source("Clifford Chance LLP, financial statements for the year ended 30 April 2025, notes 5 and 6; this series' division",
                     size=12)
        beat(self,
             f"<bookmark mark='a'/> The owners are its members, {H['members']:.0f} of them on average that year. <bookmark mark='b'/> "
             f"Divide and each took about {H['per_member']:.2f} million pounds before tax. <bookmark mark='c'/> The member with "
             f"the largest share took {H['top']:.2f} million. <bookmark mark='d'/> About {H['margin']:.0f} pence of every pound "
             "the firm billed ended up with its partners.",
             base=[src], steps=list(c) + [note])

    def people(self):
        F = R["fee"]
        groups = [("partners", F["partners"], PARTNER), ("associates and other fee earners", F["fee"], ASSOC),
                  ("trainees", F["trainees"], TRAINEE), ("administrative and support staff", F["support"], SUPPORT)]
        rows = VGroup()
        for i, (name, n, col) in enumerate(groups):
            icons = draw.crowd(int(round(n / 100)), h=0.26, color=col, cols=30)
            lab = tx(f"{n:,.0f} {name}", 15, col, bold=True)
            row = VGroup(lab, icons).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            rows.add(row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, -0.1, 0])
        fit(rows, 12.4)
        key = tx("each figure: 100 people (monthly averages, year to April 2025)", 13, GREY_B).to_edge(DOWN, buff=0.75)
        src = source("Clifford Chance LLP, financial statements for the year ended 30 April 2025, note 5", size=12)
        beat(self,
             "What did it own? Almost nothing that a factory would. It rents its offices. Its assets are people. "
             f"<bookmark mark='a'/> {F['partners']:,.0f} partners, <bookmark mark='b'/> {F['fee']:,.0f} associates and other fee "
             f"earners, <bookmark mark='c'/> {F['trainees']:,.0f} trainees, <bookmark mark='d'/> and {F['support']:,.0f} people "
             "who support them. Every one of them can walk out of the door tonight.",
             base=[key, src], steps=list(rows))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-three: professional services. How does a firm with no assets but its "
                            "people make its partners rich?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
