import sys,os;sys.path.insert(0,sys.argv[1])
from callharness import *
TAG=SUFFIX
def cur(pb): return (r(pb,'wMapGroup'),r(pb,'wMapNumber'))
def pos(pb): return (r(pb,'wXCoord'),r(pb,'wYCoord'))
def surfer(pb):
  b=SYM['wPartyMon1']; pb.memory[b+3]=0x39; pb.memory[b+24]=15
  w(pb,'wJohtoBadges',0xff); w(pb,'wKantoBadges',0xff)
# ---- P0-007 surfing across a connection (Goldenrod City -> Route 34)
pb=base(); surfer(pb); warp(pb,'GOLDENROD_CITY',12,35); press(pb,'down',wait=30)
press(pb,'a',wait=60)
for _ in range(15):
  t=screen_text(pb)
  if 'YES' in t: press(pb,'a',wait=60); break
  press(pb,'a',wait=40)
for _ in range(10): press(pb,'b',wait=40)
pb.tick(200); m1=cur(pb); p1=pos(pb); shot(pb,f'p7a{TAG}')
press(pb,'down',hold=16,wait=40); press(pb,'down',hold=16,wait=40); pb.tick(60); shot(pb,f'p7b{TAG}')
check('P0-007 surfing from Goldenrod City into Route 34 loads Route 34',cur(pb)==MAPS['ROUTE_34'],f'map={cur(pb)} pos={pos(pb)}')
# ---- P0-004 masks between ReadObjectEvents and LoadObjectMasks
pb=base(); m=pb.memory; mk=SYM['wObjectMasks']; seen=[]
def h1(c):
  for i in range(4): m[mk+i]=0xA5
def h2(c): seen.append([hex(m[mk+i]) for i in range(4)])
b1,a1=BANKSYM['ReadObjectEvents']; b2,a2=BANKSYM['LoadObjectMasks']
pb.hook_register(b1,a1,h1,None); pb.hook_register(b2,a2,h2,None)
warp(pb,'GOLDENROD_DEPT_STORE_3F',6,3); pb.tick(60)
check('P0-004 ReadObjectEvents does not overwrite wObjectMasks',seen and seen[-1]==['0xa5']*4,seen[-1] if seen else None)
# ---- P0-009b BattleAnimCmd_ClearObjs
pb=new(f'{OUT}/start.state'); m=pb.memory; a=SYM['wActiveAnimObjects']
L=10*0x18
for i in range(L): m[a+i]=0xAA
ok=call(pb,'BattleAnimCmd_ClearObjs')
left=sum(1 for i in range(L) if m[a+i]!=0)
check('P0-009b BattleAnimCmd_ClearObjs clears all 10 objects',left==0,f'{left} of {L} bytes still set')
# ---- P0-009c switch against max HP < 4 (wait for menus)
pb=base(); own_mon(pb,1,'PIDGEY',10)
warp(pb,'ROUTE_32',18,16); d=['up','down'];k=0
while not r(pb,'wBattleMode') and k<600: press(pb,d[k%2],hold=16,wait=4);k+=1
for _ in range(40):
  if 'FIGHT' in screen_text(pb): break
  press(pb,'b',wait=30)
e=SYM['wEnemyMonHP']
for o in (0,2): m=pb.memory; m[e+o]=0; m[e+o+1]=3
press(pb,'right',wait=20); press(pb,'a',wait=90)
for _ in range(10):
  if 'PIDGEY' in screen_text(pb): break
  pb.tick(30)
press(pb,'down',wait=20); press(pb,'a',wait=60); press(pb,'a',wait=90)
back=False
for i in range(60):
  if 'FIGHT' in screen_text(pb): back=True; break
  press(pb,'b',wait=30)
shot(pb,f'p0_hp4{TAG}')
check('P0-009c switching against an enemy with max HP 3 returns to the menu',back)
# ---- P0-009e catch a level 1 Medium-Slow Pokemon (Mareep)
pb=base(); warp(pb,'ROUTE_32',18,16); k=0; enemy_sp=None
for tries in range(30):
  while not r(pb,'wBattleMode') and k<4000: press(pb,d[k%2],hold=16,wait=4);k+=1
  for _ in range(40):
    if 'FIGHT' in screen_text(pb): break
    press(pb,'b',wait=30)
  enemy_sp=MON.get(r(pb,'wEnemyMonSpecies'))
  if enemy_sp=='MAREEP': break
  for _ in range(30):
    if not r(pb,'wBattleMode'): break
    press(pb,'down',wait=10); press(pb,'right',wait=10); press(pb,'a',wait=60); press(pb,'b',wait=30)
  pb.tick(120); warp(pb,'ROUTE_32',18,16)
w(pb,'wEnemyMonLevel',1)
press(pb,'down',wait=10); press(pb,'a',wait=90); press(pb,'right',wait=40); press(pb,'a',wait=40); press(pb,'a',wait=40)
for _ in range(60): press(pb,'b',wait=40)
pb.tick(200); bb=SYM['wPartyMon1']+48; m=pb.memory
check('P0-009e a caught level 1 Medium-Slow Pokemon has 0 experience',enemy_sp=='MAREEP' and m[bb+31]==1 and (m[bb+8]<<16|m[bb+9]<<8|m[bb+10])==0,f'enemy={enemy_sp} level={m[bb+31]} exp={m[bb+8]<<16|m[bb+9]<<8|m[bb+10]}')
