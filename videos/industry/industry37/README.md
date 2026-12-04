# Industry, Built: Part 37, Cloud and Data Centres

Part 37 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the second of Act VII, *Information*. It asks: how did renting out computers become one
of the most profitable businesses ever built, and what does it run on? It answers with the Forms 10-K for 2025 of Amazon,
Alphabet, Equinix, Digital Realty, CoreWeave and Constellation Energy; Amazon's and Alphabet's 10-Qs for the third quarter
of 2026; Amazon's 10-Ks for 2006 and 2015; Microsoft's and Oracle's 10-Ks for fiscal 2026; the SEC company facts of
twenty-two cloud, landlord, equipment, network and power companies; the EPA's 2007 report to Congress and Lawrence Berkeley
National Laboratory's data-centre energy reports of 2016 and 2026; the Census Bureau's construction spending; the BLS's
hosting prices, jobs and electricity prices; the Forms 20-F of Alibaba, GDS, Nebius and Sify and SAKURA internet's
results; and the Works' cloud region. The answer: by building capacity a year ahead
of demand and keeping a fifth of it spare so customers never wait; by buying servers by the million and keeping them busy
until they wear out; and by pooling so many customers that their peaks cancel, which favours the biggest. It runs on
electricity, now the scarcest input of all, and on a bet, larger every year, that today's chips will earn their keep.

It opens on Amazon's 2006 annual report describing two odd new products, S3 and EC2; on 2015, the first year AWS was
reported alone, when it made $1.86bn of the $4.52bn of Amazon's segment operating income on 7% of its sales; on 2025, when
it made $45.6bn, 57% of Amazon's operating income; and on the five largest builders' capital spending, from $24bn in 2015
to $379bn. From there it covers:

- Run it: a cloud region for eight years. In the Works, a region with 100 MW of computers, 80 MW rented, demand growing
  25% a year give or take 12 points, $18m of revenue a year per MW in use; servers at $30m a MW over six years, the hall at
  $11m over 25. Capacity is ordered a year ahead; customers turned away leave, and half never return. The viewer chooses
  a buffer first (15% short, the rule, 5%, 20% or 40% ahead), with a pause before the answer. Building 15% short of
  the rule turns away 14% of demand and ends with 213 MW of demand against 304; the best buffer, +5%, earns $9.7bn over
  eight years with 80% of capacity in use; at +60%, $2.0bn. Servers written off over four years instead of six cut the
  margin from 36% to 18%;
- a data hall and its dollar: the shell, the chillers, the substation; hot and cold aisles; PUE of 1.25; 10 to 50 times an
  office's energy per square foot (the DOE via Constellation); a megawatt's dollar at three-quarters full (37 cents of
  servers, 3 of building, 5 of power, 22 of people, 32 of profit); break-even at half full, 43% at 90%; AWS's margin of 27%
  to 35% and Google Cloud's of 5% to 24% in 2023-25;
- the server and its life: Amazon's change from five years to six in 2024 and back to five for some servers in 2025,
  citing AI ($1.4bn more depreciation); Alphabet's six years; CoreWeave's move from five to six in 2023;
- pooling: one company's demand against two hundred companies'; utilization of 46% alone, 90% for a hundred customers and
  99% for ten thousand; the price menu of on demand, committed, spot and the charge for taking data out;
- three clouds and the spending race: AWS from $91bn to $129bn and Google Cloud from $33bn to $59bn (2023-25); AWS up 39%
  and Google Cloud up 103% in the third quarter of 2026; backlogs of $678bn (Microsoft), $638bn (Oracle) and $561bn
  (Google Cloud); capital spending by company; Oracle's 83 cents of capital spending per dollar of revenue; Amazon's free
  cash flow down to $11.2bn;
- an intermission: data-centre construction from $1.6bn a year in 2014 to $96bn, two-thirds of all office building;
  hosting prices up 27% since 2000 against consumer prices up 94%; jobs in hosting and data processing; electricity
  prices;
- landlords and meeting rooms: Equinix's 255 data centres and 500,000 interconnections; the network effect of tenants;
  Digital Realty's small leases at $278 a square foot and big ones at $159; a landlord's yield of 10.8% on cost (6.8% after
  depreciation); 3,500 MW of land and halls under way;
- power: data centres' electricity from 61 TWh (2006, 1.5%) to 192 TWh (2024, 4.7%), with 649 TWh (11.8%) forecast for
  2030; power as a small cost and a hard limit; Microsoft's 20-year contract to restart Three Mile Island Unit 1 and Meta's
  for Clinton; what takes longest;
- the AI build: an AI hall at $101m a MW against $41m; its margin of 2% to 44% as its chips last three to six years, and of
  44% to 19% as rents fall up to 30%; CoreWeave from 70 MW to 850 MW, 3.1 GW contracted, $5.1bn of revenue, a $1.2bn loss,
  $21bn of debt and Microsoft as 67% of revenue; what the build depends on;
- the landscape, November 2026: twenty-one clouds, builders, landlords, equipment makers, networks and power companies by
  revenue and five-year median margin; capital spending per dollar of revenue; leaders beyond America in their latest year,
  in dollars: Alibaba's Cloud Intelligence Group ($22.3bn, revenue up 34%, 9.0 cents of adjusted EBITA a dollar), GDS
  ($1.6bn, a 0.5-cent operating loss after writing down halls by RMB 1.56bn), Nebius ($0.53bn, an operating loss larger
  than its revenue, $4.1bn of equipment bought, a Microsoft contract worth up to $17.4bn), SAKURA internet ($0.23bn, a
  1.1-cent loss) and Sify ($0.51bn, 6.7 cents; 192 MW built, 128 MW in operation); the map, with GDS, Sify and SAKURA
  added;
- *Called it?*: the EPA's 2007 forecast of more than 100 TWh by 2011 against 70 TWh in 2014; LBNL's 2016 forecast of 73 TWh
  in 2020 against 60-80 around 2017 and 192 in 2024; and our call of 60% that the Census Bureau's first estimate
  of data-centre construction for September 2027 is at least $125bn a year; what to watch;
- factories for computing: the answer, and Part 38's question: much of what these halls serve is free to its users, so
  who pays for it, for what, and how do they know it worked?

The landscape covers all five regions the series follows: America; China (Alibaba Cloud and GDS measured, Huawei and
Tencent named); Europe (Nebius, based in Amsterdam, measured); Japan (SAKURA internet measured, NTT Data named); and India
(Sify measured). The landscape and *Called it?* are the dated chapters, re-rendered at each yearly refresh; the rest are
durable.

## Build it

```bash
python -m videos.industry.industry37.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry37 -q l  # the whole part, silent preview
python tools/build.py industry37                           # 1080p30 with narration
python -m videos.industry.labs 37                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_cloud.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p37.py`) or comes from the Filing Room: the companies'
accounts (`sec_cloud.csv`), the Census Bureau's construction spending (`census_dc.csv`) and the BLS's series
(`fred_cloud.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | A bookshop's spare computers | Amazon's 2006 products; AWS's profit in 2015; the three clouds today; the spending race; the title |
| 1 | Run it: a cloud region for eight years | The region; its costs; the rule; your choice of buffer; two runs; every buffer; the trade; server life; the lesson |
| 2 | A data hall and its dollar | The building; inside a hall; PUE; against an office; the dollar; how full; the real margins |
| 3 | The server and its life | Spreading the cost; Amazon's changes; the others; how much it matters; what ends a server's life |
| 4 | Pooling: why the big get cheaper | One company; two hundred; the square-root law; the price menu; the lesson |
| 5 | Three clouds and the spending race | Revenue; the third quarter; backlogs; capital spending; per dollar; cash; the barrier |
| — | Intermission | Construction; hosting prices; jobs; electricity |
| 6 | Landlords and meeting rooms | The model; Equinix; the network effect; Digital Realty; rent per foot; a landlord's yield; the pipeline |
| 7 | Power: the binding constraint | Use; share; a small cost; Three Mile Island; what takes longest |
| 8 | The AI build | The AI hall; its dollar; chip life; rent; CoreWeave; its customers and debt; the risks |
| 9 | The landscape, November 2026 | Revenue against margin; capital intensity; beyond America; the map |
| 10 | Called it? | The EPA's 2007 forecast; LBNL's 2016 forecast; what the misses share; our call; what to watch |
| — | Factories for computing | The answer; Part 38's question, advertising |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' cloud region is `explainer/industry/works/cloud.py`, run a
year at a time for eight years: demand starts at 80 MW and grows 25% a year plus a normal shock with a standard deviation of
12 points; capacity starts at 100 MW and can only grow; each year next year's capacity is ordered as this year's demand
(less the turned-away customers who never return) times 1.25, divided by the 85% that can be sold, times one plus the
buffer. A MW in use brings $18m of revenue a year; each MW built is depreciated at $11m over 25 years (the hall) plus $30m
over six years (the servers) and costs $3m a year of staff; electricity is drawn by busy servers and, at 35%, by idle ones,
grossed up by a PUE of 1.25 at $80 a MWh. Half of any demand turned away is lost for good. Results average 400 runs with
the same random shocks for every buffer. The AI hall puts $90m of accelerators in each MW and rents it at $45m a year with
$4m of staff. Pooling covers the combined peak of n independent customers, each with mean 1 and a coefficient of variation
of 0.5, 99% of the time, under a normal approximation. A landlord's hall costs $11m a MW, is 85% leased at $180 a kW a month
and spends 35% of rent on running it. Margins in the landscape are medians of the last five fiscal years (AWS and Google
Cloud: their segments, 2023-25). The table beyond America shows each company's latest fiscal year: revenue in dollars and
operating income per dollar of revenue (Alibaba's cloud: adjusted EBITA, its segment measure); Alibaba's yuan at the H.10
average for April 2025 to March 2026 (7.1002), GDS's at the 2025 average (7.1875), SAKURA internet's yen and Sify's rupees
at the averages for April 2025 to March 2026 (150.74 and 88.37); Nebius reports in dollars.

## Problems and solutions

**1.** *A region expects 125 MW of demand next year. It never sells more than 85% of its capacity and orders a 5% buffer.
How much capacity should be ready, and how much of it will be idle if demand comes in as expected?*

*Solution.* 125 / 0.85 x 1.05 = 154.4 MW. Idle: 154.4 - 125 = 29.4 MW, 19% of it: the spare fifth is the point.

**2.** *A MW of servers costs $30m and is written off over six years; its hall costs $11m over 25 years; staff cost $3m a
year; it is three-quarters rented at $18m a year per MW in use. Busy servers draw 1 MW, idle ones 35% of that; the PUE is
1.25 and power costs $80 a MWh. What is the operating margin?*

*Solution.* Revenue 0.75 x 18 = $13.5m. Depreciation 30/6 + 11/25 = $5.44m. Power: (0.75 + 0.35 x 0.25) x 8,760 x 1.25 x 80
= $0.73m. Staff $3m. Profit 13.5 - 5.44 - 0.73 - 3 = $4.33m, a margin of 32%.

**3.** *A cloud owns $60bn of servers written off in equal parts over five years. It changes their assumed life to six. What
happens to the year's depreciation and to pre-tax profit? Amazon's 2025 change added $1.4bn of depreciation and took $1.0bn
from net income: what tax rate does that imply?*

*Solution.* Depreciation falls from 60/5 = $12bn to 60/6 = $10bn a year; pre-tax profit rises $2bn with no change in cash.
Amazon: 1 - 1.0 / 1.4 = about 29%, the tax the extra depreciation saved.

**4.** *Each customer's demand has mean 1 and a standard deviation of 0.5. To cover the peak 99% of the time takes the mean
plus 2.33 standard deviations. What share of its capacity does one customer keep busy on its own, and what do a hundred
customers keep busy if they share, their demands independent?*

*Solution.* Alone: 1 / (1 + 2.33 x 0.5) = 46%. Pooled: the sum has mean 100 and standard deviation 0.5 x 10 = 5, so the
capacity is 100 + 2.33 x 5 = 111.6 and utilization 100 / 111.6 = 90%.

**5.** *A landlord builds a hall for $11m a MW and leases 85% of it at $180 a kW a month; running it takes 35% of rent. What
is its yield on cost before and after writing the hall off over 25 years? Digital Realty's small leases bring $1.462bn of
rent on 5.266m square feet and its big ones $2.506bn on 15.783m: what are the rents per square foot?*

*Solution.* Rent 180 x 1,000 x 12 x 0.85 = $1.836m; net of costs $1.193m; yield 1.193 / 11 = 10.8%; after depreciation of
$0.44m, 6.8%. Rents: 1,462 / 5.266 = $278 and 2,506 / 15.783 = $159 a square foot.

## Glossary

- **Cloud region:** a cluster of data centres from which a cloud rents out computing.
- **Megawatt (MW) of IT load:** the electricity a hall's computers may draw; the industry's unit of size.
- **Power usage effectiveness (PUE):** all the power a data centre takes, divided by the power its computers use.
- **Utilization:** the share of capacity in use.
- **Useful life:** the years over which an asset's cost is charged as depreciation.
- **Pooling:** serving many customers from shared capacity, whose combined demand varies less than its parts.
- **On demand, reserved, spot:** renting by the second; committing to spend for a discount; taking spare capacity that can
  be withdrawn.
- **Colocation:** renting space, power and cooling to tenants who bring their own servers.
- **Interconnection:** a direct cable between two tenants' equipment in the same building.
- **Power purchase agreement (PPA):** a long contract to buy a power plant's output.
- **Accelerator:** a chip built for the arithmetic of neural networks.
- **Remaining performance obligation (RPO):** revenue under contract not yet recognized.

## Lab and interactive

- `python -m videos.industry.labs 37`: the Works' region by buffer and server life; a megawatt's dollar; pooling; the AI
  hall by chip life and rent; a landlord's yield; segments, backlogs and capital spending; construction; the electricity
  forecasts; and the film's call.
- The interactive (course site): run a cloud region. Set the buffer, demand growth and its spread, the share of
  turned-away customers who never return, the servers' life and the price of power, and see one run of capacity against
  demand and eight years' profit by buffer.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p37.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: the Forms 10-K for 2025 of Amazon, Alphabet, Equinix, Digital Realty, CoreWeave and Constellation Energy;
  Amazon's 10-Ks for 2006 and 2015; Amazon's and Alphabet's 10-Qs for the third quarter of 2026; Microsoft's and Oracle's
  10-Ks for fiscal 2026; the company facts of twenty-two companies; the Forms 20-F of Alibaba Group for the year to March
  2026 (Cloud Intelligence Group), GDS Holdings and Nebius Group for 2025, and Sify Technologies for the year to March 2026.
- SAKURA internet, summary of financial results for the fiscal year ended March 31, 2026 (English translation).
- US EPA, *Report to Congress on Server and Data Center Energy Efficiency* (August 2007); Lawrence Berkeley National
  Laboratory, *United States Data Center Energy Usage Report* (June 2016) and its *2025 Update* (June 2026), both via OSTI.
- The Census Bureau's value of private construction put in place; FRED: the BLS's producer price index for data
  processing and hosting, employment in computing infrastructure and hosting, average electricity prices and the CPI; the
  Federal Reserve's H.10 yuan, yen and rupee rates.
