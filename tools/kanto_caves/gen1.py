import re
import os
RED=os.environ.get('POKERED',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','pokered'))
BST=open(f'{RED}/gfx/blocksets/cavern.bst','rb').read()
DIMS={}
for l in open(f'{RED}/constants/map_constants.asm'):
  m=re.match(r'\s*map_const (\w+),\s*(\d+),\s*(\d+)',l)
  if m: DIMS[m.group(1)]=(int(m.group(2)),int(m.group(3)))
MAPS={'SeafoamIslands1F':'SEAFOAM_ISLANDS_1F','SeafoamIslandsB1F':'SEAFOAM_ISLANDS_B1F','SeafoamIslandsB2F':'SEAFOAM_ISLANDS_B2F',
 'SeafoamIslandsB3F':'SEAFOAM_ISLANDS_B3F','SeafoamIslandsB4F':'SEAFOAM_ISLANDS_B4F','CeruleanCave1F':'CERULEAN_CAVE_1F',
 'CeruleanCave2F':'CERULEAN_CAVE_2F','CeruleanCaveB1F':'CERULEAN_CAVE_B1F'}
SYM={0x05:'.',0x20:'^',0x21:'^',0x2a:'^',0x41:'^',0x14:'~',0x18:'L',0x1a:'L',0x22:'O',0x15:'s',0x2d:'t',0x30:'u'}
def steps(name):
  w,h=DIMS[MAPS[name]]; blk=open(f'{RED}/maps/{name}.blk','rb').read(); assert len(blk)==w*h,(name,len(blk),w,h)
  g=[[None]*(w*2) for _ in range(h*2)]
  for by in range(h):
    for bx in range(w):
      b=BST[blk[by*w+bx]*16:blk[by*w+bx]*16+16]
      for sy in range(2):
        for sx in range(2): g[by*2+sy][bx*2+sx]=b[(sy*2+1)*4+sx*2]
  return g,blk,w,h
if __name__=='__main__':
  for n in MAPS:
    g,_,w,h=steps(n); print('===',n,w,h)
    for y,row in enumerate(g): print(f'{y:2} '+''.join(SYM.get(t,'#') for t in row))
