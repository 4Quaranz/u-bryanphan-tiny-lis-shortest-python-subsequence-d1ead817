import os
from bisect import*
g=os.getenv
I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0]
a=iter(map(int,open(I+'/'+n).read().split()))
r=[]
for _ in[0]*next(a):
 s=[]
 for _ in[0]*next(a):
  x=next(a);s[(k:=bisect_left(s,x)):k+1]=[x]
 r+=str(len(s)),
open(O+'/'+n[:-2]+'out','w').write('\n'.join(r))
