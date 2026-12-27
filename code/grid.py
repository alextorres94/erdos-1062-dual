"""Rigorous upper bound for the in-fork density c* via the P-smooth decomposition.
usage: python3 grid.py MODE P Ymax   (MODE in {in,fork})"""
import sys, json, time
from fractions import Fraction as F
from ortools.sat.python import cp_model

def smooth(P,Y):
    s=[1]
    for p in P:
        t=[]
        for x in s:
            while x<=Y: t.append(x); x*=p
        s=t
    return sorted(s)

def rel(S, mode):
    idx={a:i for i,a in enumerate(S)}
    R=[]
    for i,a in enumerate(S):
        if mode=='in': R.append([idx[b] for b in S[:i] if a%b==0])
        else:          R.append([idx[b] for b in S[i+1:] if b%a==0])
    return R

def best(S, mode, lb):
    """max admissible subset of S; returns (value, witness). lb: known feasible value."""
    R=rel(S,mode); m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in S]
    for i,r in enumerate(R):
        if len(r)>=2: m.Add(sum(x[j] for j in r)<=1).OnlyEnforceIf(x[i])
    m.Maximize(sum(x))
    sv=cp_model.CpSolver(); sv.parameters.num_workers=4
    st=sv.Solve(m); assert st==cp_model.OPTIMAL
    v=int(round(sv.ObjectiveValue())); w=[S[i] for i in range(len(S)) if sv.Value(x[i])]
    return v,w

def check(w, mode):
    W=set(w)
    for a in w:
        c = sum(1 for b in w if b!=a and (a%b==0 if mode=='in' else b%a==0))
        if c>=2: return False
    return True

if __name__=='__main__':
    mode=sys.argv[1]; P=[int(p) for p in sys.argv[2].split(',')]; Y=int(float(sys.argv[3]))
    s=smooth(P,Y); G=[]; W=[]; t0=time.time(); g=0
    for k in range(len(s)):
        v,w=best(s[:k+1],mode,g); assert check(w,mode) and len(w)==v and g<=v<=g+1
        g=v; G.append(v); W.append(w)
    phi=F(1)
    for p in P: phi*=F(p-1,p)
    total=F(1)/phi            # sum over all P-smooth s of 1/s
    K=len(s)-1
    head=sum(F(G[k])*(F(1,s[k])-F(1,s[k+1])) for k in range(K))
    inv=sum(F(1,x) for x in s)
    tail=F(G[K],s[K]) + (total-inv)   # G(y)<=G[K]+#(smooth in (s_K,y]) for y>=s_K, summed by parts
    UB=phi*(head+tail)
    json.dump({'mode':mode,'P':P,'Y':Y,'s':s,'G':G,'witness_last':W[-1],'UB_num':UB.numerator,'UB_den':UB.denominator},open(f'res_{mode}_{"-".join(map(str,P))}_{Y}.json','w'))
    print(mode,P,'Y=%g'%Y,'N=',len(s),'G_last=',G[-1],'UB=%.7f'%float(UB),'tail=%.2e'%float(phi*tail-phi*F(G[K],s[K])*0),'time %.0fs'%(time.time()-t0))
