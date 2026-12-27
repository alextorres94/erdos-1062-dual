import sys, time
from ortools.sat.python import cp_model
def g(n):
    m=cp_model.CpModel(); x=[None]+[m.NewBoolVar('') for _ in range(n)]
    divs=[[] for _ in range(n+1)]
    for d in range(1,n+1):
        for k in range(2*d,n+1,d): divs[k].append(d)
    for k in range(1,n+1):
        if len(divs[k])>=2: m.Add(sum(x[d] for d in divs[k])<=1).OnlyEnforceIf(x[k])
    m.Maximize(sum(x[1:])); sv=cp_model.CpSolver(); sv.parameters.num_workers=4; sv.parameters.max_time_in_seconds=900
    st=sv.Solve(m); A=[k for k in range(1,n+1) if sv.Value(x[k])]
    for k in A: assert sum(1 for d in divs[k] if d in set(A))<=1
    return int(sv.ObjectiveValue()), int(sv.BestObjectiveBound()), st==cp_model.OPTIMAL
for n in map(int,sys.argv[1:]):
    t=time.time(); v,b,opt=g(n); print(n,v,b,opt,'ratio %.5f'%(v/n),'13n/18=%.1f'%(13*n/18),'%.0fs'%(time.time()-t),flush=True)
