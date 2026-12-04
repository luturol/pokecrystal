import sys;sys.path.insert(0,sys.argv[1])
from bag import *
def open_stats(pb):
  w(pb,'wPartyMenuCursor',1)
  press(pb,'start',wait=40)
  for _ in range(8):
    t=screen_text(pb).split('\n'); y=next(i for i,l in enumerate(t) if 'POK' in l and 'MON' in l); x=t[y].index('POK')
    if pb.memory[SYM['wTilemap']+y*20+x-1]==0xed: break
    press(pb,'down',wait=10)
  press(pb,'a',wait=60); press(pb,'a',wait=40); press(pb,'a',wait=90)   # party > mon > STATS
