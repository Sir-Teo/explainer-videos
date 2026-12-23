from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, flow_box, load, mono)


class Pki(WatchScene):
    def construct(self):
        self.card()
        self.chain()
        self.transparency()

    def card(self):
        self.chapter(11, r"Certificates and trust", r"Whose public key is this?", lit=(1988, 2011, 2013), extra=((1988, r"X.509"), (2011, r"DigiNotar"), (2013, r"Certificate Transparency"),
                                   (2015, r"Let's Encrypt")), part=PART, said="Chapter eleven. Certificates, and trust.")

    def chain(self):
        k = load("pki")
        head = label(r"A chain of signatures", font_size=34).to_edge(UP, buff=0.3)
        names = k["chain"]
        boxes = VGroup(*[flow_box(rf"\texttt{{{n}}}", c, w=4.6, h=0.8, font=20) for n, c in
                         zip(names, (YES, HEAD, DATA))]).arrange(UP, buff=0.8).next_to(head, DOWN, buff=0.5).to_edge(
            LEFT, buff=1.2)
        tags = VGroup(label(r"leaf: \ the website's key", font_size=18, color=YES),
                      label(r"intermediate CA", font_size=18, color=HEAD),
                      label(r"root CA: \ built into the browser", font_size=18, color=DATA))
        for t, b in zip(tags, boxes):
            t.next_to(b, RIGHT, buff=0.3)
        arrows = VGroup(*[Arrow(boxes[i + 1].get_bottom(), boxes[i].get_top(), buff=0.06, stroke_width=2.5,
                                color=GREY_B) for i in range(2)])
        sl = VGroup(*[label(r"signs", font_size=16, color=GREY_A).next_to(a, LEFT, buff=0.1) for a in arrows])
        checks = VGroup(
            label(rf"the chain verifies: \ {'yes' if k['ok'] else 'no'}", font_size=22, color=YES),
            label(rf"change the leaf's name: \ {'yes' if k['tampered'] else 'rejected'}", font_size=22, color=NO),
            label(rf"a self-made certificate for the same name: \ {'yes' if k['self_signed'] else 'rejected'}",
                  font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=1.1)
        note = label(r"a certificate: \ ``this public key belongs to this name'', \ signed by someone you already "
                     r"trust", font_size=21, color=WHITE).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "A signature tells you which key signed. It does not tell you whose key that is. <bookmark mark='a'/> A "
            "certificate binds a name to a public key, and is signed by a certificate authority. Here the website "
            "pebble dot example has a key, certified by an intermediate authority, which is certified in turn by a "
            "root authority. <bookmark mark='b'/> The root's key is not certified by anyone: it ships inside your "
            "browser or operating system, in a list of about a hundred and fifty root certificates. <bookmark mark='c'/> Our "
            "chain, signed with our ECDSA, verifies. Change one character of the website's name and the signature "
            "fails. A certificate the attacker signs with their own key fails too, because no trusted root vouches "
            "for it. <bookmark mark='d'/> So trust is delegated: you trust the roots, the roots trust the "
            "intermediates, and they vouch for websites."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(boxes[0]), FadeIn(tags[0]))
            self.play(FadeIn(boxes[1]), FadeIn(tags[1]), GrowArrow(arrows[0]), FadeIn(sl[0]))
            vo.wait_until("b")
            self.play(FadeIn(boxes[2]), FadeIn(tags[2]), GrowArrow(arrows[1]), FadeIn(sl[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(c) for c in checks], lag_ratio=0.5))
            vo.wait_until("d")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()

    def transparency(self):
        self.ask(r"Hundreds of trusted roots. One is careless. \\ Which sites are at risk?", [r"its own customers",
                 r"every website"], 1,
                 say="Your browser trusts hundreds of certificate authorities. One of them is careless. Which websites are at risk?",
                 reveal="Every website: any root can certify any name.")
        with self.voiceover(
            "The weakness of this system is its breadth. <bookmark mark='a'/> Any trusted root can certify any name, so "
            "the least careful authority sets the security of every website. <bookmark mark='b'/> In 2011 the Dutch "
            "authority DigiNotar was broken into, and certificates for google dot com, signed by a trusted root, were "
            "used to intercept users in Iran. DigiNotar was removed from every browser and went bankrupt. <bookmark "
            "mark='c'/> The response, from Ben Laurie and Adam Langley at Google, was Certificate Transparency: every "
            "certificate must be recorded in public, append-only logs. <bookmark mark='d'/> The logs are Part 29's "
            "Merkle trees. A short proof shows that a certificate is in the log, and another that the log has only ever "
            "grown, never been rewritten. <bookmark mark='e'/> Since 2018 Chrome rejects certificates that cannot prove "
            "they were logged, so a misissued certificate can no longer be used in secret. <bookmark mark='f'/> And "
            "since Let's Encrypt began issuing free, automated certificates in 2015, most of the web has moved to "
            "HTTPS."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "were used to", "c", "d", "e", "And since Let's"], [
                B.Panel(pix.graph({"root": (0, 1.6), "a": (-3, 0), "b": (0, 0), "c": (3, 0)}, [("root", "a"), ("root", "b"), ("root", "c")], lit=("root",), names={"a": "", "b": "", "c": ""}, r=0.6), r"trust runs down from a few names"),
                B.Panel(B.pair(D.certificate(2.8, title=""), B.say_(r"?", "#FF7A7A"), B.pic("world"), h=2.2, w=3.0, buff=0.6), r"any of them can vouch for any site"),
                B.Panel(B.row(B.pic("chain_break"), B.named(B.pair(B.say_(r"2011", "#4CD98A")), r"DigiNotar", size=40), buff=0.9), r"one is broken into"),
                B.Panel(B.pair(B.pic("envelope"), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"and mail in Iran is read"),
                B.Panel(B.then(B.pair(D.certificate(2.8, title="")), B.pair(D.newspaper(2.4))), r"the cure: every certificate in public"),
                B.Panel(pix.tree(("", ("", "", ""), ("", "", "")), lit=(0,)), r"a log that can only grow"),
                B.Panel(B.pair(B.pic("browser"), B.crossed(D.certificate(2.8, title="")), h=2.6, w=3.6, buff=0.7), r"since 2018: not in the log, not accepted"),
                B.Panel(B.pair(B.say_(r"\$0", "#FFD166"), B.pic("lock"), B.pic("browser"), h=2.2, w=3.0, buff=0.6), r"free certificates, and the web locks its doors"),
            ])
        self.clear_scene()
