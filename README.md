# The Comment Above the Code

[![make.fun](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/yudhisutawan77/makefun-comment-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/yudhisutawan77/makefun-comment-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)

Entry for the [make.fun bounty "The Comment Above the Code"](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026) — one funny, painfully honest line, written as if it were the comment a developer left above fragile production code.

## Entry

> `// This endpoint is slow because it calls itself to check if it is slow. It has been doing this for three years.`

112 characters, 112 bytes — within the 200-character gate.

## How it works

`main.py` writes the entry text (no trailing newline) to the output path, resolved in this order: `ENTRY_OUT` (file or directory) → `MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → `./entry.txt` as a last resort.

Run it with:

```sh
python3 main.py
```
