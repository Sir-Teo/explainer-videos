# The order to release in

Four series are finished and unpublished: Economics (68 films), Psychology (62), Statistics (65) and Computer Science (61).
Checked on the channel on 21 December 2026; the same check found *Industry* 54–64 missing.

Do not put up 256 films at once, or in part order. A viewer meets one film, from a title and a small picture, and the
films a newcomer would click are spread through the series. So the first weeks are the films that stand on their own and
open on something that happened; the courses fill in behind them.

This order is a judgement from the scripts, not from data. No view or retention figures were available when it was written.
After the first eight films, look at **YouTube Studio → Analytics → Content** and let what it shows overrule this page.

## The first eight weeks: three a week

| Week | Tuesday | Thursday | Saturday |
|---|---|---|---|
| 1 | econ26 How a Bank Can Die in 36 Hours | psych2 The Horse That Seemed to Do Arithmetic | stats9 How Statisticians Counted German Tanks |
| 2 | cs33 Why 1 + 1 = 1 When Two Threads Count | econ13 Why Used Cars Are Lemons | psych8 The Dead Salmon That Lit Up a Brain Scanner |
| 3 | stats41 The Bombers That Didn't Come Back | econ45 Why You Pay for a Gym You Never Visit | cs30 How Strangers Share a Secret in Public |
| 4 | psych24 The Four-Card Puzzle Most People Get Wrong | stats18 How 2.4 Million Answers Got the Election Wrong | econ68 Did New York's Congestion Charge Work? |
| 5 | cs55 The Backdoor That Isn't in the Source Code | psych18 Why Half of People Miss the Gorilla | econ1 Who Feeds Paris? |
| 6 | stats14 The Chart That Could Have Saved Challenger | cs2 The $1,000 Puzzle That Could Never Be Solved | psych56 Can You Trust an Eyewitness? |
| 7 | econ34 What Decides Exchange Rates? | stats37 How a Water Pump Proved What Causes Cholera | cs41 How Git Actually Works |
| 8 | psych34 Would You Have Pressed the Switch? | econ38 What Happens When You Raise the Minimum Wage? | stats45 Stein's Paradox |

Then each series in part order, one film a week per series, skipping what is already up. The graduate stages (Statistics
43–65, Economics 51–56, Computer Science 56–61) go last: they are for people who have come through the course.

## Before a film goes up

1. Build it again with the production voice. The camera work, the large text and the redrawn pictures are in the code, not
   in any file rendered before December 2026.
2. `python tools/watch_audit.py <film>`: at least two thirds of the time legible, and no still stretch over 30 seconds.
3. Watch the first minute on a phone, without sound, then with it.
4. `python tools/release_kit.py <film>`: the thumbnail, and the title, description and tags to paste.
5. Pin a comment with the film's question, and link the next film in the playlist from the end screen.

## What to look at after eight films

The two thresholds are rules of thumb; compare with the films already up.

* **Click-through rate**, by film: it tests the title and thumbnail. Below 3%, change the words on the thumbnail first.
* **The share still watching at 0:30**: it tests the opening. Below 60%, the opening is the problem, not the subject.
* **The first sharp fall after that**: open the film at that second. It is usually a list of words or a wall of symbols, and
  `tools/text_beats.py` will name the beat.
* **Films watched to the end by few but clicked by many** want cutting to 15 minutes, not more polish.
