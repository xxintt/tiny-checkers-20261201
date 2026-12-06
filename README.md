# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xxintt/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xxintt/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in 4,096 bytes of
Python 3.13, standard library only.

## How it plays

`main.py` talks to the make.fun env over HTTP (`$MAKEFUN_ENV_URL`):
`POST /game` serves the game in play, `POST /move` plays a move, and the
loop ends when the env answers `status: "done"`.

The engine is an alpha-beta search with iterative deepening to a fixed
node budget (never a clock, so replays play the same moves):

- bitboard-free 32-square board, incremental material + piece-square eval
  (man 100, king 130, house-style PSTs, endgame trade term)
- transposition table, killer moves, history heuristic, capture-first
  ordering with MVV-LVA-ish values, quiescence through forced captures
- late-move reductions from the 3rd move on; node budget 15,000 per root
  iteration (up from 12,000: the trial clock had ~120 s spare, and the
  extra nodes buy about one more ply), scaled down in dead endgames so
  the 360 s trial clock is never the thing that decides a game

Practice trials (kit grader): mean Elo 1323 over trials 0/1/2 (was 1269),
grade-local Elo 1251 (was 1178), 0 model calls.

One file, no other repo files read, no model calls, no randomness.

## Files

- `main.py` — the whole engine (<= 4,096 bytes)
- `LICENSE` — MIT
