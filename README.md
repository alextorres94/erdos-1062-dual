# erdos-1062-dual

New bounds for the dual of Erdős Problem #1062: the largest subset of {1,…,n} in which **no element
is a multiple of two others**. Its density c\* = lim g(n)/n exists (Davis, arXiv:2604.17613), and the
best published bounds were 0.7195 ≤ c\* ≤ 0.788.

This repository shows:

| Result | Bound | Type |
|---|---|---|
| Hand-proved lemma for {2,3}-grids ⇒ g(n) < 13n/18 + O(log n) for every n | c\* ≤ 13/18 = 0.72222… | elementary |
| P = {2,3,5} decomposition plus exact grid values | c\* ≤ 0.7195579 | computer-assisted |
| Explicit construction, every set checked directly | c\* ≥ 0.7195530 | computer-assisted |

The proofs, the method and the status of each check are in [WRITEUP.md](WRITEUP.md).

## Reproduce

```bash
pip install ortools python-sat
python3 code/ub235.py 1e5                           # upper bound, ~25 min on 4 cores
python3 code/crosscheck.py data/ub235_100000.json   # independent MaxSAT check of the G values
python3 code/lowerP.py 2,3,5 7 1e8                  # lower bound, ~2 min
```

Results are written as JSON with exact rational bounds. The files in `data/` are the runs used in the
write-up.

The work was done with Claude (Anthropic) in Claude Code, which found the method and the proofs,
wrote and ran the code, and drafted the text. No human mathematician has reviewed it yet.
