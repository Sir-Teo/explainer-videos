from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry32.common import *  # noqa: F403

OFFSET = {"Amazon": UP, "JD.com": DOWN, "Alibaba": UP, "PDD (Temu)": UP, "Coupang": RIGHT, "MercadoLibre": RIGHT, "Sea (Shopee)": DOWN,
          "Carvana": UP, "Vipshop": LEFT, "DoorDash": DOWN, "Chewy": LEFT, "Wayfair": LEFT, "Shopify": UP, "eBay": UP, "Instacart": UP,
          "Etsy": DOWN, "Revolve": UP, "Global-e": UP, "Beyond (Overstock)": RIGHT, "Warby Parker": LEFT, "FIGS": DOWN, "Jumia": UP,
          "Allbirds": LEFT, "Zalando": UL, "Mercari": UP, "Meesho": DOWN, "Eternal (Zomato)": DOWN}
FLOOR = -0.24
WORLD = ("Europe", "Japan", "India")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who sells online, and who keeps the most?",
             "Chapter nine. The landscape, as of November 2026: shops, marketplaces, tools, delivery platforms and brands, "
             "from America and China to Europe, Japan and India, by size and by what they keep.", lit=("moat", "change"))
        self.scatter()
        board_beat(self, PART)
        self.map()

    def scatter(self):
        C = R["landscape"]["companies"]

        def lx(v):
            return np.log10(v)
        pa = viz.plot_axes([-1.0, 3.0], [FLOOR - 0.02, 0.30], x_length=10.0, y_length=4.9,
                           xticks=[lx(0.1), lx(1), lx(10), lx(100), lx(1000)], yticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3],
                           xfmt=lambda v: f"${10 ** v:g}bn", yfmt=lambda v: f"{100 * v:.0f}%",
                           ylabel="net income per dollar of revenue, median of the last five years", size=13).move_to([-0.3, -0.5, 0])
        xl = tx("revenue, latest year, $ at the Fed's 2025 average rates (log scale); rings: latest year only, from the "
                "company's own report", 13, GREY_B).next_to(pa.ax, DOWN, buff=0.45)
        if xl.width > 12:
            xl.scale_to_fit_width(12)
        groups: dict = {}
        for c in C:
            col = GROUP_COL[c["group"]]
            r = 0.05 + 0.02 * np.sqrt(c["rev"] / 10)
            y = max(c["margin"], FLOOR)
            d = Dot(pa.ax.c2p(lx(c["rev"]), y), radius=r, color=col, fill_opacity=0.85)
            if c["report"]:
                d.set_fill(col, opacity=0.2).set_stroke(col, width=2.5, opacity=1)
            name = c["name"] if c["margin"] >= FLOOR else f"{c['name']} ({100 * c['margin']:.0f}%)"
            lab = tx(name, 12, col, bold=True).next_to(d, OFFSET.get(c["name"], UP), buff=0.06)
            g_ = "world" if c["region"] in WORLD else c["group"]
            groups.setdefault(g_, VGroup()).add(VGroup(d, lab))
        order = ["mixed", "market", "shop", "tools", "delivery", "brand"]
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[g]), tx(GROUP_NAME[g], 12, GROUP_COL[g])).arrange(RIGHT, buff=0.06)
                       for g in order if g in groups]).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.95)
        hd = tx("E-commerce: size against what each company kept", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        zero = DashedLine(pa.ax.c2p(-1.0, 0), pa.ax.c2p(3.0, 0), color=GREY_B, stroke_width=1.5)
        src = source("Forms 10-K and 20-F via SEC company facts; Zalando's, Mercari's, Meesho's and Eternal's own results for "
                     "2025 or the year to March or June 2026", size=12)
        g = {c["name"]: c for c in C}
        L = R["landscape"]
        pc = lambda n: 100 * g[n]["margin"]  # noqa: E731
        beat(self,
             "The whole industry in one picture, every company's revenue in dollars, with yuan, euros, yen and rupees "
             "turned into dollars at 2025's average exchange rates. Up the side, net profit per dollar of revenue. Filled "
             "dots are a five-year median; rings are a single year, from companies that report outside America's filing "
             "system. <bookmark mark='a'/> The giants that do everything: Amazon kept a median "
             f"{pc('Amazon'):.1f} cents of each dollar over five years, MercadoLibre {pc('MercadoLibre'):.1f}, Sea "
             f"{pc('Sea (Shopee)'):.1f}. <bookmark mark='b'/> The pure marketplaces keep the most: PDD {pc('PDD (Temu)'):.0f} "
             f"cents, eBay {pc('eBay'):.0f}, Etsy {pc('Etsy'):.0f}, Alibaba {pc('Alibaba'):.1f}. <bookmark mark='c'/> The "
             f"shops that own their stock keep the least: JD.com {pc('JD.com'):.1f}, Coupang {pc('Coupang'):.1f}, Chewy "
             f"{pc('Chewy'):.1f}, and Wayfair a loss. <bookmark mark='d'/> Shopify, the toll road, {pc('Shopify'):.0f}. "
             "<bookmark mark='e'/> The delivery platforms, and <bookmark mark='f'/> the direct brands, most of them still "
             "losing money. <bookmark mark='g'/> And three more markets. Europe's Zalando, which sells fashion to "
             f"more than {L['zal_cust']:.0f} million customers, partly from its own stock and partly for the brands, kept "
             f"{pc('Zalando'):.1f} cents, a shop's margin. Japan's Mercari, a marketplace with a payments arm, kept "
             f"{pc('Mercari'):.0f}, a marketplace's. India's Meesho, a marketplace too but still building, lost "
             f"{-pc('Meesho'):.0f} cents in its year to March 2026; and Eternal, the owner of Zomato and of Blinkit, which "
             "delivers everyday goods within minutes, kept less than one, on revenue that nearly tripled once Blinkit began "
             "buying much of what it sells instead of taking a commission. The same lesson in every market: owning "
             "nothing pays best, once the market is yours.",
             base=[pa, xl, hd, key, zero, src],
             steps=[groups["mixed"], groups["market"], groups["shop"], groups["tools"], groups["delivery"], groups["brand"],
                    groups["world"]])

    def map(self):
        cols = [("Giants", CLOUD, ["Amazon", "Alibaba", "JD.com", "PDD (Pinduoduo, Temu)", "Walmart", "MercadoLibre", "Sea (Shopee)"]),
                ("Marketplaces", MARKET, ["eBay", "Etsy", "Rakuten", "Mercari", "Flipkart", "Meesho", "Zalando", "TikTok Shop"]),
                ("Shops online", SHOP, ["Coupang", "Wayfair", "Chewy", "Vipshop", "Shein", "Revolve"]),
                ("Tools", TOOLS, ["Shopify", "Global-e", "Stripe", "Adyen", "PayPal"]),
                ("Delivery", SUBS, ["DoorDash", "Instacart", "Meituan", "Uber Eats", "Eternal (Zomato, Blinkit)", "Swiggy"]),
                ("Direct brands", BRAND, ["Warby Parker", "FIGS", "Allbirds"])]
        gr = VGroup()
        for i, (title, col, names) in enumerate(cols):
            box = VGroup(tx(title, 16, col, bold=True), *[tx(n, 13, WHITE) for n in names]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            if box.width > 2.1:
                box.scale_to_fit_width(2.1)
            box.move_to([-6.2 + 2.2 * i, 2.2, 0], aligned_edge=UL)
            gr.add(box)
        note = tx("Names only where this film has not measured them: Rakuten, Flipkart, TikTok Shop, Shein, Stripe, Adyen, PayPal, "
                  "Meituan, Uber Eats and Swiggy; Walmart's online sales are in Part 31", 13, GREY_B).to_edge(DOWN, buff=0.6)
        if note.width > 13:
            note.scale_to_fit_width(13)
        beat(self,
             "Now the names behind the business, group by group. <bookmark mark='a'/> The giants, each a shop, a "
             "marketplace and more, three of them Chinese. <bookmark mark='b'/> The marketplaces, from eBay and Japan's "
             "Rakuten and Mercari to India's Flipkart and Meesho and Europe's Zalando. <bookmark mark='c'/> The shops that "
             "sell online from their own stock. <bookmark mark='d'/> The tools and payment firms behind independent shops. "
             "<bookmark mark='e'/> The delivery platforms, China's Meituan and India's Eternal and Swiggy among them. "
             "<bookmark mark='f'/> And the direct brands.",
             base=[head("The map of the business"), note], steps=list(gr))
