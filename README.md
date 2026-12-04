# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Tiiashtf/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Tiiashtf/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty **“Sum up 4 December's world news in one image”**
($100 USDC pot, 1st $20). The program copies a newspaper front page that sums
up the world news of **Friday 4 December 2026** — the day is named in the
image — to `/output/entry.png`.

## The day's stories

- **Kyiv mall hit as Russia bombs capital by day** — four killed and
  26 hurt in Thursday's strike on the Oasis centre in Obolon; Kyiv holds
  a day of mourning on Friday.
- **González comes home after two years in exile** — the exiled Venezuelan
  opposition leader lands in Caracas to crowds chanting “elections now”;
  María Corina Machado greets him.
- **Iran takes the US blockade to the UN** — Tehran asks the Security Council
  to press Washington to lift its naval blockade of Iranian ports.
- **Senate GOP open to limiting the Iran war** — Republicans signal they will
  accept curbs on the war to avert a partial government shutdown.
- **Democrats flip House seat by 317 votes** — a recount hands Jake Johnson
  Minnesota's 1st District; Democrats reach 260 House seats.
- **Duterte trial enters its fifth day** — Nobel laureate Maria Ressa has
  testified in the crimes-against-humanity case in The Hague; a second
  prosecution witness is due.
- **Russia says it downed 918 drones** — Kyiv's overnight barrage reaches
  Moscow; trains disrupted near Rostov.
- Also today: Vučić's party to boycott the presidential vote, the EU
  cuts asylum relocation pledges, the Senate grills Nvidia's chief on China
  chips, oil slides about $2 a barrel, Trump signs a permitting overhaul,
  and Berlin summons Russia's envoy after the embassy strike.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG, the front page drawn by draw.py)
```

`draw.py` draws the image with Pillow (local build tool only — the entry
program itself is stdlib-only, so the grader's minimal Python image runs
it with no extra packages). `main.py` copies the pre-rendered `entry.png`
to the output directory; the two grader runs are byte-identical by
construction.

## Referral

Made with make.fun — referral code `635rx196`.
