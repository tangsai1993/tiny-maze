import os
for f in os.listdir('/input'):
 if f[-3:]=='.in':
  L=open('/input/'+f).read().splitlines();i=1;o=[]
  for _ in range(int(L[0])):
   R,C=map(int,L[i].split());g=L[i+1:i+1+R];i+=R+1
   s=[(x,y)for x in range(R)for y in range(C)if g[x][y]=='S'][0]
   d={s:0};q=[s]
   for x,y in q:
    for a,b in[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
     if 0<=a<R and 0<=b<C and g[a][b]!='#'and(a,b)not in d:d[a,b]=d[x,y]+1;q+=[(a,b)]
   o+=[str([d.get((x,y),-1)for x in range(R)for y in range(C)if g[x][y]=='E'][0])]
  open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')
