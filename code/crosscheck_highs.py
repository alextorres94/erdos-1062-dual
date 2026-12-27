"""Independent check of G(s) with the HiGHS MIP solver (big-M formulation, different from CP-SAT and RC2).
usage: crosscheck_highs.py data.json S"""
import sys, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
d=json.load(open(sys.argv[1])); s,G=d['s'],d['G']; S0=int(sys.argv[2]); k=s.index(S0); t0=time.time()
S=s[:k+1]; n=len(S); rows=[]
for i,a in enumerate(S):
    D=[j for j,b in enumerate(S[:i]) if a%b==0]
    if len(D)>=2: rows.append((i,D))
A=lil_matrix((len(rows),n)); ub=[]
for r,(i,D) in enumerate(rows):
    for j in D: A[r,j]=1
    M=len(D)-1; A[r,i]=M; ub.append(1+M)      # sum_{b|a} x_b + M x_a <= 1+M
res=milp(c=-np.ones(n),constraints=LinearConstraint(A.tocsr(),-np.inf,np.array(ub)),integrality=np.ones(n),bounds=Bounds(0,1),options={'mip_rel_gap':0})
assert res.success, res.message
x=np.round(res.x).astype(int); Aset={S[i] for i in range(n) if x[i]}
assert all(sum(1 for b in Aset if b<a and a%b==0)<=1 for a in Aset)
v=int(round(-res.fun)); print(S0,'HiGHS',v,'CP-SAT',G[k],'OK' if v==G[k] else 'MISMATCH','%.0fs'%(time.time()-t0),flush=True)
