"""Verify G(Y)=1+ceil(floor(log2 Y)/2)+floor(log3 Y) on all 3-smooth Y<=Ymax using monotonicity:
solve only at each conjectured jump t and at the smooth number just before it."""
import sys, time, json
from grid import smooth
from grid2 import best
def formula(Y):
    a=Y.bit_length()-1; b=0; t=3
    while t<=Y: b+=1; t*=3
    return 1+(a+1)//2+b
mode=sys.argv[1]; Ymax=int(float(sys.argv[2]))
s=smooth([2,3],Ymax); idx={x:i for i,x in enumerate(s)}
jumps=sorted(set([2**a for a in range(1,200,2) if 2**a<=Ymax]+[3**b for b in range(1,200) if 3**b<=Ymax]))
pts=sorted(set([idx[t]-1 for t in jumps]+[idx[t] for t in jumps]+[len(s)-1]))
t0=time.time(); w=None; log={}
for i in pts:
    v,w=best(s[:i+1],mode,w); f=formula(s[i]); log[s[i]]=v
    print(s[i],v,f,'OK' if v==f else 'MISMATCH','%.0fs'%(time.time()-t0),flush=True)
    assert v==f
json.dump(log,open(f'jumps_{mode}_{Ymax}.json','w')); print('ALL OK up to',Ymax,'N=',len(s))
