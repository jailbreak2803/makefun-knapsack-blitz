#!/usr/bin/env python3
"""Exact 0/1 knapsack batch solver (Make.Fun "Knapsack Blitz").

Reads one test file: the only ``*.in`` file in /input (or the paths given
as argv[1] / argv[2] when run locally), and writes one answer per case.

Input format: first line T; per case a line "N W" then N lines "weight
value".  Output: T lines, the maximum total value for each case.

Every case is guaranteed to meet at least one of four bounds (n = number
of items with weight <= W):

  1. n * W <= 2,000,000                -> DP over capacities
  2. n * (total value) <= 2,000,000    -> DP over values
  3. n <= 30                           -> meet in the middle
  4. total weight of usable items <= W -> take everything

solve_case() drops items that can never help (weight > W, or value 0),
answers bound 4 directly, then picks the cheaper of the two DPs when one
of them is inside its bound; otherwise it uses meet in the middle for
small n and an exact Pareto-frontier search as a last resort.
"""

import os
import sys
from bisect import bisect_right

BOUND = 2_000_000


def dp_capacity(items, W, total_w):
    """Max value with total weight <= W, DP over capacities 0..cap.

    dp[c] = best value using processed items with total weight <= c.
    The update for one item is the textbook descending loop, written as a
    slice comprehension: both slices are taken from the pre-update array,
    so the new list is built entirely from old values (0/1 semantics).
    The whole range wi..cap must be updated for every item: dp holds
    "at most c" values, and skipping the tail would leave stale zeros in
    cells that later items read as their c - wi source.
    """
    cap = W if W < total_w else total_w
    dp = [0] * (cap + 1)
    for wi, vi in items:
        dp[wi:] = [
            a if a >= b + vi else b + vi
            for a, b in zip(dp[wi:], dp[:cap + 1 - wi])
        ]
    return dp[cap]


def dp_value(items, W, total_v):
    """Max value with total weight <= W, DP over values 0..total_v.

    dp[v] = smallest total weight achieving value v (INF when not yet
    achievable).  Same slice-comprehension update as dp_capacity, with
    min instead of max.  The answer is the largest v whose min weight
    fits in W.
    """
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    hi = 0
    for wi, vi in items:
        nhi = hi + vi
        if nhi > total_v:
            nhi = total_v
        dp[vi:nhi + 1] = [
            a if a <= b + wi else b + wi
            for a, b in zip(dp[vi:nhi + 1], dp[:nhi + 1 - vi])
        ]
        hi = nhi
    for v in range(total_v, 0, -1):
        if dp[v] <= W:
            return v
    return 0


def _frontier(part, W):
    """All Pareto-optimal (weight, value) subset sums of ``part``.

    Enumerates subsets by doubling, then sorts by weight and keeps only
    pairs whose value beats every lighter pair, so the returned weights
    and values are both strictly increasing.
    """
    pairs = [(0, 0)]
    for wi, vi in part:
        pairs += [(w + wi, v + vi) for w, v in pairs if w + wi <= W]
    pairs.sort()
    ws = []
    vs = []
    best = -1
    for w, v in pairs:
        if v > best:
            ws.append(w)
            vs.append(v)
            best = v
    return ws, vs


def meet_in_middle(items, W):
    """Exact answer by splitting the items in two halves.

    Each half is reduced to its Pareto frontier of subset sums; for every
    subset of the first half, the best partner in the second half is the
    heaviest frontier entry that still fits, found with bisect_right so
    a pair filling W exactly is allowed.
    """
    half = len(items) // 2
    aws, avs = _frontier(items[:half], W)
    bws, bvs = _frontier(items[half:], W)
    ans = 0
    for w, v in zip(aws, avs):
        i = bisect_right(bws, W - w) - 1
        if i >= 0:
            s = v + bvs[i]
            if s > ans:
                ans = s
    return ans


def pareto(items, W):
    """Exact answer from the Pareto frontier of all subset sums.

    Fallback for cases outside the promised bounds: the frontier of
    nondominated (weight, value) pairs is extended item by item (merge
    the frontier with its shifted copy, then prune dominated pairs).
    The last value of the final frontier is the optimum.
    """
    ws = [0]
    vs = [0]
    for wi, vi in items:
        cand_w = []
        cand_v = []
        for w, v in zip(ws, vs):
            nw = w + wi
            if nw <= W:
                cand_w.append(nw)
                cand_v.append(v + vi)
        mw = []
        mv = []
        i = j = 0
        while i < len(ws) and j < len(cand_w):
            if ws[i] <= cand_w[j]:
                mw.append(ws[i])
                mv.append(vs[i])
                i += 1
            else:
                mw.append(cand_w[j])
                mv.append(cand_v[j])
                j += 1
        mw += ws[i:]
        mv += vs[i:]
        mw += cand_w[j:]
        mv += cand_v[j:]
        nws = []
        nvs = []
        for w, v in zip(mw, mv):
            if nvs and v <= nvs[-1]:
                continue
            if nws and nws[-1] == w:
                nvs[-1] = v
            else:
                nws.append(w)
                nvs.append(v)
        ws = nws
        vs = nvs
    return vs[-1]


def solve_case(W, raw_items):
    """Exact optimum for one case: items are (weight, value) pairs."""
    items = []
    total_w = 0
    total_v = 0
    for w, v in raw_items:
        if w <= W and v:
            items.append((w, v))
            total_w += w
            total_v += v
    if not items:
        return 0
    if total_w <= W:
        return total_v
    n = len(items)
    cap_cells = n * W
    val_cells = n * total_v
    if cap_cells <= BOUND and cap_cells <= val_cells:
        return dp_capacity(items, W, total_w)
    if val_cells <= BOUND:
        return dp_value(items, W, total_v)
    if n <= 34:
        return meet_in_middle(items, W)
    return pareto(items, W)


def main(argv):
    if len(argv) >= 3:
        in_path = argv[1]
        out_path = argv[2]
    else:
        name = next(f for f in os.listdir("/input") if f.endswith(".in"))
        in_path = os.path.join("/input", name)
        out_path = os.path.join("/output", name[:-3] + ".out")
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        raw = []
        for _ in range(n):
            raw.append((nums[pos], nums[pos + 1]))
            pos += 2
        out.append(str(solve_case(W, raw)))
    with open(out_path, "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main(sys.argv)
