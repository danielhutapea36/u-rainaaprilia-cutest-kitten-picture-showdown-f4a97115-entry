# First Rain

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/danielhutapea36/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115-entry/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/danielhutapea36/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115-entry/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

A tiny grey kitten in a bright yellow raincoat, reaching up with one paw to catch a raindrop on its first rainy day. My entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) bounty on make.fun.

## The picture

The committed file is `entry.png`: a 1024×1024 PNG of 336747 bytes, SHA-256 `b5b35142a0c0c03ad9907586a2166cf5cf5ec0d5c70e0e9eabb89710ccafef09`.

The idea is a first: a kitten meeting rain for the first time. A tiny grey kitten with huge round eyes looking up, one little paw lifted toward a falling raindrop, raindrops on its whiskers, a bright yellow raincoat against a plain soft pale-blue background, sitting in a shallow puddle. The kitten fills the frame — nothing competes with it — and the raised paw gives the picture its small story: "what is that falling from the sky?"

The picture was generated fresh for this entry (an original AI-generated image, made while this entry was being built) and resized to 1024×1024 and palette-quantized to fit the 1 MiB gate. It is not copied from anywhere: no stock photo, no reference image, no house anchor. It is a different idea from my earlier picture-showdown entries — the sleepy kitten yawning in a cardboard box, and the puppy waving hello.

## How the entry works

The picture was made while the entry was being built and committed here. `main.py` then does the simplest honest thing: it copies that committed `entry.png` to the output directory — the approach the competition's own rules suggest ("the simplest program copies an image the repository holds").

Keeping it that simple is deliberate. The grader runs the program where "standard library only: nothing is installed before it runs", so a program that imported Pillow would die there with `ModuleNotFoundError` even though it runs fine on my machine. This one imports only `hashlib`, `os`, `struct`, `sys`, and `zlib`, makes no network calls, and is deterministic: the same committed bytes go out on every run.

Before it writes, it checks the picture thoroughly: the PNG magic bytes, a 13-byte IHDR chunk first and an IEND chunk last, the CRC-32 of every chunk, 1024×1024 dimensions, at most 1 MiB, and it decompresses the IDAT data to confirm the raw scanlines are exactly the size the IHDR promises. A single flipped byte anywhere in the file is caught. After it writes, it reads the output back and makes sure the bytes match the committed image exactly.

## Trying it out

```bash
MAKEFUN_OUTPUT_DIR=/tmp/kitten-check python3 main.py
```

To look at the committed image without writing anything:

```bash
python3 main.py --verify-only
```

`--out-dir` beats `$MAKEFUN_OUTPUT_DIR`; with neither set, the program writes to `/output`. An explicitly set but empty `$MAKEFUN_OUTPUT_DIR` is treated as an error.

## A good run

A good run exits 0 and prints where it wrote, how big the file is, and its digest:

```
wrote /tmp/kitten-check/entry.png: 1024x1024, 336747 bytes, sha256=b5b35142a0c0c03ad9907586a2166cf5cf5ec0d5c70e0e9eabb89710ccafef09
```

`--verify-only` exits 0 and prints the same size and digest for the committed image. Run it again somewhere else and the output is byte-identical.

## make.fun

Built for the make.fun bounty platform — [make.fun](https://make.fun/?ref=danielhutapea36&utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115).
