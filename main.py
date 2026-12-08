"""Exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads the single batch file /input/<id>.in and writes answers to
/output/<id>.out. Standard input is closed and standard output is not
read, so all I/O goes through those files.

Per case the solver picks the cheapest exact method the case's bound
allows: DP over capacities, DP over values, meet in the middle, or the
trivial all-items-fit sum.
"""

import os
from bisect import bisect_right

INF = float("inf")


def dp_capacity(items, W):
    """Max value with capacity W; cost ~ n * W cell updates."""
    dp = [0] * (W + 1)
    lim = W + 1
    for w, v in items:
        cand = [x + v for x in dp[:lim - w]]
        tail = dp[w:]
        dp[w:] = [a if a >= b else b for a, b in zip(tail, cand)]
    return dp[W]


def dp_value(items, W, totV):
    """Min weight for each achievable value; answer is the largest
    value whose min weight fits in W. Cost ~ n * totV cell updates."""
    big = 10 ** 30
    dp = [big] * (totV + 1)
    dp[0] = 0
    lim = totV + 1
    for w, v in items:
        cand = [x + w for x in dp[:lim - v]]
        tail = dp[v:]
        dp[v:] = [a if a <= b else b for a, b in zip(tail, cand)]
    for val in range(totV, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def _subsets(part, W):
    sums = [(0, 0)]
    for w, v in part:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    return sums


def meet_in_middle(items, W):
    """Exact meet in the middle; cost ~ 2 ** (n / 2)."""
    n = len(items)
    half = n // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    # Prune the left half to its Pareto-optimal pairs as well, so the
    # bisect loop below runs over far fewer pairs.
    left.sort()
    pl = []
    best = -1
    for w, v in left:
        if v > best:
            best = v
            pl.append((w, v))
    left = pl
    right.sort()
    # Keep only Pareto-optimal (weight, value) pairs of the right half:
    # weights ascending, values strictly increasing.
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        rem = W - w
        i = bisect_right(rw, rem) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
        elif v > ans:
            ans = v
    return ans


def pareto_frontier(items, W):
    """Sparse exact DP over nondominated (weight, value) pairs.
    Safety net for any case where no cheap method applies."""
    frontier = [(0, 0)]
    for w, v in items:
        new = [(sw + w, sv + v) for sw, sv in frontier if sw + w <= W]
        if not new:
            continue
        merged = sorted(frontier + new)
        pruned = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                best = sv
                pruned.append((sw, sv))
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(items, W, totW, totV):
    n = len(items)
    if n == 0:
        return 0
    if totW <= W:
        return totV
    cap_cost = n * W if W <= 2000000 else INF
    val_cost = n * totV if totV <= 2000000 else INF
    mitm_cost = ((1 << (n // 2)) + (1 << (n - n // 2))) * 8 if n <= 30 else INF
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        return dp_capacity(items, W)
    if val_cost <= mitm_cost:
        return dp_value(items, W, totV)
    if mitm_cost < INF:
        return meet_in_middle(items, W)
    if cap_cost < INF:
        return dp_capacity(items, W)
    if val_cost < INF:
        return dp_value(items, W, totV)
    return pareto_frontier(items, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    names.sort()
    in_name = names[0]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    idx = 0
    t = nums[0]
    idx = 1
    out_lines = []
    append = out_lines.append
    for _ in range(t):
        n_in = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        totW = 0
        totV = 0
        for _i in range(n_in):
            w = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if w <= W and v:
                items.append((w, v))
                totW += w
                totV += v
        append(str(solve_case(items, W, totW, totV)))
    os.makedirs(out_dir, exist_ok=True)
    stem = in_name[:-3]
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out_lines))
        f.write("\n")


if __name__ == "__main__":
    main()
