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
| 5 | cs55 The Half Second That Gave Away a Secret Backdoor | psych18 Why Half of People Miss the Gorilla | econ1 Who Feeds Paris? |
| 6 | stats14 The Chart That Could Have Saved Challenger | cs2 The $1,000 Puzzle That Could Never Be Solved | psych56 Can You Trust an Eyewitness? |
| 7 | econ34 What Decides Exchange Rates? | stats37 How a Water Pump Proved What Causes Cholera | cs41 How Git Actually Works |
| 8 | psych34 Would You Have Pressed the Switch? | econ38 What Happens When You Raise the Minimum Wage? | stats45 Stein's Paradox |

### Short cuts

A film here runs forty to seventy minutes. The largest study of course videos (6.9 million sessions on edX; Guo, Kim and
Rubin, 2014) found that a typical viewer stays about six minutes, however long the video is. So the twelve strongest
of these films, every other Computer Science film, and most of Economics 1-50, Psychology 1-50 and Statistics 1-40 also
have a **cut**: the hook and the chapter or two that answer it, whole, in five to ten minutes, ending on a frame that
points to the full film. The rows are `cuts.txt`; `python tools/build.py econ26 --cut` makes one from scenes that are
already rendered, and `python tools/release_kit.py --cuts` its thumbnail and text.

Put the film up first and its cut a week later, so that the link in the cut works. One cut a week at most, each with its
own title and thumbnail. A cut repeats part of a film on purpose; a channel of nothing but repeats is what YouTube's
rule on [inauthentic content](https://support.google.com/youtube/answer/1311392) is about, so keep to one cut a film. The
twelve go first; the others are a stock to draw on as their films go up, not a second schedule. The films about mental
illness and care have none: what they say has to be heard whole.

Then each series in part order, one film a week per series, skipping what is already up. The graduate stages (Statistics
43–65, Economics 51–56, Computer Science 56–61) go last: they are for people who have come through the course.

## Before a film goes up

1. Build it again with the production voice. The camera work, the large text and the redrawn pictures are in the code, not
   in any file rendered before December 2026.
2. `python tools/watch_audit.py <film>`: at least two thirds of the time legible, no still stretch over 30 seconds, and no
   picture more than half a second behind its words.
3. Watch the first minute on a phone, without sound, then with it. By 0:30 a stranger should know what the question is and
   why anyone would care.
4. `python tools/release_kit.py <film>`: the thumbnails, and the title, description, chapters and tags to paste.
5. Upload the 4K master (H.264, 48 kHz stereo; `tools/build.py -q k --crf 17`) with the `.srt`, and set the video's language to
   English: automatic dubbing translates from it, and is not offered over two hours.
6. Chapters must start at 0:00, be at least three, and last ten seconds each. The kit writes them that way.
7. End screen, over the last 12 seconds. The film ends on a frame drawn for it: the next part on the large picture, Part 1
   on the small one, subscribe in the empty corner. **If the next part is not up yet, put the series' playlist, or the film
   nearest in subject, over the large picture.** That will be so for most of the first eight weeks.
8. "Altered or synthetic content": *No*, on our reading. The rule asks for the label on realistic content a viewer could
   take for a real person, place or event, and names animation as exempt. It does not mention a synthetic narrator, so
   the description says that the voice is one.
9. Pin a comment with the film's question.

## What to look at after eight films

The thresholds are rules of thumb; compare with the films already up.

* **Titles and thumbnails: test, don't guess.** For the first eight films `alternates.txt` has two more of each, and
  the kit draws them. YouTube's *Test & compare* runs up to three together for up to two weeks and picks by watch time,
  not by clicks, so a title that promises what the film does not keep will lose.
* **The share still watching at 0:30** (Studio calls it *Intro*): it tests the opening. Below 60%, the opening is the problem,
  not the subject.
* **The first sharp fall after that.** Retention is now shown second by second, but dips are marked only for films over a
  minute with at least 100 views. Open the film at that second. It is usually a list of words or a wall of symbols, and
  `tools/text_beats.py` will name the beat. A *spike* is worth as much: people went back, so it was either the best moment or
  one that went by too fast.
* **Cut against film.** If the cuts hold viewers and the films do not, cut the next films the same way before polishing
  them further.

## Where the numbers on this page come from

Read on 21 and 22 December 2026. YouTube Help: [chapters](https://support.google.com/youtube/answer/9884579),
[end screens](https://support.google.com/youtube/answer/6388789), [testing titles and
thumbnails](https://support.google.com/youtube/answer/16391400), [retention](https://support.google.com/youtube/answer/9314415),
[altered or synthetic content](https://support.google.com/youtube/answer/14328491), [upload
settings](https://support.google.com/youtube/answer/1722171), [dubbing](https://support.google.com/youtube/answer/15569972).
Research: Guo, Kim and Rubin, *How video production affects student engagement* (Learning at Scale, 2014);
[Gritz and others, 2025](https://arxiv.org/html/2505.01753), where how much the text on screen changes goes with pausing,
rewinding and leaving, and how much the pictures change does not (a correlation, in lecture videos). The rule on the first
thirty seconds is also [3Blue1Brown's](https://www.3blue1brown.com/blog/some1) for judging explainers.
