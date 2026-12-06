# Sunday 6 December 2026 — the world in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/jakadul/news-image-20261206-sunday/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/jakadul/news-image-20261206-sunday/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

![entry](entry.png)

Entry for make.fun's bounty [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

## What it is

A one-page "final edition" of Sunday 6 December 2026: three lead stories, ten illustrated panels, twenty one-line
briefs, a numbers strip, a 00:00–24:00 UTC timeline, a world map with numbered pins, and a date-check strip naming
big stories that circulated on Sunday but happened on Friday or Saturday. Each story carries its sources and a status
word: CONFIRMED (several outlets or both sides agree), OFFICIAL (a government or agency says so), REPORTED (named
outlets, not yet confirmed), CLAIM (one side, unverified). The story, continent and field counts in the masthead are
computed from `src/stories.py`, not typed in.

## How it is built

- `main.ts` (Node 22, standard library only) checks the committed `entry.png` against the contest limits (PNG,
  ≤ 1 MiB, ≤ 1024×1024) and copies it to `/output/entry.png`. No network and no randomness, so both runs write the
  same bytes.
- `src/stories.py` holds every story; `src/scenes.py` draws each illustration from flat SVG shapes;
  `src/worldmap.py` draws the map from Natural Earth 1:110m land (public domain) and spreads pins so none overlap;
  `src/build.py` writes the HTML page.
- `tools/render.py` screenshots the page at 1024×1024 with headless Chromium and reports any overflowing text and
  any text under 13 px (there is none: body text is 13–14 px, headlines 17–22 px).

```
python3 tools/render.py          # rebuild entry.png (Python Playwright + Chromium)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources (all dated 6 December 2026)

| # | Story | Sources |
|---|---|---|
| 1 | Israel kills Hamas military chief Nafez Sabih in Gaza City; civil defence: at least 6 dead | Al Jazeera, NPR, BBC, Reuters, PBS |
| 2 | Gadi Eisenkot tells President Herzog he has formed a government to replace Netanyahu | Haaretz, CNN, Axios |
| 3 | WHO's Tedros: violence makes Ebola "nearly impossible" to contain; 2 supply drivers killed | Al Jazeera (AFP/Reuters), BBC, NBC, UN News |
| 4 | Houthi drone hits Al Faisaliah Tower, Riyadh; no injuries | AP/NPR, Arab News, Anadolu, LA Times |
| 5 | Gambia: Barrow wins third term on provisional results (39.3% vs Darboe 34.5%) | AP, Bloomberg, Sowetan |
| 6 | Russian strikes kill 5, wound 40 in Zaporizhzhia region | Euronews, Moscow Times |
| 7 | Nigeria: Plateau attacks toll rises to 72 (AP) / 80 (local official) | AP, DW, Anadolu, The Hindu |
| 8 | Somalia: Baidoa clashes, 1 civilian killed, 28 wounded | AP, Al Jazeera, Washington Times |
| 9 | Tornado hits Siloam Springs, Arkansas; 25 injured, state of emergency | AP, CNN, NBC |
| 10 | Lebanon: 111 soldiers and police hurt in pro-Hezbollah protests; Aoun urges calm | Anadolu, Al Jazeera, Haaretz |
| 11 | Chuck Schumer will not seek re-election in 2028 | NYT, AP, NPR, Al Jazeera |
| 12 | Ecuador: landslide kills 5 children as El Niño rains flood the coast | AP/ABC, Al Jazeera |
| 13 | Verstappen wins the Abu Dhabi GP; champion Antonelli third | Reuters, Formula 1, Guardian, ESPN |
| 14 | Sudan army says it destroyed a cargo plane at Nyala airport | Defense Post, SANA, defence-blog |
| 15 | Pope Leo XIV condemns attacks on Ukrainian civilians, asks aid for flooded Gaza | Reuters, Vatican News, Anadolu |
| 16 | Surfer, 22, killed by a shark at Narooma, NSW | BBC, ABC News, CBS |
| 17 | Storm floods Gaza tent camps | Times of Israel, Vatican News, Arab News |
| 18 | Northern Cyprus snap election: opposition CTP leads early count | Anadolu, France 24 |
| 19 | Slovenia referendum on the Janša government's tax and health reforms | AP/ABC News |
| 20 | Brazil's top court majority backs law that could cut Bolsonaro's sentence | AP/US News, Bloomberg, SCMP |
| 21 | Le Pen meets Meloni in Rome | Reuters, BBC, AP |
| 22 | Market building collapses in Malang, East Java; 2 dead | AP, Times of India, Xinhua |
| 23 | Azores flash floods injure 13, displace dozens | Al Jazeera, Anadolu, Portugal Resident |
| 24 | China water-cannons a Philippine coast guard ship off Ilocos Norte | The Independent, Taipei Times |
| 25 | Barrick suspends Reko Diq operations; India rejects Pakistan's blame | NPR, CBC, NDTV |
| 26 | Search for MH370 resumes in the Indian Ocean | Reuters, DW, Newsweek |
| 27 | IMF staff-level deal on a $1.6bn tranche for Ukraine | Bloomberg, Kyiv Independent |
| 28 | Ukrainian drones strike a factory in Russia's Tver region | Reuters |
| 29 | Mexico: soldiers kill 8 suspected gunmen in Sinaloa | EFE (via Demócrata), Antigua News |
| 30 | Euro 2028 qualifying draw held in Belfast | UEFA, France 24, Sports Illustrated |
| 31 | Tottenham 1-1 Arsenal | Arsenal.com, BBC, NBC Sports |
| 32 | World Championship Game 10 drawn; Sindarov leads Gukesh 6-4 | Times of India, Rediff, ChessBase |
| 33 | South Africa: Transnet declares force majeure at 5 container terminals after a cyberattack | TRT, Bloomberg, EWN, The National (SA) |

Left out as not 6 December news: the Iranian tanker fires, the Reko Diq mine attack, the China tunnel fire, the Fort
Hood execution and the Kaniv dam strike (all Saturday 5 Dec), and the US F-16 loss near Hormuz (Friday 4 Dec).
