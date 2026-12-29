import sys;sys.path.insert(0,sys.argv[1])
from respawn import *
from bag import screen_text
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
def fresh(hour=None):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb)
  b=SYM['wPartyMon1']; pb.memory[b+6]=pb.memory[SYM['wPlayerID']]; pb.memory[b+7]=pb.memory[SYM['wPlayerID']+1]
  if hour is not None: w(pb,'wStartHour',hour); pb.tick(120)
  return pb
def talk_scientist(pb,n=45):   # the longest text needs about 27
  warp(pb,'CINNABAR_ISLAND',7,11); press(pb,'up'); press(pb,'a',wait=60); seen=''
  for _ in range(n):
    seen+=screen_text(pb); press(pb,'b',wait=40)
  return seen
def mew_visible(pb): return not getevent(pb,'EVENT_CINNABAR_ISLAND_MEW')
def try_mew(pb):
  warp(pb,'CINNABAR_ISLAND',12,12); press(pb,'right'); ok=until_battle(pb,30); pb.tick(600)
  return ok, enemy(pb) if ok else None
# --- Zapdos regression: visit before returning the part, then after
pb=fresh(); give_test_mon(pb); warp(pb,'POWER_PLANT',18,3); pb.tick(60); before=bool(getevent(pb,'EVENT_CAUGHT_ZAPDOS'))
warp(pb,'ROUTE_10_NORTH',8,6); setevent(pb,'EVENT_RETURNED_MACHINE_PART'); warp(pb,'POWER_PLANT',18,3); press(pb,'up')
ok=until_battle(pb,30); pb.tick(600)
rep('Zapdos appears after visiting the Power Plant before returning the part', (not before) and ok and enemy(pb)==('ZAPDOS',50), f'fought flag after 1st visit={before} battle={ok} enemy={enemy(pb) if ok else None}')
# --- Mew
pb=fresh(22); print('hour check: wTimeOfDay',r(pb,'wTimeOfDay'))
txt=talk_scientist(pb); warp(pb,'CINNABAR_ISLAND',12,12); pb.tick(60)
rep('no Mewtwo: no rumor, no Mew at night', 'MEWTWO' not in txt and not getevent(pb,'EVENT_HEARD_MEW_RUMOR') and not mew_visible(pb), f'heard={getevent(pb,"EVENT_HEARD_MEW_RUMOR")} mew visible={mew_visible(pb)}')
# Mewtwo caught, fossils not yet received: rumor first, then fossil still works
pb=fresh(22); setevent(pb,'EVENT_FOUGHT_MEWTWO')
t1=talk_scientist(pb); shot(pb,'mew_rumor_end'); h=getevent(pb,'EVENT_HEARD_MEW_RUMOR')
t2=talk_scientist(pb)
rep('rumor told once, then the fossil is still given', h and 'journal' in t1 and 'OMANYTE' in party(pb), f'heard={h} party={party(pb)}')
pb.save_state(open(f'{OUT}/mew_heard.state','wb'))
# day: no Mew; night: Mew
for hour,label in ((12,'day'),(22,'night')):
  pb=new(f'{OUT}/mew_heard.state'); w(pb,'wStartHour',hour); pb.tick(120); warp(pb,'CINNABAR_ISLAND',12,12); pb.tick(60); shot(pb,f'mew_{label}')
  rep(f'Mew visible at {label}', mew_visible(pb)==(label=='night'), f'tod={r(pb,"wTimeOfDay")} visible={mew_visible(pb)}')
# run away -> stays; catch -> gone
pb=new(f'{OUT}/mew_heard.state'); w(pb,'wStartHour',22); pb.tick(120)
ok,e=try_mew(pb); shot(pb,'mew_battle'); finish(pb,'run'); again_=try_mew(pb)
rep('Mew lv50 battle; still there after running', ok and e==('MEW',50) and again_[0], f'first={e} again={again_}')
pb=new(f'{OUT}/mew_heard.state'); w(pb,'wStartHour',22); pb.tick(120)
ok,e=try_mew(pb); use_master_ball(pb,'mew')
gone=try_mew(pb)
rep('Mew caught, then gone for good', 'MEW' in party(pb) and getevent(pb,'EVENT_FOUGHT_MEW') and not gone[0], f'party={party(pb)} again={gone}')
setevent(pb,'EVENT_GOT_KABUTO_FROM_CINNABAR'); t=talk_scientist(pb)
rep('scientist back to normal line after Mew', 'ancient' in t and 'ruins' not in t, '')
print('TOTAL',sum(R),'/',len(R))
