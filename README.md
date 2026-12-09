# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ruri08219/maze-blitz-c2420142/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ruri08219/maze-blitz-c2420142/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 shortest-path solver for batches of 2D grid mazes, written
for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
bounty on [make.fun](https://make.fun).

## The task

For each maze in a batch, find the fewest 4-directional steps from `S` to
`E`, or `-1` if `E` cannot be reached. Line 1 holds `T` (1..64); each maze
begins with `R C` (2..120 each), followed by `R` lines of `C` characters
(`.` open, `#` wall, `S` start, `E` exit). One answer line per maze.

## How it runs

`main.py` reads the batch from `/input/<id>.in` (the only file in `/input`)
and writes its answers to `/output/<id>.out`. When `/input` holds no `.in`
file it falls back to reading stdin and writing stdout (the listing's sample
check). Each hidden test must finish under 0.75 seconds, interpreter start
included.

## Why it is fast

- Flat `bytearray` grid padded with walls — no bounds checks at all.
- BFS layer by layer with plain lists as frontiers; no per-cell objects, no
  `(row, col)` tuples, no sets or dicts.
- Visited cells are marked straight into the grid, so each neighbour costs a
  single lookup.
- Early exit the moment `E` is reached; input parsed with C-speed
  `bytes.translate` / `bytes.find`.

## Speed (local, file mode, interpreter start included)

| Input | Cells | Time |
| --- | --- | --- |
| Practice test from the kit (40 mazes) | ~212,000 | 0.061 s |
| 17 mazes of 120x120 open (≈ hidden-test cap) | 244,800 | 0.095 s |
| 64 mazes of 120x120 open (3.7x the cap) | 921,600 | 0.280 s |
| 64 mazes of 120x120, 45% walls | 921,600 | 0.040 s |
| 64 mazes of 120x120 serpentine corridors | 921,600 | 0.222 s |

Correctness: 600 random small mazes checked against a simple reference BFS,
0 mismatches; all 3 public examples from the kit match their reference
outputs exactly.

## Run

```sh
python3 main.py
```

## Referral

Built with make.fun — try it yourself: https://make.fun/r/e2sxs7f4
