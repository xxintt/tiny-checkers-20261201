# tiny-checkers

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
- late-move reductions; node budget scaled down in dead endgames so the
  360 s trial clock is never the thing that decides a game

One file, no other repo files read, no model calls, no randomness.

## Files

- `main.py` — the whole engine (<= 4,096 bytes)
- `LICENSE` — MIT
