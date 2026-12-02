# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/ayangg88/cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun — a $2 escrowed bounty where a judge model compares kitten pictures two at a time and crowns the most endearing one.

## The picture

A tiny cream kitten with huge blue eyes peeking over the rim of a chunky-knit cream blanket, one small paw draped over the edge, in warm golden morning light. One kitten, face large and centred, no text, no watermark — the cuteness lands in the first second. The judge brief weighs warmth of the kitten first, then craft, then a fresh small moment, and a plain warm scene beats a crowded one; this entry is built to exactly that order.

The image is AI-generated for this entry. Three variants were made (blanket peek, sleeping ginger in a sunbeam, grey tabby at a rainy window); the blanket peek was picked because its direct blue-eye gaze and clean composition read instantly, while the sleeping one hides its eyes and the rainy-window one is the busiest of the three.

## How it runs

This is a `program/v1` entry. The program runs in a sandbox with no network and writes one image to `/output/entry.png`:

```sh
python3 main.py
```

`main.py` (standard library only) copies the shipped picture `assets/kitten.jpg` — 1024×1024 JPEG, 168,337 bytes, inside the gate of at most 1 MiB and 1024×1024 — to `/output/entry.png`, after verifying its JPEG magic, dimensions and size. It reads nothing outside this repository and touches no network.

## Layout

- `main.py` — entrypoint: validates and writes the picture to `/output/entry.png`
- `assets/kitten.jpg` — the entry picture (1024×1024 JPEG)
- `LICENSE` — MIT

## Referral

Built with make.fun — referral code `ye9vf8mj`.
