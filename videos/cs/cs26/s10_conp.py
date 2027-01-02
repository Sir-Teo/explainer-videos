from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class CoNp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.conp()
        self.pratt()
        self.ph()

    def way_in(self):
        with self.voiceover(
            "Somebody says there's a mouse in the house. They show you one, and that's settled. <bookmark "
            "mark='a'/> Somebody else says there's no mouse. What could they show you? An empty kitchen proves "
            "nothing about the attic. <bookmark mark='b'/> It's one question, and only one of its answers is easy "
            "to prove. <bookmark mark='c'/> And yet for some questions, even the no comes with a short proof. "
            "Which ones?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("rat > house"), r"here's the mouse"),
                B.Panel(picture("house > magnifier > ?"), r"how do you show no mouse?"),
                B.Panel(B.row(B.say_(r"yes","#4ADE80",130),B.say_(r"or","#9CA3AF",80),B.say_(r"no","#FF7A7A",130),buff=0.9), r"only one is easy to prove"),
                B.Panel(picture("clipboard > ?"), r"a short proof of no?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"coNP and the polynomial hierarchy", r"Can a no-answer have a short proof?", lit=(1975, 2002), extra=((1975, r"Pratt"), (2002, r"AKS")), part=PART, said="Chapter nine. coNP and the polynomial hierarchy.")

    def conp(self):
        head = label(r"coNP: \ problems whose \textbf{no}-answers have short proofs", font_size=32).to_edge(UP,
                                                                                                 buff=0.35)
        np_ = Ellipse(width=5.0, height=3.4, color=HEAD).set_fill(HEAD, 0.05).shift(LEFT * 4.2 + DOWN * 0.4)
        co = Ellipse(width=5.0, height=3.4, color=LAM).set_fill(LAM, 0.05).shift(LEFT * 1.6 + DOWN * 0.4)
        p_ = Ellipse(width=1.4, height=1.0, color=DATA).set_fill(DATA, 0.2).move_to(LEFT * 2.9 + DOWN * 0.4)
        labs = VGroup(label(r"NP", font_size=24, color=HEAD).move_to(np_.get_center() + LEFT * 1.6 + UP * 0.9),
                      label(r"coNP", font_size=24, color=LAM).move_to(co.get_center() + RIGHT * 1.4 + UP * 0.9),
                      label(r"P", font_size=22, color=DATA).move_to(p_))
        ex = VGroup(label(r"SAT", font_size=18, color=HEAD).move_to(np_.get_center() + LEFT * 1.4 + DOWN * 0.4),
                    label(r"TAUTOLOGY", font_size=18, color=LAM).move_to(co.get_center() + RIGHT * 1.2 + DOWN * 0.4),
                    label(r"factoring", font_size=18, color=YES).move_to(p_.get_center() + UP * 0.85))
        VGroup(np_, co, p_, labs, ex).scale(0.8).move_to(LEFT * 3.7 + DOWN * 0.4)
        lines = VGroup(
            flush('general-formula tautology: \\\\ falsifying assignments certify no; \\\\ brute force is one upper bound', font_size=21,
                  color=WHITE),
            flush(r"NP = coNP? \ Unknown; \ most believe not. \\ It would follow from P = NP", font_size=21,
                  color=NO),
            flush(r"NP $\cap$ coNP: \ both answers have proofs. \\ Factoring lives here", font_size=21, color=YES),
            flush('NP-complete in coNP would give \\\\ NP = coNP; factoring is probably \\\\ not NP-complete', font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.5 + DOWN * 0.2)
        fit_right(lines)
        with self.voiceover(
            
            "In NP, every yes has a short proof. <bookmark mark='a'/> Turn that round. If every no has a short "
            "proof, the problem is in coNP. <bookmark mark='b'/> Here's one: is this formula true whatever values "
            "you choose? One bad set of values proves a no. For a yes, nobody knows a short proof that always "
            "works. <bookmark mark='c'/> Are the two classes the same? Nobody knows. If P equals NP, they are. "
            "<bookmark mark='d'/> Some questions are in both, and whether a number has a factor below some limit "
            "is one of them. If an NP-complete problem were ever found in both, the two classes would be equal."
        ) as vo:
            self.play(FadeIn(head), FadeIn(np_), FadeIn(co), FadeIn(p_), FadeIn(labs), FadeIn(ex[:2]))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(ex[2]), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()

    def pratt(self):
        self.ask(r"Is there a short, checkable proof \\ that a number is prime?", [r"no", r"yes"], 1,
                 say="A factor is a short proof that a number is composite. Is there a short proof that a number is prime?",
                 reveal="Yes: Pratt's certificate, from 1975. Primality is in NP and in coNP.")
        d = load("pratt")
        head = label(r"Why factoring is in NP $\cap$ coNP", font_size=32).to_edge(UP, buff=0.35)
        N = d["N"]
        a, b = d["N_factors"]
        yes = VGroup(
            label('does $N\\ge2$ have a divisor $2\\le d\\le k<N$?', font_size=22, color=WHITE),
            label(rf"$N$ = {N}", font_size=22, color=DATA),
            flush(rf"certificate: \ the factorization {a} $\times$ {b}, \\ and proofs that both are prime",
                  font_size=21, color=YES),
            flush(r"that one certificate answers yes \textbf{and} no, \\ for every $k$", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(LEFT, buff=0.7).shift(UP * 0.8)
        tree = d["tree"]
        rows = VGroup()
        for t in tree[:14]:
            txt = rf"{t['p']}" + (rf"\ \ (witness $g$ = {t['g']})" if t["g"] else r"")
            rows.add(label(txt, font_size=17, color=[HEAD, DATA, LAM, GREY_A][min(t["depth"], 3)]).shift(
                RIGHT * 0.4 * t["depth"]))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        for r, t in zip(rows, tree[:14]):
            r.shift(RIGHT * 0.4 * t["depth"])
        more = label(r"\ldots", font_size=18, color=GREY_A).next_to(rows, DOWN, buff=0.05).align_to(rows, LEFT)
        right = VGroup(label(r"a \textbf{Pratt certificate} \ (1975) \ that $2^{61} - 1$ is prime", font_size=20,
                             color=WHITE), rows, more).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        right.to_edge(RIGHT, buff=0.6).align_to(yes, UP)
        fit_right(right)
        notes = VGroup(
            label('modulo $p$: $g^{p-1}\\equiv1$ and $g^{(p-1)/q}\\not\\equiv1$ for every certified prime $q\\mid p-1$', font_size=20, color=GREY_A),
            label(rf"complete tree: {d['checks']} certificate nodes; \\ separate arithmetic check: {d['reference']['modular_powers']} modular powers", font_size=20, color=YES),
            label(r"since 2002 primality is in P anyway \ (AKS); \ but the certificate is the idea behind NP "
                  r"$\cap$ coNP", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Here's the factor question. <bookmark mark='a'/> Does N have a divisor between two and k? One "
            "doesn't count. <bookmark mark='b'/> Show the full list of its prime factors. If the smallest is at "
            "most k, the answer is yes, and otherwise it's no. One piece of evidence proves both. <bookmark "
            "mark='c'/> But you also have to prove that those factors really are prime. Vaughan Pratt found how. "
            "You give one special number and the prime factors of p minus one, and then you prove that those are "
            "prime, and so on down. <bookmark mark='d'/> This is the whole proof for two to the sixty-first minus "
            "one, and we checked every line. <bookmark mark='e'/> Since then, testing for primes has turned out "
            "to be in P anyway. Finding the factors is still out of reach."
        ) as vo:
            self.play(FadeIn(head), FadeIn(yes[0]), FadeIn(yes[1]))
            vo.wait_until("b")
            self.play(FadeIn(yes[2]), FadeIn(yes[3]))
            vo.wait_until("c")
            self.play(FadeIn(right[0]), FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.1), FadeIn(more), FadeIn(notes[1]))
            vo.wait_until("e")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def ph(self):
        head = label(r"The polynomial hierarchy", font_size=34).to_edge(UP, buff=0.3)
        rungs = [
            (r"P", r"polynomial-time predicate", DATA),
            (r"NP = $\Sigma_1^p$", r"$\exists c$: certificate", HEAD),
            (r"coNP = $\Pi_1^p$", r"$\forall c$: dual predicate", LAM),
            (r"$\Sigma_2^p$", r"$\exists u\,\forall v$: predicate", NO),
            (r"$\Pi_2^p$", r"$\forall u\,\exists v$: predicate", NO),
        ]
        positions = [(0,-0.7),(-3.4,0.7),(3.4,0.7),(-3.4,2.0),(3.4,2.0)]
        ladder = VGroup()
        for (nm,ex,col),(x,y) in zip(rungs,positions):
            box = RoundedRectangle(width=2.0,height=0.6,corner_radius=0.08,color=col).set_fill(col,0.15)
            title = label(nm,font_size=20,color=col).move_to(box)
            detail = label(ex,font_size=17,color=WHITE).next_to(box,DOWN,buff=0.12)
            item = VGroup(box,title,detail)
            if item.width > 6.1: item.width = 6.1
            ladder.add(item.move_to([x,y,0]))
        notes = VGroup(
            label('polynomially bounded BIT LENGTH for each quantified string; NP/coNP are duals on level 1', font_size=20, color=WHITE),
            label('$\\Sigma_k^p=\\Pi_k^p$ collapses PH to level $k$; P = NP collapses it to P',
                  font_size=20, color=NO),
            label(r"so ``the hierarchy is infinite'' \ is a stronger bet than P $\ne$ NP, \ and theorists use it: \ "
                  r"Karp--Lipton \ (1980)", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "You can stack these questions up. <bookmark mark='a'/> There's something that works: that's NP. "
            "<bookmark mark='b'/> Everything works: that's coNP. They sit side by side on the first floor. "
            "<bookmark mark='c'/> On the second floor you ask: is there a move of mine that works against every "
            "move of yours? Its mirror image stands beside it. <bookmark mark='d'/> Each move may be as long as a "
            "polynomial number of bits, so there are exponentially many to choose from. <bookmark mark='e'/> The "
            "floors go on up. If the two sides of any floor turn out to be the same, everything above falls down "
            "to that floor. And if P equals NP, the whole tower falls to the ground. Nobody has proved any of "
            "these different."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(ladder[0]),FadeIn(ladder[1]))
            vo.wait_until("b")
            self.play(FadeIn(ladder[2]))
            vo.wait_until("c")
            self.play(FadeIn(ladder[3]),FadeIn(ladder[4]),FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(FadeIn(notes[1]))
            vo.wait_until("e")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()
