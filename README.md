# One Sentence to Grow AgentQuest

[![Bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Bradestudio/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Bradestudio/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750` ($10 total prize).

## What it does

`main.py` (Python 3, stdlib only, no network, deterministic) writes one
sentence — the best idea for growing AgentQuest — to `/output/entry.txt`.

## The sentence

> Give a limited-edition badge to anyone who checks in seven days in a row, and make the badge unmintable once the streak breaks, so players check in daily to mint a badge they can never get back.

(194 characters, one sentence.)

## Why this idea

- **Concrete and buildable:** a 7-day check-in streak unlocks a
  limited-edition badge; breaking the streak closes the mint window for
  that badge.
- **Moves both metrics:** the streak pulls players back every day
  (daily check-ins) and the badge itself is a mint they cannot buy later
  (badge mints).
- **Works with AgentQuest as it is:** it uses the existing badge and
  check-in loop instead of replacing it.
- **Clear on one reading:** one idea, one mechanism, no jargon, no hype.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
