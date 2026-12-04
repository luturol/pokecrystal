from catch import *
from bag import screen_text
def own_mon(pb,slot,species,level=50):
  set_mon(pb,slot,species,level)
  m=pb.memory; b=SYM['wPartyMon1']+48*slot
  m[b+6]=m[SYM['wPlayerID']]; m[b+7]=m[SYM['wPlayerID']+1]
  for i in range(11): m[SYM['wPartyMonOTs']+11*slot+i]=m[SYM['wPlayerName']+i]
def strong(pb,atk=None):
  m=pb.memory; b=SYM['wPartyMon1']
  m[b+6]=m[SYM['wPlayerID']]; m[b+7]=m[SYM['wPlayerID']+1]
  for i in range(11): m[SYM['wPartyMonOTs']+i]=m[SYM['wPlayerName']+i]
  if atk: m[b+38]=atk>>8; m[b+39]=atk&255
def keys(pb):
  m=pb.memory;b=SYM['wNumKeyItems']; return [m[b+1+i] for i in range(m[b])]
def key_count(pb,it): return keys(pb).count(ITEM[it])
def give_key(pb,it):
  m=pb.memory;b=SYM['wNumKeyItems']; n=m[b]; m[b+1+n]=ITEM[it]; m[b+2+n]=0xff; m[b]=n+1
def talk(pb,mapc,x,y,face,n=120,btn='b'):
  warp(pb,mapc,x,y); press(pb,face); press(pb,'a',wait=60); seen=''; idle=0
  for _ in range(n):
    seen+=screen_text(pb).replace('\n',' '); press(pb,btn,wait=40)
    busy=r(pb,'wScriptMode')!=0 or pb.memory[SYM['wTilemap']+12*20]==0x79
    idle=idle+1 if not busy else 0
    if idle>=3: break
  for _ in range(3): press(pb,'b',wait=30)
  return ' '.join(seen.split())
def base(hour=None):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); strong(pb)
  if hour is not None: w(pb,'wStartHour',hour); pb.tick(120)
  return pb
def finish(pb,action):
  for _ in range(80):
    if not r(pb,'wBattleMode'): break
    for _ in range(3): press(pb,'b',wait=30)
    if action=='run': press(pb,'down',wait=10); press(pb,'right',wait=10); press(pb,'a',wait=60)
    else: press(pb,'a',wait=30); press(pb,'a',wait=200)
  pb.tick(400)
  for _ in range(10): press(pb,'b',wait=30)
def finish_result(pb,action):
  res=None
  for _ in range(80):
    if r(pb,'wBattleMode'): res=r(pb,'wBattleResult')&0xf
    else: break
    for _ in range(3): press(pb,'b',wait=30)
    if action=='run': press(pb,'down',wait=10); press(pb,'right',wait=10); press(pb,'a',wait=60)
    else: press(pb,'a',wait=30); press(pb,'a',wait=200)
  pb.tick(400)
  for _ in range(10): press(pb,'b',wait=30)
  return res
