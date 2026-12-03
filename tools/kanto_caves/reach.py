import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build2 import *
from collections import deque
PASS1={0x05,0x15,0x18,0x1a,0x20,0x21,0x22,0x2a,0x2d,0x30,0x14}
PAIRS={(0x20,0x05),(0x41,0x05),(0x2a,0x05),(0x05,0x21),(0x14,0x05)}
def objects(name):
  out=[]
  for l in open(f'{RED}/data/maps/objects/{name}.asm'):
    m=re.match(r'\s*object_event\s+(\d+),\s*(\d+),\s*(\w+)',l)
    if m and m.group(3)!='SPRITE_BOULDER': out.append((int(m.group(1)),int(m.group(2)),m.group(3)))
  return out
G1={n:steps(n)[0] for n in G1MAPS}; G2={}
def refresh():
  for n in G1MAPS: G2[n]=classes2(n)[0]
refresh()
def ok1(n,a,b):
  g=G1[n];ta=g[a[1]][a[0]];tb=g[b[1]][b[0]]
  return tb in PASS1 and (ta,tb) not in PAIRS and (tb,ta) not in PAIRS
def ok2(n,a,b): return G2[n][b[1]][b[0]] in 'FSUDE~'
def explore(start_map,start,okf):
  seen={(start_map,start)};q=deque(seen);reach=set()
  while q:
    n,(x,y)=q.popleft(); g=G1[n]; H=len(g);W=len(g[0])
    for wx,wy,dst,idx in warps(n):
      if (wx,wy)==(x,y) and dst!='LAST_MAP':
        d=CONST[dst]; t=warps(d)[idx-1][:2]
        if (d,t) not in seen: seen.add((d,t));q.append((d,t))
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
      nx,ny=x+dx,y+dy
      if 0<=nx<W and 0<=ny<H:
        reach.add((n,nx,ny))   # adjacent (can talk/pick up)
        if (n,(nx,ny)) not in seen and okf(n,(x,y),(nx,ny)): seen.add((n,(nx,ny)));q.append((n,(nx,ny)))
  return {(n,p) for n,p in seen},reach
STARTS=(('SeafoamIslands1F',(4,17)),('SeafoamIslands1F',(26,17)),('CeruleanCave1F',(24,17)),('CeruleanCave1F',(25,17)))
def failures(verbose=False):
  bad=0
  for start_map,start in STARTS:
    s1,r1=explore(start_map,start,ok1); s2,r2=explore(start_map,start,ok2)
    for n in G1MAPS:
      if not n.startswith(start_map[:8]): continue
      for x,y,dst,_ in warps(n):
        a=(n,(x,y)) in s1; b=(n,(x,y)) in s2
        if a and not b: bad+=1; verbose and print(f'  warp {n} ({x},{y})->{dst}: red={a} crystal={b}')
      for x,y,what in objects(n):
        a=(n,x,y) in r1; b=(n,x,y) in r2
        if a and not b: bad+=1; verbose and print(f'  object {what} {n} ({x},{y}): red={a} crystal={b}')
  return bad
base=failures()
print('failures with high-side walls:',base)
for n in G1MAPS:
  g,_,w,h=steps(n); E=[(n,e) for e in elevation_edges(g,w,h)]
  if not E: continue
  FLIP.update(E); refresh(); f=failures()
  if f>=base: FLIP.difference_update(E); refresh(); continue
  base=f
  for x in E:
    FLIP.discard(x); refresh(); f=failures()
    if f>base: FLIP.add(x)
  refresh(); print('  map',n,'flipped',len([x for x in E if x in FLIP]),'of',len(E),'failures',failures())
refresh(); print('final failures:',failures(True)); print('FLIP=',sorted(FLIP))
