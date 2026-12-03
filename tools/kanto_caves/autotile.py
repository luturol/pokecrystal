import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gen1 import steps, MAPS as G1MAPS, RED
from gen2 import *
from collections import Counter,defaultdict
from PIL import Image
import re
META=open(f'{CR}/data/tilesets/cave_metatiles.bin','rb').read()
NMETA=len(META)//16
MC=mt_classes('cave')
def quad(mt,qx,qy): return tuple(META[mt*16+(qy*2+r)*4+qx*2+c] for r in range(2) for c in range(2))
# ---- corpus at step level
def step_grid_from_blk(b,w,h):
  cls=[[None]*(w*2) for _ in range(h*2)]; tiles=[[None]*(w*2) for _ in range(h*2)]
  for by in range(h):
    for bx in range(w):
      mt=b[by*w+bx]
      if mt>=NMETA: continue
      for qy in range(2):
        for qx in range(2):
          cls[by*2+qy][bx*2+qx]=MC[mt][qy*2+qx]; tiles[by*2+qy][bx*2+qx]=quad(mt,qx,qy)
  return cls,tiles
N8=[(0,-1),(1,0),(0,1),(-1,0),(1,-1),(1,1),(-1,1),(-1,-1)]
def ctx(cls,x,y,k):
  def at(xx,yy):
    if 0<=yy<len(cls) and 0<=xx<len(cls[0]) and cls[yy][xx]: return cls[yy][xx] if cls[yy][xx] in 'WF~LEO' else 'W' if cls[yy][xx]=='X' else 'F'
    return 'W'
  own=at(x,y); return (own,)+tuple(at(x+dx,y+dy) for dx,dy in N8[:k])
CORPUS=[defaultdict(Counter) for _ in range(3)]
for n in tileset_maps('TILESET_CAVE'):
  try: b,w,h=load_map(n)
  except Exception: continue
  cls,tiles=step_grid_from_blk(b,w,h)
  for y in range(h*2):
    for x in range(w*2):
      if tiles[y][x] is None: continue
      for lvl,k in enumerate((8,4,0)): CORPUS[lvl][ctx(cls,x,y,k)][tiles[y][x]]+=1
def pick(cls,x,y):
  for lvl,k in enumerate((8,4,0)):
    c=CORPUS[lvl].get(ctx(cls,x,y,k))
    if c: return c.most_common(1)[0][0],lvl
  raise KeyError(ctx(cls,x,y,0))
# ---- gen1 -> class grid
LOW={0x05};HIGH={0x20,0x21,0x2a,0x41}
FLIP=set()
def elevation_edges(g,w,h):
  out=[]
  for y in range(h*2):
    for x in range(w*2):
      if g[y][x] in HIGH:
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
          if 0<=x+dx<w*2 and 0<=y+dy<h*2 and g[y+dy][x+dx] in LOW: out.append(((x,y),(x+dx,y+dy)))
  return out
def gen1_classes(name,exits):
  g,_,w,h=steps(name)
  cls=[['W']*(w*2) for _ in range(h*2)]
  for y in range(h*2):
    for x in range(w*2):
      t=g[y][x]
      cls[y][x]='W' if t not in (0x05,0x15,0x18,0x1a,0x20,0x21,0x22,0x2a,0x2d,0x30,0x14,0x41) else '~' if t==0x14 else 'L' if t in (0x18,0x1a) else 'F'
  for e in elevation_edges(g,w,h):             # elevation edges -> wall on one side
    (hx,hy),(lx,ly)=e
    if (name,e) in FLIP: cls[ly][lx]='W'
    else: cls[hy][hx]='W'
  for (x,y) in exits: cls[y][x]='E'
  return cls,w,h
def build(name,exits=()):
  cls,w,h=gen1_classes(name,exits)
  tiles=[[None]*(w*2) for _ in range(h*2)]; lv=Counter()
  for y in range(h*2):
    for x in range(w*2): tiles[y][x],l=pick(cls,x,y); lv[l]+=1
  blocks=[]
  for by in range(h):
    for bx in range(w):
      t=[0]*16
      for qy in range(2):
        for qx in range(2):
          q=tiles[by*2+qy][bx*2+qx]
          for r in range(2):
            for c in range(2): t[(qy*2+r)*4+qx*2+c]=q[r*2+c]
      coll=tuple(cls[by*2+qy][bx*2+qx] for qy in range(2) for qx in range(2))
      blocks.append((tuple(t),coll))
  return blocks,w,h,cls,lv
# ---- rendering
def load_tiles(png):
  im=Image.open(png).convert('L'); tw=im.width//8; out=[]
  for i in range(tw*(im.height//8)):
    out.append(im.crop(((i%tw)*8,(i//tw)*8,(i%tw)*8+8,(i//tw)*8+8)))
  return out
G2T=load_tiles(f'{CR}/gfx/tilesets/cave.png')
PAL=[]
for l in open(f'{CR}/gfx/tilesets/cave_palette_map.asm'):
  m=re.match(r'\s*tilepal 0, (.*)',l)
  if m: PAL+= [x.strip() for x in m.group(1).split(',')]
TINT={'GRAY':(1,1,1),'BROWN':(1,.8,.55),'WATER':(.55,.7,1),'GREEN':(.6,1,.6),'YELLOW':(1,1,.5),'RED':(1,.5,.5)}
def render_g2(blocks,w,h,scale=2):
  im=Image.new('RGB',(w*32,h*32))
  for i,(t,_) in enumerate(blocks):
    bx,by=i%w,i//w
    for k,tid in enumerate(t):
      tile=G2T[tid] if tid<len(G2T) else Image.new('L',(8,8),255)
      tint=TINT.get(PAL[tid] if tid<len(PAL) else 'GRAY',(1,1,1))
      rgb=Image.merge('RGB',[tile.point(lambda v,f=f:int(v*f)) for f in tint])
      im.paste(rgb,(bx*32+(k%4)*8,by*32+(k//4)*8))
  return im.resize((im.width*scale,im.height*scale),Image.NEAREST)
G1T=load_tiles(f'{RED}/gfx/tilesets/cavern.png')
BST=open(f'{RED}/gfx/blocksets/cavern.bst','rb').read()
def render_g1(name,scale=2):
  _,blk,w,h=steps(name); im=Image.new('L',(w*32,h*32))
  for i,b in enumerate(blk):
    for k in range(16): im.paste(G1T[BST[b*16+k]],((i%w)*32+(k%4)*8,(i//w)*32+(k//4)*8))
  return im.convert('RGB').resize((im.width*scale,im.height*scale),Image.NEAREST)
