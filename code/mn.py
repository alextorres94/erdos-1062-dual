"""Exact G_P(y) via the M/N formulation: A admissible <=> A = M u N, M = minimal elements (antichain),
N = elements with exactly one element of A below them (antichain), each n in N above exactly one m in M."""
import os, sys, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from grid import smooth, check
from ortools.sat.python import cp_model
def solve(S, tl=600, workers=3, hint=None):
    idx={a:i for i,a in enumerate(S)}; n=len(S)
    below=[[idx[b] for b in S[:i] if S[i]%b==0] for i in range(n)]
    md=cp_model.CpModel(); M=[md.NewBoolVar('') for _ in S]; N=[md.NewBoolVar('') for _ in S]
    for i in range(n):
        md.AddBoolOr([M[i].Not(),N[i].Not()])
        for j in below[i]:
            md.AddBoolOr([M[i].Not(),M[j].Not()]); md.AddBoolOr([M[i].Not(),N[j].Not()])
            md.AddBoolOr([N[i].Not(),N[j].Not()])
        if below[i]: md.Add(sum(M[j] for j in below[i])==1).OnlyEnforceIf(N[i])
        else: md.Add(N[i]==0)
    md.Maximize(sum(M)+sum(N))
    if hint:
        H=set(hint)
        for i,a in enumerate(S):
            inA=a in H; isN=inA and any(S[j] in H for j in below[i])
            md.AddHint(M[i], inA and not isN); md.AddHint(N[i], isN)
    sv=cp_model.CpSolver(); sv.parameters.num_workers=workers; sv.parameters.max_time_in_seconds=tl
    st=sv.Solve(md)
    w=[S[i] for i in range(n) if sv.Value(M[i]) or sv.Value(N[i])]; assert check(w,'in')
    return sv.StatusName(st), int(sv.ObjectiveValue()), int(sv.BestObjectiveBound()), w
if __name__=='__main__':
    for y in map(int,sys.argv[1:]):
        t=time.time(); st,v,bd,w=solve(smooth([2,3,5],y))
        print('y=%d status %s value %d bound %d  %.0fs'%(y,st,v,bd,time.time()-t),flush=True)
