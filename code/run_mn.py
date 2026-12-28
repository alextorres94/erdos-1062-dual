"""Exact G5(s_k) for every 5-smooth s_k <= Y with the M/N model; checks G steps in {0,1}."""
import os, sys, time, json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from grid import smooth, check
from mn import solve
Y=int(float(sys.argv[1])); start=int(float(sys.argv[2])) if len(sys.argv)>2 else 1
s=smooth([2,3,5],Y); out=open(f'g5_mn_{Y}.txt','a'); w=None; prev=None; t0=time.time()
for k,y in enumerate(s):
    if y<start: continue
    st,v,bd,w=solve(s[:k+1],tl=3600,hint=w)
    assert st=='OPTIMAL' and v==bd and len(w)==v and check(w,'in')
    assert prev is None or prev<=v<=prev+1; prev=v
    out.write('%d %d %s\n'%(y,v,' '.join(map(str,w)))); out.flush()
    if k%25==0: print(y,v,'%.0fs'%(time.time()-t0),flush=True)
print('done',len(s),'%.0fs'%(time.time()-t0))
