# Industry, Built: Part 42, Artificial Intelligence

Part 42 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the last of Act VII, *Information*. It asks: an industry spending hundreds of billions a
year on machines: who is earning it back? It answers with Nvidia's Forms 10-K for fiscal 2023 and 2026 and its earnings
releases from August 2025 to November 2026; Microsoft's 10-K for fiscal 2026 and 10-Q to September 2026; the 10-Qs to
September 2026 of Alphabet, Amazon and Meta; Oracle's 10-K for fiscal 2026 and 10-Q to August 2026; CoreWeave's 10-K for
2025 and 10-Q to September 2026; Micron's 10-K for fiscal 2026; Reddit's 10-K for 2025; the 2012 ImageNet paper of
Krizhevsky, Sutskever and Hinton; OpenAI's announcements of 2023 and 2024 and the price lists of OpenAI, Anthropic and
DeepSeek; the BEA's and BLS's series on computer investment, imports and jobs; the SEC company facts of eighteen companies;
and the Works' model lab. The answer: the chip makers are earning it back now, keeping two-thirds of every dollar; the
clouds earn on renting out the machines and hold trillions of dollars of promises, much of them from a few labs they part
own; the labs sell tokens whose price is set by a lead that fades in months and capped by cheap rivals; the bill,
depreciation, arrives over the next five years; and whether it is all earned back depends on the customers at the top of
the stack.

It opens on 2012's winning image network, trained for five to six days on two graphics cards made for games (15.3% error
against 26.2% for the next entry), and on Nvidia's data-centre sales: $6.7bn in fiscal 2021, $193.7bn in fiscal 2026 and
$107.6bn in the single quarter to October 2026. From there it covers:

- Run it: price a model. Training cost $5bn; serving costs $1.50 a million tokens; a rival sells for $0.50; customers buy
  400 trillion tokens a month, 5% more each month; the lead in quality halves every six months above a floor. The best
  price is $8, earning $2.26bn over eighteen months with an 81% gross margin and paying back in month 10; cost plus 20%
  loses $4.4bn; a lead that halves every three months never pays back, every twelve months makes $6.1bn; a rival at $0.10
  leaves a loss at any price;
- the stack: applications, labs, clouds, chips and memory, power and buildings; Nvidia's 67 cents of operating income per
  dollar, AWS's 39 and Google Cloud's 36; Nvidia's two largest direct customers at 22% and 14% of revenue;
- the price of a token: OpenAI's frontier from $30 (GPT-4, 2023) to $10 (GPT-4 Turbo) to $8 a million input tokens (its
  flagship, November 2026); GPT-4-level ability from $30 to $0.15 (GPT-4o mini, 2024) to $0.05; today's price list from
  OpenAI, Anthropic and DeepSeek; output priced at five times input;
- the chip layer: Nvidia's revenue from $5bn to $216bn and its gross margin from 56% to 75%; a $4.5bn charge for China;
  inside the package; Micron's cloud memory unit from $3.8bn to $43.1bn and its revenue from $37bn to $133bn; Broadcom,
  AMD and Marvell;
- the build-out: five companies' capital spending since 2015; $691bn over the latest twelve months; the $365bn of revenue a
  year that would repay it at 10% over five years ($556bn over three, $284bn over seven); Nvidia's $334bn of data-centre
  sales over four quarters; Google Cloud's revenue doubled and Azure's up 48%;
- an intermission: business investment in computers from $99bn to $513bn a year, from about 0.7% to 1.6% of GDP; imports of
  computers and parts; jobs in data processing and hosting;
- labs and clouds: $2.48 trillion of contracted revenue at Microsoft, Oracle, Amazon and Google Cloud; Oracle's from $138bn
  to $664bn; Microsoft's 24% of OpenAI, $13bn of commitments and $10bn of revenue from it in one quarter; OpenAI's $138bn and
  Anthropic's $100bn-plus commitments to AWS and Amazon's $62.9bn of gains on Anthropic; the round trip;
- how long a chip lasts: a 100,000-GPU cluster earning $0.35bn a year on $6.5bn; losing money if written off over three
  years; Microsoft's two to six years and CoreWeave's six; AWS's depreciation up 63% in a year;
- data and borders: Reddit's licensing revenue from $15m to $140m; Wiley's $49m; Nvidia's H20 charge and licences;
  an outlook with no China; DeepSeek's prices;
- the landscape, November 2026: sixteen companies by revenue and five-year median margin; the private labs; operating income
  in dollars; the map;
- *Called it?*: Nvidia's five revenue outlooks from August 2025 against its results (every one beaten, by 4.6% to 7.2%), and
  this series' call of 60% that its fiscal 2028 revenue reaches $560bn;
- who is earning it back: the answer, and Part 43, banks.

## Build it

```bash
python -m videos.industry.industry42.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry42 -q l  # the whole part, silent preview
python tools/build.py industry42                           # 1080p30 with narration
python -m videos.industry.labs 42                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_lab.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p42.py`) or comes from the Filing Room: the companies'
accounts (`sec_ai.csv`) and the BEA's and BLS's series (`fred_ai.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Two graphics cards | 2012's network; Nvidia's data-centre sales; one quarter; the title |
| 1 | Run it: price a model | The lab; the customers' choice; profit by price; the path; cost plus; the lead; the rival; the lesson |
| 2 | The stack: where a dollar of AI goes | The layers; the flow; margins by layer; the buyers; the lesson |
| 3 | The price of a token | The frontier; GPT-4-level ability; today's menu; output against input; the lesson |
| 4 | The chip layer | Nvidia's revenue; its margin; inside the package; memory; the other designers; the lesson |
| 5 | The build-out | Capital spending since 2015; the latest twelve months; the revenue needed; by life; is it arriving; the lesson |
| — | Intermission | Computer investment and imports; as a share of GDP; jobs |
| 6 | Labs and clouds: the round trip | The backlogs; Oracle; Microsoft and OpenAI; Amazon and the labs; the loop; the lesson |
| 7 | How long does a chip last? | The cluster; its year; by life; by rent; the filings; AWS's depreciation; the lesson |
| 8 | Data and borders | Reddit's licensing; Wiley; the H20; no China; DeepSeek's prices; the lesson |
| 9 | The landscape, November 2026 | Revenue against margin; the private labs; operating income in dollars; the map |
| 10 | Called it? | Nvidia's outlooks; the verdict; this series' call; the path; what to watch |
| — | Who is earning it back | The answer; Part 43, banks |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' model lab is `explainer/industry/works/lab.py`. Customers
buy 400 trillion tokens a month, growing 5% a month, and split them between the lab's model and the rival's by a logit:
utility is the lab's lead in quality less 1.5 times the log of the price. The lead starts at 3.5, has a floor of 1.0, and
the part above the floor halves every six months. Profit over eighteen months is revenue less serving costs ($1.50 a million
tokens), $60m a month of staff and other costs, and the $5bn training bill. The price sweep runs from $1 to $40. The
cluster has 100,000 accelerators at $50,000 and $15,000 of building each, rented at $2.50 an hour and busy 75% of the time,
the chips depreciated over five years and the building over twenty, with $0.25 an hour of power and running costs. The
revenue a year of capital spending needs is the annuity that repays it at 10% over its life, divided by the 50% of revenue
left after running costs. Twelve-month capital spending adds each company's latest fiscal year and the quarters since,
less the same quarters a year before. Margins in the landscape are medians of the last five fiscal years; fiscal years are
named by the year in which they end.

## Problems and solutions

**1.** *A model costs $5bn to train. It sells 100 trillion tokens a month at $8 a million and costs $1.50 a million to serve.
How many months until it pays back its training, ignoring other costs?*

*Solution.* Each month brings 100 x 10^12 / 10^6 x (8 - 1.5) = $650m of gross profit, so 5,000 / 650 = 7.7 months. If a
rival halves its share after six months, payback stretches to beyond a year.

**2.** *A model priced at $30 a million input tokens in 2023 is matched in 2024 by one at $0.15. By what factor did the price
of that ability fall, and what would the same factor do to a $8 flagship over the same time?*

*Solution.* 30 / 0.15 = 200 times. The same fall would take $8 to $0.04. In practice the frontier's own price falls far more
slowly; it is last year's frontier that collapses.

**3.** *A company spends $100bn on equipment with a five-year life and wants a 10% return. What yearly revenue does it need if
half of revenue is left after running costs? With a three-year life?*

*Solution.* The annuity factor at 10% for five years is 0.1 / (1 - 1.1^-5) = 0.2638, so $26.4bn a year of cash, and $52.8bn of
revenue. For three years, 0.1 / (1 - 1.1^-3) = 0.4021: $40.2bn of cash and $80.4bn of revenue.

**4.** *A GPU costs $50,000 and earns $2.50 an hour, busy 75% of the time, with $0.25 an hour of running costs. What is its
yearly profit before interest if written off over five years? Over three?*

*Solution.* Revenue 8,760 x 0.75 x 2.50 = $16,425; running costs 8,760 x 0.25 = $2,190. Five years: depreciation $10,000,
profit $4,235. Three years: depreciation $16,667, a loss of $2,432. The same machine looks profitable or not depending on an
estimate of its life.

**5.** *Nvidia forecast $108.0bn for a quarter, plus or minus 2%, and reported $115.8bn. By how much did it beat the top of its
range?*

*Solution.* The top of the range was 108.0 x 1.02 = $110.2bn; 115.8 / 110.2 = 1.051, so 5.1% above the top, and 7.2% above
the middle.

## Glossary

- **Token:** a piece of text, often part of a word, by which models are priced.
- **Training:** the one-off computation that produces a model from data.
- **Inference (serving):** running a trained model to answer a request.
- **Accelerator (GPU):** a chip built to do the arithmetic of neural networks in parallel.
- **High-bandwidth memory:** memory stacked beside an accelerator to feed it data quickly.
- **Capital spending:** money spent on buildings and equipment, counted as an asset and depreciated.
- **Depreciation:** an asset's cost spread over its useful life as an expense.
- **Remaining performance obligations:** revenue contracted with customers but not yet earned.
- **Open weights:** a model whose parameters are published for anyone to run.
- **Export controls:** government rules on which chips may be sold to which countries.

## Lab and interactive

- `python -m videos.industry.labs 42`: the model priced against a rival; the decaying lead; token prices; Nvidia and memory;
  capital spending and the revenue it needs; a cluster under different lives; backlogs and deals; and this series' call.
- The interactive (course site): price a model. Set your price, the rival's price, how fast your lead fades, the training
  bill and the cost of serving, and see your eighteen-month profit by price and your share and money back month by month.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p42.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: Nvidia's Forms 10-K for fiscal 2023 and 2026, its earnings releases and CFO commentary of 27 August 2025 to 17
  November 2026 and its Forms 8-K of 12 and 23 November 2026; Microsoft's 10-K for fiscal 2026 and 10-Q to 30 September 2026;
  the 10-Qs to 30 September 2026 of Alphabet, Amazon and Meta; Oracle's 10-K for fiscal 2026 and 10-Q to 31 August 2026;
  CoreWeave's 10-K for 2025 and 10-Q to 30 September 2026; Micron's 10-K for fiscal 2026; Reddit's 10-K for 2025; the company
  facts of eighteen companies.
- Krizhevsky, Sutskever and Hinton, 'ImageNet Classification with Deep Convolutional Neural Networks', NeurIPS 2012.
- OpenAI's announcements of 1 March 2023, 6 November 2023 and 18 July 2024; the API price lists of OpenAI, Anthropic and
  DeepSeek, retrieved 29 November 2026.
- FRED: the BEA's private fixed investment in computers and peripheral equipment, imports of computers, peripherals and
  parts, and GDP; the BLS's employment in computing infrastructure, data processing and web hosting.
