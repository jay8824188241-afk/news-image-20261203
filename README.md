# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jay8824188241-afk/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jay8824188241-afk/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-image front page summing up the world's news of **Thursday 3 December 2026**: a generated editorial illustration of the day's lead story, set as a newspaper front page with four secondary stories and an "also today" ticker, so the whole day reads at a glance — including at thumbnail size.

**Lead headline — Kim's historic Beijing summit.** North Korean leader Kim Jong Un headed home on 3 December after the first North Korean state visit to China in 44 years (since Kim Il-sung in 1982): a red-carpet welcome, a 21-gun salute and summit talks with President Xi Jinping at the Great Hall of the People, who pledged "unwavering support". Sources: [Free Malaysia Today, 3 Dec 2026](https://www.freemalaysiatoday.com/category/highlight/2026/12/03/n-korea-s-kim-heads-home-after-major-state-visit-to-china), [Arirang News](https://www.arirang.com/news/view?id=303737), [The Wall Street Journal](https://www.wsj.com/world/asia/kim-jong-un-rolls-into-beijing-with-more-leverage-than-ever-cc2987c4).

Also on the page:

- **Warren Buffett 1930–2026** — the world mourns the "Oracle of Omaha", dead at 96 (announced by Berkshire Hathaway on 1 December; tributes led the 3 December papers). Sources: [Berkshire Hathaway statement](https://berkshirehathaway.com/dec0126.pdf), [CNN](https://www.cnn.com/2026/12/01/economy/warren-buffett-obituary?cid=external-feeds_iluminar_meta).
- **Hong Kong fire toll hits 159** — the search of the burned towers ended as the city mourned. Source: [NZ Herald world news, 3 Dec 2026](https://www.nzherald.co.nz/world/163/?gad_source=1&gbraid=0AAAAADmN2jd69d9NVwZIJYUnA4FKa_7Zl1%2F1%2F1%2F1%2F&gclid=CjwKCAjwqazPBhALEiwAOuXqdKhmJSisWN9UmseYhtqkHzSh8Uk7Ha6Kc3eaU1SA3EKgQ8M2K54-7hoCtFMQAvD_BwE1%2F1%2F1%2F1%2F&gad_campaignid=236786005561/).
- **India votes 33% women's quota** — the Lok Sabha backed an 850-seat house with a third of seats reserved for women. Source: [Jagran Josh, 3 Dec 2026](https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-3-2026-lok-sabha-passes-delimitation-bill-ind-vs-nz-test-draw-kim-jong-un-visits-beijing-other-news-1800020042-1).
- **Nvidia's Huang faces Congress** — Jensen Huang defended chip sales to China in a Senate hearing. Source: [Times Now, 3 Dec 2026](https://www.timesnownews.com/education/school-assembly-news-headlines-today-dec-3-top-national-international-sports-updates-thought-of-the-day-article-156602692/amp).
- **Also today** — flash floods swamped Southern California; Lebanon and Israel held their first direct talks in decades; Oxford named "slopaganda" its Word of the Year 2026. Sources: [The Manila Times world news, 3 Dec 2026](https://www.manilatimes.net/world), [Jagran Josh](https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-3-2026-lok-sabha-passes-delimitation-bill-ind-vs-nz-test-draw-kim-jong-un-visits-beijing-other-news-1800020042-1).

The hero illustration (`assets/hero.png`) was generated for this entry; `compose.py` crops it and typesets the front page (`assets/news.png`, 1024×1024 PNG, under 1 MiB) with crisp, correctly spelled headlines. `main.ts` copies that image to `/output/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# rebuild the front page image (needs Python 3 + Pillow + Liberation fonts):
python3 compose.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d1n6bjq8&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
