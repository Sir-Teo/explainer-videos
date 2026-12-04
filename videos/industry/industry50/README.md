# Industry, Built: Part 50, Hospitals and Doctors

Part 50 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the first of Act IX, *People*. It asks: why does nobody know what a hospital stay costs,
including the hospital? It answers with CMS's National Health Expenditure Accounts for 1960-2024 and its 2016 projection;
MedPAC's March 2026 report to the Congress; a study of hospital prices from insurers' claims; the 2025 Forms 10-K of HCA,
Tenet, Community Health Systems, DaVita and AMN Healthcare; the BLS's employment, consumer and producer price series; the
World Bank's health spending and life expectancy; the SEC company facts of twelve listed firms; the 2025 results of Fresenius
Helios and Apollo Hospitals; China's and Japan's hospital counts by owner; and the Works' hospital. The
answer: the patient receives the care, the doctor decides on it and a payer pays for it. Each payer pays its own price, set
by rule, struck in a bargain or not paid at all; the list price is about ten times the cost of care and almost nobody pays
it; private insurers make up what the public payers do not. So a hospital stay has as many prices as there are payers.

It opens in Dallas in December 1929, weeks after the crash, where the new head of Baylor University Hospital found that many
of its unpaid bills were schoolteachers'. He offered them 21 days of care for 50 cents a month, paid in advance; about 75%
joined, and the plan grew into Blue Cross. In 2024 Americans spent $5.28tn on health, $15,474 a person and 18% of GDP, and
paid 2.5% of their $1.63tn of hospital bills themselves, against 8.8% in 1970. From there it covers:

- Run it: balance the budget of a 300-bed hospital that keeps 2.6 cents of each dollar, choosing among three levers (raise
  private prices, close a unit, staff more thinly) after a pause. Medicare, Medicaid and the uninsured
  are served at a loss and private insurers at a profit. Wages rising 5% a year against Medicare's 2.6% and Medicaid's 1%
  take the margin to -10.2% in five years; raising private prices 3% a year leaves -2.7%; 6% a year, the best, ends at 4.5%;
  10% a year ends near zero, because insurers steer patients elsewhere; closing a maternity unit that loses $5.1m lifts the
  margin to 7.1%, once;
- the triangle of patient, provider and payer: who paid America's $1.63tn of hospital care in 2024 (private insurance $559bn,
  Medicare $440bn, Medicaid $319bn, patients $41bn) and how the shares moved since 1970;
- how a hospital is paid: by the day, the case, the service or the head, and the length of stay each rewards; Medicare's
  move to a price per case in 1983;
- the price list nobody pays: the chargemaster; HCA's list prices of about $663bn in 2025 against $75.6bn collected and
  $63.6bn of costs of care; uncompensated care, $48.0bn at charges and $4.6bn at cost; private spending a person that
  varies threefold across regions, half of it from prices; hospitals without rivals charging 12% more;
- payer mix as the business model: HCA's revenue by payer (private insurers 49%); MedPAC's all-payer margin of 6.5% against
  -12.1% on traditional Medicare; the Works by payer; DaVita's commercial patients, 11% of patients and 26% of revenue; the
  emergency room's duty to treat;
- an intermission: health spending from 5% of GDP in 1960 to 18% in 2024; 9.28 million jobs in clinics and 5.82 million in
  hospitals; hospital prices 23 times what they were in 1978, against 5.4 for all prices; and two indexes that split since
  1992, the one that follows patients and private insurers up 5.5 times and the one that counts every payer up 2.5 times;
- what a hospital costs: HCA's dollar (43.5 cents to salaries and benefits); 190 hospitals, 50,436 beds, 73% full; 8.7
  employees for each filled bed; $18.4 thousand of revenue and $16.0 thousand of cost per equivalent admission; travel
  nurses and AMN's revenue from $2.2bn to $5.2bn and back to $2.7bn; staffing more thinly in the Works;
- doctors and care outside the hospital: spending by kind of care; the fee schedule; surgery centres; dialysis;
- other systems: spending a person against life expectancy in eighteen countries; shares of GDP; what patients pay
  themselves; Britain, Germany, Japan, Singapore, India and China;
- the landscape, December 2026: revenue, five-year median margins and pay bills of the listed operators, whose five hospital
  systems together take about one dollar in twelve of America's hospital spending; the non-profit and public hospitals no
  listed company owns; Fresenius Helios ($15.3bn in 2025, 9.8% EBIT before special items, about 140 hospitals in Germany and
  Spain) and Apollo Hospitals ($1.44bn in the year to March 2026, 24.4% EBITDA, 8,131 beds) beside HCA, at 2025 average
  exchange rates; who owns the hospitals of China (public hospitals: 30% of 38,710 at the end of 2024, 69% of beds, 82% of
  admissions) and Japan (the state and public bodies: 19% of 8,060 in October 2024, 30% of beds; private medical
  corporations: 70% of hospitals, 56% of beds); NHS trusts, Ramsay, Fortis, Narayana and IHH;
- *Called it?*: CMS's projection of July 2016, 5.8% a year and 20.1% of GDP by 2025. Spending grew 5.78% a year, almost
  exactly as forecast, but the share was 18.0% in 2024, because GDP in dollars grew faster than expected: right about health,
  wrong about the economy. Our call: 60% that American hospital care in 2026 is $1.9tn or more;
- paid by someone else: the answer, and Part 51, health insurance and the drug channel.

## Build it

```bash
python -m videos.industry.industry50.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry50 -q l  # the whole part, silent preview
python tools/build.py industry50                           # 1080p30 with narration
python -m videos.industry.labs 50                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_hospital.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p50.py`) or comes from the Filing Room: the national
health accounts (`cms_nhe.csv`), the listed firms' accounts (`sec_care.csv`), the BLS's jobs and prices (`fred_care.csv`) and
the World Bank's health indicators (`wb_health.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Fifty cents a month | The Baylor plan of 1929; the plan; American health spending today; who pays at the bedside; the title |
| 1 | Run it: balance the hospital's budget | The hospital in the Works; its payers; the squeeze; three levers and a pause; raising private prices; closing a unit; the lesson |
| 2 | The triangle: patient, provider, payer | The picture; who paid in 2024; fifty years of shares; the lesson |
| 3 | How a hospital is paid | Four ways; by the day and by the case; by the service and by the head; 1983; the lesson |
| 4 | The price list nobody pays | The bill; HCA's charges, revenue and costs; uncompensated care; the price study; the lesson |
| 5 | Payer mix as the business model | HCA's payers; MedPAC's margins; the Works by payer; DaVita; the emergency room; the lesson |
| — | Intermission | Health spending over GDP since 1960; jobs; hospital prices; two price indexes |
| 6 | What a hospital costs | HCA's dollar; capacity; per bed and per case; agency staff; staffing thinly; the lesson |
| 7 | Doctors, and care outside the hospital | Spending by kind; doctors; surgery centres; dialysis; the lesson |
| 8 | Other systems | Spending against life expectancy; shares of GDP; out of pocket; five models; the lesson |
| 9 | The landscape, December 2026 | Revenue; margins; pay bills; the hospitals no listed company owns; groups abroad in dollars; owners in China and Japan; other names |
| 10 | Called it? | CMS's 2016 forecast; growth; the share; the verdict; our call; the path; what would move it |
| — | Paid by someone else | The answer; Part 51 |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' hospital is `explainer/industry/works/hospital.py`: 300
beds, 73% full, stays of 4.8 days (16,653 admissions a year); staff cost $1,650 a patient-day, supplies $3,000 a case and
fixed costs $125m a year; 45% of patients on Medicare at $15,900 a case, 18% on Medicaid at $14,300, 32% privately insured
at $28,500 and 5% uninsured paying $1,500. Fixed costs are shared by cases, so each payer's profit or loss is its revenue
less its cases at the average cost. The maternity unit has 1,800 cases a year, 62% on Medicaid, stays of 2.6 days and $25m
of costs of its own. Run it raises wages 5% a year, supplies 3%, fixed costs 2.5%, Medicare's price 2.6% and Medicaid's 1%;
a rise in private prices above 6% a year loses two points of privately insured patients for each point above it, each year.
Every number of the Works is an assumption with a range in the Register. HCA's charges are its costs of patient care over its
cost-to-charges ratio; its costs and revenue per equivalent admission count outpatient work. Health's share of GDP and the
growth rates are this series' arithmetic on CMS's accounts. The landscape's margins are medians of pre-tax income over
revenue for the last five fiscal years.

## Problems and solutions

**1.** *A hospital's average case costs $18,000. Medicare pays $16,000 for 45% of its cases, Medicaid $14,000 for 20%,
private insurers $28,000 for 30% and the uninsured $1,500 for 5%. What is its margin? What if five points of patients move
from private insurance to Medicaid?*

*Solution.* Revenue per case is 0.45 x 16,000 + 0.20 x 14,000 + 0.30 x 28,000 + 0.05 x 1,500 = $18,475, so the margin is
475 / 18,475 = 2.6%. With 25% private and 25% Medicaid, revenue per case is $17,775: a loss of 1.3%. Every payer but one
pays less than the average cost, so the margin depends on the mix.

**2.** *A hospital's costs of patient care are $64bn and its cost-to-charges ratio is 9.6%. What are its charges? It reports
$48bn of uncompensated care at charges; what did that care cost?*

*Solution.* Charges are 64 / 0.096 = about $667bn, about ten times costs. The uncompensated care cost about 48 x 0.096 =
$4.6bn. A figure at charges is about ten times the same figure at cost, so which one a hospital quotes depends on what it
wants to show.

**3.** *A stay costs $1,650 a day in staff, $3,000 in supplies and $7,500 of fixed cost. Compare the profit at stays of 3 and
6 days when the hospital is paid $4,200 a day, and when it is paid $20,000 a case.*

*Solution.* The cost is 1,650 L + 10,500: $15,450 at 3 days and $20,400 at 6. Paid by the day, profit is 4,200 L minus that:
-$2,850 at 3 days and +$4,800 at 6. Paid by the case: +$4,550 at 3 days and -$400 at 6. Paying by the day rewards long stays,
paying by the case short ones: the incentive Medicare chose when it began paying by the case in 1983.

**4.** *In 2014 health spending was 17.5% of GDP. If it grows 5.8% a year and GDP in dollars 4.5%, what is its share in
2025? What if GDP grows 5.2% instead?*

*Solution.* The share grows by the ratio of the growth rates each year: 17.5 x (1.058 / 1.045)^11 = 20.0%. With GDP at 5.2%,
17.5 x (1.058 / 1.052)^11 = 18.6%. A forecast of a ratio can get its numerator right and still miss, as CMS's 2016 forecast
did.

**5.** *A hospital's revenue is 100 and its costs 97: staff 60% of costs, everything else 40%. Public payers bring 55 of
revenue and private insurers 45. Next year wages rise 5%, other costs 2.5% and public prices 2%. What is the margin if private
prices do not change, and what rise in private prices keeps it at 3%?*

*Solution.* Costs become 97 x (0.6 x 1.05 + 0.4 x 1.025) = 100.9 and revenue 55 x 1.02 + 45 = 101.1: a margin of 0.2%. To
keep 3%, revenue must be 100.9 / 0.97 = 104.0, so private revenue must be 104.0 - 56.1 = 47.9, a rise of 6.4%. Wages that
outrun public prices push the whole gap onto private insurers.

## Glossary

- **Payer:** whoever pays the bill: a private insurer, Medicare, Medicaid or the patient.
- **Medicare / Medicaid:** the federal programme for people 65 and over and some disabled people / the state and federal
  programme for people with low incomes.
- **Managed Medicare (Medicare Advantage) / managed Medicaid:** the same programmes run through private insurers.
- **Chargemaster:** a hospital's list of prices for everything it does, from which almost nobody pays.
- **Cost-to-charges ratio:** costs of patient care as a share of charges at list prices.
- **Uncompensated care:** charity care and bad debt: care the hospital was not paid for.
- **Paid by the case (DRG):** one price for an admission, set by its diagnosis, whatever the length of stay.
- **Fee for service / capitation:** a fee for each service / a fixed sum a year for each member, whatever is done.
- **Payer mix:** the shares of a hospital's patients or revenue from each payer.
- **Occupancy / average length of stay:** the share of beds filled on an average day / days in hospital per admission.
- **Equivalent admission:** admissions scaled up to count outpatient work.
- **MedPAC:** the Medicare Payment Advisory Commission, which advises the Congress on Medicare's payments.
- **Site-neutral payment:** paying the same for a service whether it is done in a hospital or a clinic.

## Lab and interactive

- `python -m videos.industry.labs 50`: the Works' hospital by payer, its maternity unit and five years of budget; hospital
  care by payer; paying by the day and by the case; HCA's charges, collections and uncompensated care; MedPAC's margins;
  DaVita's commercial patients; hospital prices and jobs; the two price indexes; HCA per bed and per case; doctors, drugs and
  surgery centres; other countries; pay bills; CMS's 2016 forecast scored; and this series' call.
- The interactive (course site): balance a hospital's budget. Choose the yearly rise in private prices, whether to close the
  maternity unit, how much thinner to staff, wage growth, Medicare's price rise and how much insurers tolerate; see five
  years of margin and the margin in year 5 by yearly rise.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p50.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- CMS Office of the Actuary: National Health Expenditure Accounts, 1960-2024 (December 2025), and *National Health
  Expenditure Projections 2015-2025* (July 2016).
- MedPAC, *Report to the Congress: Medicare Payment Policy*, March 2026, chapter 3.
- SEC EDGAR: the 2025 Forms 10-K of HCA Healthcare, Tenet, Community Health Systems, DaVita and AMN Healthcare; the company
  facts of twelve listed firms.
- Cooper, Craig, Gaynor and Van Reenen, 'The Price Ain't Right? Hospital Prices and Health Spending on the Privately Insured',
  *Quarterly Journal of Economics* (2019).
- BLS via FRED: employment in hospitals and ambulatory care; the CPI for hospital and related services and the PPI for
  hospitals; the BLS fact sheet on the scope of the CPI's medical indexes.
- World Bank, World Development Indicators (from the WHO's Global Health Expenditure Database).
- Blue Cross and Blue Shield of Texas, its account of the Baylor plan: sponsor content on the Texas Tribune's site (2019) and
  its news release '95 years strong' (December 2024).
- Fresenius, press release on the fourth quarter and full year 2025 (25 February 2026): Fresenius Helios.
- Apollo Hospitals Enterprise, results for the fourth quarter of FY2026, filed with the National Stock Exchange of India
  (20 May 2026).
- National Health Commission of China, *Statistical Bulletin on the Development of Health in China, 2024* (December 2025).
- Ministry of Health, Labour and Welfare of Japan, *Survey of Medical Institutions 2024*, summary of results.
- Federal Reserve, H.10: 2025 average exchange rates for the euro and the rupee.
