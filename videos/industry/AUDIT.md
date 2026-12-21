# Industry, Built: the audit of December 2026

All sixty-four films were audited for what a general audience needs: a story to follow, motion on the screen, and
frames that carry more information in less space. This file records what was measured, what was found, what was
changed, and what is left. The standard that came out of it is SYLLABUS §1.5.

## How the films were measured

`tools/industry_audit.py` runs a film's scenes without rendering them (manim's dry run, silent narration) and measures
every beat at its last frame, on a 32 × 18 grid with the bottom strip of sources and tags left out:

- **frame filled**: the share of the frame that something occupies;
- **graphic share**: the share of the occupied frame that is a graphic (a chart, a drawing, a tile, a card), not text;
- **time something moves**: the share of a beat's time in which something in the frame enters, grows or changes (the
  camera's own movement does not count);
- **sparse beats**: beats under 20% filled; **text-only beats**: beats under 25% graphic;
- **fade-only beats**: beats whose every entrance is a plain fade;
- **only the camera moves**: the share of the time filmed as the camera's slow push-in, with nothing in the frame moving;
- **nothing moves**: the share of the time spent on a frozen frame.

```bash
EXPLAINER_TTS=silent python tools/industry_audit.py industry41        # one film, beat by beat
python tools/industry_audit.py compare renders/audit_baseline          # before against after
```

The story was audited by reading: the opening of every film, every chapter card and every outro.

## What was found

The films fell into two groups.

- **Parts 1–17** were animated by hand, scene by scene. They scored best (their frames were the fullest and most
  graphic), but nearly all of their narration (86%) ran over a frame in which nothing moved.
- **Parts 18–64** were built on the shared beat engine. Their frames were sparse (70% of beats under a fifth full in
  the sample), about half their beats were text alone (lists, recaps, equations, verdicts), 91% of beats revealed
  everything with a plain fade, and four-fifths of the narration ran over a still frame. Number-only beats (a row of
  figures and nothing else) were the most common weak frame.

On story: about two-thirds of the films already opened on a scene (Leontief's table of 1936, the oil tanks at Cushing in
April 2020, Disraeli and the Thames in 1858). Eighteen opened on a table of numbers instead. Chapter cards named the
chapter but not where the story stood, and the outros answered the question without returning to the opening.

## What was changed

**Story**

- Eighteen films now open on a scene and state their puzzle before their first number: an airport window (18), a lift
  plate (19), an operating theatre (21), a shopping street (23), an office tower (26), a phone at night (30), a Walmart
  till (31), a pharmacy counter (33), engineers writing a program (36), a living room in 2010 (39), the Thursday SVB's
  depositors left (43), a student arriving in 1963 (52), partners learning what their year was worth (53), a bank's
  code written in Bengaluru (54), a neighbour's solar panels (56), the two halves of Meta (58), a rocket on its pad
  (59), and the car's puzzle stated outright (17). Seventeen of their outros return to that scene before the answer.
- Every chapter card carries the part's own question, the film's running mystery, and a row of the film's chapters
  with a marker travelling from the last chapter to this one.

**Motion** (every film)

- *Correction, 21 December 2026.* Until that date `IndustryScene` was not a `MovingCameraScene`, and manim redraws still
  objects during a camera move only for those, so the push-in described here was filmed as a frozen frame. Films rendered
  earlier do not show it, and the column "only the camera moves" below was, on screen, "nothing moves".
- Every scene is an `IndustryScene`, filmed through a moving camera: a pause in the narration becomes a slow push-in of
  a few per cent (the documentary's slow zoom), which on a long beat eases back out and in again, so the frame never
  freezes. It moves nothing relative to anything else, so hand-placed arrows and labels in Parts 1–17 stay aligned.
  Between beats the frame slides away. The audit counts this camera time apart: it keeps a frame alive, but it is not
  animation, and the table below reports it separately.
- Every reveal made during narration is paced to it: a drawing written to take a second, followed by several seconds
  of talk before the next bookmark, runs up to two and a half times as long, so it is still being drawn while it is
  explained, and it always finishes before the next bookmark, so the timing of Parts 1–17 holds. Plain fades and quick
  emphases keep their speed.
- In the beat engine each kind of thing has its own entrance: bars grow from their base along a track, chart lines are
  drawn with a glint running along them and the area beneath filling in, numbers pop onto their tiles, markers flash,
  text slides in, lists and table rows cascade, drawings assemble from their parts.

**Compact, information-dense frames** (Parts 18–64 automatically, Parts 1 and others by hand)

- Lists of findings and the recap at the end of every chapter become numbered cards with an accent bar in each line's
  colour (or one panel when they are set tight).
- Tables are striped, and every numeric column gets in-cell bars in proportion to its largest value.
- Figures on tiles carry an arrow when they are a change and a donut when they are a share.
- A beat that is nothing but figures shows what they mean: a hundred squares with that many lit for a share, columns
  in proportion for sums of money, and otherwise a drawing of the part's industry (a blast furnace, a stadium, a
  hearse) beneath them.
- A call (this series' forecast, with a line 'Probability: N%') draws its odds as a bar, marks its reasons for and
  against with + and − chips, and sits on a panel; an industry's map by role gets a card per column in the role's
  colour; a list set as cards, and a call, get a drawing of the part's industry in the empty band beneath them; a
  table revealed column by column keeps its stripes and in-cell bars.
- New builders for frames that hold more than one thing: `pictogram`, `sparkline`, `timeline`, `flow`, `sliver` (a
  thin toll magnified against the sum it is charged on) and `stat_cards(columns=True)`.
- Beats redrawn by hand: every beat the audit found under 15% filled and under a quarter graphic, in every part, was
  redrawn or given a picture of what it says. Among them: Apple's margin as tiles and columns, and the teardown with
  its exploded phone (1); Wright's rule in the teaser for Part 4 (3) and the moat in the teaser for Part 5 (4); OPEC's
  later choices marked on WTI's price (8); the watch list pinned on a world map (9); Uri's price cap against a normal
  year's price, to scale (13); a faster rival permit as paired bars, and Thames Water's debt per customer as a row of
  houses (14); a picture under each DuPont term (16); Embraer's margin year by year (18); Caterpillar's two forecasts as
  ranges (19); markets as bubbles, what rides on each patent date, and tirzepatide under Lilly's forecasts (20); the
  FDA's roads on a risk scale (21); the newsvendor's stakes to scale (23); Carillion's provisions growing to its
  insolvency, and the high-speed line's costs to one scale (24); the lease as two landlords (26); the two kinds of
  traveller counted out with when each books (28); Aurora's slip and its promised fleet (29); Walmart's days between
  selling the beans and paying for them (31); the rating factors, the combined ratio and the call (45); the two fund
  wrappers, and Buffett's basket against two hundred hedge funds (46); a fund's value as cash and an estimate (47);
  the card user and the cash user (48); MSCI's and State Street's fees as slivers (49); the insulin pens (51); both
  profit-per-partner identities (53); the coverage checklist as tiles (62); the bottom-up market (63); and in Part 64,
  the five candidates as picture tiles, a year of funerals against 365 days, the bounds on the missing value added and
  the method as numbered tiles.

## The numbers

**Before and after**, on the same seventeen parts (every fourth part and the last), measured before any change and
again at the end. "Time something moves" counts only what moves in the frame; the camera's slow push-in, which did not
exist before, is the column after it, and "nothing moves" is the time spent on a frozen frame.

| Part | frame filled | graphic share | time something moves | sparse beats | text-only beats | fade-only beats | only the camera moves | nothing moves |
|---|---|---|---|---|---|---|---|---|
| 1 | 31% → 32% | 48% → 52% | 14% → 23% | 22% → 15% | 25% → 22% | 18% → 15% | 0% → 76% | 86% → 0% |
| 5 | 27% → 27% | 53% → 56% | 17% → 28% | 17% → 17% | 21% → 17% | 3% → 3% | 0% → 71% | 83% → 0% |
| 9 | 39% → 39% | 71% → 69% | 16% → 28% | 7% → 5% | 3% → 5% | 7% → 5% | 0% → 72% | 84% → 0% |
| 13 | 27% → 28% | 58% → 60% | 15% → 27% | 22% → 18% | 14% → 10% | 8% → 12% | 0% → 73% | 85% → 0% |
| 17 | 25% → 26% | 56% → 57% | 15% → 25% | 23% → 21% | 10% → 8% | 10% → 10% | 0% → 75% | 85% → 0% |
| 21 | 20% → 28% | 50% → 77% | 16% → 30% | 57% → 31% | 25% → 2% | 78% → 2% | 0% → 70% | 84% → 1% |
| 25 | 18% → 27% | 58% → 84% | 15% → 29% | 63% → 43% | 20% → 0% | 65% → 0% | 0% → 70% | 85% → 1% |
| 29 | 18% → 26% | 51% → 84% | 16% → 30% | 58% → 28% | 24% → 2% | 88% → 0% | 0% → 69% | 84% → 1% |
| 33 | 20% → 30% | 40% → 83% | 16% → 29% | 54% → 22% | 35% → 0% | 100% → 0% | 0% → 70% | 84% → 1% |
| 37 | 19% → 27% | 45% → 77% | 17% → 30% | 55% → 20% | 29% → 1% | 99% → 0% | 0% → 69% | 83% → 1% |
| 41 | 16% → 26% | 32% → 80% | 18% → 30% | 78% → 40% | 46% → 0% | 99% → 0% | 0% → 69% | 82% → 1% |
| 45 | 18% → 24% | 44% → 79% | 19% → 31% | 64% → 39% | 34% → 0% | 99% → 0% | 0% → 69% | 81% → 1% |
| 49 | 18% → 25% | 38% → 72% | 22% → 34% | 68% → 23% | 35% → 1% | 99% → 0% | 0% → 65% | 78% → 1% |
| 53 | 16% → 25% | 32% → 82% | 21% → 32% | 78% → 28% | 47% → 0% | 99% → 0% | 0% → 67% | 79% → 1% |
| 57 | 15% → 26% | 25% → 88% | 19% → 29% | 79% → 18% | 63% → 0% | 87% → 0% | 0% → 70% | 81% → 1% |
| 61 | 14% → 23% | 24% → 91% | 20% → 30% | 85% → 38% | 65% → 0% | 91% → 0% | 0% → 69% | 80% → 1% |
| 64 | 15% → 28% | 25% → 88% | 19% → 30% | 78% → 17% | 64% → 1% | 99% → 0% | 0% → 69% | 81% → 1% |
| **all** | **20% → 27%** | **41% → 77%** | **17% → 29%** | **60% → 26%** | **37% → 3%** | **76% → 2%** | **0% → 70%** | **83% → 1%** |

**Every part, after.** All sixty-four films, measured with the final kit:

| Part | beats | frame filled | graphic share | time something moves | sparse beats | text-only beats | only the camera moves | nothing moves |
|---|---|---|---|---|---|---|---|---|
| 1 | 40 | 32% | 52% | 23% | 15% | 22% | 76% | 0% |
| 2 | 39 | 39% | 61% | 25% | 3% | 13% | 75% | 0% |
| 3 | 34 | 33% | 55% | 23% | 9% | 21% | 76% | 0% |
| 4 | 31 | 32% | 56% | 30% | 23% | 19% | 69% | 0% |
| 5 | 35 | 27% | 56% | 28% | 17% | 17% | 71% | 0% |
| 6 | 34 | 28% | 65% | 28% | 21% | 9% | 71% | 0% |
| 7 | 39 | 29% | 58% | 25% | 21% | 23% | 75% | 0% |
| 8 | 44 | 31% | 68% | 26% | 18% | 5% | 73% | 0% |
| 9 | 44 | 39% | 69% | 28% | 5% | 5% | 72% | 0% |
| 10 | 45 | 34% | 66% | 29% | 7% | 7% | 70% | 0% |
| 11 | 54 | 28% | 60% | 25% | 19% | 13% | 74% | 0% |
| 12 | 56 | 31% | 63% | 30% | 11% | 9% | 70% | 0% |
| 13 | 50 | 28% | 60% | 27% | 18% | 10% | 73% | 0% |
| 14 | 44 | 31% | 60% | 27% | 16% | 14% | 73% | 0% |
| 15 | 44 | 29% | 64% | 27% | 18% | 7% | 72% | 0% |
| 16 | 54 | 25% | 63% | 31% | 30% | 4% | 68% | 1% |
| 17 | 52 | 26% | 57% | 25% | 21% | 8% | 75% | 0% |
| 18 | 50 | 29% | 70% | 27% | 18% | 2% | 72% | 1% |
| 19 | 47 | 30% | 78% | 30% | 19% | 2% | 70% | 1% |
| 20 | 43 | 25% | 72% | 28% | 44% | 5% | 72% | 1% |
| 21 | 51 | 28% | 77% | 30% | 31% | 2% | 70% | 1% |
| 22 | 46 | 26% | 79% | 28% | 33% | 0% | 71% | 1% |
| 23 | 59 | 26% | 78% | 25% | 31% | 0% | 74% | 1% |
| 24 | 52 | 26% | 79% | 26% | 35% | 0% | 73% | 1% |
| 25 | 54 | 27% | 84% | 29% | 43% | 0% | 70% | 1% |
| 26 | 54 | 28% | 82% | 27% | 31% | 2% | 72% | 1% |
| 27 | 58 | 31% | 81% | 32% | 21% | 2% | 68% | 1% |
| 28 | 55 | 28% | 82% | 31% | 36% | 2% | 68% | 1% |
| 29 | 50 | 26% | 84% | 30% | 28% | 2% | 69% | 1% |
| 30 | 57 | 25% | 80% | 32% | 35% | 0% | 67% | 1% |
| 31 | 52 | 27% | 80% | 28% | 35% | 4% | 71% | 1% |
| 32 | 54 | 30% | 84% | 30% | 22% | 0% | 69% | 1% |
| 33 | 46 | 30% | 83% | 29% | 22% | 0% | 70% | 1% |
| 34 | 52 | 28% | 81% | 30% | 23% | 0% | 69% | 1% |
| 35 | 62 | 28% | 76% | 29% | 19% | 0% | 70% | 1% |
| 36 | 51 | 29% | 79% | 29% | 18% | 0% | 71% | 1% |
| 37 | 69 | 27% | 77% | 30% | 20% | 1% | 69% | 1% |
| 38 | 65 | 23% | 80% | 33% | 38% | 0% | 66% | 1% |
| 39 | 64 | 23% | 81% | 33% | 42% | 0% | 66% | 1% |
| 40 | 65 | 23% | 80% | 32% | 45% | 0% | 68% | 1% |
| 41 | 67 | 26% | 80% | 30% | 40% | 0% | 69% | 1% |
| 42 | 65 | 27% | 80% | 33% | 22% | 0% | 66% | 1% |
| 43 | 63 | 28% | 81% | 29% | 29% | 0% | 71% | 1% |
| 44 | 67 | 26% | 81% | 31% | 25% | 1% | 68% | 1% |
| 45 | 67 | 24% | 79% | 31% | 39% | 0% | 69% | 1% |
| 46 | 87 | 24% | 75% | 30% | 29% | 1% | 69% | 1% |
| 47 | 74 | 25% | 74% | 33% | 24% | 1% | 67% | 1% |
| 48 | 72 | 25% | 78% | 33% | 25% | 1% | 66% | 1% |
| 49 | 69 | 25% | 72% | 34% | 23% | 1% | 65% | 1% |
| 50 | 63 | 26% | 83% | 34% | 16% | 0% | 65% | 1% |
| 51 | 67 | 24% | 77% | 34% | 36% | 0% | 65% | 1% |
| 52 | 65 | 26% | 84% | 34% | 34% | 0% | 65% | 1% |
| 53 | 72 | 25% | 82% | 32% | 28% | 0% | 67% | 1% |
| 54 | 77 | 24% | 85% | 33% | 36% | 0% | 66% | 1% |
| 55 | 77 | 25% | 86% | 30% | 23% | 1% | 69% | 1% |
| 56 | 70 | 26% | 86% | 30% | 17% | 0% | 69% | 1% |
| 57 | 67 | 26% | 88% | 29% | 18% | 0% | 70% | 1% |
| 58 | 75 | 25% | 88% | 30% | 25% | 0% | 69% | 1% |
| 59 | 78 | 25% | 91% | 30% | 31% | 0% | 69% | 1% |
| 60 | 80 | 23% | 91% | 29% | 38% | 0% | 70% | 1% |
| 61 | 81 | 23% | 91% | 30% | 38% | 0% | 69% | 1% |
| 62 | 74 | 23% | 86% | 25% | 47% | 0% | 74% | 1% |
| 63 | 65 | 23% | 88% | 28% | 38% | 0% | 71% | 1% |
| 64 | 69 | 28% | 88% | 30% | 17% | 1% | 69% | 1% |
| **all** | **3706** | **27%** | **77%** | **29%** | **27%** | **3%** | **70%** | **1%** |

How to read it: a fifth of the frame filled is a single chart or a list of cards with room around it, which is often
the right frame for one idea; under a fifth, with little graphic, is what the audit flags. No beat in the series now
falls under 15% filled and under a quarter graphic except two in Part 4, and neither is a sparse frame: the Concorde
beat flies its drawing off the screen before the audit takes its last frame, and the six-tenths rule's bar chart is
under-measured (below).

All of these numbers, before and after, were measured with the same rule, which counts a shape by its children when it
has any: a bar that carries its value label as a child is counted as the label. That under-counts charts built that
way, the same on both sides of the comparison; the audit has since been fixed to count the shape as well, so a fresh
run reads the frames somewhat fuller than these tables do.

## What is left

- Parts 1–17 keep their own choreography. They gained the moving camera, the pacing, the transitions and the story
  thread, but their beats do not use the engine's entrances, and their frames move less than the later parts'.
- About three beats in ten are still under a fifth full. Most are a single chart, the right frame for one idea; the
  rest are lists and calls that now carry a drawing of the industry, where a purpose-built graphic would carry more.
- Something in the frame moves about three-tenths of the time; the camera fills most of the rest. More would need
  animation written for each beat (a figure counting up, a flow that runs), not a change in the kit.
- The films are code only from Part 18 on; nothing here has been rendered at full quality, and the moving camera
  costs render time (a moving frame is redrawn every frame).

## The second pass, and what it left

A second pass (SYLLABUS §9) edited every narration, widened every landscape to the five regions, and put the Board
in every industry's landscape chapter. What it could not do, part by part:

- **Regions not measured** (named on the map, with the reason on screen or in the README): India in Parts 19, 21, 38,
  41 and 44 (Part 28 has India's market shares only, from the regulator); Korea in Parts 27 (HMM's filings would not
  load), 34 and 41 (HYBE named only); Europe, India, Japan and Korea in Part 39, which measures America and China.
- **Sites that would not serve their filings:** ANA and IndiGo (Part 28), Oriental Land, IHCL and EIH, Lemon Tree,
  Seibu and JPX (Part 35), HYBE, Nexon and Ubisoft (Parts 40 and 41), the BSE and Escorts (Part 19), the Department of
  Transportation's note on its fare-premium method (Part 28, a 403), and EUR-Lex for the EU's slot regulation (Part 28,
  which drops it).
- **Read from a copy, not the company's own site:** JAL's results (an Infomart mirror), Emirates' annual report (the
  copy filed with the Bundestag's lobby register) and India's airline shares (a Tijori Finance copy of the DGCA's
  table), in Part 28; Baylor's 1929 plan (sponsored content on the Texas Tribune's site), in Part 50.
- **Figures that stand in for another:** Alibaba Cloud's adjusted EBITA for operating profit (Part 37); Alibaba's
  advertising, which includes some commissions, and LY's media business for its advertising (Part 38, with Dentsu's
  figures for Japan cited through LY); Japan Post Insurance's ordinary income, which includes investment income (Part
  45, labelled on screen).
- **Press-sourced rows:** UPI's October 2026 month, its fiscal years 2023-2025 and the merchant fee (Part 48).
- **Read from a scan:** Eternal's (Zomato's) results, from an OCR'd filing (Part 32); Mercari's figures were not
  checked against the corrected securities reports it filed on 10 November 2026 (Part 32).
- **Names without a source row:** the countries and parents of the companies named, not measured, in the landscape
  maps' last columns (Tesco, Carrefour, Würth, Cargill and others) are identity facts, not Register rows.
- **Fractions spoken as words** ("a sixth", "nearly a fifth"), checked by an assert against the data where a scene
  computes them, are still words a refresh must re-read (Part 38 has several).
- **Nothing is rendered.** The pass was checked by dry runs (`tools/industry_audit.py`), the Register, the course
  checks and the lecture notes recorded from those dry runs; the films from Part 18 on are still code only.
