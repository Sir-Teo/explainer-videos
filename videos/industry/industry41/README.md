# Industry, Built: Part 41, Music, Books and Creators

Part 41 of a sixty-four-part series on how each industry works (see [the series plan](../README.md) and
[the syllabus](../SYLLABUS.md)), the sixth of Act VII, *Information*. It asks: when a song is played, who is paid, and how
much? It answers with Spotify's Forms 20-F for 2018 to 2025 and its shareholder decks for 2026; Warner Music Group's 10-K
for fiscal 2026; Live Nation's 10-K for 2025 and its 10-Q to September 2026; News Corp's 10-K for fiscal 2026
(HarperCollins); Wiley's and Reservoir Media's 10-Ks for fiscal 2026; Sony's Form 20-F for the year to March 2026;
Alphabet's 10-K for 2025; Tencent Music's Form 20-F for 2025; the Copyright Royalty Judges' Phonorecords IV determination; the Census Bureau's revenues of
record companies, music and book publishers and live promoters; the BLS's prices of concerts and books; the SEC company
facts of eighteen companies, Tencent Music's and Pearson's among them; and the Works' music business. The answer: a play has no price of its own; it is a share of a
pot, and the rule for sharing it decides who gets what. The service keeps about a third; the owners of the recording and
the song get the rest; the label lends against hits and is repaid before the artist; old songs are bonds priced by
interest rates; and the money of music has moved to the one thing that cannot be copied, the night out.

It opens on the Census Bureau's count of American record companies' revenue ($10.5bn in 2002, $5.0bn in 2013, $11.8bn in
2022), on Spotify's 788 million monthly users and 306 million subscribers, and on what a play is worth. From there it
covers:

- Run it: share out a month of streams. First a choice of rule: A, pro rata; B, user-centric; C, pro rata with no account
  counted past 5,000 plays a month. A million subscribers at $11; 68% to rights holders, a pot of $7.48m; heavy
  listeners (a fifth, 4,000 plays a month), casual listeners, jazz fans (a quarter, 300 plays) and a loop farm (0.2% of
  accounts, 40,000 plays each). Under pro rata a play is worth 0.56 cents: the pop star gets $5.44m, the jazz trio $0.59m,
  sleep sounds $1.00m and the loop farm $0.45m. Under user-centric: $4.88m, $2.08m, $0.50m and $0.01m. Only 8% of the jazz
  fans' money reaches the jazz trio under pro rata; under C the farm falls to $0.06m and the jazz trio barely moves
  ($0.62m); at 2% of accounts the farm takes $2.92m under pro rata. Only B pays the jazz fans' money to jazz;
- a subscription's dollar: of $11, the service about $3.52 (Spotify's 32% gross margin), the songs the Copyright Royalty
  Board's 15.3%, the label $4.64 and the artist $1.16 at a 20% royalty; Spotify's gross margin from 14% (2016) to 32% (2025);
  a play worth 0.56 cents to the rights holders and about 0.09 cents to the artist; a million plays, about $870;
- two copyrights: the recording and the song; Warner Music's $5.99bn from recordings ($4.04bn streaming and downloads,
  $0.59bn physical) and $1.46bn from songs; the Copyright Royalty Board's headline rate from 15.1% (2023) to 15.35% (2027);
  Sony's streaming revenue from ¥709bn to ¥853bn in two years;
- the label: Warner's artist and repertoire costs of $2.60bn, 35% of revenue; a Works record deal with a $250,000 advance
  and $150,000 of costs, in which the label is $922,000 ahead after eight years while the artist still owes $136,000; on a
  50% distribution deal the album recoups and pays the artist $261,000; 72% of label-delivered streams on Spotify from the
  three majors and Merlin; 47% of Warner's recorded-music revenue from Spotify, YouTube and Apple;
- the streamer: Spotify's users from 124 million (2016) to 751 million (2025) and subscribers from 48 million to 290
  million; operating losses in seven of ten years, then EUR 1.37bn in 2024 and EUR 2.20bn in 2025; EUR 4.63 a month per
  subscriber; the third quarter of 2026;
- an intermission: the Census Bureau's revenues of live promoters ($12bn in 2002, $50bn in 2024), book publishers (flat near
  $28bn), record companies and music publishers; concert, theatre and cinema tickets up 139% since December 1997, all prices
  109%, books down 2%;
- old songs as bonds: a Works catalogue that fades and then grows; worth 14.4 times a year's revenue at 7%, 19.7 at 5% and
  8.8 at 11%; Reservoir's $102m of purchases and $789m of catalogues; Warner and Bain Capital's $1.65bn fund; music
  publishers' revenue from $3.3bn to $8.0bn;
- live: Live Nation's 159 million fans, 346 million fee-bearing tickets and 460 venues; concerts $20.9bn at a 3% margin,
  ticketing $3.1bn at 37%, sponsorship $1.3bn at 64%; revenue from $11.5bn (2019) to $1.9bn (2020) to $25.2bn (2025); a
  $120 ticket split; the Justice Department's suit, its March 2026 settlement and the states' April 2026 jury verdict;
- books and creators: HarperCollins' $2.29bn at a 12.5% EBITDA margin, 23% digital; book publishers' revenue flat for
  twenty years; Wiley's research arm at a 33.2% margin and $49m of AI licensing; the long tail of 200,000 artists, in
  which 78 earn over $1m, the top 1% take 64% and the median earns $782; YouTube's $40.4bn of advertising;
- the landscape, November 2026: fourteen listed companies by revenue and five-year median margin, China's Tencent
  Music ($4.6bn, 22%, with its online music revenue up 22.9% in 2025 on subscriptions) and Britain's Pearson ($4.7bn, 14%)
  among them; operating income in dollars (Tencent Music about $1.0bn in a typical year, beside Warner's $0.95bn);
  HarperCollins and Sony Music inside larger groups; the map, with Korea's HYBE named;
- *Called it?*: Spotify's forecasts for the first three quarters of 2026 against its results (all nine forecasts of users,
  subscribers and revenue within 1%, all six of margin and profit beaten), and our call of 55% that Spotify's
  2027 gross margin reaches 34.5%;
- paid by the play: the answer, and a machine that reads the book: who is paid, and who pays for the machine? Part 42,
  artificial intelligence.

## Build it

```bash
python -m videos.industry.industry41.compute               # every number, printed
EXPLAINER_TTS=silent python tools/build.py industry41 -q l  # the whole part, silent preview
python tools/build.py industry41                           # 1080p30 with narration
python -m videos.industry.labs 41                          # the lab
python -m pytest tests/industry                            # the Register and the Works (test_catalogue.py)
```

Every figure is a row of the Register (`explainer/industry/data/rows_p41.py`) or comes from the Filing Room: the companies'
accounts (`sec_music.csv`) and the Census Bureau's and BLS's series (`fred_music.csv`).

## Chapters

| # | Chapter | What it does |
|---|---|---|
| 0 | A fraction of a cent | The record business's fall and return; Spotify's users; a play's worth; the title |
| 1 | Run it: share out a month of streams | The month; the subscribers; the plays; A, B or C; pro rata; user-centric; the cap; the jazz fans' money; the loop farm; the lesson |
| 2 | A subscription's dollar | The split; Spotify's margin; a play's worth; what plays add up to; the lesson |
| 3 | Two copyrights in every track | Recording and song; Warner's recordings; Warner's songs; the Copyright Royalty Board; Sony; the lesson |
| 4 | The label: a bank for artists | Artist and repertoire; a record deal; recoupment; better terms; the majors; the lesson |
| 5 | The streamer | Users; profit; revenue per subscriber; the latest quarter; the lesson |
| — | Intermission | The Census Bureau's revenues; ticket and book prices; copyable and not |
| 6 | Old songs as bonds | A catalogue's revenue; its value; by discount rate; the buyers; music publishers; the lesson |
| 7 | Live: the ticket and the fee | The scale; segments; margins; a ticket; the pandemic; the courts; the lesson |
| 8 | Books, and the long tail of creators | HarperCollins; flat revenue; Wiley; the long tail; the counts; YouTube; the lesson |
| 9 | The landscape, November 2026 | Revenue against margin; inside larger groups; operating income in dollars; the map |
| 10 | Called it? | Spotify's forecasts; the verdict; our call; the path; what to watch |
| — | Paid by the play | The answer; a machine reads the book: Part 42, artificial intelligence |

## What is computed, and from what

`compute.py` reads the Filing Room and the Register. The Works' music business is `explainer/industry/works/catalogue.py`.
The pool has a million accounts paying $11 a month, 68% of it paid to rights holders; four groups of accounts with their
shares, monthly plays and mix of four artists (heavy: 20%, 4,000 plays, 80% pop and 20% sleep sounds; casual: 55%, 700
plays; jazz fans: 24.8%, 300 plays, 90% jazz; looping accounts: 0.2%, 40,000 plays, all the farm's). Pro rata splits the
pot by all plays; user-centric splits each account's money by its own plays. The subscription's split uses Spotify's 2025
gross margin, the Copyright Royalty Board's 2026 rate, a 20% artist royalty and a half share for songwriters (assumptions).
The record deal pays 0.4 cents per play to the label, 150 million plays in the first year and 45% fewer each year after.
The catalogue earns $10m this year, 55% of it permanent and growing 4% a year, the rest fading at 25% a year, valued over
forty years. The ticket's shares and fees are assumptions. The long tail shares $1bn among 200,000 artists in proportion
to one over rank. Spotify's 2026 gross margin weights its three reported quarters and its fourth-quarter forecast by
revenue. Margins in the landscape are medians of the last five fiscal years; Spotify's revenue is converted at its own
rate of EUR 0.8828 per dollar, Tencent Music's yuan and Pearson's pounds at FRED's 2025 averages of the Federal Reserve's
rates. Tencent Music's 2025 figures are from its Form 20-F (the SEC extract ends at 2024); its operating profit, as it
presents it, includes interest income and other gains (RMB2.6bn of other gains in 2025). Option C's cap of 5,000 plays a
month is an assumption, above the heavy listeners' 4,000.

## Problems and solutions

**1.** *A service has two subscribers paying $10 each, all of which goes to artists. One plays a pop song 900 times a
month; the other plays a jazz record 100 times. What does each artist get under pro rata, and under user-centric?*

*Solution.* Pro rata: the pot is $20 and there are 1,000 plays, so the pop song gets 900/1,000 x $20 = $18 and the jazz
record $2. User-centric: each subscriber's $10 goes to what they played: $10 each. The light listener's money follows
their own listening only under the second rule.

**2.** *A subscription costs $11. The service keeps 32%, songs get 15.3% of revenue and the label pays its artist a 20%
royalty on the rest. What does the artist receive, and what would a 25% royalty add?*

*Solution.* The label's share is 11 x (1 - 0.32 - 0.153) = $5.80; the artist gets 0.2 x 5.80 = $1.16. At 25%, $1.45: $0.29
more a month per subscriber's worth of listening.

**3.** *A label advances $250,000 and spends $150,000 on an album. The label receives $600,000 in the first year and the
artist's royalty is 20%. How much does the artist still owe after the first year, and how much is the label ahead?*

*Solution.* The royalty is 0.2 x 600,000 = $120,000, all applied to the $400,000 owed, leaving $280,000. The label received
$600,000 and paid nothing further, so it is 600,000 - 400,000 = $200,000 ahead while the artist still owes $280,000.

**4.** *A catalogue earns $10m a year for ever, with no growth. What is it worth at a discount rate of 5%, and at 10%?*

*Solution.* A perpetuity is worth cash over rate: 10 / 0.05 = $200m, or 20 times revenue; at 10%, $100m, or 10 times. Doubling
the rate halves the price, which is why catalogue prices fell when interest rates rose.

**5.** *Live Nation's concerts earned $20.86bn of revenue and $0.69bn of adjusted operating income; ticketing earned $3.08bn
and $1.13bn. What is each margin, and what share of the two segments' income comes from ticketing?*

*Solution.* Concerts: 0.69 / 20.86 = 3.3%. Ticketing: 1.13 / 3.08 = 36.8%. Ticketing brings 1.13 / (1.13 + 0.69) = 62% of
the two segments' income from 13% of their revenue.

## Glossary

- **Master recording:** the copyright in a particular recording of a song.
- **Composition (musical work):** the copyright in the song itself, its melody and words.
- **Pro rata (stream share):** paying artists by their share of all plays on a service.
- **User-centric:** paying artists from each subscriber's money in proportion to that subscriber's plays.
- **Advance:** money paid to an artist or author before any sales, repaid from their royalties.
- **Recoupment:** the point at which royalties have repaid the advance and costs.
- **Artist and repertoire (A&R):** a label's spending on finding, signing, recording and paying artists.
- **Compulsory licence:** the right to record a published song by paying a rate set by law.
- **Catalogue:** a collection of songs or recordings owned for their future royalties.
- **Promoter:** the company that books an artist, rents a hall and takes the risk of a show.

## Lab and interactive

- `python -m videos.industry.labs 41`: the pool under both rules; a loop farm; a subscription's split; Spotify's margin;
  Warner's revenue; the Copyright Royalty Board's rates; a record deal; a catalogue's value; Live Nation's segments; a
  ticket; books and the long tail; and this series' call.
- The interactive (course site): share out a month of streams. Set how much the heavy listeners play, how many subscribers
  are jazz fans, how many accounts a loop farm runs, how often they play and the price, and see each artist's month under
  both rules and the loop farm's take as it grows.

## Sources

Every figure is in the Register (`explainer/industry/data/rows_p41.py`) or the Filing Room
(`explainer/industry/data/SOURCES.md`). The main ones:

- SEC EDGAR: Spotify's Forms 20-F for 2018, 2020, 2022, 2024 and 2025 and its shareholder decks for the first three
  quarters of 2026 (Forms 6-K, exhibit 99.1); Warner Music Group's Form 10-K for fiscal 2026; Live Nation's 10-K for 2025 and
  10-Q to 30 September 2026; News Corp's 10-K for fiscal 2026; John Wiley & Sons' and Reservoir Media's 10-Ks for fiscal 2026;
  Sony's Form 20-F for the year to March 2026; Alphabet's 10-K for 2025 and 10-Q to 30 September 2026; Tencent Music
  Entertainment Group's Form 20-F for 2025; the company facts of eighteen companies, Tencent Music's and Pearson's among them.
- FRED: the Federal Reserve's yuan and pound exchange rates (2025 averages).
- Copyright Royalty Judges, *Determination of Royalty Rates and Terms for Making and Distributing Phonorecords (Phonorecords
  IV)*, 87 Fed. Reg. 80448 (30 December 2022), via govinfo.
- FRED: the Census Bureau's revenues of integrated record production and distribution, music publishers, book publishers
  and promoters of performing arts (Service Annual Survey and Annual Integrated Economic Survey); the BLS's consumer price
  indexes for admission to movies, theaters and concerts, for recreational books and for all items.
