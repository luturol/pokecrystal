# Title screen: 'COMPLETE DEX' is drawn below the logo.
import sys;sys.path.insert(0,sys.argv[1])
import os
from pyboy import PyBoy
from lib import check
sym={p[1]:p[0] for p in (l.split() for l in open(os.environ['QA_SYM'])) if len(p)==2}
pb=PyBoy(os.environ['QA_ROM'],window='null',cgb=True)
hit=[]
bank,addr=sym['_TitleScreen'].split(':')
pb.hook_register(int(bank,16),int(addr,16),lambda c:hit.append(1),None)
for i in range(1000):
  if hit: break
  pb.button('start',2); pb.tick(8)
check('the title screen opens',bool(hit),i)
pb.tick(400)
pb.screen.image.convert('RGB').save(os.path.join(os.environ['QA_OUT'],'title.png'))
row=0x9800+10*32
tiles=[pb.memory[0,row+x] for x in range(20)]
attrs=[pb.memory[1,row+x]&7 for x in range(6,15)]
check('the edition text is below the logo',tiles[6:15]==list(range(0x1c,0x25)),tiles)
check('it uses the palette of CRYSTAL VERSION',attrs==[1]*9,attrs)
gfx=[pb.memory[0,0x9000+0x1c*16+i] for i in range(9*16)]
check('all of its tiles are drawn',all(any(gfx[t*16:t*16+16]) for t in range(9)),'')
pb.stop(save=False)
