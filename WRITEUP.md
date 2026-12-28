# The dual of Erdős #1062: no element is a multiple of two others

**Result.** Let g(n) be the largest size of a set A ⊆ {1,…,n} in which no element is a multiple of
two other elements of A. Then

    0.7195530 ≤ liminf g(n)/n ≤ limsup g(n)/n ≤ 0.7195579,

and, with no computer at all, g(n) ≤ 13n/18 + F(n) for every n (F(n) = O(log n) below).
The best previous bounds were 0.7195 ≤ c* ≤ 0.788 (Davis [D], Remark 5). The width of the
interval shrinks from about 0.07 to 5·10⁻⁶.

Claim labels: **(a)** elementary-rigorous, proved here. **(d)** computational, with the checks stated.

## 1. The problem and what was known

Erdős asked both for the largest subset of {1,…,n} with no element *dividing* two others
(#1062, the "two-fork") and for the dual question with no element being a *multiple* of two others
(the "in-fork"); Davis [D, Remark 5] records the dual as also posed by Erdős (Guy, *Unsolved
Problems in Number Theory*, B24). For the two-fork the density is now known exactly
(Kruer–Kohlmeyer [KK], c = 0.672965651…). For the in-fork, Davis proved that c* = lim g(n)/n exists
and is computable, and estimated **0.7195 ≤ c\* ≤ 0.788** [D, Remark 5]. We found no later work
on the in-fork constant (searches of arXiv, Hexagon, the Palomar registry, erdosproblemaday.com and
the web; not exhaustive).

Our bounds are on liminf and limsup directly, so they do not need Davis's existence theorem.

## 2. Decomposition (a)

Fix a finite set of primes P and let φ_P = ∏_{p∈P}(1 − 1/p). Every m ≤ n is uniquely u·s with
gcd(u, P) = 1 and s P-smooth. For such m = us and m′ = u′s′, we have m′ | m iff u′ | u and s′ | s.
So, inside one class u·{P-smooth}, divisibility is exactly divisibility of the smooth parts, and
the restriction of an admissible A to a class is admissible. Writing G_P(y) for the largest
admissible subset of the P-smooth numbers ≤ y,

    g(n) ≤ Σ_{u ≤ n, (u,P)=1} G_P(n/u).                                         (1)

Counting the u in each interval of n/u gives
limsup g(n)/n ≤ φ_P ∫_1^∞ G_P(y) y⁻² dy, the error being O((log n)^{2|P|}) = o(n).

## 3. The {2,3} lemma and the bound 13/18 (a)

**Lemma.** Let Y ≥ 1, a₀ = ⌊log₂ Y⌋, b₀ = ⌊log₃ Y⌋. Any subset A of {2^a 3^b ≤ Y} in which no
element is a multiple of two others satisfies

    |A| ≤ F(Y) := 1 + ⌊(a₀ + 1)/2⌋ + b₀.

*Proof.* Identify 2^a 3^b with (a, b); divisibility is the componentwise order.
Each row R_b = {(a, b)} is a chain. Three elements of A in a row would put two elements below the
top one, so |A ∩ R_b| ≤ 2. Call a row *double* if it holds two elements u < v of A. Then u is the
only element of A below v. In particular u is minimal in A: anything below u would also be below v.

Take double rows b < b′, with pairs (a₁, b) < (a₁′, b) and (a₂, b′) < (a₂′, b′). The two lower
elements are minimal in A. If a₁ ≤ a₂, then (a₁, b) < (a₂, b′) would make (a₂, b′) non-minimal, so
a₂ < a₁. The element (a₂′, b′) has (a₂, b′) as its only element of A below it, so it is not above
(a₁, b). Since b′ > b, this forces a₂′ < a₁. Hence a₂ < a₂′ < a₁ < a₁′.

So the integer intervals [a₂, a₂′] and [a₁, a₁′] are disjoint, and each contains at least two of
the a₀ + 1 values 0, …, a₀. There are therefore at most ⌊(a₀ + 1)/2⌋ double rows. There are at
most b₀ + 1 rows in all, so |A| ≤ (b₀ + 1) + ⌊(a₀ + 1)/2⌋. ∎

The lemma is sharp: computing G_{2,3} exactly (CP-SAT) gives G_{2,3}(Y) = F(Y) for every
3-smooth Y ≤ 1.4·10⁷ (`data/lemma_equality_check_upto_1.4e7.txt`). The upper bound does not
need this.

**Theorem 1 (a).** For every n ≥ 1, g(n) < 13n/18 + F(n). Hence c\* ≤ 13/18 = 0.72222…

*Proof.* F(y) is the number of t ∈ T := {1} ∪ {2^(2j+1) : j ≥ 0} ∪ {3^b : b ≥ 1} with t ≤ y.
The number of u ≤ x coprime to 6 is at most x/3 + 1. By (1) and the Lemma,

    g(n) ≤ Σ_{t ∈ T, t ≤ n} (n/(3t) + 1) < (n/3) Σ_{t∈T} 1/t + F(n) = (n/3)(1 + 2/3 + 1/2) + F(n),

which equals 13n/18 + F(n). ∎

(Checked against exact values of g(n), d: no violation for n ≤ 120 or n ∈ {150, 200, 300, 400, 600}.)

## 4. Sharper upper bound with P = {2, 3, 5}: c\* ≤ 0.7195579 (a + d)

Let G = G_{2,3,5}. Split the 5-smooth numbers ≤ y into those prime to 5, which form a {2,3}-grid
bounded by F(y), and 5·(5-smooth ≤ y/5). This gives **G(y) ≤ G(y/5) + F(y)** (a). Iterating, for
y > Y₀ with j minimal such that y/5^j ≤ Y₀:

    G(y) ≤ G(y/5^j) + Σ_{c<j} F(y/5^c).

Substituting this into φ_P ∫ G y⁻² dy, with φ = 4/15, and summing the geometric series gives

    c* ≤ (4/15) [ ∫_1^{Y₀} G/z² + ¼ ∫_{Y₀/5}^{Y₀} G/z² + (5/4) ∫_{Y₀}^∞ F/z² ],          (2)

where ∫_{Y₀}^∞ F/z² = F(Y₀)/Y₀ + 13/6 − Σ_{t∈T, t≤Y₀} 1/t is exact. The only computational input
is G(s) for the 313 five-smooth numbers s ≤ Y₀ = 10⁵. These were computed with OR-Tools CP-SAT,
each to proven optimality. Every optimal set was re-checked directly, and every step satisfies
G(s_{k+1}) − G(s_k) ∈ {0, 1}. The values were recomputed independently with PySAT RC2 MaxSAT, using a different encoding
(clauses ¬x_a ∨ ¬x_b ∨ ¬x_c for each element and each pair of its divisors). Every one of the 175
values for s ≤ 10⁴ agrees.

For larger s, monotonicity means it is enough to confirm G at the last index before each increment
and at the final index. Those values bound every entry from above. All 210 values for s ≤ 19440
also agree with RC2, each run to optimality (`data/crosscheck_rc2_all_210_upto_19440.txt`). A third solver, HiGHS MIP with a big-M
formulation, also agrees at s = 19440 and s = 32768.

Evaluating (2) in exact rational arithmetic gives

    c* ≤ 0.719557895…   (Y₀ = 19440; every G value double-checked; data/ub235_19440_doublechecked.json)

The run with Y₀ = 10⁵ (CP-SAT only, data/ub235_100000.json) gives the same value to 12 digits, so
the G values above 19440 do not change the bound.

Sanity checks: (i) replacing G in (2) by the proven bound Σ_c F(y/5^c) returns exactly 13/18;
(ii) the same pipeline for the two-fork with P = {2,3} gives 0.6731655, above the known exact value
0.672966 [KK], as an upper bound must be.

## 5. Lower bound by an explicit construction: c\* ≥ 0.7195530 (a + d)

Take P = {2,3,5}, so φ = 4/15 and every u coprime to 30 has all prime factors ≥ 7. For each such
u ≤ n, let T_u be an admissible set of 5-smooth numbers in (Y/7, Y], where Y = n/u, and put
A = ∪_u u·T_u. Every element of A lies in (n/7, n].

If m′ = u′s′ divides m = us with u′ ≠ u, then u′ | u, so m/m′ ≥ 7. That is impossible for two
numbers in (n/7, n]. So all divisibilities inside A stay within one class, and A is admissible.
Hence g(n) ≥ Σ_u |T_u|, and c\* ≥ (4/15) ∫_1^{Y_max} B(y) y⁻² dy, where B(y) is the size of the
chosen set for (y/7, y].

With Y_max = 10⁸ (1918 distinct windows), this gives **c\* ≥ 0.71955306…**. This direction needs
no proof of optimality: each chosen set is checked directly to be admissible (`code/lowerP.py`).

## 6. Reproduction

Python 3.13, OR-Tools 9.15, python-sat (RC2).

    python3 code/ub235.py 1e5          # upper bound (2); ~25 min on 4 cores
    python3 code/crosscheck.py data/ub235_100000.json 0 # MaxSAT check (stop after s = 19440: enough for the bound)
    python3 code/lowerP.py 2,3,5 7 1e8 # lower bound (§5); ~2 min
    python3 code/jumps.py in 1e7       # sharpness of the Lemma (optional)
    python3 code/exact.py 1000 4000    # exact g(n) for comparison (optional)

Exact values for comparison (d): g(100) = 72, g(1000) = 722, g(2000) = 1438, g(4000) = 2879,
g(8000) = 5755.

## 7. What this does not do

It does not determine c\* exactly, and it says nothing about whether c\* is irrational. It also
does not touch the two-fork problem #1062 itself, which [KK] settles.

## References

- [D] D. Davis, *Forbidden subgraphs in divisor graphs and an Erdős divisibility problem*,
  arXiv:2604.17613v1 (2026), Remark 5.
- [KK] L. Kruer and J. Kohlmeyer, *An exact formula for fork-free sets of integers and the
  irrationality of their density*, hexagon:2611.00774v1 (2026).
- R. K. Guy, *Unsolved Problems in Number Theory*, 3rd ed., Springer 2004, Problem B24
  (as cited by [D]; not re-checked here).

*Tools:* Claude (Anthropic), in Claude Code, found the method and the proofs, wrote and ran all
the code, and drafted this text. The human submitter has not checked the mathematics.
