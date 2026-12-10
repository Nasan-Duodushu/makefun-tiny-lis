import os,bisect
a=os.listdir('/input')[0]
i=iter(map(int,open('/input/'+a).read().split()))
o=''
for _ in range(next(i)):
 d=[]
 for _ in range(next(i)):
  x=next(i);j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 o+=str(len(d))+'\n'
open('/output/'+a[:-2]+'out','w').write(o)
