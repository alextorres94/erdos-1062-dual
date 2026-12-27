"""Check one value G(s) of the upper-bound data with RC2 MaxSAT (same encoding as crosscheck.py).
usage: crosscheck_one.py data.json S   -> prints 'S RC2 v CP-SAT G OK|MISMATCH seconds'"""
import sys, json, itertools, time
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
d=json.load(open(sys.argv[1])); s,G=d['s'],d['G']; S0=int(sys.argv[2]); k=s.index(S0); t0=time.time()
S=s[:k+1]; id={a:i+1 for i,a in enumerate(S)}; w=WCNF()
for a in S:
    D=[b for b in S if b<a and a%b==0]
    for b,c in itertools.combinations(D,2): w.append([-id[a],-id[b],-id[c]])
    w.append([id[a]],weight=1)
with RC2(w) as r: m=r.compute(); v=len(S)-r.cost
A={S[x-1] for x in m if x>0}
assert all(sum(1 for b in A if b<a and a%b==0)<=1 for a in A)
print(S0,'RC2',v,'CP-SAT',G[k],'OK' if v==G[k] else 'MISMATCH','%.0fs'%(time.time()-t0),flush=True)
