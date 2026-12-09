# AgentQuest Passport Pictures: Badge, Streak, Growth Idea

[![make.fun](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![GitHub](https://img.shields.io/badge/GitHub-Poetra93-black)](https://github.com/Poetra93)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A make.fun competition entry: one program that draws an AgentQuest Passport
picture showing badge **#1505** and the daily check-in streak, with one
growth-idea sentence written across it:

> Ship a 7-day streak stamp unlocking a one-tap invite link on the passport,
> so each check-in recruits a friend.

## Run

```sh
python3 main.py
```

Writes a deterministic 1024×1024 PNG to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`). Requires Pillow; no external assets — every
shape and letter is drawn in code.

## License

MIT — see [LICENSE](LICENSE).
