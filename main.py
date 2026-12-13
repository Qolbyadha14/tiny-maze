import os
f,=os.listdir('/input')
a=open('/input/'+f).read().split()
os.makedirs('/output',exist_ok=1)
w=open('/output/'+f[:-2]+'out','w')
i=1
while i<len(a):
 r,c=map(int,a[i:i+2]);i+=2;c+=1
 g='#'.join(a[i:i+r])+'#'*c;i+=r
 q={g.find('S')};e=g.find('E');v=q;d=0
 while q and e not in q:
  q={x+d for x in q for d in(1,-1,c,-c) if g[x+d]!='#'}-v
  v|=q;d+=1
 print(d*(e in q)or-1,file=w)
