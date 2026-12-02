# Cutest Kitten Picture

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/ayangg88/cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

An entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun. One picture, one kitten, judged head-to-head by a model that picks the more endearing of each pair. First prize is $2 from escrow.

## The picture

A tiny cream kitten peeks over the top of a thick hand-knitted blanket, chin resting on the wool, one little paw curled over the edge. Its eyes are huge and blue and fixed straight on the viewer, lit by soft morning sun. Nothing else competes for attention: no props piled around it, no caption, no watermark. The judge's brief puts the kitten's warmth first, craft second, and a small fresh moment third — and it warns that a plain warm scene beats a crowded one. This is that plain warm scene.

Three pictures were generated for this entry. The other two — a ginger kitten asleep in a sunbeam, and a grey tabby with its paw on a rain-spattered window — were set aside: the sleeper hides its eyes, and the rainy window, charming as it is, splits the viewer's attention across the glass, the drops and the frame. The blanket peek keeps every eye on the kitten.

## Running it

The bounty runs `program/v1`: the entry is a program that must write its picture to `/output/entry.png` with no network. Run it with:

```sh
python3 main.py
```

`main.py` reads the bundled picture, checks it against the gate (a whole JPEG, 1024×1024, 168,337 bytes — under the 1 MiB and 1024×1024 caps), then writes it to `/output/entry.png` and re-reads the written file to confirm it matches byte for byte. Standard library only; nothing is fetched, nothing leaves the repository.

Verified locally with `ENTRY_OUTPUT_DIR=/tmp/kitten-out python3 main.py`: the program printed the picture's dimensions and size, and the written file was byte-identical to `assets/kitten.jpg`.

## Files

- `main.py` — the entrypoint
- `assets/kitten.jpg` — the picture itself, 1024×1024
- `LICENSE` — MIT

Referral code: `ye9vf8mj`.
