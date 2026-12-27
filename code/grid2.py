"""Faster rigorous UB with checkpoints, monotonicity G(y)<=G(c_next) and G(y)<=G(c_prev)+#new.
usage: grid2.py MODE P Ymax step  (checkpoint every `step` smooth numbers)"""
import sys, json, time
from fractions import Fraction as F
from ortools.sat.python import cp_model
from grid import smooth, rel, check
def best(S,mode,hint=None):
    R=rel(S,mode); m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in S]
    for i,r in enumerate(R):
        if len(r)>=2: m.Add(sum(x[j] for j in r)<=1).OnlyEnforceIf(x[i])
    m.Maximize(sum(x))
    if hint:
        H=set(hint)
        for i,a in enumerate(S): m.AddHint(x[i], a in H)
    sv=cp_model.CpSolver(); sv.parameters.num_workers=4
    assert sv.Solve(m)==cp_model.OPTIMAL
    w=[S[i] for i in range(len(S)) if sv.Value(x[i])]; assert check(w,mode)
    return int(round(sv.ObjectiveValue())), w
if __name__=='__main__':
    mode=sys.argv[1]; P=[int(p) for p in sys.argv[2].split(',')]; Y=int(float(sys.argv[3])); step=int(sys.argv[4])
    s=smooth(P,Y); K=len(s)-1; t0=time.time()
    cps=list(range(0,K,step))+[K]; Gc={}; w=None
    for c in cps:
        Gc[c],w=best(s[:c+1],mode,w)
        print(c,s[c],Gc[c],'%.0fs'%(time.time()-t0),flush=True)
    ub=[0]*(K+1)
    for a,b in zip(cps,cps[1:]):
        for k in range(a,b+1): ub[k]=min(Gc[b], Gc[a]+(k-a))
    phi=F(1)
    for p in P: phi*=F(p-1,p)
    head=sum(F(ub[k])*(F(1,s[k])-F(1,s[k+1])) for k in range(K))
    tail=F(Gc[K],s[K])+(1/phi-sum(F(1,x) for x in s))
    UB=phi*(head+tail)
    json.dump({'mode':mode,'P':P,'Y':Y,'checkpoints':{str(s[c]):Gc[c] for c in cps},'witness_last':w,'UB':[UB.numerator,UB.denominator]},open(f'res2_{mode}_{"-".join(map(str,P))}_{Y}.json','w'))
    print('RESULT',mode,P,'Y=%g'%Y,'N=',len(s),'UB=%.7f'%float(UB),'tailmass=%.2e'%float(phi*(1/phi-sum(F(1,x) for x in s))),'time %.0fs'%(time.time()-t0))
