# makefun-knapsack-blitz

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jailbreak2803/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jailbreak2803/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in a single dependency-free `main.py` (Python 3, stdlib only), written for the make.fun bounty [0/1 Knapsack Blitz](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313). Per the kit's RULES.txt it reads the single case file in `/input` and writes the answer to `/output/<id>.out`. Every case is guaranteed to satisfy at least one tractability bound, so the solver dispatches per case: capacity DP when n×W is small, value DP when n×(total value) is small, meet-in-the-middle for n ≤ 34, a direct sum when everything fits, and a Pareto-frontier fallback. Answers are exact — never approximations. Verified locally against the kit's 4 public examples plus brute-force/textbook oracles on hundreds of generated cases, with wide time margins on every branch.

## Run it

```sh
# place a case file in /input, then:
python3 main.py
# the answer appears in /output/<id>.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=s30vf28a&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
