"""Rigorous LB via explicit construction: A = union over u (coprime to P) of u*T_u, T_u an optimal in-fork-free
subset of P-smooth numbers in (n/(r u), n/u], r = smallest prime not in P. Elements of different classes lie in
(n/r, n] so cannot divide one another (ratio would be >= r). c* >= phi * int_1^Ymax B(y)/y^2 dy."""
import sys, time, json
from fractions import Fraction as Fr
from grid import smooth, check
from grid2 import best
P=[int(p) for p in sys.argv[1].split(',')]; r=int(sys.argv[2]); Ymax=int(float(sys.argv[3]))
s=smooth(P,r*Ymax)
ev=sorted(set([Fr(x) for x in s if x<=Ymax]+[Fr(r*x) for x in s if r*x<=Ymax]+[Fr(Ymax)]))
phi=Fr(1)
for p in P: phi*=Fr(p-1,p)
cache={}; I=Fr(0); t0=time.time()
for e,nx in zip(ev,ev[1:]):
    S=tuple(x for x in s if Fr(x)*r>e and x<=e)
    if S not in cache:
        v,w=best(list(S),'in') if S else (0,[])
        assert check(w,'in') and len(w)==v; cache[S]=v
    I+=cache[S]*(1/e-1/nx)
LB=phi*I
print(P,'r',r,'Ymax %g'%Ymax,'LB=%.8f'%float(LB),'bands',len(cache),'%.0fs'%(time.time()-t0),flush=True)
json.dump({'P':P,'r':r,'Ymax':Ymax,'LB':[LB.numerator,LB.denominator]},open(f'lb_{"-".join(map(str,P))}_{Ymax}.json','w'))
