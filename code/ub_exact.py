"""c* <= (4/15)[ int_1^Y0 G/z^2 + 1/4 int_{Y0/5}^Y0 G/z^2 + 5/4 int_Y0^inf F/z^2 ]  (WRITEUP eq. (2)),
with G = G5 exact at every 5-smooth s <= Y0, read from g5_mn_*.txt files (Y0 = largest s present)."""
import os, sys, json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from ub235 import intG, intF
from grid import smooth
G={}
for f in sys.argv[1:]:
    for l in open(f):
        a=l.split(); G[int(a[0])]=int(a[1])
s=smooth([2,3,5],max(G)); assert all(x in G for x in s), 'gap in data'
Gv=[G[x] for x in s]; Y0=s[-1]
UB=Fr(4,15)*(intG(s,Gv,1,Y0)+intG(s,Gv,Fr(Y0,5),Y0)/4+Fr(5,4)*intF(Y0))
print('Y0=%d (%d values)  UB=%.12f'%(Y0,len(s),float(UB)))
json.dump({'Y0':Y0,'UB':[UB.numerator,UB.denominator]},open('ub_exact_%d.json'%Y0,'w'))
