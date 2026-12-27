"""Rigorous UB for the in-fork density c* using P={2,3,5}.
  g(n) <= sum_{(u,30)=1} G(n/u),  G(y) = max in-fork-free subset of 5-smooth numbers <= y.
  Proven:  G(y) <= G(y/5) + F(y)   (split off the 5-adic valuation-0 slice, a {2,3}-grid; Lemma -> F)
  Hence for y>Y0, with j minimal s.t. y/5^j<=Y0: G(y) <= G(y/5^j) + sum_{c<j} F(y/5^c).
  c* <= (4/15)[ int_1^Y0 G/z^2 + (1/4) int_{Y0/5}^{Y0} G/z^2 + (5/4) int_{Y0}^inf F/z^2 ].
  G(s_k) for 5-smooth s_k<=Y0 by CP-SAT (exact, every k) — the only computational input."""
import sys, time, json
from fractions import Fraction as Fr
from grid import smooth, check
from grid2 import best
def F(Y):
    if Y<1: return 0
    a=0
    while 2**(a+1)<=Y: a+=1
    b=0
    while 3**(b+1)<=Y: b+=1
    return 1+(a+1)//2+b
T_JUMPS=lambda lim:[t for t in [1]+[2**a for a in range(1,300,2)]+[3**b for b in range(1,200)] if t<=lim]
def intF(a,b=None):
    """exact int_a^b F(z)/z^2 dz (b=None: infinity). F jumps by 1 at each t in T."""
    a=Fr(a)
    if b is None: return Fr(F(a))/a + (Fr(13,6)-sum(Fr(1,t) for t in T_JUMPS(a)))
    b=Fr(b); return Fr(F(a))*(1/a-1/b)+sum(1/Fr(t)-1/b for t in T_JUMPS(b) if t>a)
def intG(s,G,a,b):
    """exact int_a^b G(z)/z^2, G step function: G(z)=G[k] for s_k<=z<s_{k+1}; a>=1."""
    a=Fr(a); b=Fr(b); tot=Fr(0)
    for k in range(len(s)):
        lo=max(a,Fr(s[k])); hi=min(b,Fr(s[k+1]) if k+1<len(s) else b)
        if hi>lo: tot+=G[k]*(1/lo-1/hi)
    return tot
if __name__=='__main__':
    Y0=int(float(sys.argv[1])); s=smooth([2,3,5],Y0); t0=time.time(); G=[]; w=None
    for k in range(len(s)):
        v,w=best(s[:k+1],'in',w); assert check(w,'in') and len(w)==v
        assert (not G) or G[-1]<=v<=G[-1]+1
        G.append(v)
    assert G[-1]<=sum(F(Fr(s[-1],5**c)) for c in range(40))
    I1=intG(s,G,1,Y0); I2=intG(s,G,Fr(Y0,5),Y0); I3=intF(Y0)
    UB=Fr(4,15)*(I1+I2/4+Fr(5,4)*I3)
    json.dump({'Y0':Y0,'s':s,'G':G,'UB':[UB.numerator,UB.denominator]},open(f'ub235_{Y0}.json','w'))
    print('Y0=%g N=%d UB=%.8f  (13/18=%.8f)  %.0fs'%(Y0,len(s),float(UB),13/18,time.time()-t0),flush=True)
