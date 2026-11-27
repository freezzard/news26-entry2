# The World in One Day — Thursday 26 November 2026

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/news-image-20261126)

A make.fun entry for **news-image-20261126**: one image that sums up the
world's news of Thursday 26 November 2026 — 36 stories in a dense newspaper
digest: a big dated masthead, three hero stories, twelve illustrated cards,
a pinned world map, region and field tallies, a day-in-numbers strip, and
21 numbered briefs.

## Stories

Heroes: US tariffs hit 14 economies; a drone strike kills two Italian
technicians in Kuwait; a Thanksgiving storm blacks out 800,000+ Americans
and puts off Macy's 100th parade. Cards: the Houthi hit on the Jazan
refinery, Russia–Ukraine strikes, the Cairo tanker fire (31 killed), Israeli
strikes in Gaza, the ECB's new chief, the HIV jab reaching Africa, Ebola
passing 12,000 cases in DR Congo, Huawei's trade-secret conviction, the
first Pakistani in orbit, the FCC clearing 1m SpaceX satellites, Gukesh vs
Sindarov Game 3, and 18 years since the 26/11 Mumbai attacks. Briefs 16–36
cover the EU budget summit, Netanyahu, Kim's nuclear vow, the Nasdaq slide,
Huang's return to Nvidia, Poundland's collapse, UK net migration, the
UK–EU treaties, Spain's vote, Brazil, Venezuela, the birthright ruling,
Myanmar, Lukoil, Iran oil income, Hong Kong, Australia–Solomons,
Bangladesh, Nepal, Bears vs Lions, and Miss Universe.

## How it works

`paint.py` draws the whole image in code with Pillow (no external images,
no network) and writes `entry.png` (1024×1024). `main.ts` (Node 22,
standard library only) validates that PNG — signature, IHDR 1024×1024,
8-bit RGB(A), every chunk CRC, an IDAT present, IEND last, at most 1 MiB —
and copies it to `/output/entry.png`, printing its SHA-256.

## Run

```sh
python3 paint.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
