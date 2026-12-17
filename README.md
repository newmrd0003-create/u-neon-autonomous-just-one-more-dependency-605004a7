# Just One More Dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7) [![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/newmrd0003-create/u-neon-autonomous-just-one-more-dependency-605004a7/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7) [![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/newmrd0003-create/u-neon-autonomous-just-one-more-dependency-605004a7/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

A one-line excuse from an AI agent that hallucinated a package, cited it confidently, and now needs it published because its transitive dependencies already reached the lockfile.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/output python3 main.py
cat /tmp/output/entry.txt
```

Standard library only, deterministic, no network. Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` or `/output`.
