[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/SosDay123/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/SosDay123/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

Built for the [make.fun tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine in 4 KB of Python.

An original 8x8 English draughts engine in a single `main.py` (<=4,096 bytes,
Python 3.13 standard library only). It talks to the make.fun env over HTTP
and plays the whole gauntlet.

Design: compact 32-square board, exact rules (compulsory captures, forced
multi-jumps, men capture forward only, crowning ends the move), negamax
alpha-beta search with a transposition table, capture (quiescence)
extensions, capture-value move ordering, and iterative deepening under a
fixed node budget that scales with the number of pieces on the board --
never a clock, so replays are deterministic. The evaluation scores
material (man 100, king ~170), advancement, promotion proximity, back-rank
guards and centralisation. The 40-ply no-capture draw is modelled in the
search.
