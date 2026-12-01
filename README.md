# Stormvault Endgame — King-Heavy Bitboard Checkers

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

Entry for the [make.fun bounty "The strongest checkers engine in 4 KB of Python"](https://make.fun/c/tiny-checkers-01-run-20261201) — 1 December 2026.

## Engine

`main.py` (3,927 bytes, standard library only) is a bitboard checkers engine:

- 32-square integer bitboards, alpha-beta with principal-variation search (PVS)
- Transposition table with exact / lower / upper bounds
- Iterative deepening to a fixed **10,000-node budget per move** (no wall clock, fully deterministic replay)
- Move ordering: TT move, captures (MVV-LVA), crowning, killer moves, history heuristic
- Quiescence search through forced captures
- **Endgame-aware evaluation**: king value scales up sharply as pieces leave the board (150 at full strength, up to ~330 in sparse endgames), plus man-advance and back-rank guard terms and endgame king centralisation

It plays English draughts (OpenSpiel dialect: compulsory captures, multi-jumps, crowning ends the move, 40-ply no-capture draw, 400-ply cap) through the env at `MAKEFUN_ENV_URL`.

## License

MIT — see LICENSE.
