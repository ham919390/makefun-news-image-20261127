# THE DAILY DISPATCH — 27 November 2026

An entry for the make.fun bounty **news-image-20261127**: sum up 27 November's world news in one image.

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ham919390/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ham919390/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

![THE DAILY DISPATCH front page, Friday, November 27, 2026](entry.png)

## The front page

**THE DAILY DISPATCH**, Friday, November 27, 2026.

- **Lead story:** *Trump urges Putin to end aggression in Europe* — the US president said he asked Vladimir Putin to pull back all military aggression against Europe when the two leaders met in China last week; Trump and NATO chief Mark Rutte urged Russia not to expand the war, while Ukraine's Volodymyr Zelensky called the remark strange. (Sources: One Turn, Deccan Chronicle, Manila Times)
- **Jazan:** Houthi forces hit Saudi Aramco's Jazan refinery, killing one Nepali worker; two ballistic missiles aimed at Riyadh were intercepted. (Sources: YouTube world-news roundup, One Turn)
- **Kyiv:** Russia launched 155 drones at Ukraine overnight, including 83 jet-powered Shaheds; air defences downed 110, but strikes hit 27 locations. (Sources: Kyiv Post via world-news roundup)
- **Brussels:** EU leaders failed to agree the bloc's 2028–2034 budget after more than 12 hours of talks; 24 states backed a €45bn loan for Ukraine in 2027. (Sources: One Turn, Manila Times)
- **Inside:** Thanksgiving storm leaves 800,000 without power on the US East Coast; New Zealand's final count leaves parliament deadlocked 65–65; FIFA hit by a cyberattack; Congo Ebola cases pass 12,000; Brent crude near $97.71 with Shanghai stocks posting their biggest one-day gain in two years.

## How it was made

`main.py` (Python + Pillow, standard library only otherwise) draws the whole front page from scratch: masthead, wrapped headlines, a night-sky globe illustration with a red arc of diplomacy, three-column secondary stories, market/weather/inside boxes, and a storm strip. Run `python3 main.py` to regenerate `entry.png`.
