import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import re
from gen2 import *
from PIL import Image,ImageDraw
TINT={'GRAY':(1,1,1),'BROWN':(1,.8,.55),'WATER':(.55,.7,1),'GREEN':(.6,1,.6),'YELLOW':(1,1,.5),'RED':(1,.5,.5),'ROOF':(1,.6,.6)}
def render(ts,blk,w,h,scale=2,grid=True):
  im0=Image.open(f'{CR}/gfx/tilesets/{ts}.png').convert('L'); tiles=[im0.crop(((i%16)*8,(i//16)*8,(i%16)*8+8,(i//16)*8+8)) for i in range(96)]
  pal=[]
  for l in open(f'{CR}/gfx/tilesets/{ts}_palette_map.asm'):
    m=re.match(r'\s*tilepal 0, (.*)',l)
    if m: pal+=[x.strip() for x in m.group(1).split(',')]
  meta=open(f'{CR}/data/tilesets/{ts}_metatiles.bin','rb').read()
  im=Image.new('RGB',(w*32,h*32))
  for i,b in enumerate(blk[:w*h]):
    for k in range(16):
      tid=meta[b*16+k]
      t=tiles[tid] if tid<96 else Image.new('L',(8,8),200)
      f=TINT.get(pal[tid] if tid<len(pal) else 'GRAY',(1,1,1))
      im.paste(Image.merge('RGB',[t.point(lambda v,f=ff:int(v*f)) for ff in f]),((i%w)*32+(k%4)*8,(i//w)*32+(k//4)*8))
  im=im.resize((im.width*scale,im.height*scale),Image.NEAREST)
  if grid:
    d=ImageDraw.Draw(im); s=16*scale
    for x in range(0,w*2,2): d.text((x*s+2,2),str(x),fill='red')
    for y in range(0,h*2,2): d.text((2,y*s+2),str(y),fill='red')
  return im
if __name__=='__main__':
  name,ts,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
  render(ts,open(f'{CR}/maps/{name}.blk','rb').read(),w,h).save(f'{name}.png')
