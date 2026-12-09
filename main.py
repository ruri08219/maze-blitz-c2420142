#!/usr/bin/env python3
"""64-Maze Blitz: fastest Python shortest-path solver for batches of grid mazes.

Reads the batch from /input/<id>.in (the only file in /input) and writes one
answer line per maze to /output/<id>.out. When /input holds no .in file it
falls back to reading stdin and writing stdout (the listing's sample check).

Speed: flat bytearray grid padded with walls (no bounds checks), BFS layer by
layer with plain lists as frontiers, visited cells marked straight into the
grid (one lookup per neighbour), early exit the moment 'E' is reached.
"""

import os
import sys

# '#' -> 1 (wall), every other byte -> 0 (open). bytes.translate runs in C.
_TR = bytes(1 if i == 35 else 0 for i in range(256))


def _solve_maze(rows, nrows, ncols):
    """Minimum 4-directional steps from 'S' to 'E', or -1 if unreachable."""
    w = ncols + 2
    grid = bytearray(b"\x01" * ((nrows + 2) * w))
    start = end = -1
    base = w + 1
    for r in range(nrows):
        row = rows[r]
        off = base + r * w
        grid[off:off + ncols] = row.translate(_TR)
        j = row.find(b"S")
        if j >= 0:
            start = off + j
        j = row.find(b"E")
        if j >= 0:
            end = off + j
    grid[start] = 1  # mark visited
    if end >= 0:
        grid[end] = 2  # the exit: a neighbour probe finds it by value,
        # so the hot loop needs one grid lookup per neighbour and no
        # separate coordinate comparison against end
    frontier = [start]
    dist = 0
    while frontier:
        nxt = []
        ap = nxt.append
        for p in frontier:
            q = p - 1
            v = grid[q]
            if v == 2:
                return dist + 1
            if not v:
                grid[q] = 1
                ap(q)
            q = p + 1
            v = grid[q]
            if v == 2:
                return dist + 1
            if not v:
                grid[q] = 1
                ap(q)
            q = p - w
            v = grid[q]
            if v == 2:
                return dist + 1
            if not v:
                grid[q] = 1
                ap(q)
            q = p + w
            v = grid[q]
            if v == 2:
                return dist + 1
            if not v:
                grid[q] = 1
                ap(q)
        frontier = nxt
        dist += 1
    return -1


def solve_all(data):
    """Solve a whole batch; return the answer text as bytes."""
    lines = data.split(b"\n")
    total = int(lines[0])
    idx = 1
    out = []
    ap = out.append
    for _ in range(total):
        r, c = lines[idx].split()
        nrows = int(r)
        ncols = int(c)
        idx += 1
        ap(str(_solve_maze(lines[idx:idx + nrows], nrows, ncols)))
        idx += nrows
    return ("\n".join(out) + "\n").encode()


def main():
    in_path = None
    try:
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                in_path = "/input/" + name
                break
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        case_id = os.path.basename(in_path)[:-3]
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + case_id + ".out", "wb") as f:
            f.write(solve_all(data))
    else:
        sys.stdout.buffer.write(solve_all(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
