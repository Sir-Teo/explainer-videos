# Industry, Built: Part 58, The Giants

Part 58 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the third of Act X, *Systems*. It asks: why are some companies in twenty industries at
once, and is that ever a good idea? It answers with the segment accounts of Meta, Alphabet, Amazon, Microsoft, Berkshire
Hathaway, GE, Honeywell, Sony and Alibaba (read from the inline XBRL of their Forms 10-K and 20-F); the SEC company facts of
sixteen large groups; Berkshire's, Danaher's, Alphabet's and Honeywell's 10-Ks for 2025; GE's 8-K of November 2021 and
Honeywell's of February 2025; Honeywell's and Meta's 10-Qs for the third quarter of 2026; the abstracts of Lang and Stulz
(1994) and Campa and Kedia (2002); *Economics, Built*'s simulation of the diversification discount; and the Works' group.
The answer: a giant is, among other things, an investor that does not have to ask anyone; that pays when its head office
knows more than the market and outside money is dear, which is why business groups thrive where capital markets are thin,
and costs when the head office spends for size or shares the money out for peace; today's giants are mostly one great
business paying for bets, some of which work; and the old industrial portfolios are taking themselves apart, on time and by
their own choice.

It opens with Meta read as two businesses: in 2025 its apps (Facebook, Instagram, WhatsApp, Messenger) earned $102.5bn of
operating income and Reality Labs, the headsets and glasses, lost $19.2bn on $2.2bn of sales; over 2020-2025 the apps
earned $391bn and Reality Labs lost $83.6bn. From there it covers:

- Run it: one pool of cash. The viewer, running the head office, ranks four rules for the cash (stand alone, pick
  winners, spend it all, share by size) before any result is shown. Five of the series' businesses (soap brands with $4bn of cash and $0.2bn of good projects, a
  cloud business with $1bn of cash and $5.3bn of projects, a steel mill, a drug laboratory, hotels) over ten years. Standing
  alone, with outside money at 13%, they create $39.1bn; a head office that picks winners $50.5bn; one that spends all the
  cash $45.5bn; one that shares it by size $0.1bn, the soap brands and the steel mill destroying $21bn and $13bn;
- the head office as a capital market: Sloan's General Motors and Chandler's multidivisional firm; the 1960s conglomerates
  and the 1980s break-ups; Stein's winner-picking; in the Works, with free outside money the group is worth $1.3bn less than
  its parts, with a 10-point premium $19.6bn more, and a head office that badly misreads its businesses makes $32.9bn, less
  than standing alone; Amazon, where AWS earned $22.8bn in 2022 while the North American and international segments lost
  $2.8bn and $7.7bn, made 57% of segment operating income in 2025 on 18% of sales, and took 69% ($96.5bn) of the long-lived
  additions;
- the conglomerate discount: the excess-value method; Lang and Stulz's lower q for diversified firms, and their finding that
  diversifiers were already poor performers; Campa and Kedia's selection; a simulation in which a measured discount of 12.6%
  holds 5.9 points of selection, and a method that finds 6.6% where there is no effect at all;
- when it works: Berkshire's 'unusually decentralized' businesses and its chief executive's capital allocation; its insurers
  earning $71.4bn before tax over 2023-2025 against $0.3bn of capital spending, its energy business earning $5.6bn against
  $28.8bn; the float of $176bn; 387,800 people; Danaher's Business System and its spin-offs of Fortive (2016), Envista (2019)
  and Veralto (2023);
- the technology giants as conglomerates: Alphabet's Google Services ($139.4bn in 2025), Google Cloud (from a $5.6bn loss in
  2020 to $13.9bn of profit) and Other Bets ($31.9bn lost over 2020-2025); Microsoft's three profitable segments; Alibaba's
  China e-commerce (RMB 107.5bn of adjusted EBITA) against everything else; Sony's five profitable businesses;
- an intermission: the largest segment's share of the segments' profit, from 128% (Alibaba) and 123% (Meta) to 30% (Sony);
- bundling and self-preferencing: the European Commission's fines on Google (shopping, EUR 2.4bn, 2017; Android, EUR 4.3bn,
  cut to 4.1bn; AdSense, EUR 1.5bn, annulled; advertising technology, EUR 3.0bn, 2025); America's search case (ruling of
  August 2024, judgment of December 2025, appeals) and advertising technology case (a mixed decision, April 2025);
- business groups and pyramids: chaebol, business houses, keiretsu, family holding companies; why groups fill 'institutional
  voids'; a family with 51% at each step owning 13.3% of the third company's profits while controlling it, and gaining 86.7
  cents of every dollar tunnelled out; Samsung Electronics' chips (KRW 106.5tn of operating profit in the third quarter of
  2026) against its phones (a loss); state-owned groups;
- capital allocation: seven giants' latest year (Amazon put 94% of its operating cash into capital spending, Microsoft 63%,
  Apple 6% while buying back shares with 60%); Apple's $903bn of buybacks since 2013; Berkshire's buybacks, only below
  intrinsic value, and none in 2025;
- spin-offs and break-ups: GE's four businesses in 2022 (aerospace $26.1bn of revenue, healthcare $18.5bn, power $16.3bn,
  renewables $13.0bn); eleven spin-offs from 2016 to 2026; Honeywell's segments in 2025 and its stated reason; how a spin-off
  works;
- Called it?: GE's November 2021 plan (healthcare in early 2023, energy in early 2024: done 3 January 2023 and 2 April 2024)
  and Honeywell's February 2025 plan ('the second half of 2026': done 29 June 2026), right both times. This series' call:
  Meta's Reality Labs will lose less in 2027 than in 2026, at 60%.
- the close sets up Part 59 on a launch pad: dozens of organizations trying for orbit in 2025, one company making about half
  of the attempts.

`DATED` in `manifest.py` (chapters re-rendered at a yearly refresh): the technology giants, the intermission, bundling and
self-preferencing, capital allocation, spin-offs and break-ups, and Called it?. The part has no landscape chapter; its
examples already span America (Meta, Alphabet, Amazon, Microsoft, Berkshire, GE, Honeywell, Danaher), China (Alibaba),
Japan (Sony, the keiretsu), Korea (Samsung, the chaebol), India (the business houses), Europe (Holcim, the European
Commission's cases) and state groups (Temasek).

## Build it

```bash
python -m videos.industry.industry58.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry58 -q l  # the whole part, silent preview
python tools/build.py industry58                           # 1080p30 with narration
python -m videos.industry.labs 58                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_group.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p58.py`, with earlier parts' rows reused by key) or
comes from the Filing Room: segment results (`sec_segments.csv`, read from the filings' inline XBRL) and the giants' cash
flows (`sec_giants.csv`, SEC company facts).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | One company, two businesses | Meta's two segments; six years summed; the multidivisional shape; giants in many industries; the questions; the title |
| 1 | Run it: one pool of cash | Five businesses; the mismatch; the viewer's choice of rule; standing alone; picking winners; four rules; where sharing loses; the lesson |
| 2 | The head office as a capital market | Sloan's GM; four waves; Stein's argument; outside money's price; the head office's knowledge; Amazon's segments and capital; the lesson |
| 3 | The conglomerate discount | The method; Lang and Stulz; Campa and Kedia; a simulation; selection alone; the lesson |
| 4 | When it works | Berkshire's structure; its segments; who funds whom; the float; Danaher's system; its spin-offs; the lesson |
| 5 | The technology giants as conglomerates | Alphabet's segments; the bets summed; Microsoft; Alibaba; Sony; the lesson |
| — | Intermission | The largest segment's share of profit, seven groups |
| 6 | Bundling and self-preferencing | The idea; Europe's four cases; Android; America's search case; advertising technology; the lesson |
| 7 | Business groups and pyramids | Groups by country; why groups; a pyramid; control and claims; tunnelling; Samsung; state-owned groups; the lesson |
| 8 | Capital allocation | Four uses; seven giants; reinvest or pay out; Apple's buybacks; Berkshire's; the lesson |
| 9 | Spin-offs and break-ups | GE's four businesses; eleven spin-offs; Honeywell's segments; why; how a spin-off works; the lesson |
| 10 | Called it? | GE's plan; its dates; Honeywell's plan and date; the verdict; this series' call; what to watch |
| — | The giants | The answer; five numbers; Part 59's launch pad |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' group is `explainer/industry/works/group.py`. Each business
has capital, a cash yield and a schedule of projects: the I-th billion invested in a year returns a e^(-I/s) a year forever,
so a year's investment creates V(I) = (a s (1 - e^(-I/s)) - r I) / r of value at the cost of capital r, and the best
investment is s ln(a/r). Standing alone, a business invests its own cash first and raises outside money only at r plus a
premium; the group pools the cash, pays its head office and either equalizes the marginal returns it sees (picking
winners, paying out what beats nothing above r), spends everything (the empire), or shares the cash in proportion to
capital (socialism). Ten years are played with capital growing by what is invested; values are discounted at r; borrowing
at the premium is charged as a perpetuity. Noise is a lognormal error in the returns the head office sees. The pyramid
multiplies stakes for the family's claim and keeps control while every stake exceeds a half. The diversification discount
is *Economics, Built*'s `agora.org.conglomerates`. Segment figures are the filings' tagged facts on the business-segment
axis; Microsoft's fiscal years 2021-2023 come from its 2023 10-K, before it redrew its segments. Shares of operating cash
divide each use by the year's net cash from operations.

## Problems and solutions

**1.** *A business's first new dollar returns 30% a year, and the return falls by a factor of e for every $4bn invested in a
year. Money costs 8%. How much should it invest, and how much value does that create?*

*Solution.* Invest until the marginal return falls to 8%: I = 4 ln(0.30/0.08) = 4 x 1.32, about $5.3bn. The projects
return a s (1 - e^(-I/s)) = 0.30 x 4 x (1 - 0.267), about $0.88bn a year, against 0.08 x 5.3 = $0.42bn of cost of capital:
an excess of $0.46bn a year, worth 0.46 / 0.08, about $5.7bn.

**2.** *The same business has only $1bn of its own cash, and outsiders charge a 5-point premium. How much does it invest
standing alone, and what does the premium cost it in value?*

*Solution.* At 13% it would invest 4 ln(0.30/0.13), about $3.3bn, so it raises $2.3bn outside. Valued at 8%, those
projects create (0.30 x 4 x (1 - e^(-0.84)) - 0.08 x 3.3) / 0.08, about $5.2bn. The premium, 0.05 x 2.3 = $0.12bn a year
forever, costs about $1.5bn, leaving $3.7bn, against $5.7bn if a parent with spare cash funded it at 8%.

**3.** *A family owns 60% of company A, which owns 60% of B, which owns 60% of C. What is its claim on C's profits, and what
does it gain if C overpays a firm the family owns outright by $10m?*

*Solution.* Its claim is 0.6^3 = 21.6%. If C overpays by $10m, C's owners lose $10m, of which the family bears $2.16m, and
the family's own firm gains $10m: a net gain of $7.84m to the family, paid by C's other shareholders.

**4.** *A company has two segments worth $60bn and $30bn on their industries' multiples, and the market values it at $81bn.
What is its excess value, and what would you need to know before calling it a discount caused by diversification?*

*Solution.* ln(81 / 90) is about -0.105: a discount of about 10%. Before blaming diversification you would need to know
whether the company was already worth less than its peers before it diversified, as Lang and Stulz and Campa and Kedia
found many were; the comparison must be with what the same firm would be worth undiversified, not with other firms.

**5.** *A company has $140bn of operating cash and spends $132bn on capital projects. If those projects return 12% a year
forever and its cost of capital is 9%, how much value do they create? And if they return 7%?*

*Solution.* At 12%, the excess is 3% of $132bn, $3.96bn a year, worth 3.96 / 0.09, about $44bn. At 7%, the shortfall is 2%,
$2.64bn a year, destroying about $29bn. The same spending is a good or a bad use of cash depending only on the projects'
returns, which outsiders see only years later.

## Glossary

- **Conglomerate:** a company that owns businesses in unrelated industries.
- **Multidivisional firm (M-form):** divisions run their own businesses; a head office sets policy and allocates capital.
- **Internal capital market:** a head office moving cash between its divisions instead of each raising money outside.
- **Winner-picking / corporate socialism:** sending cash to the best projects / sharing it out to keep divisions content.
- **Segment information:** the results by business that a company must report in its annual accounts.
- **Excess value, the diversification (conglomerate) discount:** the log of a company's value over the sum of its segments'
  stand-alone values; negative is a discount.
- **Selection:** the companies that choose to diversify differing from those that do not before they do.
- **Business group, pyramid:** listed companies controlled by one family through chains of holdings.
- **Tunnelling:** moving profit from a company the controller owns little of to one it owns more of.
- **Self-preferencing, bundling:** favouring one's own product on one's own platform / selling products together.
- **Spin-off:** a parent giving the shares of a business to its own shareholders, creating a separate company.
- **Share buyback:** a company buying its own shares, paying out cash to those who sell.

## Lab and interactive

- `python -m videos.industry.labs 58`: Meta's segments; the Works' group under four rules, against outside money's price
  and the head office's knowledge; Amazon's segments; the simulated discount; Berkshire's segments; Alphabet's; the largest
  segment's share for seven groups; pyramids; seven giants' uses of cash and Apple's buybacks; GE's and Honeywell's dates;
  and this series' call.
- The interactive (course site): run a group of five businesses. Choose how the head office allocates, what outside money
  costs, how well the head office knows its businesses and what it costs; see the value created under each rule and where
  the money goes.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p58.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR, inline XBRL segment information: Meta's and Alphabet's Forms 10-K for 2022 and 2025; Amazon's for 2022 and 2025;
  Microsoft's for fiscal 2023 and 2026; Berkshire Hathaway's for 2022 and 2025; GE's for 2022; Honeywell's for 2025; Sony's
  and Alibaba's Forms 20-F for the year to March 2026.
- SEC company facts: Alphabet, Amazon, Apple, Microsoft, Meta, Berkshire Hathaway, GE, Honeywell, 3M, Johnson & Johnson,
  Danaher, Nvidia, Tesla, Disney, Comcast, Emerson.
- Forms 10-K for 2025 of Berkshire Hathaway, Danaher, Alphabet (legal matters) and Honeywell; GE's Form 8-K of 9 November
  2021; Honeywell's of 6 February 2025; Honeywell's and Meta's Forms 10-Q for the third quarter of 2026.
- Lang and Stulz, 'Tobin's q, Corporate Diversification, and Firm Performance', Journal of Political Economy (1994); Campa
  and Kedia, 'Explaining the Diversification Discount', Journal of Finance (2002); abstracts via RePEc.
- Chandler, *Strategy and Structure* (1962); Sloan, *My Years with General Motors* (1963); Stein (1997); Scharfstein and
  Stein (2000); Khanna and Yafeh (2007); Morck, Wolfenzon and Yeung (2005); Thorndike, *The Outsiders* (2012).
