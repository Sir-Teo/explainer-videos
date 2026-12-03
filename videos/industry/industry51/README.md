# Industry, Built: Part 51, Health Insurance and the Drug Channel

Part 51 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the second of Act IX, *People*. It asks: where does the money go between the premium and the
pill? It answers with the 2025 Forms 10-K of UnitedHealth, CVS Health, Cigna, Elevance, Humana, Centene, Molina and Eli
Lilly; the Senate Finance Committee's 2021 staff report on insulin; the FTC's two interim reports on pharmacy benefit managers;
KFF's 2025 employer survey; MedPAC's March 2026 chapters on Medicare Advantage and Part D; CMS's national health accounts, its
2026 open enrollment report and its actuary's 2010 memorandum on the Affordable Care Act; the loss-ratio rules; the World
Bank's health spending by payer; the SEC company facts of eleven listed firms; and the Works' health plan and drug channel.
The answer: to an insurer that keeps a few cents of each premium dollar if it keeps the right pool; through risk adjustment,
which turns diagnoses into money; mostly from employers and the government, with the insurer often just running the plan;
through benefit managers that trade a place on the drug list for a share of the list price; and, more and more, around a
circle inside one company that owns every link.

It opens with Eli Lilly telling the Senate Finance Committee in 2019 that it kept about $28 for a Humalog KwikPen in 2015 and
about $24 in 2018, while the pen's list price nearly doubled. In 2025 Lilly reported $65.2bn of revenue after $62.1bn of
rebates, discounts and returns: about 49 cents of each list-price dollar went back down the channel. From there it covers:

- Run it: price a health plan for a town of 20,000 people who must all pay the same; the viewer picks a price, then one
  way to hold the healthy in (a penalty, a subsidy, a deductible or a narrow network), before seeing what each does. At the town's average cost of $7,752, 61%
  buy, and they cost $9,958; repricing each year to the buyers' cost settles at $12,118 with 35% insured. A $3,000 subsidy holds
  74% at $9,151, a $1,000 penalty 45%; a deductible or a narrow network alone drives the healthy away. When the subsidy ends the
  market falls back, as America's did in 2026, when the enhanced subsidies expired, the average premium before tax credits rose
  from $619 to $741 a month and sign-ups fell from 24.3 to 23.1 million;
- an insurer's books: UnitedHealth's $352bn of premiums and $314bn of medical costs (89.1%, up from 83.2% in 2023) and a 4.2%
  operating margin; the loss ratios of the large insurers since 2017; the 80% and 85% floors; private insurance's $176bn of
  administration and profit on $1.64tn in 2024; 2025's squeeze;
- selection and risk adjustment: community rating; transfers between plans by risk score in the Works, and coding that moves
  money without anyone being sicker; Centene's $504m cut and $545m payable; MedPAC's coding intensity (14%) and favourable
  selection (11%, $57bn);
- networks and the employer: negotiated prices; KFF's 2025 premiums of $9,325 single and $26,993 family, of which workers pay
  $1,440 and $6,850; 67% of covered workers in self-funded plans; UnitedHealthcare's 21.5 million fee-based members against 8.2
  million risk-based;
- Medicare and Medicaid run by insurers: Medicare Advantage from 37% of eligible beneficiaries in 2018 to 55% in 2025, 34.9
  million members and $537bn, 14% ($76bn) above traditional Medicare in 2026; Humana's shrinking membership; Medicaid's
  enrolment and the Medicaid insurers' rising ratios;
- an intermission: Americans by type of coverage since 1987; the uninsured from 48.1 million in 2010 to 25.2 million in 2023
  and 28.0 million in 2024; the Marketplace from 5.5 million to 21.1 million, and its 2026 premiums;
- the benefit manager: what it does; the three largest processed nearly 80% of 6.6 billion prescriptions in 2023; their claims
  and their margins of 3 to 5 cents; Part D rebates from $16bn in 2014 to $77bn in 2024;
- list against net: one pack at $300 followed link by link in the Works; at the same $100 net, raising the rebate from 0 to 70%
  lifts the list price from $102 to $357, the patient's coinsurance from $27 to $92 and the benefit manager's take from $3 to
  $28, while the plan's net cost falls; spread pricing on generics; the FTC's $7.3bn on 51 specialty generics; patients' share
  of retail drug spending from 82% in 1970 to 12% in 2024;
- one company, every link: UnitedHealth's businesses sold $173bn to one another and CVS's $72bn; segment earnings in a bad
  year; CVS's stores from more than 9,900 to about 9,000; Walgreens' closures and buyout;
- the landscape, December 2026: revenue and five-year median margins of eight insurers and three wholesalers; 2025 against the
  median; who pays for health care in fourteen countries; the payers that file no accounts;
- *Called it?*: the CMS actuary's April 2010 forecast for 2019, scored against CMS's own accounts: right about Medicare and
  Medicaid, but the Exchanges drew 9.8 million against about 31 million, employer cover held up and 31.9 million stayed
  uninsured against 23.1 million; and this series' call of 60% that the uninsured number 30 million or more in 2026;
- between the premium and the pill: the answer, and Part 52, education.

## Build it

```bash
python -m videos.industry.industry51.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry51 -q l  # the whole part, silent preview
python tools/build.py industry51                           # 1080p30 with narration
python -m videos.industry.labs 51                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_healthplan.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p51.py`) or comes from the Filing Room: the national
health accounts' insurance and drug tables (`cms_ins.csv`), the listed firms' accounts (`sec_plans.csv`) and the World Bank's
health spending by payer (`wb_payers.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Twenty-four dollars a pen | Lilly's net price; list prices; the chain and the rebates; Lilly's 2025 rebates; the title |
| 1 | Run it: price a health plan | The town; the first premium; the spiral; the curves; the levers; the subsidy ends; the lesson |
| 2 | An insurer's books | UnitedHealth's dollar; loss ratios; the floors; private insurance's overhead; 2025; the lesson |
| 3 | Selection and risk adjustment | The rules; transfers; coding; Centene; Medicare Advantage; the lesson |
| 4 | Networks, and the employer who pays | Networks; employer premiums; self-funding; who bears the risk; the lesson |
| 5 | Medicare and Medicaid, run by insurers | Medicare Advantage's share and size; Humana; Medicaid; the lesson |
| — | Intermission | Coverage by type since 1987; the uninsured; the Marketplace |
| 6 | The benefit manager | Its jobs; the three; claims; margins; Part D rebates; the lesson |
| 7 | List against net, link by link | One pack; the rebate ladder; who gains; spread pricing; specialty generics; the patient's share; the lesson |
| 8 | One company, every link | The picture; UnitedHealth; segment earnings; CVS; the pharmacies; the lesson |
| 9 | The landscape, December 2026 | Revenue; margins; 2025; who pays abroad; the map |
| 10 | Called it? | The 2010 forecast; the score; the verdict; this series' call; the path; what would move it |
| — | Between the premium and the pill | The answer; Part 52 |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' health plan is `explainer/industry/works/healthplan.py`:
20,000 people whose expected yearly costs are lognormal with a mean of $7,000 and a spread of 0.7 (what each knows of next
year); a year's claims are exponential around that expectation; with a deductible D the plan pays c x exp(-D / c) on average.
A person buys when the plan's value, 1.5 times the claims it expects to pay times a personal taste (lognormal, spread 0.5), plus
$2,000, and any penalty for going without, is at least the premium less any subsidy. The plan's cost is the claims it pays (85%
in a narrow network, which is worth 75% as much to members) plus $750 of administration; each year it charges last year's
average cost of its buyers. Risk adjustment pays each plan (its risk score less one) times the market's average cost per
member, so transfers sum to zero; coding raises a plan's recorded score. The drug channel is
`explainer/industry/works/rx.py`: the maker sells at list less 2% for prompt payment, the pharmacy buys at list less 0.5% and is
paid list plus 2% and a $2 fee, the patient pays 25% coinsurance on that, the maker rebates a share of list to the benefit
manager, which keeps 10% and charges a $3 fee. Every number of the Works is an assumption with a range in the Register.
Loss ratios are claims over premiums as tagged in the companies' XBRL; Lilly's sales at list are revenue plus its reductions
of net sales; the landscape's margins are medians of pre-tax income over revenue for the last five fiscal years.

## Problems and solutions

**1.** *An insurer collects $100bn of premiums, pays 88% out in medical costs and spends 9% on administration. What is its
margin? If medical costs rise two points faster than it priced for, what then?*

*Solution.* 100 - 88 - 9 = $3bn, a 3% margin. With a 90% ratio the margin is $1bn: two points of the loss ratio take two-thirds
of the profit. That is why insurers watch the ratio quarter by quarter, and why 2025 hurt.

**2.** *An insurer's individual plans in one state collect $500m of premiums and pay $370m of claims. The floor is 80%. What
must it do?*

*Solution.* Its loss ratio is 370 / 500 = 74%, six points below the floor, so it must rebate 0.06 x 500 = $30m to its members.
(The real rule averages three years and allows some adjustments; the idea is the same.)

**3.** *A town has 60 healthy people who cost $2,000 a year and value cover at $3,500, and 40 sick people who cost $12,000 and
value it at $14,000. An insurer must charge one premium equal to the average cost of its buyers. Where does the market settle?
What is the smallest subsidy per buyer that keeps everyone insured, and what does it cost?*

*Solution.* At the average cost of all, $6,000, the healthy do not buy ($3,500 < $6,000); the buyers are the sick, who cost
$12,000, so the premium becomes $12,000 and only the sick buy (they value cover at $14,000). To keep everyone, the healthy must
face a net price of $3,500 or less at a premium of $6,000: a subsidy of $2,500 a buyer, costing $250,000 for the town's 100
people.

**4.** *A drug lists at $400. The maker pays a 60% rebate, the benefit manager keeps a tenth of it, and the patient pays 30%
coinsurance on the list price. What do the patient, the maker and the plan get or pay? If the maker cut the list to $170 and
paid no rebate, what would the patient pay?*

*Solution.* The rebate is $240: the benefit manager keeps $24 and the plan gets $216 back. The patient pays $120; the maker
keeps about $160. At a $170 list price with no rebate, the maker keeps about the same, the patient pays $51, and the plan loses
its $216 rebate but pays less at the counter. A high list price with a high rebate moves cost from the plan to the patient.

**5.** *Plan A has 50,000 members who cost $4,000 a year; Plan B has 50,000 who cost $8,000. What does risk adjustment
transfer? If Plan A records 6% more diagnoses for the same people, how much moves?*

*Solution.* The market's average is $6,000, so A's score is 0.67 and B's 1.33; A pays B (1 - 0.67) x 6,000 x 50,000 = $100m.
With A's recorded score raised 6% and the scores renormalized, A's score is about 0.69 and it pays about $92m: some $8m moves
from B to A through paperwork alone.

## Glossary

- **Premium / claims / medical care ratio:** what members or their employers pay / what the plan pays for care / claims over
  premiums.
- **Medical loss ratio floor:** the minimum share of premiums that must go to care (80% or 85%), or the difference is rebated.
- **Community rating:** one price for everyone in a market, varied only by age, place and smoking, not health.
- **Adverse selection / death spiral:** the people most likely to need cover are the most likely to buy it / premiums chasing a
  pool that gets sicker as the healthy leave.
- **Risk adjustment / risk score / coding intensity:** transfers between plans by the expected cost of their members / a
  number computed from members' diagnoses / recording more diagnoses for the same people.
- **Self-funded plan / administrative services only:** an employer pays its workers' claims itself and hires an insurer to run
  the plan for a fee.
- **Medicare Advantage / Medicaid managed care:** private plans paid a sum per member to run Medicare or a state's Medicaid.
- **Pharmacy benefit manager (PBM):** the firm that runs a plan's drug benefit: the formulary, the pharmacy network, rebates
  and its own mail and specialty pharmacies.
- **Formulary:** the list of drugs a plan covers and what each costs the patient.
- **List price (WAC) / net price:** the maker's published price to wholesalers / what it keeps after rebates and discounts.
- **Rebate / spread pricing:** money the maker pays back for formulary placement / a benefit manager charging the plan more
  than it pays the pharmacy.
- **NADAC:** the national average drug acquisition cost, a survey of what pharmacies pay for drugs.

## Lab and interactive

- `python -m videos.industry.labs 51`: Lilly's net and list prices and rebates; the Works' plan, its spiral and its levers; the
  subsidy's end; UnitedHealth's books; the floors; private insurance's overhead; risk adjustment and coding; employer premiums;
  Medicare Advantage; coverage in 2024 and the 2026 Marketplace; benefit managers' shares, claims, margins and Part D rebates;
  the rebate ladder; the FTC's specialty generics; internal sales; the 2010 forecast scored; and this series' call.
- The interactive (course site): price a health plan that everyone pays the same for. Choose a subsidy, a penalty for going
  without, a deductible, a narrow or broad network, how much people know of their own costs and the plan's administration; see
  demand against the buyers' average cost and the market year by year.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p51.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: the 2025 Forms 10-K of UnitedHealth, CVS Health, Cigna, Elevance, Humana, Centene, Molina and Eli Lilly; CVS's
  10-K for 2021; Walgreens Boots Alliance's 10-K for fiscal 2024 and 8-K of 28 August 2025; the company facts of eleven listed
  firms.
- Senate Finance Committee, 'Insulin: Examining the Factors Driving the Rising Cost of a Century Old Drug' (2021).
- FTC, interim staff reports on pharmacy benefit managers (July 2024; January 2025).
- KFF, 2025 Employer Health Benefits Survey.
- MedPAC, *Report to the Congress: Medicare Payment Policy*, March 2026, chapters 12 and 13.
- CMS: National Health Expenditure Accounts, 1960-2024 (Tables 16, 20 and 22); *Health Insurance Exchanges 2026 Open
  Enrollment Report*; Office of the Actuary, memorandum of 22 April 2010.
- 45 CFR 158.210 and 42 CFR 422.2410.
- World Bank, World Development Indicators (from the WHO's Global Health Expenditure Database).
