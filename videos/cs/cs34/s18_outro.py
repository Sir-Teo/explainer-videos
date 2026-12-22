from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs34.common import (BG, BITS, DATA, HEAD, JRN, KERN, NO, PART, YES)


def tile(content, caption, color, TW=3.6, TH=2.3):
    frame = RoundedRectangle(width=TW + 0.3, height=TH + 0.75, corner_radius=0.15, stroke_color=GREY_D,
                             stroke_width=1.5, fill_color=BG, fill_opacity=1)
    if content.width > TW:
        content.scale_to_fit_width(TW)
    if content.height > TH:
        content.scale_to_fit_height(TH)
    content.move_to(frame.get_center() + UP * 0.25)
    cap = label(caption, font_size=22, color=color).move_to(frame.get_bottom() + UP * 0.3)
    return Group(frame, content, cap)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ Storage", font_size=38).to_edge(UP, buff=0.3)
        tiles = Group(
            tile(MathTex(r"475\times", font_size=56, color=NO), r"random against sequential", NO),
            tile(MathTex(r"\frac{1 + p}{2p}", font_size=56, color=DATA), r"flash's write amplification", DATA),
            tile(MathTex(r"2^k", font_size=60, color=HEAD), r"every crash point, \ checked", HEAD),
            tile(MathTex(r"\textsf{commit}", font_size=52, color=JRN), r"journals and replay", JRN),
            tile(MathTex(r"\frac{2}{1 - u}", font_size=56, color=YES), r"logs and their cleaners", YES),
            tile(MathTex(r"P \oplus Q", font_size=56, color=BITS), r"RAID, \ and real failure rates", BITS),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        with self.voiceover(
            "What we built in this part. A model of the disk, where reading in order is nearly five hundred times "
            "faster than reading at random, and a simulated flash drive with its translation layer and garbage "
            "collector. A Unix file system, crashed at every write and checked each time. The defences: careful "
            "ordering, journaling with its commit block, logs and their cleaners, copy-on-write trees with checksums, "
            "RAID and the failure rates disks really have. What fsync means, LSM trees, and PebbleOS reading the "
            "novels from a disk of its own."
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Why do checksums live in parent pointers?", r"They catch misdirected and lost writes"),
             (r"What do LSM trees trade?", r"Write, read and space amplification")],
            narration="Last checkpoint. Why do copy-on-write file systems keep checksums in the parent? And what do LSM designs trade against each other?",
            answers_narration="A parent's checksum catches lost and misdirected writes. And write, read and space "
                              "amplification: no design wins all three.")

    def payoffs(self):
        card = payoff_card([
            (r"write-ahead logging, \ ARIES, \ B+ trees and LSM trees in a database", [35]),
            (r"replication: \ copies on other machines, \ quorums", [39]),
            (r"object storage and its durability, \ in dollars", [45]),
            (r"the partitioned log: \ streams built on sequential writes", [46]),
            (r"availability arithmetic and failure in production", [50]),
        ], font_size=23)
        with self.voiceover(
            "Where this comes back. Part 35's database keeps a write-ahead log, recovers with ARIES, and indexes with "
            "B-plus trees and this part's LSM trees. Part 39 puts copies on other machines, because one machine's "
            "disks are never enough. Part 45 prices durability in the cloud. Part 46 builds streaming systems on the "
            "partitioned log, the sequential write at datacenter scale. And Part 50 does availability arithmetic "
            "with the failure rates of chapter 12."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"file systems", r"ext4 or XFS by default; \ ZFS or btrfs when you want checksums and snapshots"),
            (r"durability", r"write a new file, \ fsync it, \ rename it, \ fsync the directory; \ never retry a "
                            r"failed fsync"),
            (r"flash", r"leave spare space, \ keep TRIM on, \ watch the wear counters; \ write sequentially when you "
                       r"can"),
            (r"redundancy", r"RAID 6 or mirrors for big disks; \ scrub regularly; \ RAID is not a backup"),
            (r"engines", r"LSM for write-heavy data, \ B-trees for reads; \ tune compaction for the workload"),
        ])
        with self.voiceover(
            "In practice. Use ext4 or XFS unless you need checksums and snapshots, which ZFS and btrfs give. To "
            "replace a file durably, write a new one, fsync it, rename it over the old, and fsync the directory; and "
            "if fsync ever fails, treat the data as lost. Leave flash some spare room, keep TRIM on, and watch its "
            "wear. Protect large disks with RAID 6 or mirrors, scrub them, and remember that RAID is not a backup: it "
            "faithfully copies your mistakes. And pick an LSM engine for write-heavy data, a B-tree for read-heavy, "
            "and tune compaction to the workload."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Derive the average seek of the square-root model: \ show $E\sqrt{|U - V|} = 8/15$ for independent "
            r"uniform $U, V$.",
            r"Show that a flash collector whose victims hold on average a fraction $u$ of live pages has write "
            r"amplification $1/(1 - u)$, \ and that LFS's cleaner, \ which also reads each segment, \ has write cost "
            r"$2/(1 - u)$.",
            r"Show that ordered journaling with a commit block leaves, \ after any crash and replay, \ either the old "
            r"file system or the new one.",
            r"For RAID 6, \ derive the formula that recovers two lost data blocks from $P$ and $Q$.",
            r"\textit{Build.} \ Give PebbleOS a \texttt{write} system call for files, \ allocating blocks with "
            r"\texttt{bread} and a bitmap; \ crash-test it with the checker.",
            r"$\bigstar$ \textit{Research.} \ Minimum flushes: \ for each PebbleFS operation, \ find the fewest "
            r"flushes \ (and a write order) \ so that every crash state is at worst a leak; \ is there a "
            r"polynomial algorithm from the dependency graph?",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: teach PebbleOS to write files, and crash-test your code with our checker. The last, marked with "
            "a star, is a research problem: the fewest flushes that make each operation safe, which careful ordering "
            "only approximates."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time, Part 35: Databases. In 1970 Codd said that programs should say what data they want, never how "
            "to find it. <bookmark mark='a'/> From that came relational algebra, an optimizer that searches for the cheapest plan, <bookmark mark='b'/> and "
            "transactions that let thousands of users act as if each were alone, even through crashes, using this "
            "part's log. <bookmark mark='c'/> The Job becomes one line of SQL. Part 35, Databases."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.box(r"what", YES, 90), B.crossed(pix.box(r"how", GREY_B, 90)), B.named(label(r"Codd", font_size=76, color=HEAD), r"1970", GREY_A, 54), buff=0.8), r"say what you want, never how to get it", HEAD),
                B.Panel(B.row(pix.tree((r"$\Join$", (r"$\sigma$", "R"), "S"), dx=1.5, dy=1.1, color=DATA, r=0.45, size=48), pix.math(r"\equiv", WHITE, 130), pix.tree((r"$\sigma$", (r"$\Join$", "R", "S")), dx=1.5, dy=1.1, color=DATA, r=0.45, size=48), buff=0.9), r"many plans for one question: find the cheapest", DATA),
                B.Panel(B.row(B.people(9, DATA, h=0.9, cols=3), B.arrow(), D.server_rack(2.8), B.pic("shield_check", 2.0), buff=0.7), r"thousands at once, each as if alone", YES),
                B.Panel(B.row(D.bookshelf(2.6), B.arrow(), pix.mono("SELECT word, COUNT(*) ...", KERN, 54), buff=0.6), r"the Job, in one line", KERN),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Arpaci-Dusseau and Arpaci-Dusseau, \textit{Operating Systems: Three Easy Pieces}, \ persistence",
             r"Petrov, \textit{Database Internals}, \ part I; \ Giampaolo, \textit{Practical File System Design}",
             r"McKusick and Neville-Neil, \textit{The Design and Implementation of the FreeBSD Operating System}"],
            [r"McKusick et al. \ (1984); \ Ganger and Patt \ (1994); \ Hagmann \ (1987); \ Rosenblum and Ousterhout "
             r"\ (1992)",
             r"Patterson, Gibson and Katz \ (1988); \ Schroeder and Gibson \ (2007); \ Bairavasundaram et al. \ "
             r"(2007, \ 2008)",
             r"Agrawal et al. \ (2008); \ Pillai et al. \ (2014); \ O'Neil et al. \ (1996); \ Athanassoulis et al. \ "
             r"(2016)",
             r"Chen et al., \ FSCQ \ (2015); \ Dayan et al., \ Monkey \ (2017); \ Bj{\o}rling et al., \ ZNS \ (2021)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
