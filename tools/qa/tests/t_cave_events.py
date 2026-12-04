import sys;sys.path.insert(0,sys.argv[1])
from respawn import *
from bag import screen_text
from collections import Counter
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
def strong(pb):
  b=SYM['wPartyMon1']; pb.memory[b+6]=pb.memory[SYM['wPlayerID']]; pb.memory[b+7]=pb.memory[SYM['wPlayerID']+1]
def setup2(mapc,x,y,face='up'):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); strong(pb); warp(pb,mapc,x,y); press(pb,face); return pb
for mon,mp,x,y,lvl,flag in [('ARTICUNO','SEAFOAM_ISLANDS_B4F',6,2,50,'EVENT_FOUGHT_ARTICUNO'),('MEWTWO','CERULEAN_CAVE_B1F',27,14,70,'EVENT_FOUGHT_MEWTWO')]:
  pb=setup2(mp,x,y); shot(pb,f'{mon}_map')
  for action in ('run','catch'):
    if action=='catch': pb=setup2(mp,x,y)
    e=encounter(pb)
    if action=='catch': use_master_ball(pb,mon); 
    else: finish(pb,'run')
    again_=again(pb,mp,x,y)
    exp_back = action!='catch'
    rep(f'{mon} {action}', e[1]==(mon,lvl) and (bool(again_[0])==exp_back) and getevent(pb,flag)==(action=='catch'),
        f'first={e[1]} reappears={again_[0]} flag={getevent(pb,flag)} party={party(pb)}')
# items
ITEMS=[('CERULEAN_CAVE_1F',7,13,'FULL_RESTORE'),('CERULEAN_CAVE_1F',19,3,'MAX_ELIXER'),('CERULEAN_CAVE_1F',5,0,'NUGGET'),
       ('CERULEAN_CAVE_2F',29,9,'PP_UP'),('CERULEAN_CAVE_2F',4,15,'ULTRA_BALL'),('CERULEAN_CAVE_2F',13,6,'FULL_RESTORE'),
       ('CERULEAN_CAVE_B1F',16,9,'ULTRA_BALL'),('CERULEAN_CAVE_B1F',18,1,'MAX_REVIVE')]
import re
COLL=[[x.strip() for x in m.split(',')] for m in re.findall(r'tilecoll\s+(.*?)\s*;',open(f'{ROOT}/data/tilesets/cave_collision.asm').read())]
NAMES={'CERULEAN_CAVE_1F':'CeruleanCave1F','CERULEAN_CAVE_2F':'CeruleanCave2F','CERULEAN_CAVE_B1F':'CeruleanCaveB1F'}
def coll(mp,x,y):
  b=open(f'{ROOT}/maps/{NAMES[mp]}.blk','rb').read(); return COLL[b[(y//2)*15+x//2]][(y%2)*2+x%2] if 0<=x<30 and 0<=y<18 else 'WALL'
POCKET={'ULTRA_BALL':'wNumBalls'}
def count_any(pb,it):
  if it=='ULTRA_BALL':
    b=SYM['wNumBalls']; m=pb.memory
    return sum(m[b+2+2*i] for i in range(m[b]) if m[b+1+2*i]==ITEM[it])
  return count_item(pb,it)
for mp,x,y,it in ITEMS:
  for d,(dx,dy) in (('up',(0,1)),('down',(0,-1)),('left',(1,0)),('right',(-1,0))):
    if coll(mp,x+dx,y+dy)=='FLOOR': break
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_items(pb,[]); w(pb,'wNumBalls',0); w(pb,'wBalls',0xff)
  warp(pb,mp,x+dx,y+dy); press(pb,d); press(pb,'a',wait=60)
  for _ in range(8): press(pb,'a',wait=40)
  c=count_any(pb,it)
  rep(f'item {it} at {mp} ({x},{y})',c==1,f'count={c} stood at {(x+dx,y+dy)} facing {d}')
# wild encounters
for mp,x,y in (('SEAFOAM_ISLANDS_1F',10,6),('CERULEAN_CAVE_2F',3,7)):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); strong(pb); warp(pb,mp,x,y); c=Counter(); k=0
  b0=coll if mp in NAMES else None
  d=['up','down'] if mp!='CERULEAN_CAVE_2F' else ['left','right']
  while sum(c.values())<8 and k<3000:
    press(pb,d[k%2],hold=16,wait=4); k+=1
    if r(pb,'wBattleMode'):
      pb.tick(500); c[enemy(pb)]+=1; finish(pb,'run'); warp(pb,mp,x,y)
  rep(f'wild encounters in {mp}',len(c)>0,dict(c))
print('TOTAL',sum(R),'/',len(R))
