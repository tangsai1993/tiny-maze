# BFS over each maze; queue doubles as the visited order.
import os
for name in os.listdir('/input'):
 if name.endswith('.in'):
  rows=open('/input/'+name).read().splitlines()
  pos=1
  answers=[]
  for case in range(int(rows[0])):
   h,w=map(int,rows[pos].split())
   grid=rows[pos+1:pos+1+h]
   pos+=h+1
   start=[(r,c) for r in range(h) for c in range(w) if grid[r][c]=='S'][0]
   dist={start:0}
   queue=[start]
   for r,c in queue:
    for nr,nc in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
     if 0<=nr<h and 0<=nc<w and grid[nr][nc]!='#' and (nr,nc) not in dist:
      dist[nr,nc]=dist[r,c]+1
      queue.append((nr,nc))
   goal=[dist.get((r,c),-1) for r in range(h) for c in range(w) if grid[r][c]=='E'][0]
   answers.append(str(goal))
  open('/output/'+name[:-2]+'out','w').write('\n'.join(answers)+'\n')
