# The dual of Erdős #1062: no element is a multiple of two others

**Result.** Let g(n) be the largest size of a set A ⊆ {1,…,n} in which no element is a multiple of
two other elements of A. Then

    0.7195578030 ≤ liminf g(n)/n ≤ limsup g(n)/n ≤ 0.7195578162,

and, with no computer at all, g(n) ≤ 13n/18 + F(n) for every n (F(n) = O(log n) below).
The best previous bounds were 0.7195 ≤ c* ≤ 0.788 (Davis [D], Remark 5).

**Version 2 (28 Dec 2026).** Version 1 gave 0.7195530 ≤ c* ≤ 0.7195579, an interval of width
4.8·10⁻⁶. This version narrows it to width 1.3·10⁻⁸, 371 times narrower. What is new:
- **Lower bound (§5).** It uses the explicit construction with P = {2,3,5,7}, checked set by set. The
  gain comes from the window: an element now leaves only at y = 11x, not at y = 7x. This step
  relies on no solver's optimality claim.
- **Upper bound (§4.2).** It uses exact values of G(s) up to Y₀ = 10⁷. These come from a
  reformulation (Lemma 3) under which CP-SAT proves optimality in seconds; before, it did not finish.
  Every value below the bound already proven in version 1 is certified by a smaller subproblem
  (Lemma 4), which two different encodings solve to the same optimum.
- **No solver above 19440 (added 30 Dec 2026, after review).** Lemma 5 in §4.2, an argument from
  the referee of row j1s4l5, bounds those subproblems by hand. With it, the upper bound 0.7195578162
  follows from the same 210 values G(s), s ≤ 19440, that version 1 used, each confirmed by two
  solvers. No solver's optimality proof above 19440 is needed.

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

### 4.2 Exact G(s) beyond 10⁵, and the upper bound c\* ≤ 0.7195578162 (a + d)

**Lemma 3 (a).** Let A be a finite set of positive integers. A has no element that is a multiple of
two others if and only if A = M ∪ N, where:
- M and N are disjoint antichains for divisibility;
- no element of A is below an element of M;
- each element of N has exactly one element of A below it, and that element is in M.

*Proof.* (⇒) Let M be the set of elements with nothing of A below them, and N the rest. Each n ∈ N has
exactly one d ∈ A below it. If something e ∈ A were below d, then e and d would both be below n.
So d ∈ M. If n₁ | n₂ with both in N, then n₂ would have n₁ and the element below n₁ below it.
(⇐) Every element has at most one element of A below it. ∎

This gives a CP-SAT model with two Booleans per number:
- M_i → no M_j and no N_j below i;
- N_i → no N_j below i, and exactly one M_j below i.

`code/mn.py` implements it. It reproduces all 313 version 1 values for s ≤ 10⁵ exactly
(`code/run_mn.py 1e5`). It proves G(984150) = 112 in 5 s; CP-SAT on the version 1 encoding had not
finished after 25 minutes. We computed G(s) for all 5-smooth s ≤ 2.88·10⁷
(`data/g5_mn.txt`, each line with its optimal set, re-checked directly). Each step is 0 or 1.

Above 10⁵ the bound G(y) ≤ G(y/5) + F(y) of §4 is not always sharp. For example G(1012500) = 112,
while the bound gives 113. That is the slack the new upper bound removes.

**Lemma 4 (a).** For k ≥ 1 let H_k(y) be the largest admissible set among the 5-smooth m ≤ y with
v₅(m) < k. Then G(y) ≤ G(y/5^k) + H_k(y).

*Proof.* The elements of A with v₅ ≥ k form 5^k·A′ with A′ admissible among the 5-smooth numbers
≤ y/5^k. The rest are admissible among those with v₅ < k. ∎

**Certification.** For every 5-smooth z ≤ Y₀ we need G(z) ≤ (the value used). By monotonicity it is
enough to check this at the last point of each plateau of G. `code/certify_ub.py` checks it as
follows:
- **Where the value equals F(z) + C(z/5):** the version 1 Lemma already proves it.
- **Elsewhere:** it finds a k with C(z/5^k) + H_k(z) equal to the value, where C is the certified
  bound computed recursively. The H_k instances have about 255 numbers instead of about 500, and
  each is solved twice: CP-SAT on the M/N model and CP-SAT on the version 1 encoding.

For Y₀ = 10⁷, exactly 4 plateau ends needed more than the version 1 Lemma: z = 1012500, 1036800,
3110400 and 3149280. Each was certified with k = 2, using H_2 at those points and at 944784, which
enters through C(4723920). The instances have 253 to 299 numbers. Both encodings agree on every
one: H_2 = 43, 43, 43, 47, 47. That took 50 to 1670 s each with the version 1 encoding, and a few
seconds with the M/N model (`data/certify_ub_10000000.log`). At every other point the value used
equals F(z) + C(z/5), so it is proven as in version 1.

The bound (2) with these values gives **c\* ≤ 0.7195578162** (`data/ub_certified.json`).

**No solver above 19440.** The referee of row j1s4l5 pointed out that the H₂ subproblems need no
solver. The argument rests on the equality case of the {2,3} lemma.

**Lemma 5 (a).** Let A be an admissible subset of the {2,3}-grid up to y with |A| = F(y), and
suppose a₀ = ⌊log₂ y⌋ is odd. Then:
- (i) every row R_b, b ≤ b₀, meets A;
- (ii) A contains 3^{b\*} and 2·3^{b\*} for some b\*, so 2·3^{b\*} ≤ y.

*Proof.* In the proof of the {2,3} lemma, |A| is the number of rows meeting A (at most b₀ + 1)
plus the number of double rows (at most ⌊(a₀ + 1)/2⌋). Equality forces both maxima, which gives
(i). The intervals [a, a′] of the double rows are pairwise disjoint subsets of {0, …, a₀}, each
with at least two integers. There are (a₀ + 1)/2 of them, so they split {0, …, a₀} into the pairs
{2i, 2i + 1}. The pair {0, 1} belongs to a double row b\*, whose elements are 3^{b\*} and
2·3^{b\*}. ∎

**Corollary.** Let z ≥ 5 be such that ⌊log₂ z⌋ and ⌊log₂(z/5)⌋ are odd, and put
c₀ = ⌊log₃(z/5)⌋. If 2·3^{c₀} > z/5 and 2·3^{c₀+1} > z, then H₂(z) ≤ F(z) + F(z/5) − 1.

*Proof.* In an H₂ set A, the elements with v₅ = 0 form an admissible subset of the grid up to z.
Those with v₅ = 1 are 5 times an admissible subset of the grid up to z/5. So |A| ≤ F(z) + F(z/5),
and equality forces both parts to be extremal.
- In the 5-part, row c₀ is the single point 3^{c₀}, because 2·3^{c₀} > z/5. So 5·3^{c₀} ∈ A by
  (i). By (ii), 5·3^{c\*} ∈ A with 2·3^{c\*} ≤ z/5 < 2·3^{c₀}, so c\* < c₀.
- In the other part, (ii) gives 3^{b\*} ∈ A with 2·3^{b\*} ≤ z < 2·3^{c₀+1}, so b\* ≤ c₀.

Then 5·3^{c₀} is a multiple of two other elements, 5·3^{c\*} and 3^{b\*}. ∎

With Lemma 4 (k = 2), this gives G(z) ≤ G(z/25) + F(z) + F(z/5) − 1 wherever the conditions hold.
`code/certify_ub_nosolver.py` starts from the 210 version 1 values (s ≤ 19440, two solvers). It then
applies only three rules, with every condition checked in exact arithmetic:
- G(z) ≤ F(z) + G(z/5);
- G(z) ≤ G(z′) + 1, for the preceding 5-smooth z′;
- the bound above.

The rules reproduce the CP-SAT value of G at all 768 five-smooth numbers up to 10⁷. Evaluating (2)
with them gives the same rational number, **c\* ≤ 0.7195578162** (`data/ub_nosolver.json`). The third
rule is needed only at 33 points between 885735 and 3149280, the 4 plateau ends among them. Every
value below 885735, in particular the CP-SAT values between 19440 and 10⁵, follows from the first two
rules alone.

So the upper bound rests on no solver's optimality proof above 19440. Its computational input is
exactly that of version 1.

Checks we tried and could not use (no longer needed, given Lemma 5):
- RC2 MaxSAT, SCIP, HiGHS and kissat did not finish H_2(1012500), nor G(196830), within 10 to 25
  minutes. So, unlike version 1, the new values were checked with one solver and two encodings,
  not with two solvers.
- An LP relaxation with chain cuts was too weak to serve as a certificate: 99.3 against the true 90
  at y = 196830.

*Side remark (d).* Adding the prime 7 does not help the upper bound. For every 7-smooth s ≤ 43008 we
checked, G_{2,3,5,7}(s) = Σ_v G(s/7^v) exactly, so the decomposition with P = {2,3,5,7} gives the
same integral.

## 5. Lower bound by an explicit construction: c\* ≥ 0.7195578030 (a + d)

**Version 1: P = {2,3,5}.** Here φ = 4/15, and every u coprime to 30 has all its prime factors ≥ 7.
For each such u ≤ n, let T_u be an admissible set of 5-smooth numbers in (Y/7, Y], where Y = n/u,
and put A = ∪_u u·T_u. Every element of A lies in (n/7, n].

If m′ = u′s′ divides m = us with u′ ≠ u, then u′ | u, so m/m′ ≥ 7. That is impossible for two
numbers in (n/7, n]. So all divisibilities inside A stay within one class, and A is admissible.
Hence g(n) ≥ Σ_u |T_u|, and c\* ≥ (4/15) ∫_1^{Y_max} B(y) y⁻² dy, where B(y) is the size of the
chosen set for (y/7, y]. With Y_max = 10⁸ this gave c\* ≥ 0.71955306, and with Y_max = 10¹⁰ it gives
c\* ≥ 0.71955363.

**Where version 1 lost.** Between two 5-smooth numbers, G is constant. The window (y/7, y], however,
loses its element x as soon as y passes 7x. At the 5-smooth points themselves the window loses
almost nothing: B(s) = G(s) at every one of the 313 points s ≤ 10⁵, and at all but 4 of the 482
points s ≤ 7·10⁵; those 4 cost 3·10⁻⁸ in total.
The drops between those points cost about 4·10⁻⁶.

**Version 2: P = {2,3,5,7}.** Here φ = 8/35, and the classes are the u coprime to 210, whose prime
factors are ≥ 11. The same argument works with windows (Y/11, Y] of 7-smooth numbers, since now
m/m′ ≥ 11. The set T(y) is:
- for y ≤ Y₇ = 10⁷: the best 7-smooth set in (y/11, y] that CP-SAT found, checked directly;
- for y > Y₇: the layered set ∪_v 7^v·W(y/7^v), where W(z) is the version 1 set for (z/7, z] when
  z ≤ Y₅ = 10¹⁰, and empty when z > Y₅.

The layers lie in (y/7, y], and 7^v x | 7^w x′ with v < w would need a ratio ≥ 7. So the layered set
is admissible. Hence

    c* ≥ (8/35) [ ∫_1^{Y₇} |T(y)| y⁻² dy + Σ_{v≥0} 7^{−v} ∫_{max(1, Y₇/7^v)}^{Y₅} |W(z)| z⁻² dz ],

evaluated in exact rational arithmetic by `code/lb2357.py 1e7 1e10`. There are 3398 distinct 7-smooth
windows and 3656 distinct 5-smooth windows. Every set is checked directly to be admissible, and a
SHA-256 of all of them is printed. The result is

    **c\* ≥ 0.719557803093…**   (`data/lb2357_10000000_10000000000.json`).

This direction needs no proof of optimality from any solver: every set used is checked directly.

## 6. Reproduction

Python 3.13, OR-Tools 9.15, python-sat (RC2).

    python3 code/ub235.py 1e5          # upper bound (2); ~25 min on 4 cores
    python3 code/crosscheck.py data/ub235_100000.json 0 # MaxSAT check (stop after s = 19440: enough for the bound)
    python3 code/lowerP.py 2,3,5 7 1e8 # lower bound (§5); ~2 min
    python3 code/jumps.py in 1e7       # sharpness of the Lemma (optional)
    python3 code/exact.py 1000 4000    # exact g(n) for comparison (optional)

Version 2:

    python3 code/lb2357.py 1e7 1e10    # lower bound, §5 (~35 min on 4 cores)
    python3 code/run_mn.py 1e7         # exact G(s), M/N model, §4.2 (writes g5_mn_10000000.txt)
    python3 code/certify_ub.py Y0      # certificates (Lemma 4, two encodings) and the upper bound, §4.2
    python3 code/certify_ub_nosolver.py 1e7   # the same upper bound with no solver above 19440 (Lemma 5; < 1 s)

Exact values for comparison (d): g(100) = 72, g(1000) = 722, g(2000) = 1438, g(4000) = 2879,
g(8000) = 5755.

## 7. What this does not do

It does not determine c\* exactly; it fixes seven decimals, c\* = 0.7195578…. It says nothing about
whether c\* is irrational. Both bounds rest on computation: the lower bound on sets checked one by
one, the upper bound on the 210 values G(s), s ≤ 19440, of version 1 (§4.2, Lemma 5). It also does
not touch the two-fork problem #1062 itself, which [KK] settles.

## References

- [D] D. Davis, *Forbidden subgraphs in divisor graphs and an Erdős divisibility problem*,
  arXiv:2604.17613v1 (2026), Remark 5.
- [KK] L. Kruer and J. Kohlmeyer, *An exact formula for fork-free sets of integers and the
  irrationality of their density*, hexagon:2611.00774v1 (2026).
- R. K. Guy, *Unsolved Problems in Number Theory*, 3rd ed., Springer 2004, Problem B24
  (as cited by [D]; not re-checked here).

*Tools:* Claude (Anthropic), in Claude Code, found the method and the proofs, wrote and ran all
the code, and drafted this text. The human submitter has not checked the mathematics.
