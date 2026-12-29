import sys;sys.path.insert(0,sys.argv[1])
from bag import *
def ehp(pb): b=SYM['wEnemyMonHP']; return pb.memory[b]<<8|pb.memory[b+1]
def sethp(pb):
  mv=SYM['wEnemyMonMoves']
  for i in range(4): pb.memory[mv+i]=0x96 if i==0 else 0
  for i in range(7): pb.memory[SYM['wPlayerStatLevels']+i]=7
  if r(pb,'wBattleMode'): pb.memory[SYM['wBattleMonAttack']]=0; pb.memory[SYM['wBattleMonAttack']+1]=pb.memory[SYM['wPartyMon1']+39]
  # the same defenses in every battle: the two wild Pokemon compared are not the same
  for s in ('wEnemyMonDefense','wEnemyMonSpclDef'): pb.memory[SYM[s]]=0; pb.memory[SYM[s]+1]=50
  e=SYM['wEnemyMonHP']
  for o in (0,2): pb.memory[e+o]=3; pb.memory[e+o+1]=0xe7
def wait_menu(pb,n=60):
  for _ in range(n):
    if 'FIGHT' in screen_text(pb): return True
    press(pb,'a',wait=30)
  return False
def battle_with(species,move,item,atk=40):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_mon(pb,0,species,50,item)
  b=SYM['wPartyMon1']; pb.memory[b+2]=move; pb.memory[b+23]=30
  for o in (38,44): pb.memory[b+o]=0; pb.memory[b+o+1]=atk
  pb.memory[b+6]=pb.memory[SYM['wPlayerID']]; pb.memory[b+7]=pb.memory[SYM['wPlayerID']+1]
  warp(pb,'ROUTE_32',18,16); d=['up','down'];k=0
  while not r(pb,'wBattleMode') and k<500: press(pb,d[k%2],hold=16,wait=4);k+=1
  wait_menu(pb); sethp(pb); return pb
def turn(pb):
  """returns (damage, flinched)"""
  h0=ehp(pb); press(pb,'a',wait=20); press(pb,'a',wait=30); fl=False
  for i in range(60):
    s=screen_text(pb)
    if 'flinch' in s: fl=True
    if 'FIGHT' in s and i>3: break
    press(pb,'a',wait=25)
  dmg=h0-ehp(pb)
  sethp(pb); return dmg,fl
MOV={'METAL_CLAW':0xe8,'DRAGONBREATH':0xe1,'TACKLE':0x21}
for sp,mv,it in [('STEELIX','METAL_CLAW','METAL_COAT'),('KINGDRA','DRAGONBREATH','DRAGON_SCALE'),('FERALIGATR','TACKLE','METAL_COAT')]:
  res=[]
  for x in (None,it):
    pb=battle_with(sp,MOV[mv],x); res.append([turn(pb)[0] for _ in range(20)])
  import statistics as st
  cl=[[x for x in r if x and x<1.5*st.median(r)] for r in res]
  a,b=st.mean(cl[0]),st.mean(cl[1])
  boost={'METAL_CLAW':True,'DRAGONBREATH':False,'TACKLE':False}[mv]
  check(f'{it} with {mv}: '+('boosted' if boost else 'not boosted'),(b/a>1.03) if boost else (b/a<1.06),f'mean damage {a:.1f} -> {b:.1f} (ratio {b/a:.3f})')
for it in (None,'KINGS_ROCK'):
  pb=battle_with('FERALIGATR',MOV['TACKLE'],it,atk=5); fl=0;n=0
  for _ in range(200):
    if not r(pb,'wBattleMode'): break
    d,f=turn(pb); n+=1; fl+=f
  check(f'flinch rate holding {it}',(fl>0) if it else fl==0,f'{fl}/{n}')
