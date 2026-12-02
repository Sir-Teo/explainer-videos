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

BEFORE_AFTER_TABLE

**Every part, after.** All sixty-four films, measured with the final kit:

SERIES_TABLE

How to read it: a fifth of the frame filled is a single chart or a list of cards with room around it, which is often
the right frame for one idea; under a fifth, with little graphic, is what the audit flags. No beat in the series now
falls under 15% filled and under a quarter graphic, except where the audit measures a beat's last frame after its own
animation has cleared it (two in Part 4, which fly a drawing off the screen before the next beat).

## What is left

- Parts 1–17 keep their own choreography. They gained the moving camera, the pacing, the transitions and the story
  thread, but their beats do not use the engine's entrances, and their frames move less than the later parts'.
- About three beats in ten are still under a fifth full. Most are a single chart, the right frame for one idea; the
  rest are lists and calls that now carry a drawing of the industry, where a purpose-built graphic would carry more.
- Something in the frame moves about three-tenths of the time; the camera fills most of the rest. More would need
  animation written for each beat (a figure counting up, a flow that runs), not a change in the kit.
- The films are code only from Part 18 on; nothing here has been rendered at full quality, and the moving camera
  costs render time (a moving frame is redrawn every frame).
