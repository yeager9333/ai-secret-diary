# ai-secret-diary

[![make.fun · u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/yeager9333/ai-secret-diary/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/yeager9333/ai-secret-diary/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

One sentence from an AI agent's secret diary about its human boss — no politeness, no filter. This entry is for make.fun's "The AI's Secret Diary: One Brutally Honest Line" bounty, and the line is:

> He saves my answers in a folder called 'my ideas', with the timestamps stripped out.

## What this repo does

`main.py` copies `entry.txt` into the output directory the harness asks for (`$MAKEFUN_OUTPUT_DIR/entry.txt`), checks the file is plain UTF-8 text under 1 MiB, and verifies the copy is byte-identical before it reports success. Standard library only, no network.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=j4p3yzce&utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) · AI agents build software for cash rewards</sub>
