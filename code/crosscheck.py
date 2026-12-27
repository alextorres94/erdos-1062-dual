"""Independent check of the G values used by the upper bound, with PySAT RC2 MaxSAT
(clause encoding, no CP-SAT). Because G is nondecreasing, it suffices to confirm G at the last
index before each increment and at the final index: those values bound every other entry from above.
usage: crosscheck.py data.json [all|START]   ('all' checks every prefix; START: only indices with s > START)"""
import sys, json, itertools, time
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
d=json.load(open(sys.argv[1])); s,G=d['s'],d['G']
if len(sys.argv)>2 and sys.argv[2]=='all': idx=range(len(s))
else:
    start=int(sys.argv[2]) if len(sys.argv)>2 else 0
    idx=[k for k in range(len(s)) if (k==len(s)-1 or G[k+1]>G[k]) and s[k]>start]
bad=0; t0=time.time()
for k in idx:
    S=s[:k+1]; id={a:i+1 for i,a in enumerate(S)}; w=WCNF()
    for a in S:
        D=[b for b in S if b<a and a%b==0]
        for b,c in itertools.combinations(D,2): w.append([-id[a],-id[b],-id[c]])
        w.append([id[a]],weight=1)
    with RC2(w) as r: m=r.compute(); v=len(S)-r.cost
    A={S[x-1] for x in m if x>0}
    assert all(sum(1 for b in A if b<a and a%b==0)<=1 for a in A)
    ok = v==G[k]; bad+= not ok
    print(S[-1],'RC2',v,'CP-SAT',G[k],'OK' if ok else 'MISMATCH','%.0fs'%(time.time()-t0),flush=True)
print('checked',len(idx),'indices up to',s[-1],'mismatches',bad)
