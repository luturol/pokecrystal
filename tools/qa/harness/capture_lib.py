from jlib import *
def wild_battle(pb):
  w(pb,'wRepelEffect',0); warp(pb,'ROUTE_32',18,16); d=['up','down'];k=0
  while not r(pb,'wBattleMode') and k<3000: press(pb,d[k%2],hold=16,wait=4);k+=1
  for _ in range(40):
    if 'FIGHT' in screen_text(pb): return True
    press(pb,'b',wait=30)
  return False
def set_enemy(pb,species,maxhp=100,hp=None,status=0,catch=45,dvs=(0xff,0xff),level=20,sub5=0):
  m=pb.memory
  for s in ('wEnemyMonSpecies','wTempEnemyMonSpecies'): w(pb,s,MONID[species])
  e=SYM['wEnemyMonHP']; hp=maxhp if hp is None else hp
  m[e]=hp>>8; m[e+1]=hp&255; m[e+2]=maxhp>>8; m[e+3]=maxhp&255
  w(pb,'wEnemyMonStatus',status); w(pb,'wEnemyMonCatchRate',catch); w(pb,'wEnemyMonLevel',level)
  m[SYM['wEnemyMonDVs']]=dvs[0]; m[SYM['wEnemyMonDVs']+1]=dvs[1]
  w(pb,'wEnemySubStatus5',sub5)
HOOK=None
for l in open(SYMPATH):
  p=l.split()
  if len(p)==2 and p[1]=='PokeBallEffect.skip_hp_calc':
    b,a=p[0].split(':'); HOOK=(int(b,16),int(a,16))
def throw(pb,ball):
  m=pb.memory; m[SYM['wNumBalls']]=1; m[SYM['wBalls']]=ITEM[ball]; m[SYM['wBalls']+1]=5; m[SYM['wBalls']+2]=0xff
  got=[]
  pb.hook_register(HOOK[0],HOOK[1],lambda c: got.append(pb.register_file.A),None)
  press(pb,'down',wait=10); press(pb,'a',wait=90); press(pb,'right',wait=40); press(pb,'a',wait=40); press(pb,'a',wait=200)
  pb.hook_deregister(HOOK[0],HOOK[1])
  return got[0] if got else None
