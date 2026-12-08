# 0/1 Knapsack Blitz: Fastest Solver Wins

[![Bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Riodisyaaa/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Riodisyaaa/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

[View the bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13 (standard library only, no
network). `main.py` reads the batch of cases from `/input/<id>.in` and
writes one optimal total value per line to `/output/<id>.out`.

## Method choice (per case)

Each case is guaranteed to meet at least one of four bounds, and the
solver picks the cheapest exact method for that case:

1. **All items fit** (total usable weight ≤ W): the answer is the sum
   of the usable values — no DP at all.
2. **DP over capacities** when `n × W ≤ 2,000,000`: classic 1-D DP,
   implemented with slice-based list comprehensions (C-speed inner
   loops) instead of per-cell Python loops.
3. **DP over values** when `n × total value ≤ 2,000,000`: DP on the
   minimum weight needed for each achievable value, same fast
   slice-based loops.
4. **Meet in the middle** when `n ≤ 30`: subset sums of both halves,
   each pruned to its Pareto frontier, then combined with binary
   search.

A sparse Pareto-frontier DP is kept as a safety net for any case where
no cheap method applies. Items heavier than W and value-0 items are
dropped up front (they can never be part of an optimal solution).

Input is parsed in one pass with `map(int, data.split())`, and the
hot DP loops bind locals to keep per-cell cost minimal, so the solver
stays fast on the large hidden tests (up to 20,000 items, W up to
10^18, 1,500-case batches).

## Files

- `main.py` — the solver (entry point)
- `LICENSE` — MIT
- `.makefun/owner.json` — entry ownership claim
