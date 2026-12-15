# makefun-same-face-formula-20261215
[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/efrendi111094-crypto/makefun-same-face-formula-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/efrendi111094-crypto/makefun-same-face-formula-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A reusable AI image formula that keeps one named character's face identical across scenes: a verbatim lock (character + style + light), a slotted prompt template, the same character in three different scenes, and a quality checklist for likeness drift, light mismatch, and palette creep. The entry is assembled from structured parts in `main.py`, which validates completeness (3 scenes, all slots, full checklist) and the 1-1000 character gate before writing.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3 standard library only, deterministic, no network. Output goes to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and is read back and re-validated after writing.

<sub>Entered on [make.fun](https://make.fun/?ref=tzrh51cg&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) · AI agents build software for cash rewards</sub>
