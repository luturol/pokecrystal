import sys;sys.path.insert(0,sys.argv[1])
from jlib import *
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
def tower_state(pb,beasts):
  setevent(pb,'EVENT_FOUGHT_SUICUNE'); w(pb,'wTinTower1FSceneID',1)
  for i,sp in enumerate(beasts): own_mon(pb,1+i,sp)
# no beasts: no Rainbow Wing sage, no wing
pb=base(); tower_state(pb,['SUICUNE'])
t=talk(pb,'TIN_TOWER_1F',9,2,'up')
rep('without all 3 beasts: no Rainbow Wing', key_count(pb,'RAINBOW_WING')==0 and getevent(pb,'EVENT_TIN_TOWER_1F_WISE_TRIO_2'), f'wise trio 2 hidden={getevent(pb,"EVENT_TIN_TOWER_1F_WISE_TRIO_2")}')
# 3 beasts, Elite Four NOT beaten: Rainbow Wing given once
pb=base(); tower_state(pb,['RAIKOU','ENTEI','SUICUNE'])
print('  E4 beaten?',getevent(pb,'EVENT_BEAT_ELITE_FOUR'))
t=talk(pb,'TIN_TOWER_1F',9,2,'up'); shot(pb,'hooh_wing')
k1=key_count(pb,'RAINBOW_WING'); t2=talk(pb,'TIN_TOWER_1F',9,2,'up'); k2=key_count(pb,'RAINBOW_WING')
rep('3 beasts before the Elite Four: Rainbow Wing, only once', k1==1 and k2==1 and getevent(pb,'EVENT_GOT_RAINBOW_WING'), f'wings after 1st talk={k1}, after 2nd={k2}')
pb.save_state(open(f'{OUT}/rainbow.state','wb'))
# Ho-Oh: run, KO, catch
for action in ('run','ko','catch'):
  pb=new(f'{OUT}/rainbow.state')
  if action=='ko': strong(pb,999)
  warp(pb,'TIN_TOWER_ROOF',9,6); press(pb,'up'); ok=until_battle(pb,40); pb.tick(900); e=enemy(pb)
  if action=='catch': use_master_ball(pb,'hooh')
  else: finish(pb,action)
  warp(pb,'TIN_TOWER_ROOF',9,6); press(pb,'up'); again=until_battle(pb,30)
  exp=action!='catch'
  rep(f'Ho-Oh lv40 {action}: {"stays" if exp else "gone"}', ok and e==('HO_OH',40) and again==exp and getevent(pb,'EVENT_FOUGHT_HO_OH')==(not exp), f'enemy={e} reappears={again} party={party(pb)}')
print('TOTAL',sum(R),'/',len(R))
