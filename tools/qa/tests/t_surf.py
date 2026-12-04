import sys;sys.path.insert(0,sys.argv[1])
from catch import *
from bag import screen_text
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
def pos(pb): return (r(pb,'wXCoord'),r(pb,'wYCoord'))
def cur(pb): return (r(pb,'wMapGroup'),r(pb,'wMapNumber'))
def surfer(e4=False):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb)
  b=SYM['wPartyMon1']; pb.memory[b+3]=0x39; pb.memory[b+24]=15      # 2nd move SURF
  pb.memory[b+6]=pb.memory[SYM['wPlayerID']]; pb.memory[b+7]=pb.memory[SYM['wPlayerID']+1]
  w(pb,'wJohtoBadges',0xff); w(pb,'wKantoBadges',0xff)
  if e4: setevent(pb,'EVENT_BEAT_ELITE_FOUR')
  w(pb,'wRepelEffect',250)   # no wild encounters while walking the test path
  return pb
def start_surf(pb,facing):
  press(pb,facing); press(pb,'a',wait=60)
  for _ in range(12):
    t=screen_text(pb)
    if 'YES' in t: press(pb,'a',wait=60); break
    press(pb,'a',wait=40)
  for _ in range(10): press(pb,'a',wait=40)
  pb.tick(120); return r(pb,'wPlayerState')
def walk(pb,d,n=1):
  for _ in range(n): press(pb,d,hold=16,wait=30)
# 1. Cerulean Cave entrance before / after E4
for e4 in (False,True):
  pb=surfer(e4); warp(pb,'CERULEAN_CITY',10,6); shot(pb,f'cer_shore_{e4}')
  st=start_surf(pb,'up'); walk(pb,'up'); walk(pb,'left',2); walk(pb,'up'); shot(pb,f'cer_front_{e4}')
  walk(pb,'up'); pb.tick(300); shot(pb,f'cer_enter_{e4}')
  inside=cur(pb)==MAPS['CERULEAN_CAVE_1F']
  rep(f'Cerulean Cave entrance (E4 beaten={e4})', inside==e4, f'surf state={st} map={cur(pb)} pos={pos(pb)} state after={r(pb,"wPlayerState")}')
  if e4:
    pb.tick(300); walk(pb,'up',2); shot(pb,'cer_inside'); rep('walks normally inside the cave after surfing in', r(pb,'wPlayerState')==0 and pos(pb)[1]<17, f'state={r(pb,"wPlayerState")} pos={pos(pb)}')
# 2. Seafoam current B3F -> B4F while surfing
pb=surfer(); warp(pb,'SEAFOAM_ISLANDS_B3F',20,12)
for _ in range(1): pass
# find a floor next to the B3F water column x=20 (rows 0..17): stand at (21? ) -> use (20,12) region check
shot(pb,'cur0'); print('B3F start tile pos',pos(pb))
