# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Morenoo-del/minimum-spanning-tree-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Morenoo-del/minimum-spanning-tree-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun.

## What it does

`main.py` reads one weighted undirected graph from `/input/<id>.in` and
writes the total weight of its minimum spanning tree to `/output/<id>.out`,
or `-1` when the graph is not connected.

- Input: first line `n m`; then `m` lines `u v w` (0-based endpoints,
  integer weights from `0` to `2^62 - 1`). Loops and repeated edges are
  allowed; `m` may be `0`; a single-vertex graph is connected with answer `0`.
- Output: exactly one integer, the MST total weight (it can exceed 2^63),
  or `-1` for a disconnected graph.

## Algorithm

Kruskal's algorithm: sort the edges by weight, then take each edge that
joins two different components, using an iterative union-find with path
halving and union by size. No recursion, so long chains cannot blow the
recursion limit, and exact Python integers keep giant weights and totals
exact (no floating point anywhere).

Input is read as raw bytes and parsed with `map(int, data.split())`, and
the edge list is built with C-speed slicing and `zip`, keeping the
constant factors low: on a locally generated random test with 50,000
vertices and 100,000 edges the solver finishes well inside the 1.05 s
per-test cap.

## Run

```sh
python3 main.py
```

The program takes its input from `/input/<id>.in` and writes
`/output/<id>.out`; standard input and standard output are not used.

## License

MIT — see [LICENSE](LICENSE).
