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
- Beats redrawn by hand, where the audit found a frame under 15% filled and mostly text: Part 1 (Apple's margin as
  tiles and columns; the teardown with its exploded phone), Part 45 (the rating factors with a picture each; the
  combined ratio as a split bar of premiums; the call against its history), Part 49 (MSCI's and State Street's fees as
  magnified slivers; the ratings verdict; CME's call against its volumes), Part 53 (both profit-per-partner identities
  with a picture under each term), Part 63 (the bottom-up market against the deck's), Part 64 (a year of funerals
  against 365 days, the bounds on the missing value added, the projection against the count, SCI's revenue change year
  by year, the backlog in years of revenue, the 64 parts by act).

## The numbers

Measured on the same seventeen parts (every fourth part and the last) before and after:

BEFORE_AFTER_TABLE

## What is left

- Parts 1–17 keep their own choreography; they gained the moving camera, the transitions and the story thread, but
  their beats do not use the engine's entrances, and some hold an empty chart while the narrator explains it.
- A third of beats are still under a fifth full. Many are a single chart, which is the right frame for one idea; the
  rest are rows of unrelated figures that now carry a drawing, where a purpose-built graphic would carry more.
- The films are code only from Part 18 on; nothing here has been rendered at full quality, and the slow push-in costs
  render time (a moving frame is redrawn every frame).
