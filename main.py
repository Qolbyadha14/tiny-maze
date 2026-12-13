import os
p='/input/';n=os.listdir(p)[0]
t=open(p+n).read().split();i=1
o=open('/output/'+n[:-2]+'out','w')
while t[i:]:
 r,c=map(int,t[i:i+2]);i+=2;w=c+1
 g='#'*w+'#'.join(t[i:i+r])+'#'*w;i+=r
 d={g.index('S'):0};q=[*d]
 for x in q:
  for y in(x-1,x+1,x-w,x+w):
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 o.write(f"{d.get(g.index('E'),-1)}\n")
