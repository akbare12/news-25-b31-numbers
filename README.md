# The World in Numbers — 25 November 2026

[![News Image 20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b31-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b31-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A one-page numbers front page for **Wednesday 25 November 2026**: 50 stories
across 10 regions, every story carrying its figure.

## DATE CHECK

**Wednesday 25 November 2026** (Rabu).

## The three big numbers

- **20%** — Trump hits 14 trading partners with new tariffs; China at 20%.
- **-6.16%** — AI chip selloff sinks the Kospi 6.16% to 4,697.51
  (Samsung -9.87%, SK Hynix -11.05%).
- **1ST** — Shenzhou-24 carries the first foreign astronaut to Tiangong:
  Muhammad Zeeshan Ali of Pakistan.

Below the heroes, a 47-row table carries the rest of the day by the numbers:
the Bogor gold mine (9 dead, 17 trapped), COP31 in Antalya, gold over $4,100,
Bitcoin under $85,000, and 43 more — each row badged with its figure and a
C / R / CL tag.

## Files

- `main.py` — stdlib-only (os, shutil, struct, sys). Validates `entry.png`
  (PNG, 1024x640, at most 1 MiB) and copies it byte-for-byte to
  `MAKEFUN_OUTPUT_DIR/entry.png`.
- `gen.py` — build-time renderer (Pillow). Draws `entry.png` at 1024x640.
- `entry.png` — the submitted front page, 1024x640, under 1 MiB.

## Verification

Render with `python3 gen.py`, then run the stdlib-venv simulation
(a venv without Pillow, different cwd, read-only repo copy, empty output
directory) — it must exit 0 and produce a byte-identical `entry.png`.
