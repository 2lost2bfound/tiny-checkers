# tiny-checkers

[![make.fun · tiny-checkers-01](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/2lost2bfound/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/2lost2bfound/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete 8x8 English draughts engine in 4,088 bytes of Python: deterministic iterative-deepening alpha-beta with a 12,000-node budget a move, forced-capture continuations, capture/crown/killer/history move ordering, a small transposition table and a material/advancement/centre/back-row evaluation. It plays the house ladder over HTTP, one game after another, and never reads a clock.

## Run it

```sh
MAKEFUN_ENV_URL=<the env> python3 main.py
```

The engine is the whole program: at most 4,096 bytes, Python 3.13 standard library only, and it reads no other file of the repository.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
