import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from autotile import *
import re
FLOORS={'SeafoamIslands1F':0,'SeafoamIslandsB1F':-1,'SeafoamIslandsB2F':-2,'SeafoamIslandsB3F':-3,'SeafoamIslandsB4F':-4,
        'CeruleanCave1F':0,'CeruleanCave2F':1,'CeruleanCaveB1F':-1}
CONST={v:k for k,v in G1MAPS.items()}
def warps(name):
  out=[]
  for l in open(f'{RED}/data/maps/objects/{name}.asm'):
    m=re.match(r'\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)',l)
    if m: out.append((int(m.group(1)),int(m.group(2)),m.group(3),int(m.group(4))))
  return out
# quadrant sources: (metatile, qx, qy) ; None = use same position
SRC={'W':(0x2d,None),'F':(0x09,None),'~':(0x0f,None),'S':(0x12,(1,1)),'U':(0x07,(1,1)),'D':(0x0b,(1,1)),'E':(0x13,(1,1))}
COLL={'W':'WALL','F':'FLOOR','~':'WATER','S':'FLOOR','U':'LADDER','D':'LADDER','E':'WARP_CARPET_DOWN'}
WATER_WARPS={('SeafoamIslandsB3F',(20,17)),('SeafoamIslandsB3F',(21,17)),('SeafoamIslandsB4F',(20,17)),('SeafoamIslandsB4F',(21,17))}
def classes2(name):
  g,_,w,h=steps(name)
  cls,_,_=gen1_classes(name,())
  for y in range(h*2):
    for x in range(w*2):
      if g[y][x]==0x15 and cls[y][x]=='F': cls[y][x]='S'
      if cls[y][x]=='L': cls[y][x]='F'
  for x,y,dst,_ in warps(name):
    if (name,(x,y)) in WATER_WARPS: continue
    if dst=='LAST_MAP': cls[y][x]='E'
    else: cls[y][x]='D' if FLOORS[CONST[dst]]<FLOORS[name] else 'U'
  return cls,w,h
def blocks2(name):
  cls,w,h=classes2(name); out=[]
  for by in range(h):
    for bx in range(w):
      t=[0]*16; coll=[]
      for qy in range(2):
        for qx in range(2):
          c=cls[by*2+qy][bx*2+qx]; mt,pos=SRC[c]; px,py=pos or (qx,qy)
          q=quad(mt,px,py)
          for r in range(2):
            for cc in range(2): t[(qy*2+r)*4+qx*2+cc]=q[r*2+cc]
          coll.append(COLL[c])
      out.append((tuple(t),tuple(coll)))
  return out,w,h,cls
if __name__=='__main__':
  allb=set()
  for n in G1MAPS:
    b,w,h,_=blocks2(n); allb|=set(b)
    a=render_g1(n); r=render_g2(b,w,h); o=Image.new('RGB',(a.width*2+8,a.height),'white'); o.paste(a,(0,0)); o.paste(r,(a.width+8,0)); o.save(f'cmp_{n}.png')
  print('unique blocks total',len(allb))
