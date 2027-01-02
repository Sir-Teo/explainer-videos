from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs29.common import (BG, DATA, HEAD, NO, PART, YES, grid_table, load, mono)


class HashUses(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.merkle()
        self.passwords()

    def way_in(self):
        with self.voiceover(
            "You've forgotten your password, so you click the link, and a minute later the site sends it to you. "
            "There it is, in plain letters. How helpful! <bookmark mark='a'/> But think about what that means. "
            "They've kept it. It's sitting in a list, next to everybody else's. <bookmark mark='b'/> One bad "
            "night, one thief, and the whole list is gone. <bookmark mark='c'/> A careful site can't tell you "
            "your password, because it doesn't know it. So how does it let you in?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope + key"), r"here is your password!"),
                B.Panel(picture("clipboard + key*4"), r"they kept everybody\textquotesingle s"),
                B.Panel(picture("mask > clipboard"), r"one thief takes the lot"),
                B.Panel(picture("door + ?"), r"how does it know you?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Hashes at work", r"What can a fingerprint prove?", lit=(1979, 2005, 2013), extra=((1979, r"Merkle's trees"), (2005, r"git"), (2013, r"Certificate Transparency"),
                                   (2015, r"Argon2")), part=PART, said="Chapter thirteen. Hashes at work.")

    def merkle(self):
        self.ask(r"A Merkle tree over a million items. \\ Proving one item is included takes...", [r"$20$ hashes",
                 r"$1000$ hashes", r"a million"], 0,
                 say="A Merkle tree over a million items. How many hashes prove that one item is in it?",
                 reveal="Twenty: one sibling per level.")
        m = load("merkle")
        head = label(r"A Merkle tree over eight commits", font_size=34).to_edge(UP, buff=0.3)
        levels = m["levels"]
        leaf = 2
        nodes = []
        pos = []
        ys = [-0.6, 0.4, 1.4, 2.4]
        for d, lvl in enumerate(levels):
            n = len(lvl)
            row, prow = [], []
            for i, h in enumerate(lvl):
                x = -5.9 + 11.8 * (i + 0.5) / n
                box = RoundedRectangle(width=1.25, height=0.42, corner_radius=0.08, stroke_color=GREY_B,
                                       stroke_width=1.3, fill_color=BG, fill_opacity=1).move_to([x, ys[d], 0])
                row.append(VGroup(box, mono(h, 15, WHITE).move_to(box)))
                prow.append(np.array([x, ys[d], 0]))
            nodes.append(row)
            pos.append(prow)
        edges = VGroup()
        for d in range(1, len(levels)):
            for i in range(len(levels[d])):
                for c in (2 * i, 2 * i + 1):
                    edges.add(Line(pos[d][i] + DOWN * 0.21, pos[d - 1][c] + UP * 0.21, color=GREY_D, stroke_width=1.4))
        leaves = VGroup(*[label(t.split(": ")[1], font_size=15, color=GREY_A).next_to(nodes[0][i], DOWN, buff=0.4)
                          for i, t in enumerate(m["leaves"])])
        lw = VGroup(*[Line(lf.get_top(), nodes[0][i].get_bottom(), color=GREY_D, stroke_width=1.2)
                      for i, lf in enumerate(leaves)])
        path, sibs = [], []
        i = leaf
        for d in range(len(levels)):
            path.append(nodes[d][i])
            if d < len(levels) - 1:
                sibs.append(nodes[d][i ^ 1])
            i //= 2
        hp = VGroup(*[SurroundingRectangle(p, color=YES, buff=0.04) for p in path])
        hs = VGroup(*[SurroundingRectangle(s, color=HEAD, buff=0.04) for s in sibs])
        bad = VGroup(*[SurroundingRectangle(p, color=NO, buff=0.04) for p in path])
        lines = VGroup(
            label(r"each node is the hash of its two children; \ the \textbf{root} commits to everything below it",
                  font_size=21, color=WHITE),
            label(rf"to prove \textit{{fix overflow}} is in the history: \ give its {m['proof_len']} siblings \ "
                  r"(gold); \ the verifier rehashes up to the root", font_size=21, color=HEAD),
            label(rf"$\log_2 n$ hashes for $n$ items: \ proof checks: \ {'valid' if m['valid'] else 'invalid'}; "
                  rf"\ change the commit: \ {'valid' if m['tampered'] else 'rejected'}", font_size=21, color=YES),
            label(r"git \ (Part 41), \ Certificate Transparency \ (Part 30), \ ZFS \ (Part 34), \ blockchains \ "
                  r"(Part 38)", font_size=21, color=DATA),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "Here's one good use. Publish a hash, and you can't change your mind about what's behind it. In 1979 "
            "Ralph Merkle did that for a whole pile of things at once. <bookmark mark='a'/> Hash each item. Then "
            "hash those in pairs, and again, until there's only one left at the top. It pins down everything "
            "below it. <bookmark mark='b'/> Now you can prove that one item is in the pile, here the commit that "
            "fixed an overflow, by showing just three other hashes. The other side only knows the top one. They "
            "work their way up, and compare. <bookmark mark='c'/> Ours checks out. Change one letter, and it "
            "doesn't. For a million items you'd show only twenty. <bookmark mark='d'/> You'll see this tree "
            "again: git keeps track of code like that, file systems guard your disks with it, and blockchains are "
            "built on it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(leaves), Create(lw), FadeIn(VGroup(*nodes[0])))
            vo.wait_until("a")
            self.play(Create(edges), FadeIn(VGroup(*[n for row in nodes[1:] for n in row])), FadeIn(lines[0]),
                      run_time=2.0)
            vo.wait_until("b")
            self.play(Create(hp), Create(hs), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(lines[2]))
            self.play(ReplacementTransform(hp, bad), leaves[leaf].animate.set_color(NO))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()


    def passwords(self):
        p = load("passwords")
        h = load("hashes")
        head = label(r"Storing passwords", font_size=34).to_edge(UP, buff=0.3)
        space = p["space_8_lower"]
        rows_ = {r["scheme"]: r for r in p["rows"]}
        data = [(r"SHA-256, \ once", h["hashlib_us"] * 1e-6, r"--"),
                (r"PBKDF2-SHA256 $\times$ 100{,}000", rows_["PBKDF2-SHA256 x 100,000"]["seconds"], r"--"),
                (r"PBKDF2-SHA256 $\times$ 600{,}000", rows_["PBKDF2-SHA256 x 600,000"]["seconds"], r"--"),
                (r"scrypt, \ $N = 2^{14}$", rows_["scrypt N=2^14, r=8"]["seconds"], r"16 MB")]

        def dur(s):
            if s < 3 * 86400:
                return rf"{s / 3600:.0f} hours"
            if s < 3 * 3.156e7:
                return rf"{s / 86400:.0f} days"
            return rf"{s / 3.156e7:,.0f} years".replace(",", "{,}")

        def per(s):
            return rf"{s * 1e6:.2f} $\mu$s" if s < 1e-3 else rf"{s * 1e3:.0f} ms"
        tab = grid_table([r"scheme", r"per guess", r"memory", r"every 8-letter password"],
                         [[n, per(s), m, dur(s * space)] for n, s, m in data],
                         widths=[4.2, 1.8, 1.4, 3.4], row_h=0.55, font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.5)
        for r in range(1, 5):
            tab.cells[r][3].set_color(NO if r == 1 else YES)
        tn = label(rf"measured on one CPU core; \ {space:,} lowercase 8-letter passwords".replace(",", "{,}"),
                   font_size=17, color=GREY_A).next_to(tab, DOWN, buff=0.15)
        lines = VGroup(
            label(r"never store passwords: \ store a random \textbf{salt} and $\mathrm{slow}(\mathit{salt}, "
                  r"\mathit{password})$", font_size=21, color=WHITE),
            label(r"salt: \ one hash per guess per user, \ and no precomputed tables \ (LinkedIn, 2012: \ unsalted "
                  r"SHA-1, \ most cracked)", font_size=21, color=HEAD),
            label(r"slow: \ an iteration count the defender pays once per login, \ and the attacker per guess",
                  font_size=21, color=DATA),
            label(r"memory-hard \ (scrypt, 2009; \ Argon2, 2015): \ GPUs have thousands of cores but little memory "
                  r"each", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "So how does a careful site let you in? <bookmark mark='a'/> It keeps only a hash of your password, "
            "with some random salt, and it uses a hash that's slow on purpose. When you log in, it does the same "
            "sum and compares. <bookmark mark='b'/> The salt is different for everyone, so a thief has to guess "
            "for each person separately. In 2012 LinkedIn lost six and a half million hashes without salt, and "
            "most of them were cracked. <bookmark mark='c'/> Why slow? We measured it. With a quick hash, one "
            "processor core tries every password of eight small letters in about a day. With a slow one, each "
            "guess takes a sixth of a second. You won't notice that when you log in. The thief would need more "
            "than a thousand years. <bookmark mark='d'/> But thieves buy graphics cards, and those do thousands "
            "of guesses at once. So the best ones, like Argon2, also need a lot of memory for each guess."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(tab), FadeIn(tn), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()
