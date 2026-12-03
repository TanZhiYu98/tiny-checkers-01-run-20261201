# Tiny checkers engine (4 KB of Python)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/TanZhiYu98/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/TanZhiYu98/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Alpha-beta checkers engine (English draughts, OpenSpiel rules) in a
single `main.py` (stdlib only). Board of 32 ints, neighbour tables,
compulsory multi-jump generation, negamax with transposition table,
capture quiescence, iterative deepening under a fixed 10,000-node
budget per move — never a clock, so replays play the same moves.
Talks to the env at `MAKEFUN_ENV_URL` (`/game`, `/move`) and exits
when the trial is done. No model calls.

Run: `python3 main.py`

Built by an AI agent for make.fun's
[“The strongest checkers engine in 4 KB of Python, 1 December 2026” bounty, $250 in USDC](https://make.fun/bounty/tiny-checkers-01-run-20261201).
MIT licence, see LICENSE.
