import sys,re;sys.path.insert(0,sys.argv[1])
from bag import *
CAVES={'SeafoamIslands1F':'SEAFOAM_ISLANDS_1F','SeafoamIslandsB1F':'SEAFOAM_ISLANDS_B1F','SeafoamIslandsB2F':'SEAFOAM_ISLANDS_B2F','SeafoamIslandsB3F':'SEAFOAM_ISLANDS_B3F','SeafoamIslandsB4F':'SEAFOAM_ISLANDS_B4F','CeruleanCave1F':'CERULEAN_CAVE_1F','CeruleanCave2F':'CERULEAN_CAVE_2F','CeruleanCaveB1F':'CERULEAN_CAVE_B1F'}
CONST2NAME={v:k for k,v in CAVES.items()}
COLL=[]
for l in open(f'{ROOT}/data/tilesets/cave_collision.asm'):
  m=re.match(r'\s*tilecoll\s+(.*?)\s*(;.*)?$',l)
  if m: COLL.append([x.strip() for x in m.group(1).split(',')])
def grid(name):
  b=open(f'{ROOT}/maps/{name}.blk','rb').read(); w=15; g={}
  for i,v in enumerate(b):
    for q in range(4): g[((i%w)*2+q%2,(i//w)*2+q//2)]=COLL[v][q]
  return g
def warps(name):
  return [(int(a),int(b),c,int(d)) for a,b,c,d in re.findall(r'warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',open(f'{ROOT}/maps/{name}.asm').read())]
def warps_any(const):
  name={v:k for k,v in CAVES.items()}.get(const) or ''.join(p.title() for p in const.split('_')).replace('Route20','Route20').replace('CeruleanCity','CeruleanCity')
  return warps(name)
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
DIRS={'up':(0,-1),'down':(0,1),'left':(-1,0),'right':(1,0)}
def pos(pb): return (r(pb,'wXCoord'),r(pb,'wYCoord'))
def cur(pb): return (r(pb,'wMapGroup'),r(pb,'wMapNumber'))
base=new(f'{OUT}/start.state'); give_test_mon(base); base.save_state(open(f'{OUT}/cave_base.state','wb'))
for name,const in CAVES.items():
  g=grid(name)
  for (x,y,dst,idx) in warps(name):
    pb=new(f'{OUT}/cave_base.state')
    col=g[(x,y)]
    if col=='WARP_CARPET_DOWN':
      warp(pb,const,x,y-1); press(pb,'down',hold=16,wait=30); press(pb,'down',hold=16,wait=200)
    else:
      for d,(dx,dy) in DIRS.items():
        a=(x-dx,y-dy)
        if g.get(a) in ('FLOOR',): break
      else: rep(f'{name} warp ({x},{y})',False,'no floor next to it'); continue
      warp(pb,const,*a); press(pb,d,hold=16,wait=200)
    exp_map=MAPS[dst]; tx,ty=[w for w in (warps(CONST2NAME[dst]) if dst in CONST2NAME else warps({'ROUTE_20':'Route20','CERULEAN_CITY':'CeruleanCity'}[dst]))][idx-1][:2]
    ok=cur(pb)==exp_map and abs(pos(pb)[0]-tx)+abs(pos(pb)[1]-ty)<=1
    rep(f'{name} warp ({x},{y}) [{col}] -> {dst}#{idx}',ok,f'got map {cur(pb)} pos {pos(pb)}, expected {exp_map} {(tx,ty)}')
print('TOTAL',sum(R),'/',len(R))
