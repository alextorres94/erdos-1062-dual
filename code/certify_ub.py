"""Certified upper bounds C(z) >= G5(z) for 5-smooth z <= Y0, and the upper bound (2) with G replaced by the
CP-SAT values G(z), after checking C(z) = G(z) at every z <= Y0 that needs it.
 C(z) = double-checked value             for z <= 1e5 (data/ub235_100000.json, CP-SAT + RC2, WRITEUP §4)
 C(z) = min( F(z) + C(z/5),  min_k C(z/5^k) + H_k(z) )   for z > 1e5,
 where H_k(z) (max admissible set among 5-smooth m <= z with v_5(m) < k) is computed with CP-SAT on the M/N
 model AND with CP-SAT on the original encoding, and used only when both agree.
 G(z) >= C(z) is NOT needed; we need G(z) <= C(z)... precisely: the bound uses G only where G(z) = C(z)
 (and G(z) <= G(z') for z <= z' fills the rest by monotonicity)."""
import os, sys, json, bisect, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from grid import smooth, check
from grid2 import best as best_orig
from mn import solve
from hk import Hset
from ub235 import F, intG, intF
Y0=int(float(sys.argv[1]))
d=json.load(open('data/ub235_100000.json')); s5,G5v=d['s'],d['G']
G={}
for f in ['data/g5_mn.txt']:
    for l in open(f): a=l.split(); G[int(a[0])]=int(a[1])
for x,g in zip(s5,G5v): G[x]=g
s=smooth([2,3,5],Y0); assert all(x in G for x in s)
log=open('data/certify_ub_%d.log'%Y0,'w')
def out(*a):
    print(*a,flush=True); log.write(' '.join(map(str,a))+'\n'); log.flush()
memoH={}
def H(z,k):
    if (z,k) not in memoH:
        S=Hset(z,k); st,v,bd,w=solve(S,tl=3600); assert st=='OPTIMAL' and len(w)==v and check(w,'in')
        t=time.time(); v2,w2=best_orig(S,'in'); assert check(w2,'in')
        out('  H_%d(%d) n=%d  M/N=%d  orig=%d  %s (%.0fs)'%(k,z,len(S),v,v2,'AGREE' if v==v2 else 'DISAGREE',time.time()-t))
        memoH[(z,k)]=v if v==v2 else None
    return memoH[(z,k)]
def Gat(z):  # value of the step function G at real z >= 1
    return G[s_all[bisect.bisect_right(s_all,z)-1]]
s_all=sorted(G)
memoC={}
def C(z):
    """certified upper bound for G5 at real z (G5 is a step function; evaluate at the largest 5-smooth <= z)."""
    if z<1: return 0
    z=s_all[bisect.bisect_right(s_all,z)-1]
    if z<=100000: return G[z]
    if z in memoC: return memoC[z]
    c=F(z)+C(z/5)
    k=2
    while c>G[z] and k<=4:
        h=H(z,k)
        if h is not None: c=min(c,C(z/5**k)+h)
        k+=1
    memoC[z]=c; return c
t0=time.time(); need=0
# monotone filling: an upper bound for G(s_i) is min over j >= i of C(s_j); we use G(s_i) and certify by
# checking that for every i some j >= i with G(s_j) = G(s_i) has C(s_j) = G(s_j).
ok=[False]*len(s)
for i in range(len(s)-1,-1,-1):
    z=s[i]
    if i+1<len(s) and ok[i+1] and G[s[i+1]]==G[z]: ok[i]=True; continue
    if z<=100000 or F(z)+C(z/5)==G[z]: ok[i]=True; continue
    need+=1; out('point',z,'G',G[z],'F+C(z/5)',F(z)+C(z/5)); ok[i]=(C(z)==G[z]); out('  certified' if ok[i] else '  NOT CERTIFIED')
assert all(ok), 'some value not certified'
Gv=[G[x] for x in s]
UB=Fr(4,15)*(intG(s,Gv,1,Y0)+intG(s,Gv,Fr(Y0,5),Y0)/4+Fr(5,4)*intF(Y0))
out('Y0=%d points needing a certificate: %d  UB=%.12f  (%.0fs)'%(Y0,need,float(UB),time.time()-t0))
json.dump({'Y0':Y0,'UB':[UB.numerator,UB.denominator]},open('data/ub_certified.json','w'))
