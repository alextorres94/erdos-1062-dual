"""Rigorous lower bound for the in-fork density with P = {2,3,5,7} (exact rational arithmetic).
Construction: for n and each u <= n coprime to 210, put Y = n/u and choose a set T_u of 7-smooth numbers in
(Y/11, Y] with no element a multiple of two others; A = union of u*T_u. All elements lie in (n/11, n]; a
divisibility u's' | us with u' != u forces u' | u, hence a ratio >= 11: impossible. So A is admissible and
c* >= phi7 * int_1^inf |T(y)| y^-2 dy,  phi7 = 8/35.
T(y): for y <= Y7, the best set found by CP-SAT among 7-smooth numbers in (y/11, y] (checked admissible);
for y > Y7, the layered set  U_v 7^v * W(y/7^v),  W(z) = best 5-smooth set in (z/7, z] for z <= Y5 (checked),
empty for z > Y5. Layers lie in (y/7, y]; 7^v x | 7^w x' (v < w) would need ratio >= 7: so the union is admissible.
  int_Y7^inf |T|/y^2 = sum_v 7^-v int_{max(1, Y7/7^v)}^{Y5} |W(z)|/z^2 dz.
usage: lb2357.py Y7 Y5"""
import os, sys, time, json, hashlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from grid import smooth, check
from grid2 import best
Y7=int(float(sys.argv[1])); Y5=int(float(sys.argv[2])); t0=time.time(); H=hashlib.sha256()
def step(P, r, Ymax):
    """exact step function y -> size of the best P-smooth set in (y/r, y], on [1, Ymax]: list of (start, size)."""
    s=smooth(P, r*Ymax)
    ev=sorted(set([Fr(x) for x in s if x<=Ymax]+[Fr(r*x) for x in s if r*x<=Ymax]+[Fr(Ymax)]))
    cache={}; out=[]
    for e in ev[:-1]:
        S=tuple(x for x in s if r*x>e and x<=e)
        if S not in cache:
            v,w=best(list(S),'in') if S else (0,[]); assert check(w,'in') and len(w)==v and set(w)<=set(S)
            cache[S]=v; H.update(repr((P,S[:1],S[-1:],len(S),sorted(w))).encode())
        out.append((e,cache[S]))
    return out+[(Fr(Ymax),None)], len(cache)
def integral(st, a, b):
    """int_a^b f(z)/z^2 for the step function st (f = 0 outside its range)."""
    a=Fr(a); b=Fr(b); tot=Fr(0)
    for (e,v),(e2,_) in zip(st,st[1:]):
        lo=max(a,e); hi=min(b,e2)
        if hi>lo: tot+=v*(1/lo-1/hi)
    return tot
st7,n7=step([2,3,5,7],11,Y7); print('7-smooth windows to %g: %d distinct  (%.0fs)'%(Y7,n7,time.time()-t0),flush=True)
st5,n5=step([2,3,5],7,Y5);   print('5-smooth windows to %g: %d distinct  (%.0fs)'%(Y5,n5,time.time()-t0),flush=True)
I=integral(st7,1,Y7); v=0
while Fr(Y7,7**v)>1 or v==0:
    I+=Fr(1,7**v)*integral(st5,max(Fr(1),Fr(Y7,7**v)),Y5); v+=1
I+=Fr(1,7**v)*integral(st5,1,Y5)*Fr(7,6)   # remaining layers v' >= v all start at 1: sum_{v'>=v} 7^-v' = 7^-v * 7/6
LB=Fr(8,35)*I
print('LB = %.12f  (Y7=%g, Y5=%g, %.0fs)  sets-hash %s'%(float(LB),Y7,Y5,time.time()-t0,H.hexdigest()[:16]))
json.dump({'Y7':Y7,'Y5':Y5,'LB':[LB.numerator,LB.denominator],'hash':H.hexdigest()},open('lb2357_%d_%d.json'%(Y7,Y5),'w'))
