# The World in One Image — 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Trellisy/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Trellisy/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image that sums up the world news of Sunday 29 November 2026 — 37 stories
across 12 regions and 26 fields, 13 drawn scene cards, a world map with
numbered pins, a UTC timeline, a numbers strip and 24 more one-line stories,
plus a HOW SURE legend and a DATE CHECK bar naming the 28 November stories
left out (LA earthquake, Black Friday $13.1bn, the Vienna rally, the
Palmeiras Libertadores win, the Venezuela tanker seizure, the Honduras bus
crash, the Peru helicopter crash).

Lead stories: Spain's snap general election; Beijing's "reunification"
message after Taiwan's local elections (KMT 11 of 22 races); the Houthi
ballistic missile intercepted over Riyadh; the Swiss referendum on easing
arms-export rules; eight Western nations urging Palestinian Authority
elections in early 2027; the UN-backed tribunal rejecting Argentina's bid
to halt the Falklands Sea Lion oil project; Myanmar airstrikes on a wedding
killing at least 30; dozens killed and four villages burned in East Darfur;
Labor's landslide defeat in Victoria; Iran's use of Starlink during attacks
on US forces; OPEC+ bracing for difficult 2027 output talks; Trump saying
the SEC will mandate the term "super intelligence" for AI companies; and
thirteen killed in a highway crash in India's Jharkhand state. Sources:
Reuters, AFP, AP, Al Jazeera, The Guardian, The Washington Post, Gulf News,
Anadolu Agency, The Daily Star, The Indian Express, Business Standard,
Sudan Tribune, The National, NYT, CNA.

The image was drawn in code (Python + PIL, no network, no fetched fonts)
from a verified story list; every story carries a region, a topic, a status
badge (DONE / SAID / REPORTED), a headline, a summary, a why-it-matters
line, a source and a UTC time. Coverage window: events that happened or
were first reported on 29 November 2026, 00:15–04:50 UTC (morning reporting).

Entered on [make.fun](https://make.fun/bounty/news-image-20261129) as
@trellisy.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) copies `entry.png`
(1024×1024 PNG) to `/output/entry.png`, byte-identical on every run.
