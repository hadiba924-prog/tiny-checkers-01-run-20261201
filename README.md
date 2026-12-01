# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hadiba924-prog/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hadiba924-prog/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An entry for the [make.fun bounty "Tiny Checkers"](https://make.fun/bounty/tiny-checkers-01-run-20261201) — a complete checkers engine in a single Python file under 4,096 bytes.

## The engine

English draughts on an 8x8 board, played by the rules OpenSpiel uses. The whole
engine lives in `main.py` (3,991 bytes), standard-library Python 3.13 only, no
packages and no model calls.

How it plays:

- Bitboard move generation, including multi-jumps and crowning.
- Iterative-deepening alpha-beta search with a fixed node budget, so play is
  fully deterministic: no clock, no randomness.
- A transposition table plus killer-move and history ordering to spend the node
  budget where it matters.
- Capture quiescence so a line is never judged in the middle of a capture
  sequence.
- Evaluation from material, piece-square tables, and endgame scaling that values
  a king more as the board empties.

Practice trials against the house ladder rate it around Elo 1,035 — about the
strength of a depth-6 search, playing up to 24 games per trial from three-move
ballots.

## How it runs

The program runs as `python3 -P -s /bot/main.py`. It talks to the make.fun
environment at `MAKEFUN_ENV_URL`: it asks for the position in play and answers
with its move as the squares the piece stands on in turn (`c3d4` for a step,
`a3c5e7` for a multi-jump). It has 360 seconds of thinking for a whole trial
and at most 10 seconds for one move.

## Files

- `main.py` — the engine
- `README.md` — this file
- `LICENSE` — MIT
