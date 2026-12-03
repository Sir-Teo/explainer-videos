# Industry, Built: Part 56, The Energy Transition

Part 56 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the first of Act X, *Systems*. It asks: what does it cost to rebuild the energy system,
and who is making the equipment? It answers with IRENA's and Nemet's module prices and capacity, IRENA's levelized costs
and installed capacity by country (via Our World in Data); the Department of Energy's battery pack costs; the EIA's Annual
Energy Outlooks of 2010 to 2020 and its Electric Power Annual 2025; First Solar's, GE Vernova's, Southern Company's and
Albemarle's Forms 10-K for 2025 and JinkoSolar's, Daqo's and ReNew's Forms 20-F; CATL's and Vestas's annual reports for 2025,
Siemens Energy's results for fiscal 2025, LG Energy Solution's audited accounts for 2025 and Panasonic's results for fiscal
2026; the SEC company facts of twenty-six makers,
developers and suppliers; 26 U.S.C. 45Y as amended in July 2025; interest rates via FRED; and the Works' learning curves,
power plants and electrolyser. The answer: the parts made in factories by the million have learned, solar a quarter
cheaper for every doubling and batteries a sixth, so most of the cost is a learning investment paid early and the price
of the money borrowed to build; the makers, most of them Chinese, mostly lose money while protected factories and
regulated owners earn it; as panels get cheaper, more of the bill is wires, storage and steady power; and the hard cases,
hydrogen and new nuclear, are still far from competing on their own.

It opens with fifty years of solar modules: $132 a watt in 1975, when 0.54 MW had ever been installed, and $0.12 in 2025,
against 2.4 TW: 24% cheaper for each doubling, over twenty-two doublings. The EIA's 2010 outlook expected 19 billion kWh
of American solar in 2025; 393 billion came. From there it covers:

- Run it: buy four technologies down their learning curves with $100bn. The Works' electrolysers ($2,000/kW today,
  competitive at $500, 3 GW built, 18% a doubling) reach parity after 380 GW for $69bn; offshore wind needs $72bn,
  grid batteries $58bn, small reactors $26bn if they learn at 8%, and nothing at all can carry them if they learn at 0%.
  Split evenly, none reaches parity; concentrated, two can. Solar has already paid: about $917bn spent on modules since
  1975, $631bn of it above today's price, half of it by 2018;
- learning curves, measured: IRENA's levelized costs from $408 to $44 per MWh for solar, $114 to $33 for onshore wind and
  $208 to $78 for offshore wind, 2010-2025; DOE's battery packs from $1,415 to $139 per kWh, 2008-2023 (2023 dollars), about
  15% cheaper per doubling of electric cars sold; Vogtle Units 3 and 4 at $9,647 per kW of Georgia Power's share;
- the cost of capital: the Works' solar farm at $40 per MWh at 4% and $74 at 12% (1.9 times), against 1.4 times for a gas
  plant; capital 80% of solar's cost at 6%; the ten-year Treasury from 0.6% in 2020-21 to 4.8% by 2023;
- solar's chain: Daqo's polysilicon from $11.48 a kilogram in 2023 to $5.25 in 2025, its revenue from $4.6bn in 2022 to
  $0.67bn; JinkoSolar's revenue from RMB 118.7bn to 65.5bn and an RMB 9.2bn loss before tax in 2025 on 86.8 GW shipped;
  First Solar's 17.5 GW at about 30 cents a watt against a world price of 12, and $1,402m of Section 45X credits sold
  against $1,581m of pre-tax profit (4 cents a watt for a cell, 7 for a module); Enphase, SolarEdge and Nextpower;
- wind and the grid's equipment: world wind capacity from 17 GW in 2000 to 1,291 GW in 2025; GE Vernova's wind segment
  EBITDA of -$1,033m in 2023 and -$598m in 2025 on about $9bn of revenue, offshore revenue from $1,455m to $652m, while
  grid revenue rose from $3,955m to $6,620m; in Europe, Siemens Gamesa's loss before special items of €1.36bn on €10.4bn
  of revenue in fiscal 2025 against Siemens Energy's grid business, up a fifth at a 16% margin; capacity factors of 91%
  for nuclear, 34% for wind and 24% for solar;
- an intermission: solar capacity by country (China 1,202 GW in 2025, the EU 368, the US 211, India 136, Japan 92) and wind
  (China 641 GW); China's half of both; world solar ten times its 2015 level;
- batteries and cars: a 60 kWh pack at $85,000 in 2008 and $8,300 in 2023; electric cars at 25% of new car sales worldwide in
  2025 (China 53%, Europe 28%, the US 10%); Albemarle's and SQM's boom and bust; Tesla; Fluence and grid storage;
- the system: America's 2025 capacity (gas 513 GW, solar 212, coal 169, wind 159, nuclear 98) and generation (gas 1,811 TWh,
  nuclear 785, solar 393); rooftops' 93 TWh from 59 GW; solar's twofold seasons; what a levelized cost leaves out;
- hard cases: the Works' hydrogen at $5.21 a kilogram, $3.65 on cheap midday power, $2.02 with cheap power and a busy
  machine, against $1.50 from gas; Plug Power's losses; Vogtle at about $10,600 per kW of average output against $4,600 for
  a solar farm; Constellation's profits and the small-reactor developers' losses;
- policy and the landscape in December 2026: the Inflation Reduction Act (2022) and its July 2025 amendment, which ends the
  production credit for wind and solar projects started after 4 July 2026 unless in service by the end of 2027; revenue
  and median pre-tax margins of twenty-four listed companies; then the leaders outside America from their own reports, in
  dollars at 2025's H.10 averages: CATL ($59bn, 21% kept before tax), JinkoSolar (a 14% loss), Siemens Energy ($44bn, 6%),
  Vestas ($21bn, 6%), LG Energy Solution ($17bn, 2%, its operating profit smaller than the American production credit it
  booked), Panasonic's Energy segment ($6.6bn, 7% operating) and India's ReNew ($1.5bn, 10%, with finance costs 46% of
  revenue), so the landscape covers America, China, Europe, Japan and Korea, and India; the map;
- Called it?: every EIA outlook from 2010 to 2020 projected less American solar in 2025 than came, from 19 billion kWh in
  the 2010 edition (twenty times short) to 312 billion in the 2020 edition (21% short). This series' call: American solar
  generation in 2026 above 470 billion kWh, at 60%.

## Build it

```bash
python -m videos.industry.industry56.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry56 -q l  # the whole part, silent preview
python tools/build.py industry56                           # 1080p30 with narration
python -m videos.industry.labs 56                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_transition.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p56.py`) or comes from the Filing Room: module prices,
levelized costs and capacity (`owid_transition.csv`), battery packs (`doe_battery.csv`), the EIA's outlooks
(`eia_aeo_solar.csv`) and its 2025 power data (`eia_power.csv`, from Part 13), electric cars (`owid_ev.csv`, from Part 17),
the companies' accounts (`sec_transition.csv`) and interest rates (`fred_transition.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Twenty-two doublings | Fifty years of modules; the fitted rate; the outlooks; one machine; the title |
| 1 | Run it: buy a technology down its curve | The learning investment; four technologies; their buydowns and the choice (pause and pick); even split; concentrate; no learning; solar's bill; the lesson |
| 2 | Learning curves, measured | Levelized costs; battery packs; their learning rate; Vogtle; rates compared; the lesson |
| 3 | The cost of capital | A solar farm; costs against rates; the split; interest rates; three costs of money; the lesson |
| 4 | Solar's chain | The five stages; polysilicon; modules; First Solar; the 45X credit; inverters and trackers; the lesson |
| 5 | Wind, and the grid's equipment | Wind capacity; GE Vernova's wind; offshore, with Siemens Gamesa; the grid business, with Siemens Energy's; capacity factors; the lesson |
| — | Intermission | Solar capacity by country; wind; China's half |
| 6 | Batteries and cars | A pack's cost; electric cars' share; lithium; Tesla; grid storage; the lesson |
| 7 | The system | Capacity; generation; rooftops; seasons; what is left out; the lesson |
| 8 | Hard cases: hydrogen and nuclear | A kilogram of hydrogen; its cases; Plug Power; nuclear; a kilowatt delivered; the nuclear companies; the lesson |
| 9 | Policy and the landscape, December 2026 | The credits and their end; revenue; margins; the leaders outside America (China, Europe, Korea, Japan, India); the map |
| 10 | Called it? | The outlooks' fan; outlook by outlook; the verdict; this series' call; what to watch |
| — | Rebuilding the machine | The answer; five numbers; one fire in the Ruhr as Part 57's question |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' transition is `explainer/industry/works/transition.py`. A
technology's cost follows Wright's law, c(q) = c0 (q/q0)^-b with b = -log2(1 - learning rate); its learning investment is
the area between that curve and the price at which it competes, from today's cumulative output to the output at parity,
computed in closed form; a budget is run down the curve by bisection. Solar's learning rate is a least-squares fit of log
price on log cumulative capacity, 1975-2025; the battery rate fits DOE's pack costs against cumulative electric car sales
(a stand-in for batteries made). Solar's historic spending multiplies each year's added capacity by that year's
inflation-adjusted module price. Levelized cost recovers capital with the capital recovery factor r / (1 - (1 + r)^-T),
adds fixed operating cost and fuel, and divides by 8.76 MWh per kW a year times the capacity factor; capacity factors are
the EIA's 2025 averages, and the nuclear plant takes Vogtle's cost per kW. Hydrogen adds electricity (kWh per kg times its
price) to the electrolyser's capital and upkeep spread over the kilograms it makes. Every number of the Works is an
assumption with a range in the Register. Margins are medians of pre-tax income over revenue for the last three fiscal
years.

## Problems and solutions

**1.** *A technology's cost falls from $100 to $64 as cumulative output grows from 10 to 40 units. What is its learning
rate, and what will it cost at 160 units?*

*Solution.* From 10 to 40 is two doublings, so (1 - l)^2 = 0.64 and l = 20%. Two more doublings to 160 units multiply the
cost by 0.64 again: $64 x 0.64, about $41.

**2.** *A technology costs $1,500 per kW, competes at $600, has 4 GW built and learns at 20%. How much must be built before
it competes, and roughly what subsidy carries it there?*

*Solution.* b = -log2(0.8), about 0.32, and parity needs (1,500 / 600)^(1/b) = 2.5^3.1, about 17 times today's output:
about 69 GW. The subsidy is the area between the cost curve and $600 from 4 to 69 GW. Integrating c0 (q/q0)^-b gives about
$52.1bn of cost, less 65 GW at $600 ($38.9bn): about $13bn.

**3.** *A solar farm costs $1,000 per kW, $20 per kW a year to run, produces at 25% of capacity and lasts 25 years. What is
its cost per MWh at 7%?*

*Solution.* The capital recovery factor is 0.07 / (1 - 1.07^-25), about 0.0858, so capital costs $85.8 per kW a year. A kW
produces 8.76 x 0.25 = 2.19 MWh a year. Capital is 85.8 / 2.19, about $39 per MWh, and running costs 20 / 2.19, about $9:
about $48 per MWh, four-fifths of it capital.

**4.** *An electrolyser uses 50 kWh per kilogram of hydrogen, buys power at $30 per MWh, costs $1,500 per kW and runs 60% of
the time; its capital costs 13.2% of its price a year including upkeep. What does a kilogram cost?*

*Solution.* Electricity is 50 x 30 / 1,000 = $1.50. A kW makes 8,760 x 0.6 / 50, about 105 kg a year, and costs 1,500 x
0.132, about $198 a year: about $1.88 a kilogram. The total, about $3.38, is still more than twice hydrogen from gas.

**5.** *A reactor costs $9,647 per kW and runs 91% of the time; a solar farm costs $1,100 per kW and runs 24%. Compare
their cost per kW of average output.*

*Solution.* 9,647 / 0.91 is about $10,600 and 1,100 / 0.24 about $4,600: the reactor costs about 2.3 times as much per
kW delivered, though its power comes at night and in winter and the solar farm's does not, so the comparison flatters
solar unless storage or backup is added.

## Glossary

- **Learning curve (Wright's law, Swanson's law):** cost falling by a fixed share for each doubling of cumulative output.
- **Learning rate:** that share; 24% for solar modules since 1975 in this part's fit.
- **Learning investment (buydown cost):** the subsidy needed to carry a technology from today's cost to the cost at which
  it competes.
- **Levelized cost of electricity:** the price per MWh that repays a plant's building, running and fuel over its life.
- **Cost of capital, capital recovery factor:** the return investors require / the level yearly payment per dollar of
  capital at that rate.
- **Capacity factor:** a plant's output over a year divided by what it would produce at full power all year.
- **Polysilicon, wafer, cell, module:** the stages of a crystalline solar panel; thin film skips the first three.
- **Inverter, tracker:** turns a panel's direct current into the grid's alternating current / turns panels to follow the sun.
- **Firming:** power that fills the gaps when wind and sun are short: storage, gas, hydro.
- **Electrolyser:** a machine that splits water into hydrogen and oxygen with electricity.
- **Small modular reactor:** a nuclear reactor designed to be built in factories in many identical units.
- **Section 45X / 45Y:** America's credit for clean-energy parts made in the country / for clean electricity produced.

## Lab and interactive

- `python -m videos.industry.labs 56`: solar's learning curve; the Works' four technologies and four budget plans; solar's
  historic spending; levelized costs and battery packs; Vogtle; costs at each cost of capital; the solar chain; GE Vernova;
  capacity by country; electric cars; America's power in 2025; hydrogen; the EIA's outlooks scored; and this series' call.
- The interactive (course site): buy four technologies down their learning curves. Share out $100bn and change how fast
  they learn; see how far each gets towards competing, what each would need, and which reach parity.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p56.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- IRENA and Nemet via Our World in Data: module prices against cumulative capacity, levelized costs, installed solar and
  wind capacity (CC BY 4.0).
- US Department of Energy, Vehicle Technologies Office, Fact of the Week #1354 (August 2024).
- EIA: Annual Energy Outlooks 2010 and 2012-2020, Table 16; Electric Power Annual 2025.
- SEC EDGAR: the 2025 Forms 10-K of First Solar, GE Vernova, Southern Company and Albemarle; JinkoSolar's and Daqo's Forms
  20-F for 2025; the company facts of twenty-six companies.
- 26 U.S.C. 45Y and its notes (Pub. L. 117-169, 2022; Pub. L. 119-21, 2025), via Cornell's Legal Information Institute.
- Federal Reserve H.15 and Moody's via FRED; IEA's Global EV Outlook via Our World in Data.
- Wright, 'Factors Affecting the Cost of Airplanes', Journal of the Aeronautical Sciences (1936).
