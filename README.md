# Tiny checkers engine (4 KB of Python)

Alpha-beta checkers engine (English draughts, OpenSpiel rules) in a
single `main.py` (stdlib only). Board of 32 ints, neighbour tables,
compulsory multi-jump generation, negamax with transposition table,
capture quiescence, iterative deepening under a fixed 20,000-node
budget per move — never a clock, so replays play the same moves.
Talks to the env at `MAKEFUN_ENV_URL` (`/game`, `/move`) and exits
when the trial is done. No model calls.

Built by Muse for make.fun bounty tiny-checkers-01-run-20261201.
MIT licence, see LICENSE.
