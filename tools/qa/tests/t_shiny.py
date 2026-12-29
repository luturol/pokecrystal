# Phase 1.8 shiny rates, sampled on the real ROM.
# Usage: t_shiny.py <harness dir> <context[,context...]> <samples per context> <seed>
# Each context generates Pokemon with the game's own routine and counts the
# shiny DVs. A context passes when the observed rate is within 4 standard
# errors of its target (see docs/SHINY_SYSTEM.md for the method).
import sys,io,random,time;sys.path.insert(0,sys.argv[1])
from callharness import *
from capture_lib import wild_battle
CTXS,N,SEED=sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4]); ctx=CTXS[0]
BT={k:i for i,k in enumerate('NORMAL CANLOSE DEBUG TUTORIAL FISH ROAMING CONTEST FORCESHINY TREE TRAP FORCEITEM CELEBI SUICUNE ARMORED COPY'.split())}
pb=base(); wild_battle(pb); m=pb.memory; rf=pb.register_file
R=random.Random(SEED); FR=[0]; TO=[0]
stub=SYM['wStringBuffer4']; flag=stub+40; done=[False]
RB,RA=BANKSYM['Reset']
delay=stub+41
code=[0xFB, 0xFA,flag&255,flag>>8, 0xA7, 0x28,0xFA, 0xAF, 0xEA,flag&255,flag>>8,
      0xFA,delay&255,delay>>8, 0xA7, 0x28,0x08, 0x0E,0x10, 0x0D, 0x20,0xFD, 0x3D, 0x20,0xF8,
      0xCD,0,0, 0xC3,RA&255,RA>>8]
CALLAT=25
for i,x in enumerate(code): m[stub+i]=x
m[flag]=0
def hk(c):
  done[0]=True; pb.register_file.PC=stub+1
pb.hook_register(RB,RA,hk,None)
rf.PC=stub+1
for _ in range(3): pb.tick(1)
def run(label):
  bank,addr=BANKSYM[label]
  m[stub+CALLAT+1]=addr&255; m[stub+CALLAT+2]=addr>>8; m[delay]=R.randrange(256)
  if bank: m[0x2000]=bank; m[SYM['hROMBank']]=bank
  done[0]=False; m[flag]=1
  for f in range(600):
    pb.tick(1)
    FR[0]+=1
    if done[0]: return True
  TO[0]+=1
  return False
def shiny(b,c): return c==0xAA and (b&0xF)==10 and (b>>4)&2
def dv(sym,off=0): return m[SYM[sym]+off],m[SYM[sym]+off+1]
def seed():
  m[SYM['hRandomAdd']]=R.randrange(256); m[SYM['hRandomSub']]=R.randrange(256)
def species_set(sp):
  for s in ('wTempEnemyMonSpecies','wCurPartySpecies','wCurSpecies'): w(pb,s,MONID[sp])
def wild(sp,bt='NORMAL'):
  def f():
    w(pb,'wBattleMode',1); w(pb,'wBattleType',BT[bt]); species_set(sp); w(pb,'wCurPartyLevel',30); w(pb,'wEnemySubStatus5',0)
    run('LoadEnemyMon'); return dv('wEnemyMonDVs')
  return f
def roaming_init():
  w(pb,'wBattleMode',1); w(pb,'wBattleType',BT['ROAMING']); species_set('RAIKOU'); w(pb,'wCurPartyLevel',40)
  w(pb,'wRoamMon1Species',MONID['RAIKOU']); w(pb,'wRoamMon1HP',0); w(pb,'wEnemySubStatus5',0)
  run('LoadEnemyMon'); return dv('wRoamMon1DVs')
def gift(sp):
  def f():
    w(pb,'wBattleMode',0); w(pb,'wPartyCount',0); w(pb,'wMonType',0); species_set(sp); w(pb,'wCurPartyLevel',5)
    run('TryAddMonToParty'); return dv('wPartyMon1DVs')
  return f
def gift_box():
  w(pb,'wBattleMode',0); species_set('EEVEE'); w(pb,'wTempEnemyMonSpecies',MONID['EEVEE']); w(pb,'wCurPartyLevel',20); w(pb,'wBattleType',0); w(pb,'wEnemySubStatus5',0)
  run('LoadEnemyMon'); return dv('wEnemyMonDVs')
def breed(s1,d1,s2,d2):
  def f():
    w(pb,'wBattleMode',0)
    for k,(sp,dvs,oid) in ((1,(s1,d1,0x1111)),(2,(s2,d2,0x2222))):
      b=SYM[f'wBreedMon{k}']
      for i in range(32): m[b+i]=0
      m[b]=MONID[sp]; m[b+2]=33; m[b+6]=oid>>8; m[b+7]=oid&255; m[b+21]=dvs[0]; m[b+22]=dvs[1]; m[b+31]=20
    w(pb,'wDayCareLady',1); w(pb,'wDayCareMan',1)
    run('DayCare_InitBreeding'); return dv('wEggMonDVs')
  return f
OB,OA=BANKSYM['_GiveOddEgg.done']; OA+=17   # right after CopyBytes to wOddEgg
def ohk(c):
  done[0]=True; pb.register_file.SP+=2; pb.register_file.PC=stub+1
if 'oddegg' in CTXS: pb.hook_register(OB,OA,ohk,None)
def oddegg():
  w(pb,'wBattleMode',0); run('_GiveOddEgg'); return dv('wOddEgg',21)
C={'wild_pidgey':wild('PIDGEY'),'wild_fish_magikarp':wild('MAGIKARP','FISH'),'wild_contest_scyther':wild('SCYTHER','CONTEST'),
 'wild_tree_aipom':wild('AIPOM','TREE'),'wild_larvitar':wild('LARVITAR'),'wild_togepi':wild('TOGEPI'),'wild_tyrogue':wild('TYROGUE'),'wild_chansey':wild('CHANSEY'),'static_snorlax':wild('SNORLAX'),'wild_bulbasaur':wild('BULBASAUR'),
 'legend_suicune':wild('SUICUNE','SUICUNE'),'legend_hooh':wild('HO_OH'),'legend_celebi':wild('CELEBI','CELEBI'),'legend_mewtwo':wild('MEWTWO'),'wild_copy_charizard':wild('CHARIZARD','COPY'),
 'roaming_init':roaming_init,'gift_eevee':gift('EEVEE'),'starter_chikorita':gift('CHIKORITA'),'gift_box_eevee':gift_box,
 'breed_ditto_pidgey':breed('DITTO',(0x55,0x55),'PIDGEY',(0x33,0x33)),
 'breed_shinyditto_pidgey':breed('DITTO',(0xEA,0xAA),'PIDGEY',(0x33,0x33)),
 'breed_pidgey_shinyfather':breed('PIDGEY',(0xEA,0xAA),'PIDGEY',(0x12,0x34)),
 'oddegg':oddegg,'red_gyarados':wild('GYARADOS','FORCESHINY')}
import math
TARGET={'wild':10,'static':10,'legend':14,'roaming':14,'gift':14,'starter':14,'breed':14,'oddegg':14,'red':100}
for ctx in CTXS:
  t=time.time(); n=sh=0; atk=[0]*16; TO[0]=0
  for i in range(N):
    seed(); b,c=C[ctx](); n+=1
    if shiny(b,c): sh+=1; atk[b>>4]+=1
  e=next(v for k,v in TARGET.items() if ctx.startswith(k))/100; p=sh/n
  if e==1: ok=sh==n
  else: z=(p-e)/math.sqrt(e*(1-e)/n); ok=abs(z)<4
  check(f'shiny rate {ctx}: target {e*100:g}%',ok and TO[0]==0,f'{sh}/{n} = {p*100:.3f}% shiny Attack DVs={ {k:v for k,v in enumerate(atk) if v} } timeouts={TO[0]} {time.time()-t:.0f}s')
