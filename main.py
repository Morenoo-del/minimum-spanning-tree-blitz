#!/usr/bin/env python3
"""Minimum spanning tree solver (Kruskal + union-find).

Reads one graph from /input/<id>.in and writes the total weight of its
minimum spanning tree (or -1 when the graph is not connected) to
/output/<id>.out. Standard input/output are not used in grading.
"""

import os

# In the real grader /input and /output are mounts. The local process
# driver instead points these two variables at per-case directories,
# so honour them when set and fall back to the mount paths otherwise.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]

    with open(in_path, "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0

    if n == 1:
        answer = 0
    else:
        # Triples are laid out as u, v, w, u, v, w, ... after n and m.
        # Slice them into three C-speed lists and zip into (weight, u, v)
        # tuples so the sort orders by weight first.
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        edges = list(zip(ws, us, vs))
        if len(edges) < n - 1:
            # Fewer edges than a spanning tree needs: disconnected.
            answer = -1
            out_path = os.path.join(OUTPUT_DIR, case_id + ".out")
            with open(out_path, "w") as fh:
                fh.write("-1\n")
            return
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            # Iterative find with path halving for u.
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            # Iterative find with path halving for v.
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            rv = v
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    out_path = os.path.join(OUTPUT_DIR, case_id + ".out")
    with open(out_path, "w") as fh:
        fh.write(str(answer))
        fh.write("\n")


if __name__ == "__main__":
    solve()
