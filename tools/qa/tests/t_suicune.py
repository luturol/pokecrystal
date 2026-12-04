import sys;sys.path.insert(0,sys.argv[1])
from jlib import *
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
def suicune_scene(pb,action):
  setevent(pb,'EVENT_CLEARED_RADIO_TOWER'); w(pb,'wTinTower1FSceneID',0)
  warp(pb,'TIN_TOWER_1F',10,14); ok=until_battle(pb,200); pb.tick(900); e=enemy(pb)
  if action=='catch': use_master_ball(pb,'sui'); res='caught'
  else: res=finish_result(pb,'ko')
  for _ in range(120):
    press(pb,'b',wait=40)
    if r(pb,'wScriptMode')==0 and pb.memory[SYM['wTilemap']+240]!=0x79 and r(pb,'wBattleMode')==0: break
  pb.tick(300)
  return ok,e,res
# KO in the scripted battle
pb=base(); strong(pb,999); ok,e,res=suicune_scene(pb,'ko'); shot(pb,'sui_after')
rep('Suicune lv40 scripted battle, KO: story continues, Suicune waits', ok and e==('SUICUNE',40) and res==0 and getevent(pb,'EVENT_FOUGHT_SUICUNE') and getevent(pb,'EVENT_SUICUNE_ESCAPED_TIN_TOWER') and r(pb,'wTinTower1FSceneID')==1,
    f'enemy={e} result={res} fought={getevent(pb,"EVENT_FOUGHT_SUICUNE")} escaped={getevent(pb,"EVENT_SUICUNE_ESCAPED_TIN_TOWER")} scene={r(pb,"wTinTower1FSceneID")}')
warp(pb,'TIN_TOWER_1F',9,10); pb.tick(60); shot(pb,'sui_waiting'); vis=not getevent(pb,'EVENT_TIN_TOWER_1F_SUICUNE')
press(pb,'up'); ok2=until_battle(pb,40); pb.tick(900); e2=enemy(pb); use_master_ball(pb,'sui2')
warp(pb,'TIN_TOWER_1F',9,10); pb.tick(60); press(pb,'up'); again=until_battle(pb,20)
rep('Suicune rematch on 1F, caught, then gone', vis and ok2 and e2==('SUICUNE',40) and 'SUICUNE' in party(pb) and not again and not getevent(pb,'EVENT_SUICUNE_ESCAPED_TIN_TOWER'), f'visible={vis} enemy={e2} again={again} party={party(pb)}')
# caught on the first try
pb=base(); ok,e,res=suicune_scene(pb,'catch')
warp(pb,'TIN_TOWER_1F',9,10); pb.tick(60)
rep('Suicune caught in the scripted battle: no rematch object', 'SUICUNE' in party(pb) and not getevent(pb,'EVENT_SUICUNE_ESCAPED_TIN_TOWER') and getevent(pb,'EVENT_TIN_TOWER_1F_SUICUNE'), f'party={party(pb)}')
print('TOTAL',sum(R),'/',len(R))
