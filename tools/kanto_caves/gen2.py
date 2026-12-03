import re,os
CR=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
DIMS={}
for l in open(f'{CR}/constants/map_constants.asm'):
  m=re.match(r'\s*map_const (\w+),\s*(\d+),\s*(\d+)',l)
  if m: DIMS[m.group(1)]=(int(m.group(2)),int(m.group(3)))
def const_of(name): return re.sub(r'(?<!^)(?=[A-Z])|(?<=[a-z])(?=[0-9])','_',name).upper().replace('B_1F','B1F')
BLK={};labels=[]
for l in open(f'{CR}/data/maps/blocks.asm'):
  m=re.match(r'(\w+)_Blocks:',l)
  if m: labels.append(m.group(1))
  m=re.search(r'INCBIN "(.*)"',l)
  if m:
    for lb in labels: BLK[lb]=m.group(1)
    labels=[]
def load_coll(ts):
  c=[]
  for l in open(f'{CR}/data/tilesets/{ts}_collision.asm'):
    m=re.match(r'\s*tilecoll\s+(.*?)\s*(;.*)?$',l)
    if m: c.append([x.strip() for x in m.group(1).split(',')])
  return c
CLS={'WALL':'W','UP_WALL':'W','FLOOR':'F','WATER':'~','WATERFALL':'X','LADDER':'L','WARP_CARPET_DOWN':'E','CAVE':'E','PIT':'O','TALL_GRASS':'G'}
def mt_classes(ts):
  return [tuple(CLS.get(q,'X') for q in c) for c in load_coll(ts)]
def tileset_maps(ts_const):
  out=[]
  for l in open(f'{CR}/data/maps/maps.asm'):
    m=re.match(r'\s*map (\w+), (\w+),',l)
    if m and m.group(2)==ts_const: out.append(m.group(1))
  return out
def load_map(name):
  # find dims: map const name from maps.asm order is hard; search constant by heuristic
  for k,(w,h) in DIMS.items():
    if k.replace('_','')==name.upper(): break
  else: raise KeyError(name)
  b=open(f'{CR}/{BLK[name]}','rb').read(); return b,w,h
