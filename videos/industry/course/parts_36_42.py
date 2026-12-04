"""Parts 36-42."""

from videos.coursekit import Part

PARTS = [
    Part(
        n=36, level="U", widget="saasrun", prereq=(3, 4, 5),
        question="What is a business worth when the second copy costs nothing?",
        story="The part opens on Microsoft's $332bn of revenue and $155bn of operating income in the year to June 2026, with "
              "223,000 employees; licences and devices cost 19 cents to deliver per dollar, services and the cloud 35. The "
              "viewer runs a software company with $200m of ARR and 100 salespeople: a dollar of new subscriptions costs $1.56 "
              "to win and pays back in about two years; with no new hires growth slows from 25% to 13% while the margin climbs "
              "from 23% to 44%; an extra $30m a year split half and half between salespeople and engineers ends with $588m of "
              "ARR, all on engineers with the most cash. Salesforce spends 35 cents a dollar on selling and 14 on engineering; "
              "stock pay reaches 34 cents at Snowflake. Adobe's revenue fell 8% in 2013 as it moved to Creative Cloud, then "
              "grew to $23.8bn, 96% subscriptions. Net revenue retention is 125% at Snowflake; Salesforce holds $72bn of "
              "contracted revenue; Microsoft and Oracle hold $678bn and $638bn, mostly cloud. Microsoft's capital spending "
              "reached $116bn and its gross margin slipped as AI costs real computing; Oracle's free cash flow turned to "
              "-$24bn. Salesforce's $50bn target for fiscal 2026 came in at $41.5bn; the series gives 55% that Microsoft "
              "Cloud reaches $275bn in fiscal 2027.",
        handoff="Part 37, cloud and data centres, follows the money into the buildings where software runs.",
        outside="Fixed and marginal costs; Part 3's accounts and Part 4's cost curve; Part 5's moats; discounting; Economics, "
                "Built's platforms, lock-in and bundling.",
        objectives={
            "U": ["Explain why software's costs are almost all fixed and its largest cost is selling.",
                  "Explain the move from licences to subscriptions and why revenue first falls.",
                  "Explain why retention and lock-in decide what a software company is worth, and how AI changes its costs."],
            "M": ["Compute ARR's change from new business, expansion and churn, and net revenue retention.",
                  "Compute the cost of winning a dollar of new subscriptions, its payback and its lifetime gross profit.",
                  "Compute deferred revenue, remaining performance obligations and the gap between cash flow and profit."],
            "D": ["Read a company's long-range target against its results, and make and state a dated, scorable forecast."],
            "I": ["Read a software company's revenue mix, cost structure and stock pay in its filings.",
                  "Read retention, ARR, backlog and capital spending from software and cloud filings."],
        },
        results=[
            ("ARR's change", r"\\Delta\\text{ARR} = \\text{new} + \\text{expansion} - \\text{churn}"),
            ("Net revenue retention", r"\\text{NRR} = 1 - c + e"),
            ("Payback in months", r"T = 12 \\cdot \\frac{\\text{S\\&M}}{\\text{new ARR} \\times \\text{gross margin}}"),
            ("Lifetime gross profit of $1 of ARR", r"\\sum_{t=0}^{T-1} g\\,\\frac{(1 - c + e)^t}{(1 + r)^t}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 36", "explainer/industry/data/rows_p36.py"),
              ("The software company, its cohorts and the J-curve", "explainer/industry/works/saas.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=37, level="U", widget="cloudbuild", prereq=(4, 13, 36),
        question="How did renting out computers become one of the most profitable businesses ever built, and what does it run on?",
        story="The part opens on Amazon's 2006 annual report describing two odd products, S3 and EC2; in 2015, the first year "
              "AWS was reported alone, it made $1.86bn of the $4.52bn of Amazon's segment operating income on 7% of its sales, "
              "and in 2025 $45.6bn, 57% of Amazon's operating income. The viewer runs a cloud region of 100 MW that must order "
              "capacity a year ahead: building 15% short turns away 14% of demand and ends with 213 MW of demand against 304; "
              "the best buffer, +5%, earns $9.7bn over eight years with a fifth of capacity idle on purpose; servers written "
              "off over four years instead of six cut the margin from 36% to 18%. Amazon changed its servers' life from five "
              "years to six in 2024 and partly back in 2025, citing AI. Pooling: one customer keeps 46% of its capacity busy, "
              "ten thousand 99%. AWS grew 39% and Google Cloud 103% in the third quarter of 2026; Google Cloud's backlog is "
              "$561bn. The five largest builders spent $379bn in their latest years; Amazon's free cash flow fell to $11.2bn. "
              "Data-centre construction reached $96bn a year, two-thirds of all office building; Equinix runs 255 data "
              "centres; Digital Realty's small tenants pay $278 a square foot, its big ones $159. Data centres used 1.5% of US "
              "electricity in 2006 and 4.7% in 2024, with 11.8% forecast for 2030; Microsoft is paying to restart a reactor at "
              "Three Mile Island. CoreWeave went from 70 MW to 850 MW in two years with $21bn of debt and Microsoft as 67% of "
              "its revenue. The EPA's 2007 forecast was too high by about half and LBNL's 2016 forecast too low by more than "
              "half; the series gives 60% that data-centre construction for September 2027 is at least $125bn a year.",
        handoff="Part 38, advertising, follows the business that paid for much of the free internet these halls serve.",
        outside="Fixed costs and utilization from Part 4; electricity from Part 13; software from Part 36; the square-root law "
                "of pooling; depreciation; Economics, Built's menus of prices and its investment under uncertainty.",
        objectives={
            "U": ["Explain why capacity must be built ahead of demand and why the best region runs partly empty.",
                  "Explain why pooling many customers favours the largest clouds.",
                  "Explain why power, not price, now limits the industry, and what the AI build depends on."],
            "M": ["Compute a megawatt's dollar: depreciation of servers and buildings, electricity with PUE, staff and margin.",
                  "Compute how a server's assumed life changes reported profit.",
                  "Compute the utilization a pool of customers allows and a landlord's yield on cost."],
            "D": ["Score official forecasts against later estimates, and make and state a dated, scorable forecast."],
            "I": ["Read cloud segments, capital spending, useful-life changes and backlogs in the filings.",
                  "Read data-centre construction, electricity estimates and landlords' leases from official sources."],
        },
        results=[
            ("Capacity to order", r"K_{t+1} = \\frac{\\mathbb{E}[D_{t+1}]}{u_{\\max}} (1 + b)"),
            ("Power usage effectiveness", r"\\text{PUE} = \\frac{\\text{all power}}{\\text{IT power}}"),
            ("Pooled utilization", r"u_n = \\frac{n}{n + z\\,\\sigma \\sqrt{n}}"),
            ("A landlord's yield", r"y = \\frac{12\\,r\\,\\phi\\,(1 - o)}{c}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 37", "explainer/industry/data/rows_p37.py"),
              ("The cloud region, pooling and a landlord's hall", "explainer/industry/works/cloud.py"),
              ("The SEC, Census and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=38, level="U", widget="adload", prereq=(5, 7, 32),
        question="How does attention get a price, and who collects it?",
        story="The part opens on the auction behind a search page and on 2025's advertising revenue: $295bn at Google, $196bn at "
              "Meta, $69bn at Amazon, against $17.3bn of revenue at Omnicom, the agency group; Meta earned $57 for each of "
              "its 3.58 billion daily users. The viewer runs an app with 10 million users: three ad slots earn $118 per thousand "
              "pages, eight earn the most in the first year but leave 5 million users, and three or four slots earn the most over "
              "five years, about $2.3bn. The generalized second price ranks ads by bid times quality: an advertiser bidding $3 "
              "comes third and pays $2.75 a click; revenue per page rises tenfold from two bidders to twenty; a reserve helps only "
              "thin markets. Google's search revenue reached $225bn, it paid $60bn to partners, $26.3bn for defaults in 2021 "
              "(four times its other search costs) and about $20bn to Apple in 2022; a court found it a monopolist, then "
              "declined to break it up. Meta's revenue is impressions times price (+12%, +9%); on the open web about 57 cents "
              "of an advertiser's dollar reaches the page, and a court found Google's ad exchange charged 20% for over a decade. "
              "Newspaper employment fell from 480,000 to 82,000; eBay's experiments turned a measured return of 4,100% into "
              "-63%; Amazon's advertising reached $68.6bn. Google promised in 2020 to end third-party cookies within two years "
              "and in 2025 kept them; the series gives 55% that Google Search & other reaches $280bn in 2027.",
        handoff="Part 39, media and streaming, follows the businesses that make what all this advertising interrupts.",
        outside="Auctions and reserve prices; Part 5's moats and network effects; Part 7's sizing; Part 32's marketplaces; "
                "Economics, Built's auctions (the generalized second price) and platforms; experiments and causal inference.",
        objectives={
            "U": ["Explain how a quality-scored second-price auction ranks and prices ads.",
                  "Explain why the best ad load is a long-run choice and why competition and targeting raise prices.",
                  "Explain why measurement decides where advertising budgets go, and how privacy changes it."],
            "M": ["Compute each winner's price in a generalized second-price auction with quality scores and a reserve.",
                  "Compute revenue as impressions times price, and a publisher's revenue over years as users leave.",
                  "Compute what reaches a publisher through a chain of intermediaries' takes."],
            "D": ["Score a company's announced plan against what it did, and make and state a dated, scorable forecast."],
            "I": ["Read advertising revenue, traffic acquisition costs, impressions and prices in the platforms' filings.",
                  "Read courts' findings of fact and an experiment's estimates as evidence about an industry."],
        },
        results=[
            ("Price per click in slot k", r"p_k = \\max\\left(\\frac{b_{k+1} q_{k+1}}{q_k},\\ r\\right)"),
            ("Advertising revenue", r"\\text{revenue} = \\text{impressions} \\times \\text{price per impression}"),
            ("Users after a year", r"N_{t+1} = N_t (1 + g - c - a\\,s)"),
            ("What reaches the page", r"\\prod_i (1 - \\tau_i)"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 38", "explainer/industry/data/rows_p38.py"),
              ("The auction, the publisher and the chain", "explainer/industry/works/ads.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=39, level="U", widget="greenlight", prereq=(4, 5, 36),
        question="Why did the most profitable arrangement in entertainment collapse, and has what replaced it ever paid?",
        story="The part opens on the cable bundle (ESPN in 99 million American homes in 2013, Disney's main channels in about 54 "
              "million in 2026), on Netflix's growth from 30 million paying members in 2012 to 302 million in 2024, and on 2026's "
              "deals: Netflix's agreement to buy Warner Bros.' studios and HBO, Paramount Skydance's winning bid, a $2.8bn fee "
              "to Netflix, completion at $31.02 a share, and Fox's purchase of Roku. The viewer green-lights ten titles from "
              "thirty pitches whose returns are lognormal: chosen at random the slate breaks even and loses money six years in "
              "ten; chosen by judgment it returns about 63% a year, yet half the titles still lose money and the biggest brings "
              "in about 30% of the year's revenue; making only the five rated best returns 99% on the money spent but earns "
              "$298m a year against $378m for ten. A film is sold window by window and amortized against forecast revenue; "
              "bundling sixty channels earns 60% more than selling them alone and reaches 81% of viewers; Charter's video "
              "revenue fell from $16.4bn to $13.7bn. Netflix's margin rose from 13% (2019) to 29.5% (2025) and 34.6% in the "
              "third quarter of 2026, after it enforced one household per account. Disney earns $39.6bn from its parks; AMC "
              "pays studios 48% of ticket revenue and keeps 80 cents of each food dollar; the box office is a quarter below "
              "2019. A subscriber at $15 is worth $600 at 2.5% monthly churn. Netflix forecast +2.5m members for the first "
              "quarter of 2022 and lost 0.2m; the series gives 50% that its 2027 revenue reaches $57bn.",
        handoff="Part 40, video games, asks who decides what runs on the console under the television, and who takes the 30%.",
        outside="Part 4's fixed costs, Part 5's moats, Part 36's subscriptions; lognormal returns and portfolios; Economics, "
                "Built's bundling and large bundles; churn and lifetime value.",
        objectives={
            "U": ["Explain why a studio's returns are carried by a few hits and why it sells a portfolio, not a film.",
                  "Explain why bundling channels raised revenue and why streaming broke the bundle.",
                  "Explain why streaming pays only at scale and why the old media groups merged in 2026."],
            "M": ["Compute a slate's return and chance of loss when titles' returns are lognormal and judgment is noisy.",
                  "Compute revenue by window and a film's amortization against its forecast revenue.",
                  "Compute a service's steady-state subscribers and a subscriber's lifetime revenue from churn."],
            "D": ["Score a company's own forecasts against its results, and make and state a dated, scorable forecast."],
            "I": ["Read members, content spending, amortization and margins in a streamer's filings.",
                  "Read channels' reach, distributors' video revenue and a cinema chain's split of a ticket in the filings."],
        },
        results=[
            ("Steady-state subscribers", r"N^* = \\frac{a}{c}"),
            ("Lifetime revenue of a subscriber", r"L = \\frac{p}{c}"),
            ("Amortization in year t", r"A_t = \\text{cost} \\times \\frac{\\text{revenue}_t}{\\text{total forecast revenue}}"),
            ("Mean of a lognormal multiple", r"\\mathbb{E}[m] = e^{\\mu + \\sigma^2/2}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 39", "explainer/industry/data/rows_p39.py"),
              ("The slate, the windows, the bundle and the subscriber", "explainer/industry/works/studio.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=40, level="U", widget="consolewar", prereq=(4, 5, 39),
        question="How did games become one of the biggest businesses in entertainment, and who takes the 30%?",
        story="The part opens on Grand Theft Auto VI's first day, 19 November 2026: $3.79bn of retail sales by Take-Two's "
              "estimate and 32.5 million copies sold before release, more than half of everything the company booked the year "
              "before. The viewer launches a console against a rival at $499, first choosing $449, $499 or $549: the best price "
              "is $449, below the $500 it costs "
              "to make, losing $0.45bn on boxes in the first year and earning $8.85bn over seven years, $6.42bn of it from a "
              "30% fee on games; $50 under the rival wins 69% of owners and 520 games against 108. A $70 game leaves the "
              "publisher about $38 after the store and marketing, so a $300m game needs 7.8 million copies; the Epic Games "
              "Store takes 12%. Sony's network services grew 40% in two years; in the Switch 2's launch year Nintendo's sales "
              "doubled while its gross margin fell from 61% to 39%. Tencent sold $33.6bn of games in 2025 and NetEase $12.8bn; "
              "Krafton and CD Projekt kept about 40 cents of each dollar; India banned the money games that made 77% of its "
              "market. Microsoft paid $75.4bn for Activision Blizzard, "
              "ten times its sales; Electronic Arts was taken private at $210 a share on 4 August 2026. Live services are 71% "
              "of EA's revenue and recurrent spending 78.1% of Take-Two's; 1.3% of Roblox's 138 million daily players pay, "
              "about $10 a day each. In Epic v. Apple the 30% survived; Apple's 27% on purchases through a link was found in "
              "willful violation in April 2025. Take-Two moved the game from autumn 2025 to May 2026 to November 2026 and "
              "then shipped on the day; the series gives 60% that its fiscal 2027 net bookings reach $8.2bn.",
        handoff="Part 41, music, books and creators, asks who is paid when a song plays through headphones, and how much.",
        outside="Part 4's fixed costs, Part 5's moats and Part 39's slates; two-sided markets and network effects; logit "
                "choice; Economics, Built's platforms and tipping; antitrust and the law of app stores.",
        objectives={
            "U": ["Explain why console makers sell boxes near or below cost and earn on every game sold.",
                  "Explain why players and developers follow each other and why a platform market tips.",
                  "Explain where a game's price goes, why the stores take 30%, and why publishers turned games into services."],
            "M": ["Compute a platform's profit over a generation from its hardware price and its fee on games.",
                  "Compute a game's break-even copies from its budget and what the publisher keeps of each sale.",
                  "Compute a free-to-play game's revenue from daily players, the share who pay and what each spends."],
            "D": ["Score a company's own release dates against the day it shipped, and make and state a dated, scorable forecast."],
            "I": ["Read net bookings, deferred revenue and live-services shares in a publisher's filings.",
                  "Read a platform's segment sales and a court's findings on an app store's fee."],
        },
        results=[
            ("A player's choice of console", r"P_i = \\frac{e^{\\beta_g \\ln G_i - \\beta_p p_i}}{\\sum_j e^{\\beta_g \\ln G_j - \\beta_p p_j} + e^{u_0}}"),
            ("A platform's profit in a year", r"\\pi_t = b_t (p - c_t) + f \\, S_t"),
            ("Break-even copies", r"n^* = \\frac{\\text{budget}}{p (1 - f - m)}"),
            ("Free-to-play revenue a day", r"R = N \\times s_{\\text{pay}} \\times a_{\\text{payer}}"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 40", "explainer/industry/data/rows_p40.py"),
              ("The console generation, a game's dollar and free to play", "explainer/industry/works/console.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=41, level="U", widget="streampool", prereq=(5, 36, 39),
        question="When a song is played, who is paid, and how much?",
        story="The part opens on the record business's fall and return in the Census Bureau's counts ($10.5bn in 2002, $5.0bn in "
              "2013, $11.8bn in 2022) and on Spotify's 788 million monthly users and 306 million subscribers. The viewer shares "
              "out a month of a million subscribers' money, choosing first between pro rata, user-centric and pro rata with a "
              "cap on any one account: under pro rata a play is worth 0.56 cents and a jazz trio whose fans "
              "are a quarter of subscribers gets $0.59m; under user-centric $2.08m, and a loop farm with 0.2% of accounts falls "
              "from $0.45m to $0.01m; the cap stops the farm ($0.06m) but leaves the jazz trio at $0.62m. Of $11, the service keeps about $3.52 (Spotify's 32% gross margin), songs get the Copyright "
              "Royalty Board's 15.3%, and the artist about $1.16. Warner Music earned $5.99bn from recordings and $1.46bn from "
              "songs; its artist and repertoire costs are 35% of revenue; a Works deal leaves the label $922k ahead while the "
              "artist still owes $136k. Spotify lost money in seven of ten years before earning EUR 2.2bn in 2025. A catalogue "
              "is worth 19.7 times a year's revenue at 5% and 8.8 at 11%. Live Nation keeps 3% of concert revenue, 37% of "
              "ticketing and 64% of sponsorship; the United States settled in March 2026 and a jury found for the other states "
              "in April. Book publishers' revenue has been flat for twenty years; Wiley earned $49m licensing to AI companies. "
              "China's Tencent Music ($4.6bn of revenue) earns about as much in a typical year as Warner Music. "
              "Spotify met all nine of its 2026 forecasts of users, subscribers and revenue; the series gives 55% that its 2027 "
              "gross margin reaches 34.5%.",
        handoff="Part 42, artificial intelligence, asks who is paid when a machine reads the book, and who pays for the machine.",
        outside="Part 5's moats, Part 36's subscriptions and Part 39's slates; copyright and compulsory licences; present values "
                "and discount rates; power laws; Economics, Built's superstars and two-sided platforms.",
        objectives={
            "U": ["Explain the two copyrights in a track and who is paid for each.",
                  "Explain how a streaming service shares its revenue under pro rata and user-centric rules, and who gains from each.",
                  "Explain why the money in music has moved from recordings to concerts, and why a ticket company earns more than a promoter."],
            "M": ["Compute payouts to artists from a month's plays under both rules, and the value of one play.",
                  "Compute an artist's recoupment and a label's return from an advance, costs and a royalty.",
                  "Compute a catalogue's value as the present value of its revenue at a discount rate."],
            "D": ["Score a company's own quarterly forecasts against its results, and make and state a dated, scorable forecast."],
            "I": ["Read a music company's revenue by kind, its artist and repertoire costs and its segment profits in the filings.",
                  "Read a live-entertainment company's segments and a court case's status in its filings."],
        },
        results=[
            ("Pro rata payout to artist a", r"P_a = M \\frac{s_a}{\\sum_b s_b}"),
            ("User-centric payout to artist a", r"U_a = \\sum_i m_i \\frac{s_{ia}}{\\sum_b s_{ib}}"),
            ("Value of a catalogue", r"V = \\sum_{t=1}^{T} \\frac{CF_t}{(1 + r)^t}"),
            ("Recoupment", r"\\text{owed}_t = \\max\\left(0, \\text{advance} + \\text{costs} - \\textstyle\\sum_{k \\le t} \\rho R_k\\right)"),
        ],
        U=(0, 1, 2, 3, 4, 5, "s07_intermission", 6, 7, 8), I=(9,), D=(10,),
        also=(("The Register's rows for Part 41", "explainer/industry/data/rows_p41.py"),
              ("The pool, the deal, the catalogue, the ticket and the long tail", "explainer/industry/works/catalogue.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
    Part(
        n=42, level="U", widget="modelprice", prereq=(15, 36, 37),
        question="An industry spending hundreds of billions a year on machines: who is earning it back?",
        story="The part opens on 2012's winning image network, trained for five to six days on two gaming graphics cards (15.3% "
              "error against 26.2%), and on Nvidia's data-centre sales: $6.7bn in fiscal 2021, $193.7bn in fiscal 2026 and "
              "$107.6bn in one quarter to October 2026. The viewer prices a model trained for $5bn against a rival at $0.50 a "
              "million tokens: the best price is $8, earning $2.26bn over eighteen months; cost plus 20% loses $4.4bn; a lead that "
              "halves every three months never pays back. OpenAI's frontier price fell from $30 to $8 a million input tokens since "
              "2023, while GPT-4-level ability fell from $30 to $0.05. Nvidia keeps 67 cents of operating income per dollar; "
              "Micron's cloud memory sales grew from $3.8bn to $43.1bn. Microsoft, Alphabet, Amazon, Meta and Oracle spent $691bn "
              "in twelve months, which at a 10% return over five years needs $365bn of revenue a year; the clouds hold $2.48 "
              "trillion of contracted revenue; Microsoft recorded $10bn from OpenAI in a quarter and Amazon $62.9bn of gains on "
              "Anthropic. A cluster written off over three years loses money and over six earns it. A token is about three "
              "quarters of a word; training compute grew more than a million-fold from 2017's Transformer to 2024's Llama 3, "
              "while DeepSeek's published day of serving cost about 11 cents of chip time per million tokens and Google's API "
              "tokens a minute grew more than fourfold in a year. An accelerator draws about a kilowatt with its building, "
              "electricity is under a tenth of its cost, and America's data centres may use 12% of its power by 2030. Open "
              "weights set a floor near the cost of serving; a court found training on books a fair use, but Anthropic agreed "
              "to pay at least $1.5bn over pirated copies; America rules on chips, Europe on uses and the largest models, China "
              "on what models say, and India pays for shared computing. Beyond America: Alibaba, Tencent and Baidu, ASML and "
              "SAP, Samsung and SK hynix, and Infosys. Nvidia beat its last five revenue forecasts by 4.6% to 7.2%; the series "
              "gives 60% that its fiscal 2028 revenue reaches $560bn.",
        handoff="Part 43, banks, opens Act VIII with the businesses that lend what they borrow.",
        outside="Part 5's moats, Part 15's chips, Part 36's software and Part 37's data centres; logit choice; depreciation "
                "and the cost of capital; AI, Built for what a model is; Economics, Built's automation and frontier models.",
        objectives={
            "U": ["Explain the five layers of the AI stack and why the chip layer keeps the most of each dollar today.",
                  "Explain why a model's price is set by its lead in quality rather than by its cost to serve, why the lead "
                  "decays, and why open-weight models put a floor under prices.",
                  "Explain what a token is, how training a model differs from serving it, and how the clouds, the labs and "
                  "the chip makers are tied together by commitments, stakes and revenue."],
            "M": ["Compute a model's best price and payback from its training cost, serving cost and a rival's price.",
                  "Compute the yearly revenue needed to repay a year's capital spending at a given life and return.",
                  "Compute a GPU cluster's yearly profit under different depreciation lives and hourly rents."],
            "D": ["Score a company's own quarterly forecasts against its results, and make and state a dated, scorable forecast."],
            "I": ["Read capital spending, remaining performance obligations and related-party revenue in the clouds' filings.",
                  "Read a chip maker's customer concentration, export-control disclosures and quarterly outlooks."],
        },
        results=[
            ("A customer's choice of model", r"s = \\frac{e^{L_t - \\beta \\ln p}}{e^{L_t - \\beta \\ln p} + e^{-\\beta \\ln p_r}}"),
            ("A lead that decays", r"L_t = L_0 + (L - L_0)\\,2^{-t/h}"),
            ("Revenue needed to repay capital", r"R = \\frac{K\\, r / (1 - (1+r)^{-n})}{m}"),
            ("A cluster's yearly profit", r"\\pi = N h u \\cdot \\text{rent} - \\frac{N c}{n} - \\text{running}"),
        ],
        U=(0, 1, 2, 3, 4, 5, 6, 7, 8, "s10_intermission", 9, 10, 11, 12, 13), I=(14,), D=(15,),
        also=(("The Register's rows for Part 42", "explainer/industry/data/rows_p42.py"),
              ("The model, the cluster and the revenue a build-out needs", "explainer/industry/works/lab.py"),
              ("The SEC and FRED extracts", "explainer/industry/data/SOURCES.md")),
    ),
]
