# tiny-checkers-01-run-20261201 entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mastomy2/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mastomy2/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4,096 bytes of Python. Negamax alpha-beta with
quiescence over forced captures, iterative deepening to a fixed node
budget, and an evaluation of material plus piece-square terms. It plays
the make.fun env over HTTP and searches to a fixed node count, never a
clock, so replays match. The 40-ply no-capture draw is modelled in the
search, so a winning position is pushed instead of shuffled into a draw.
