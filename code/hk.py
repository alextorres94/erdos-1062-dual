"""H_k(y) = max admissible subset of {5-smooth m <= y : v_5(m) < k}.  G(y) <= G(y/5^k) + H_k(y)."""
import os, sys, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from grid import smooth, check
from mn import solve
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ub235 import F
def v5(m):
    c=0
    while m%5==0: m//=5; c+=1
    return c
def Hset(y,k): return [m for m in smooth([2,3,5],y) if v5(m)<k]
if __name__=='__main__':
    y=int(sys.argv[1])
    for k in map(int,sys.argv[2:]):
        S=Hset(y,k); t=time.time(); st,v,bd,w=solve(S,tl=1800)
        print('y=%d k=%d n=%d H=%d (%s)  sum F(y/5^c),c<k = %d   %.0fs'%(y,k,len(S),v,st,sum(F(y/5**c) for c in range(k)),time.time()-t),flush=True)
