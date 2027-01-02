from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, flow_box, load, mono)


class Pki(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.chain()
        self.transparency()

    def way_in(self):
        with self.voiceover(
            "Somebody in a smart uniform rings your doorbell, says they've come about the gas, and holds up a "
            "badge with their photo on it. <bookmark mark='a'/> Very nice. But who says the badge is real? They "
            "do. <bookmark mark='b'/> So you close the door and phone the gas company. And you don't use the "
            "number on the badge. You use the one you had already. <bookmark mark='c'/> Every time you open your "
            "bank's website, your browser does that for you. Whose number does it ring?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("door",2.5),B.named(picture("person").scale_to_fit_height(1.8),"GAS",size=50),buff=0.8), r"who is at the door?"),
                B.Panel(picture("passport + ?"), r"who says it is real?"),
                B.Panel(picture("desk_phone"), r"ring a number you trust"),
                B.Panel(picture("browser > desk_phone > ?"), r"whose number does it ring?"),
            ])
        self.clear_scene()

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
            
            "A signature tells you which key was used. It doesn't tell you whose key it is. <bookmark mark='a'/> "
            "A certificate does: it says this key belongs to this name, and somebody has signed that. Here our "
            "website was signed for by one authority, and that one by a bigger one, called a root. <bookmark "
            "mark='b'/> Nobody signs for the root. That's the phone number you had already: your browser comes "
            "with a list of about a hundred and fifty of them. <bookmark mark='c'/> Our chain checks out. Change "
            "one letter of the name, and it doesn't. Sign your own, and it's refused, because no root stands "
            "behind it. <bookmark mark='d'/> So you trust the roots, they trust the ones in the middle, and those "
            "vouch for the website."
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
            
            
            
            "But look at the weak spot. <bookmark mark='a'/> Any root on that list can vouch for any website at "
            "all. So you're only as safe as the most careless one. <bookmark mark='b'/> In 2011 somebody broke "
            "into DigiNotar, a Dutch authority, and made certificates for Google. They were used to spy on people "
            "in Iran. Every browser threw DigiNotar out, and it went bankrupt. <bookmark mark='c'/> Then Ben "
            "Laurie and Adam Langley at Google had an idea: every certificate has to be written in a public log. "
            "<bookmark mark='d'/> The log is one of those hash trees. You can prove that a certificate is in it, "
            "and that nobody has gone back and changed the past. <bookmark mark='e'/> Since 2018 Chrome turns "
            "away certificates that aren't in a log, so a fake can't stay hidden. <bookmark mark='f'/> And since "
            "Let's Encrypt began in 2015, certificates have cost nothing. Now nearly every site has a padlock."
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
