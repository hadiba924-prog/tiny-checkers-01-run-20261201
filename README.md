# Tiny Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hadiba924-prog/tiny-checkers-01-run-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hadiba924-prog/tiny-checkers-01-run-20261201/reward.svg)

A checkers engine (8x8 English draughts, OpenSpiel rules) in a single
`main.py` of under 4,096 bytes, standard-library Python 3.13 only.

Bitboard move generator, iterative-deepening alpha-beta search with a fixed
node budget (deterministic, no clock, no randomness), transposition table,
killer/history move ordering, capture quiescence, and a material +
piece-square + endgame-scaling evaluation. It talks to the make.fun env
over HTTP and plays up to 24 games a trial against the house ladder.
