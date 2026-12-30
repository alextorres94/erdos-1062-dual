# erdos-1062-dual

New bounds for the dual of Erdős Problem #1062: the largest subset of {1,…,n} in which **no element
is a multiple of two others**. Its density c\* = lim g(n)/n exists (Davis, arXiv:2604.17613), and the
best published bounds were 0.7195 ≤ c\* ≤ 0.788.

This repository shows:

| Result | Bound | Type |
|---|---|---|
| Hand-proved lemma for {2,3}-grids ⇒ g(n) < 13n/18 + O(log n) for every n | c\* ≤ 13/18 = 0.72222… | elementary |
| P = {2,3,5} decomposition plus exact grid values ≤ 10⁵ (v1, two solvers) | c\* ≤ 0.7195579 | computer-assisted |
| Same, with exact values ≤ 10⁷ from a new model; after review, derived from the v1 values ≤ 19440 by hand-proved recursions (Lemma 5), no solver above 19440 (v2) | c\* ≤ 0.7195578162 | computer-assisted |
| Explicit construction with P = {2,3,5,7}, every set checked directly (v2) | c\* ≥ 0.7195578030 | computer-assisted |

So c\* = 0.7195578… The interval has width 1.3·10⁻⁸. Version 1 had [0.7195530, 0.7195579], and it was
reviewed VERIFIED on erdosproblemaday.com; version 2 was reviewed VERIFIED too (row j1s4l5).

The proofs, the method and the status of each check are in [WRITEUP.md](WRITEUP.md).

## Reproduce

```bash
pip install ortools python-sat
python3 code/ub235.py 1e5                           # upper bound, ~25 min on 4 cores
python3 code/crosscheck.py data/ub235_100000.json   # independent MaxSAT check of the G values
python3 code/lowerP.py 2,3,5 7 1e8                  # lower bound, ~2 min
# version 2
python3 code/lb2357.py 1e7 1e10                     # lower bound 0.7195578030, ~35 min
python3 code/certify_ub.py 1e7                      # upper bound 0.7195578162 from data/g5_mn.txt, ~1 h
python3 code/certify_ub_nosolver.py 1e7             # the same bound, no solver above 19440, < 1 s
```

Results are written as JSON with exact rational bounds. The files in `data/` are the runs used in the
write-up.

The work was done with Claude (Anthropic) in Claude Code, which found the method and the proofs,
wrote and ran the code, and drafted the text. Apart from the erdosproblemaday.com reviews, no human mathematician has reviewed it.
