# Industry, Built: Part 52, Education

Part 52 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the third of Act IX, *People*. It asks: why does the price of a degree rise faster than
almost anything else? It answers with the National Center for Education Statistics' *Digest of Education Statistics* (tuition
since 1963-64, enrolment since 1947, institutions, aid, and the accounts of public and private non-profit colleges) and its
2014 *Projections of Education Statistics to 2022*; the Bureau of Labor Statistics' price indexes and employment counts and
the Federal Reserve's student loan series via FRED; the 2025 Forms 10-K of Duolingo, Chegg, Coursera and Grand Canyon
Education and New Oriental's 20-F for the year to May 2022; the SEC company facts of nineteen listed firms; the 90/10 rule;
the World Bank's education spending and enrolment by country; and the Works' college. The answer: because teaching's
productivity barely grows, so its price rises with wages; because colleges spend what they raise, more and more of it around
teaching; because a high list price with aid lets a college charge each family closer to what it can pay; because when
states paid less per student, students borrowed more; and because the best colleges sell scarcity, a place in a queue.

It opens with a year at an American public college: $234 of tuition and fees in 1963-64, about $2,349 in 2023-24 dollars,
against $8,125 in 2023-24. Private non-profit colleges charged $39,303, or $54,510 with room and board, and the price index for
tuition, other school fees and childcare has risen about 16 times since 1978, against 5.4 times for all consumer prices. From
there it covers:

- Run it: price a class of 1,000 from 6,000 applicants who differ in ability and family income. One price of $35,000 brings in
  $35.0m with a strong class; $52,500, the best single price, brings in $51.7m with a weak one and nobody from a family under
  $60,000. A $70,000 list with need-based aid brings in $39.5m with a strong class, 41% of it lower-income, at an average
  discount of 44%, with 24% paying the list; merit aid buys a slightly abler class for $3.0m and takes places from poorer
  students. Charge everyone $20,000 and the class is the ablest of all, but tuition covers $20m of $38m of costs;
- a university's accounts: public colleges took in $475bn in 2021-22, $84bn from states and $83bn of tuition, $73bn from
  hospitals, and lost $12bn on investments; they spent $118bn, 26%, on instruction; private non-profits lived on $81bn of net
  tuition, $38bn of gifts and grants and $38bn of federal money; about $35,000 of revenue per public student and $53,500 per
  private one; instruction's share falling from 32% in 2009-10 to 26%;
- list price, net price: 82% of new full-time students at private non-profits got a grant from their college in 2022-23,
  averaging $25,857 against tuition of $38,315; 50% at public colleges and 26% at for-profits; the share at all colleges from
  31% in 2000-01 to 55%;
- why costs rise: Baumol's cost disease (2.2 times the relative price in 40 years at 2% productivity growth in goods); public
  colleges' spending up 61% from 2009-10 to 2021-22, instruction 32% and hospitals 147%; Bowen's revenue theory of cost; 8.2
  million people in local government education, 2.6 million in state government education and 4.1 million in private
  educational services;
- who pays: state appropriations per public student from $6,635 in 2007-08 to $4,692 in 2011-12 and $6,166 in 2021-22 (in
  2021-22 dollars), a record in the dollars of each year; student loans outstanding from $0.48tn in 2006 to $1.78tn; 71% of new
  full-time students at for-profits borrowing, 52% at private non-profits and 38% at all colleges; other countries' ways to pay;
- an intermission: seventy-six years of students, from 2.3 million in 1947 to a peak of 21.0 million in 2010 and 19.0 million
  in 2023; colleges from 3,004 in 1974-75 to 4,726 in 2012-13 and 3,896 in 2022-23, with the public count barely changed;
- for-profit colleges: enrolment from 0.2 million in 1990 to 2.0 million in 2010 and 1.0 million in 2023; the 90/10 rule;
  Perdoceo's revenue from $1.80bn in 2009 to $0.85bn in 2025; Grand Canyon Education, paid 60% of a non-profit university's
  tuition and fees for its services;
- schools, apps and tutors: $814bn of public school spending in 2020-21 for 49.4 million pupils, $14,248 each; Duolingo's 52.7
  million daily users and 12.2 million subscribers; Chegg's revenue halving, which its 10-K puts down to AI search and students' use of AI; China's ban on for-profit
  school-subject tutoring in July 2021, and New Oriental's staff falling from 88,126 to 46,653;
- research, hospitals and the top: $47bn and $27bn of research at public and private universities, $73bn and $39bn of hospital
  revenue; why the most famous universities do not grow: in the Works, 500 more places raise revenue from $36.5m to $51.6m and
  lower the class's ability from 1.47 to 1.18;
- the landscape, December 2026: revenue and five-year median margins of sixteen listed education companies (together about
  $32bn, less than a tenth of public colleges' revenue); government spending on education and tertiary enrolment in seventeen
  countries; the map;
- *Called it?*: NCES's 2014 projection of 23.9 million students in fall 2022, scored against 18.6 million: wrong by 22%; and
  this series' call of 65% that the price index for tuition, other school fees and childcare rises more than all prices in the
  twelve months to December 2027;
- a place in a queue: the answer, five numbers, and Part 53, professional services.

## Build it

```bash
python -m videos.industry.industry52.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry52 -q l  # the whole part, silent preview
python tools/build.py industry52                           # 1080p30 with narration
python -m videos.industry.labs 52                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_university.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p52.py`) or comes from the Filing Room: NCES's Digest
tables (`nces_edu.csv`), the listed firms' accounts (`sec_edu.csv`), the price, loan and employment series (`fred_edu.csv`)
and the World Bank's education indicators (`wb_edu.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | Two hundred and thirty-four dollars | Tuition then and now; since 2000; the price index against all prices; the paths; the title |
| 1 | Run it: price a class | The applicants; one price; the frontier; the schemes; merit aid; the cheap price; the lesson |
| 2 | A university's accounts | Public revenue; public spending; private non-profits; per student; teaching's share; the lesson |
| 3 | List price, net price | Who gets a grant; how large; the Works' discount; the spread of discounting; the lesson |
| 4 | Why costs rise | Baumol; the relative price; spending around teaching; Bowen; the people; the lesson |
| 5 | Who pays | State money per student, real and in each year's dollars; student loans; who borrows; abroad; the lesson |
| — | Intermission | Seventy-six years of students; the number of colleges, public and private |
| 6 | For-profit colleges | Enrolment; the 90/10 rule and borrowing; Perdoceo; Grand Canyon's services; the lesson |
| 7 | Schools, apps and tutors | Public schools; Duolingo and Coursera; Chegg; China's tutoring ban; the lesson |
| 8 | Research, hospitals and the top | Research; hospitals; why the top does not grow; scarcity; the lesson |
| 9 | The landscape, December 2026 | Revenue; margins; spending abroad; tertiary enrolment; the map |
| 10 | Called it? | The 2014 projection; the path; the verdict; this series' call; the record; what would move it |
| — | A place in a queue | The answer; five numbers; Part 53 |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' college is `explainer/industry/works/university.py`: 6,000
applicants with an ability (normal) and a family income (lognormal, median $90,000, spread 0.75). What a year is worth to an
applicant is $32,000 for the median applicant of median income, rising 30% for each standard deviation of ability and with
income to the power 0.55. Need-based aid brings the list price down to an expected family contribution of half of income;
merit aid pays a set sum per standard deviation of ability above the mean. An applicant enrols if the net price is no more
than the year is worth to them; the college takes the ablest of those willing, up to its places. Teaching a student costs
$38,000. Baumol's arithmetic gives goods a constant productivity growth and teaching none, with wages equal across sectors.
Every number of the Works is an assumption with a range in the Register. Real dollars are NCES's constant 2023-24 dollars, or
the CPI for all items where NCES gives none; revenue per student divides NCES's finance totals by fall enrolment; the
landscape's margins are medians of pre-tax income over revenue for the last five fiscal years.

## Problems and solutions

**1.** *A private college lists tuition at $60,000. Of its 1,000 students, 200 pay the full list and 800 pay $30,000 on
average after the college's grants. What is its net tuition revenue, and its discount rate?*

*Solution.* Net tuition is 200 x 60,000 + 800 x 30,000 = $12m + $24m = $36m. At list it would be $60m, so the discount rate is
1 - 36 / 60 = 40%. The list price is a starting point: the college's real price is what it collects.

**2.** *A college lists $70,000 and expects families to pay half of their income. What do families earning $40,000, $100,000
and $200,000 pay? If it also gives $4,000 of merit aid for each standard deviation of ability, what does an applicant 1.5
standard deviations above the mean from the $100,000 family pay?*

*Solution.* Half of income is $20,000, $50,000 and $100,000, so the first two pay $20,000 and $50,000 and the third pays the
$70,000 list, since half its income is more than the list. The able applicant gets 4,000 x 1.5 = $6,000 of merit aid and pays
$44,000. Need aid prices by income; merit aid by what the student brings to the class.

**3.** *Goods' productivity grows 2.5% a year and wages in teaching keep pace with wages in goods, while a class still needs
the same teacher-hours. How much dearer, relative to goods, is a year of teaching after 30 years? How long does it take to
double?*

*Solution.* 1.025 to the power 30 is about 2.10: teaching's relative price more than doubles. It doubles in ln 2 / ln 1.025, or
about 28 years. Nobody need be wasteful for this to happen; it is enough that teaching does not get faster.

**4.** *A for-profit college takes in $100m a year, $93m of it federal student aid. Under the 90/10 rule, at least 10% must come
from other sources. Keeping its federal aid at $93m, how much more must it raise elsewhere?*

*Solution.* Federal aid can be at most 90% of revenue, so revenue must be at least 93 / 0.9 = $103.3m, and other sources must
supply at least $10.3m, up from $7m: $3.3m more. The alternative is to take less federal aid, that is, fewer aided students.

**5.** *A public university has 20,000 students. The state pays $6,600 per student and tuition is $8,000. The state cuts to
$4,700 per student. If the university keeps its spending per student, what must tuition become, and by how much does it rise?*

*Solution.* The cut is $1,900 a student, or $38m in all, so tuition must rise to $9,900, about 24%. If the state later restores
its money and tuition stays where it is, the university has $38m more to spend: one reason prices rarely fall back.

## Glossary

- **List price (sticker price) / net price:** the published tuition / what a family pays after the college's grants and other
  aid.
- **Discount rate:** the college's grants as a share of tuition at list prices.
- **Need-based aid / expected family contribution:** grants that bring the price down to what a family is judged able to pay /
  that judged amount.
- **Merit aid:** grants for ability, test scores or talent, whatever a family's income.
- **Baumol's cost disease:** the rising relative price of services whose productivity grows slowly, when their wages keep pace
  with the rest of the economy.
- **Revenue theory of cost (Bowen):** a college raises all the money it can and spends all it raises.
- **State appropriations:** money a state legislature gives its public colleges for their running costs.
- **Pell Grant:** the federal grant for students from low-income families.
- **90/10 rule:** a for-profit college must get at least 10% of its revenue from sources other than federal student aid.
- **Gross enrolment ratio:** students of any age as a share of the age group that would normally be enrolled.
- **Online program manager / services agreement:** a company that recruits students, runs technology and provides back-office
  services for a university, for a share of its tuition.

## Lab and interactive

- `python -m videos.industry.labs 52`: tuition then and now; the Works' schemes, its best single price, a larger class and a
  cheap price; public and private colleges' accounts; institutional grants; Baumol and spending growth; state appropriations;
  student loans and borrowing; enrolment; for-profit enrolment; public schools; New Oriental's staff; the listed companies'
  revenue; the 2014 projection scored; and this series' call.
- The interactive (course site): price a class. Choose a list price, need-based aid, merit aid, how much families are expected
  to pay and how many places; see revenue against the class's ability beside the single-price frontier, and each admitted
  student's family income and price.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p52.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- NCES, *Digest of Education Statistics* 2023 and 2024: Tables 203.10, 236.10, 303.10, 317.10, 330.10, 331.20, 333.10, 333.40,
  334.10 and 334.30.
- NCES, *Projections of Education Statistics to 2022* (NCES 2014-051, February 2014).
- BLS consumer price indexes and Current Employment Statistics, and the Federal Reserve's G.19 student loans, via FRED.
- SEC EDGAR: the 2025 Forms 10-K of Duolingo, Chegg, Coursera and Grand Canyon Education; New Oriental's Form 20-F for the year
  to 31 May 2022; the company facts of nineteen listed firms.
- 34 CFR 668.28 (the 90/10 rule), via eCFR.
- World Bank, World Development Indicators (from the UNESCO Institute for Statistics).
