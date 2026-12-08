# BUILD NOTES — Knapsack Blitz entry

Built 2026-12-08 (ICT) in one session, code written from scratch for this
entry. Files: `main.py` (the solver) + `LICENSE` (MIT). Repo size 17,472
bytes, far under the 1 MiB cap.

- `main.py` SHA-256: `b0c143638bb46c6da2148275653b94417d1971865579751b5041999446b93217`

## Design

Reads the only `*.in` file in `/input`, writes `/output/<id>.out`
(argv[1]/argv[2] override the paths for local testing; the grader path
with no arguments was verified against real `/input` + `/output` dirs).
Per case: drop items with weight > W or value 0; if the usable items all
fit, answer their total value; else pick the cheaper of DP-over-capacities
and DP-over-values when inside the 2,000,000-cell bound, meet-in-the-
middle for n <= 34, and an exact Pareto-frontier search as fallback.
Both DPs use a slice-comprehension form of the textbook descending loop
(measured fastest of three variants locally: 0.062 s per 1.2M cells).

## Bug found and fixed during the build

The first version of `dp_capacity` skipped DP cells above a "reachable
so far" watermark. That breaks the "weight at most c" semantics of the
capacity DP (tail cells keep stale zeros that later items read as their
c - wi source) and produced low answers on 2 of the 20 practice cases
(e.g. 10228358 instead of 10470920). Fixed by updating the full range for
every item; the practice example and a 3,000-case fuzz against a textbook
DP are clean after the fix. `dp_value` keeps its watermark, which is
sound there because its semantics are exact-value, not at-most.

## How to run the tests

Harness (outside the repo): `~/workspace/makefun/knapsack-tests/run_tests.py`

    python3 run_tests.py examples   # the kit's 4 public examples
    python3 run_tests.py random     # 400 random cases vs independent oracles
    python3 run_tests.py branches   # generated cases per hidden-test shape

Oracles are independent implementations in the harness: exhaustive
subset enumeration, a plain-loop textbook DP (capacities and values),
and a pruned Pareto search. Extra fuzz scripts cross-checked the
value-DP path (300 cases), the Pareto fallback path (60 cases, n 35-60,
against a scaled textbook DP), and mixed cases (500) — 0 failures.
Determinism: two runs on p1-practice give byte-identical output.

## Results (local: Python 3.12.3 on this VM, wall time incl. start-up)

Grader estimate = local x 4.5 (kit says graders run Python 4-5x slower).

| test | local | est. grader | cap |
|---|---|---|---|
| ex1-brief | 0.064 s | 0.29 s | 1.0 s |
| ex2-brief | 0.032 s | 0.14 s | 1.0 s |
| ex3-edges | 0.065 s | 0.29 s | 1.0 s |
| p1-practice (20 cases) | 0.114 s | 0.52 s | 1.6 s |
| all-fit 15,000 items x3 shapes | 0.065 s | 0.29 s | 1.5 s |
| N=20,000 W=4,000 (250 usable) | 0.114 s | 0.52 s | 1.5 s |
| N=20,000 W=60 | 0.114 s | 0.51 s | 1.6 s |
| N=150 W=8,000 (~1.2M DP cells) | 0.114 s | 0.51 s | 1.6 s |
| N=500 value-DP x2 | 0.064 s | 0.29 s | 1.6 s |
| MITM N=26 / 28 / 30 | 0.064 / 0.064 / 0.114 s | <=0.51 s | 1.6 s |
| 1,500 tiny cases in one file | 0.064 s | 0.29 s | 1.5 s |

All correctness checks PASS (4/4 public examples, every generated case
matches its oracle).

## Still uncertain

- Local Python is 3.12.3; the grader runs 3.13.17. The code uses no
  version-specific features, but it has not run under 3.13 here.
- The 4.5x grader slowdown is the kit's own estimate; even at that
  factor every measured case keeps a >= 3x margin to its cap.
- The Pareto fallback is only reachable if a hidden case breaks the
  four promised bounds; it is tested correct but not speed-guaranteed.
- Small-test timings sit near the interpreter start-up floor locally,
  so their grader estimates are dominated by that floor, not the DP.
