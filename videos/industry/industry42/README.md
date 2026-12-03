# Industry, Built: Part 42, Artificial Intelligence

Part 42 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the last of Act VII, *Information*. It asks: an industry spending hundreds of billions a
year on machines: who is earning it back? It answers with Nvidia's Forms 10-K for fiscal 2023 and 2026 and its earnings
releases from August 2025 to November 2026; Microsoft's 10-K for fiscal 2026 and 10-Q to September 2026; the 10-Qs to
September 2026 of Alphabet, Amazon and Meta; Oracle's 10-K for fiscal 2026 and 10-Q to August 2026; CoreWeave's 10-K for
2025 and 10-Q to September 2026; Micron's 10-K for fiscal 2026; Reddit's 10-K for 2025; the 2012 ImageNet paper of
Krizhevsky, Sutskever and Hinton; the papers and model cards behind the Transformer, GPT-3, InstructGPT, Llama 3 and
DeepSeek-V3, and DeepSeek's published day of serving; Alphabet's quarterly releases; OpenAI's announcements of 2023 to 2025
and the price lists of OpenAI, Anthropic and DeepSeek; the open-weight licences of Meta, DeepSeek and OpenAI; Lawrence
Berkeley National Laboratory's 2025 report on data centres' electricity and the EIA's prices; the court record of Bartz v.
Anthropic, the Commerce Department's export rules, the EU's AI Act, China's rules for generative AI and its register of
filed services, and India's AI mission; the Forms 20-F and annual results of Alibaba, Tencent, Baidu, ASML, SAP, Samsung,
SK hynix and Infosys; the BEA's and BLS's series on computer investment, imports and jobs and the Federal Reserve's exchange
rates; the SEC company facts of twenty-three companies; and the Works' model lab. The answer: the chip makers are earning it back now, keeping two-thirds of every dollar; the
clouds earn on renting out the machines and hold trillions of dollars of promises, much of them from a few labs they part
own; the labs sell tokens whose price is set by a lead that fades in months and capped by cheap rivals; the bill,
depreciation, arrives over the next five years; and whether it is all earned back depends on the customers at the top of
the stack, while open models, the grid and four different rulebooks keep moving where the profit stops.

It opens on 2012's winning image network, trained for five to six days on two graphics cards made for games (15.3% error
against 26.2% for the next entry), and on Nvidia's data-centre sales: $6.7bn in fiscal 2021, $193.7bn in fiscal 2026 and
$107.6bn in the single quarter to October 2026. From there it covers:

- Run it: price a model, choosing $2, $8 or $20 a million tokens. Training cost $5bn; serving costs $1.50 a million tokens; a rival sells for $0.50; customers buy
  400 trillion tokens a month, 5% more each month; the lead in quality halves every six months above a floor. The best
  price is $8, earning $2.26bn over eighteen months with an 81% gross margin and paying back in month 10; cost plus 20%
  loses $4.4bn; a lead that halves every three months never pays back, every twelve months makes $6.1bn; a rival at $0.10
  leaves a loss at any price;
- the stack: applications, labs, clouds, chips and memory, power and buildings; Nvidia's 67 cents of operating income per
  dollar, AWS's 39 and Google Cloud's 36; Nvidia's two largest direct customers at 22% and 14% of revenue;
- making a model: what a token is (about three quarters of a word); gathering text, pre-training, fine-tuning; training
  compute from the Transformer of 2017 (eight GPUs, 3.5 days) to GPT-3 (about 14,000 times as much) and Llama 3 (more than
  1.6 million times); Llama 3.1's 30.8 million H100-hours against DeepSeek-V3's 2.8 million and $5.6m for the final run only;
  who does the work: Nvidia's 42,000 staff, InstructGPT's 40 contractors, Infosys's 328,594 and its warning about AI;
- serving a model: training paid once, inference paid per token; DeepSeek's published day (about 227 machines of eight
  H800s, $87,072 of chip time, 608bn tokens read and 168bn written, more than half of the reading from cache): about 11
  cents of chip time per million tokens, against R1's $2.19 for a million written; machines moved to training at night;
  Alphabet's API tokens a minute from 7bn to nearly 32bn in a year; the Gemini app's billion users;
- the price of a token: OpenAI's frontier from $30 (GPT-4, 2023) to $10 (GPT-4 Turbo) to $8 a million input tokens (its
  flagship, November 2026); GPT-4-level ability from $30 to $0.15 (GPT-4o mini, 2024) to $0.05; today's price list from
  OpenAI, Anthropic and DeepSeek; output priced at five times input;
- the chip layer: Nvidia's revenue from $5bn to $216bn and its gross margin from 56% to 75%; a $4.5bn charge for China;
  inside the package; Micron's cloud memory unit from $3.8bn to $43.1bn and its revenue from $37bn to $133bn; Broadcom,
  AMD and Marvell;
- the build-out: five companies' capital spending since 2015; $691bn over the latest twelve months; the $365bn of revenue a
  year that would repay it at 10% over five years ($556bn over three, $284bn over seven); Nvidia's $334bn of data-centre
  sales over four quarters; Google Cloud's revenue doubled and Azure's up 48%;
- power: about a kilowatt per accelerator with its building (700 W times an average PUE of 1.45); a gigawatt runs about a
  million; electricity about $0.10 an accelerator-hour at September 2026's industrial price, against $1.14 of chip
  depreciation and $2.50 of rent; Llama 3.1's training at about 22 GWh, two thousand homes' year; data centres at 4.7% of US
  electricity in 2024 and 11.8% in 2030 on LBNL's middle case (9.5% to 15.3%); 148 GW of grid connections needed;
- an intermission: business investment in computers from $99bn to $513bn a year, from about 0.7% to 1.6% of GDP; imports of
  computers and parts; jobs in data processing and hosting;
- labs and clouds: $2.48 trillion of contracted revenue at Microsoft, Oracle, Amazon and Google Cloud; Oracle's from $138bn
  to $664bn; Microsoft's 24% of OpenAI, $13bn of commitments and $10bn of revenue from it in one quarter; OpenAI's $138bn and
  Anthropic's $100bn-plus commitments to AWS and Amazon's $62.9bn of gains on Anthropic; the round trip;
- how long a chip lasts: a 100,000-GPU cluster earning $0.35bn a year on $6.5bn; losing money if written off over three
  years; Microsoft's two to six years and CoreWeave's six; AWS's depreciation up 63% in a year;
- open weights: what they are; Llama 3.1 (free below 700 million monthly users), DeepSeek-R1 (MIT) and gpt-oss (Apache
  2.0); Meta's 98% of revenue from advertising and its 10-K on open and closed models; distillation into six small models
  built on Qwen and Llama; the floor an open model puts under the price;
- data and borders: Reddit's licensing revenue from $15m to $140m; Wiley's $49m; Nvidia's H20 charge and licences;
  an outlook with no China; Alibaba's own GPU in production; DeepSeek's prices;
- the rules: Bartz v. Anthropic (training a fair use; pirated copies not) and the settlement of at least $1.5bn for about
  500,000 books; America's export rules from October 2022 to November 2026; the EU's AI Act (the 10^25-operation threshold,
  fines up to 7% of turnover); China's rules and its 1,234 filed services; the IndiaAI Mission (Rs 10,372 crore, more than
  38,000 GPUs);
- the landscape, November 2026: sixteen American companies by revenue and five-year median margin; the private labs;
  operating income in dollars; beyond America, in dollars at the year's H.10 average rate: Alibaba, Tencent and Baidu;
  ASML and SAP; Samsung and SK hynix; Infosys; Japan, whose companies enter mostly upstream in chip-making equipment and
  materials (Part 15); the map;
- *Called it?*: Nvidia's five revenue outlooks from August 2025 against its results (every one beaten, by 4.6% to 7.2%), and
  this series' call of 60% that its fiscal 2028 revenue reaches $560bn;
- who is earning it back: the answer, and Part 43's question: what does a bank sell, and why can one that was profitable
  on Wednesday be gone by Friday?

## Build it

```bash
python -m videos.industry.industry42.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry42 -q l  # the whole part, silent preview
python tools/build.py industry42                           # 1080p30 with narration
python -m videos.industry.labs 42                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_lab.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p42.py`) or comes from the Filing Room: the companies'
accounts (`sec_ai.csv`, with Alibaba and Baidu in yuan, ASML and SAP in euros) and the BEA's, BLS's and Federal Reserve's
series (`fred_ai.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Two graphics cards | 2012's network; Nvidia's data-centre sales; one quarter; the title |
| 1 | Run it: price a model | The lab; the customers' choice; profit by price; the path; cost plus; the lead; the rival; the lesson |
| 2 | The stack: where a dollar of AI goes | The layers; the flow; margins by layer; the buyers; the lesson |
| 3 | Making a model | What a token is; how a model is made; training compute since 2017; DeepSeek-V3's footnote; the people; the lesson |
| 4 | Serving a model | Two kinds of cost; DeepSeek's day; cost against price; day and night; who is asking; the lesson |
| 5 | The price of a token | The frontier; GPT-4-level ability; today's menu; output against input; the lesson |
| 6 | The chip layer | Nvidia's revenue; its margin; inside the package; memory; the other designers; the lesson |
| 7 | The build-out | Capital spending since 2015; the latest twelve months; the revenue needed; by life; is it arriving; the lesson |
| 8 | Power | One accelerator; a gigawatt; the hourly bill; one model's training; the nation; the grid connection; the lesson |
| — | Intermission | Computer investment and imports; as a share of GDP; jobs |
| 9 | Labs and clouds: the round trip | The backlogs; Oracle; Microsoft and OpenAI; Amazon and the labs; the loop; the lesson |
| 10 | How long does a chip last? | The cluster; its year; by life; by rent; the filings; AWS's depreciation; the lesson |
| 11 | Open weights | Closed and open; three releases; Meta's reason; distillation; the floor; the lesson |
| 12 | Data and borders | Reddit's licensing; Wiley; the H20; no China; DeepSeek's prices; the lesson |
| 13 | The rules: courts and four rulebooks | Bartz v. Anthropic; the settlement; America; Europe; China; India; the lesson |
| 14 | The landscape, November 2026 | Revenue against margin; the private labs; operating income in dollars; beyond America; the map |
| 15 | Called it? | Nvidia's outlooks; the verdict; our call; the path; what to watch |
| — | Who is earning it back | The answer; Part 43's question |

Chapters 4, 5, 7, 9, 12, 13, 14 and 15 rest on the last two years' figures and are re-rendered at each yearly refresh
(`DATED` in `manifest.py`); the rest are durable.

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

**6.** *DeepSeek counted 226.75 machines of eight chips for a day at $2 a chip-hour, and 608 billion tokens read and 168
billion written. What did the chips' time cost per million tokens, and per million written if writing bore it all?*

*Solution.* 226.75 x 8 x 24 = 43,536 chip-hours, or $87,072. Divided by 776 million million-token units: about $0.11. Divided
by 168,000 million-token units of writing: about $0.52. R1's list price for a million written was $2.19.

**7.** *An accelerator draws 700 W and its building adds 45% (a PUE of 1.45). Power costs 9.52 cents a kWh. What does an hour
of electricity cost, and how many accelerators does a gigawatt run?*

*Solution.* 0.7 x 1.45 = 1.015 kW, so 1.015 x $0.0952 = about $0.10 an hour. A gigawatt is 1,000,000 kW: 1,000,000 / 1.015 =
about 985,000 accelerators.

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
- **Pre-training:** the costly first stage of training, in which a model learns by guessing the next token of a vast text.
- **Distillation:** training a small model on a large model's answers.
- **Power usage effectiveness (PUE):** a data centre's whole electricity use divided by its computers' use.
- **Gigawatt:** a billion watts, about the output of one large power station; at about a kilowatt each, a million
  accelerators.
- **Fair use:** the American legal doctrine that allows some copying without permission when the use is transformative.
- **API:** a programming interface through which a business sends text to a model and pays by the token.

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
  parts, and GDP; the BLS's employment in computing infrastructure, data processing and web hosting; the Federal Reserve's
  H.10 exchange rates for the yuan, euro, won and rupee.
- Papers and model cards: Vaswani and others (2017); Brown and others (2020); Ouyang and others (2022); the Llama Team
  (2024) and the Llama 3.1 model card and licence; DeepSeek-AI's DeepSeek-V3 Technical Report (2024); DeepSeek's
  inference-system overview of 1 March 2025 and R1 release note of 20 January 2025; OpenAI's help page on tokens and its
  gpt-oss announcement of 5 August 2025.
- Alphabet's Forms 8-K (exhibit 99.1) for the third quarter of 2025 to the third quarter of 2026; Meta's 10-K for 2025;
  Nvidia's 10-K for fiscal 2026 (employees).
- Lawrence Berkeley National Laboratory, *United States Data Center Energy Usage Report: 2025 Update* (June 2026); EIA,
  *Electric Power Monthly* table 5.6.A (November 2026) and its average home's use.
- Bartz v. Anthropic PBC, N.D. Cal. No. 3:24-cv-05417-WHA, dockets 231 and 362; the Bureau of Industry and Security's
  rules at 87 FR 62186, 88 FR 73458, 90 FR 4544 and 91 FR 74970; Regulation (EU) 2024/1689; the Cyberspace Administration
  of China's interim measures of 2023 and its list of filed services to October 2026; India's Press Information Bureau,
  releases of 7 March 2024 and 25 March 2026.
- Beyond America: Forms 20-F of Alibaba (fiscal 2026), Baidu (2025), ASML and SAP (2025, company facts) and Infosys
  (fiscal 2026); Tencent's 2025 annual results (18 March 2026); Samsung Electronics' and SK hynix's 2025 results (January
  2026).
