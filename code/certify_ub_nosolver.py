"""Upper bound (2) of WRITEUP §4 with no solver above 19440.
Values C(z) >= G(z) for every 5-smooth z <= Y0, built in increasing order from the 210 version 1 values
(s <= 19440, CP-SAT + RC2, data/ub235_19440_doublechecked.json) by three proven rules:
  (R1) G(z) <= F(z) + G(z/5)                                   (WRITEUP §4)
  (R2) G(z) <= G(z_prev) + 1, z_prev the previous 5-smooth number (drop z itself)
  (R3) G(z) <= G(z/25) + F(z) + F(z/5) - 1  where Lemma 5 applies (WRITEUP §4.2: Lemma 4 with k = 2,
       and H_2(z) <= F(z) + F(z/5) - 1 by the equality case of the {2,3} lemma).
Then (2) is evaluated exactly with C in place of G, and C is compared with the CP-SAT values.
usage: python3 code/certify_ub_nosolver.py 1e7"""
import os, sys, json, bisect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from grid import smooth
from ub235 import F, intG, intF

def a0(y):  # largest a with 2^a <= y
    a = 0
    while 2 ** (a + 1) <= y: a += 1
    return a
def b0(y):  # largest b with 3^b <= y
    b = 0
    while 3 ** (b + 1) <= y: b += 1
    return b

def lemma5(z):
    """Conditions of Lemma 5 for H_2(z) <= F(z) + F(z/5) - 1 (all checked exactly)."""
    y1 = Fr(z, 5)
    if y1 < 1: return False
    c0 = b0(y1)
    return (a0(z) % 2 == 1 and a0(y1) % 2 == 1      # both grids: a0 odd, so the equality case is rigid
            and 2 * 3 ** c0 > y1                     # top row of the 5-layer is the single point 5*3^c0
            and 2 * 3 ** (c0 + 1) > z)               # every double row b of the 1-layer has b <= c0

Y0 = int(float(sys.argv[1]))
s = smooth([2, 3, 5], Y0)
base = json.load(open('data/ub235_19440_doublechecked.json'))
B = dict(zip(base['s'], base['G'])); assert len(B) == 210 and max(B) == 19440
C = {}
def Cat(x):
    if x < 1: return 0
    return C[s[bisect.bisect_right(s, x) - 1]]
used3 = []
for i, z in enumerate(s):
    if z <= 19440: C[z] = B[z]; continue
    r1 = F(z) + Cat(Fr(z, 5)); r2 = C[s[i - 1]] + 1
    c = min(r1, r2)
    if lemma5(z):
        r3 = Cat(Fr(z, 25)) + F(z) + F(Fr(z, 5)) - 1
        if r3 < c: used3.append(z)
        c = min(c, r3)
    C[z] = c
G = {}
for l in open('data/g5_mn.txt'):
    a = l.split(); G[int(a[0])] = int(a[1])
for x, g in B.items(): G[x] = g
diff = [z for z in s if C[z] != G[z]]
assert all(C[z] >= G[z] for z in s)
Cv = [C[z] for z in s]
UB = Fr(4, 15) * (intG(s, Cv, 1, Y0) + intG(s, Cv, Fr(Y0, 5), Y0) / 4 + Fr(5, 4) * intF(Y0))
old = json.load(open('data/ub_certified.json')); old = Fr(*old['UB'])
print('5-smooth points <= Y0:', len(s))
print('rule R3 (Lemma 5) strictly needed at:', used3)
print('points where C differs from the CP-SAT value G:', len(diff), diff[:20])
print('UB = %.12f   same as the solver-certified bound: %s' % (float(UB), UB == old))
json.dump({'Y0': Y0, 'UB': [UB.numerator, UB.denominator], 'R3_points': used3,
           'C_equals_G_everywhere': not diff}, open('data/ub_nosolver.json', 'w'))
