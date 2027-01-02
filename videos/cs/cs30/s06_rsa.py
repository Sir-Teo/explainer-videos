from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono)


class Rsa(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.toy()
        self.why()
        self.real()
        self.textbook()

    def way_in(self):
        with self.voiceover(
            "There's a letterbox in your front door. The whole street can push a letter through it, and nobody "
            "has to ask you for a key. <bookmark mark='a'/> But only you can open the door and read what's there. "
            "<bookmark mark='b'/> Anybody can put something in, and one person can take it out. Ordinary keys "
            "aren't like that. If a key locks a drawer, it opens it too. <bookmark mark='c'/> How do you build a "
            "letterbox out of numbers?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope*3 > door"), r"anybody can post a letter"),
                B.Panel(picture("key > door"), r"only you can open it"),
                B.Panel(picture("key = key"), r"one key locks and unlocks"),
                B.Panel(B.row(B.pic("door",2.5),B.say_("?","#FFD166",150),B.say_(r"$n = p\,q$","#FFD166",120),buff=0.6), r"a letterbox made of numbers?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"RSA", r"Can a key be public and still lock a secret?", lit=(1977,), extra=((1977, r"Rivest, \ Shamir, \ Adleman"),), part=PART, said="Chapter five. RSA.")

    def toy(self):
        self.ask(r"RSA publishes $n$ and $e$. \\ Computing the private $d$ needs...", [r"$n$ alone",
                 r"the primes $p$ and $q$"], 1,
                 say="RSA publishes n and e. What does it take to compute the private exponent d?",
                 reveal="The primes p and q. Factor n, and RSA falls.")
        s = load("rsa")["small"]
        head = label(r"RSA with small numbers", font_size=34).to_edge(UP, buff=0.3)
        rows = [(r"pick two primes", rf"$p = {s['p']}$, \ $q = {s['q']}$", WHITE),
                (r"multiply", rf"$n = pq = {s['n']}$ \ (public)", DATA),
                (r"count the coprimes", rf"$\varphi(n) = (p-1)(q-1) = {s['phi']}$ \ (secret)", GREY_A),
                (r"public exponent", rf"$e = {s['e']}$, \ with $\gcd(e, \varphi) = 1$", DATA),
                (r"private exponent", rf"$d = e^{{-1}} \bmod \varphi = {s['d']}$ \ (chapter 2's Euclid)", HEAD),
                (r"encrypt", rf"$c = m^e \bmod n$: \ $m = {s['m']}$ $\to$ $c = {s['c']}$", YES),
                (r"decrypt", rf"$m = c^d \bmod n$: \ ${s['c']}^{{{s['d']}}} \bmod {s['n']} = {s['m']}$", YES)]
        tab = VGroup()
        for a, b, c in rows:
            tab.add(VGroup(label(a, font_size=21, color=GREY_B), label(b, font_size=24, color=c)))
        for r in tab:
            r[1].next_to(r[0], RIGHT, buff=0.5)
        tab.arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(head, DOWN, buff=0.5)
        for r in tab:
            r[1].set_x(r[0].get_left()[0] + 3.4 + r[1].width / 2)
        note = label(r"anyone may encrypt with $(n, e)$; \ only the holder of $d$ \ (who knows $p$ and $q$) \ can "
                     r"decrypt", font_size=22, color=YES).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "The next year Ron Rivest, Adi Shamir and Leonard Adleman built the letterbox. <bookmark mark='a'/> "
            "Pick two primes, here sixty-one and fifty-three. Multiply them: three thousand two hundred and "
            "thirty-three. Everybody may know that. <bookmark mark='b'/> Now count the numbers below it that "
            "share no factor with it. If you know the two primes, that's easy: three thousand one hundred and "
            "twenty. <bookmark mark='c'/> Choose a public number, seventeen, and find its partner on that clock. "
            "There it is again: two thousand seven hundred and fifty-three. Keep that one to yourself. <bookmark "
            "mark='d'/> To post the message sixty-five, raise it to the power seventeen: two thousand seven "
            "hundred and ninety. To read it, raise that to your secret power, and sixty-five comes back. "
            "<bookmark mark='e'/> To find your secret number, a thief would need those two primes."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab[0]), FadeIn(tab[1]))
            vo.wait_until("b")
            self.play(FadeIn(tab[2]))
            vo.wait_until("c")
            self.play(FadeIn(tab[3]), FadeIn(tab[4]))
            vo.wait_until("d")
            self.play(FadeIn(tab[5]))
            self.play(FadeIn(tab[6]))
            vo.wait_until("e")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()

    def why(self):
        with self.voiceover(
            
            "Why does the message come back? <bookmark mark='a'/> Multiply the public number and its partner, and "
            "you get one more than a whole number of trips round the ring. <bookmark mark='b'/> So raising to one "
            "and then the other takes you round and round, back to the start, and then one step further. That one "
            "step is the message. <bookmark mark='c'/> For the very few messages that share a factor with n, you "
            "check the two primes separately, and it still works. <bookmark mark='d'/> We're betting that without "
            "the secret, nobody can go backwards. <bookmark mark='e'/> If you can split n into its primes, you "
            "can. Is there an easier way in? Nobody knows, even now."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.math("m", YES, 150), B.arrow(), pix.math("m^e", NO, 150), B.arrow(), pix.math("m", YES, 150), buff=0.6), r"why does it come back?", HEAD),
                B.Panel(pix.math((("e\\,d", HEAD), ("\\;=\\;1 + k\\,", WHITE), ("\\varphi(n)", LAM)), 170), r"$d$ undoes $e$, up to a multiple of $\varphi(n)$", WHITE),
                B.Panel(pix.math((("m^{ed}", NO), ("=", GREY_A), ("m", YES), ("\\cdot(", GREY_A), ("m^{\\varphi(n)}", LAM), (")^k", GREY_A), ("=", GREY_A), ("m", YES)), 120), r"Euler: this factor is 1, and $m$ is left", YES),
                B.Panel(B.row(pix.box(r"mod $p$", DATA, 64), label("+", font_size=100), pix.box(r"mod $q$", LAM, 64), B.arrow(), pix.box(r"mod $n$", HEAD, 64), buff=0.5), r"the rare exceptions: two checks, then combine", HEAD),
                B.Panel(B.row(pix.math(r"m^e", NO, 150), VGroup(a := B.arrow(1.8), pix.cross(0.7).move_to(a)), pix.math("m", YES, 150), buff=0.8), r"without $d$, nobody can take the root", NO),
                B.Panel(B.row(pix.box(r"factor $n$", DATA, 60), B.arrow(), pix.box(r"break RSA", NO, 60), B.arrow().rotate(PI), label("?", font_size=160, color=HEAD), buff=0.5), r"is there an easier way? unknown", DATA),
            ])
        self.clear_scene()

    def real(self):
        r = load("rsa")
        head = label(r"A real key, \ from scratch", font_size=34).to_edge(UP, buff=0.3)
        tab = grid_table([r"step", r"measured"], [
            [r"random odd 1024-bit numbers tried until one is prime", r", \ ".join(str(c) for c in r["cands"]) +
             rf" \ (expected about {r['expected_cands']:.0f})"],
            [r"Miller--Rabin \ (Part 20), \ 40 rounds per survivor", r"under half a second per prime"],
            [r"a 2048-bit key: \ $n$, \ $e = 65537$, \ $d$", rf"{r['keygen_s']:.1f} s"],
            [r"decrypt: \ $c^d \bmod n$ directly", rf"{r['plain_ms']:.0f} ms"],
            [r"decrypt with CRT: \ mod $p$ and mod $q$, \ then combine", rf"{r['crt_ms']:.1f} ms \ "
                                                                         rf"({r['plain_ms'] / r['crt_ms']:.1f}$\times$ faster)"],
        ], widths=[6.6, 4.6], row_h=0.6, font_size=21, mono_cols=())
        tab.next_to(head, DOWN, buff=0.5)
        nl = VGroup(label(r"$n$ = ", font_size=22, color=GREY_A), mono(r["n_hex"] + "...", 20, DATA)).arrange(
            RIGHT, buff=0.15).next_to(tab, DOWN, buff=0.45)
        lines = VGroup(
            label(r"primes are common: \ about one in $\ln 2^{1024} \approx 710$ numbers, \ one in 355 odd ones",
                  font_size=21, color=WHITE),
            label(r"the CRT works with half-size numbers: \ about four times less work, \ the reason every library "
                  r"keeps $p$ and $q$", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            
            "Real primes here have a thousand bits or more. <bookmark mark='a'/> To find one, pick a big odd "
            "number at random, and test it. At that size about one odd number in three hundred and fifty-five is, "
            "so you don't wait long. Ours took three hundred and fifty-four tries, then ninety-nine, then three "
            "hundred and sixty. <bookmark mark='b'/> A whole key took less than a second. <bookmark mark='c'/> "
            "Reading a message takes twenty-nine milliseconds. But you know the two primes, so you can do the sum "
            "on two smaller clocks and put the answers together. That takes nine."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[1], *tab.cells[2])), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[3])), FadeIn(nl))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[4], *tab.cells[5])), FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def textbook(self):
        r = load("rsa")
        head = label(r"Textbook RSA is not secure", font_size=34).to_edge(UP, buff=0.3)
        lines = VGroup(
            label(r"\textbf{deterministic}: \ the same message gives the same ciphertext \ (Part 29: \ not "
                  r"CPA-secure)", font_size=22, color=NO),
            label(r"\textbf{malleable}: \ $(c \cdot 2^e)^d = 2m$: \ multiply the ciphertext, \ multiply the message",
                  font_size=22, color=NO),
            label(rf"ours: \ \texttt{{PAY BOB \$100}} as a number, \ times $2^e$, \ decrypts to exactly twice it: \ "
                  rf"{'yes' if r['doubled_ok'] else 'no'}", font_size=22, color=WHITE),
            label(r"\textbf{OAEP} \ (Bellare and Rogaway, 1994): \ pad with randomness through two hash-based masks "
                  r"before encrypting", font_size=22, color=YES),
            label(rf"two encryptions of the same message now differ: \ {'yes' if r['oaep_differ'] else 'no'}; \ and "
                  rf"it decrypts to \texttt{{{r['oaep_back'].replace('$', chr(92) + '$')}}}", font_size=22,
                  color=YES),
            label(r"\textbf{signing}: \ $\sigma = H(m)^d$, \ checked as $\sigma^e = H(m)$: \ hash first, \ or "
                  r"$\sigma_1 \sigma_2$ signs $m_1 m_2$", font_size=22, color=HEAD),
            label(r"our hash-and-sign encoding is educational; \ standard signatures use RSA-PSS",
                  font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.24).next_to(head, DOWN, buff=0.55)
        with self.voiceover(
            
            
            "But please don't use it like that. <bookmark mark='a'/> The same letter always looks the same, so an "
            "attacker can post their own guesses and compare. <bookmark mark='b'/> And a stranger can change "
            "what's inside. Multiply the locked message by the right number, and the one inside doubles. "
            "<bookmark mark='c'/> We locked up: pay Bob one hundred dollars. We multiplied, and out came exactly "
            "twice the number. <bookmark mark='d'/> The cure is called OAEP, from Mihir Bellare and Phillip "
            "Rogaway. It stirs fresh random bits into the message first. <bookmark mark='e'/> Now the same "
            "message looks different each time, and it still comes back. <bookmark mark='f'/> You can also run "
            "the whole thing backwards, and that gives you a signature: only you could have made it, and anyone "
            "can check it. Hash the message first, or the doubling trick works there too. <bookmark mark='g'/> "
            "And use a tested library."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()
