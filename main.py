import os
from bisect import*
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];v=iter(map(int,open(I+'/'+f).read().split()));r=[]
for _ in range(next(v)):
 d=[]
 for _ in range(next(v)):
  x=next(v);j=bisect_left(d,x);d[j:j+1]=[x]
 r.append(len(d))
open(O+'/'+f[:-2]+'out','w').write('\n'.join(map(str,r))+'\n')
