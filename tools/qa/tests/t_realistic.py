import sys;sys.path.insert(0,sys.argv[1])
from jlib import *
from capture_lib import wild_battle
TAG=SUFFIX; out=[]
def txt(pb): return ' '.join(screen_text(pb).split())
def granny(pb,slot):
  warp(pb,'DAY_CARE',4,3); press(pb,'right'); press(pb,'a',wait=60)
  for i in range(80):
    t=txt(pb)
    if 'YES' in t: press(pb,'a',wait=40); continue
    if 'Choose a POK' in t:
      for _ in range(slot): press(pb,'down',wait=20)
      press(pb,'a',wait=60); continue
    press(pb,'a' if i<3 else 'b',wait=40)
    if r(pb,'wScriptMode')==0 and pb.memory[SYM['wTilemap']+240]!=0x79 and i>8: break
pb=base(); own_mon(pb,1,'PIDGEY',20); m=pb.memory; bb=SYM['wPartyMon1']+48
n=20; minexp=int(1.2*n**3-15*n**2+100*n-140); e=minexp+500; m[bb+8]=e>>16; m[bb+9]=(e>>8)&255; m[bb+10]=e&255
mb=SYM['wMoney']; m[mb]=0; m[mb+1]=0x27; m[mb+2]=0x10
granny(pb,1); dep=(MON.get(r(pb,'wBreedMon1Species')),list(party(pb)))
granny(pb,0); got=None
for i,sp in enumerate(party(pb)):
  if sp=='PIDGEY': a=SYM['wPartyMon1']+48*i; got=m[a+8]<<16|m[a+9]<<8|m[a+10]
check('P1-PRO-002 Day-Care through the menu keeps experience',got==e,f'exp before={e} after={got}')
# Hyper Beam vs King's Rock, holder slower
pb=base(); b=SYM['wPartyMon1']; m=pb.memory
m[b+6]=m[SYM['wPlayerID']]; m[b+7]=m[SYM['wPlayerID']+1]; m[b+1]=ITEM['KINGS_ROCK']; m[b+42]=0; m[b+43]=1; m[b+38]=0; m[b+39]=5
wild_battle(pb); acts=[]
for t in range(60):
  for _ in range(60):
    if 'FIGHT' in screen_text(pb): break
    press(pb,'b',wait=30)
  m=pb.memory; e_=SYM['wEnemyMonMoves']; m[e_]=0x3f; m[e_+1]=m[e_+2]=m[e_+3]=0; m[SYM['wEnemyMonPP']]=30
  h=SYM['wEnemyMonHP']; m[h]=3; m[h+1]=0xe7; m[h+2]=3; m[h+3]=0xe7
  hb=SYM['wBattleMonHP']; m[hb]=3; m[hb+1]=0xe7; m[hb+2]=3; m[hb+3]=0xe7
  press(pb,'a',wait=30); press(pb,'a',wait=30); seen=''
  for i in range(40):
    seen+=txt(pb)+' '
    if 'FIGHT' in screen_text(pb) and i>3: break
    press(pb,'b',wait=30)
  S_=seen.upper(); a='HB' if 'USED HYPER BEAM' in S_ else ('RECHARGE' if 'RECHARGE' in S_ else '?')
  if 'FLINCH' in S_: a+='+flinch'
  if 'MISSED' in S_ or 'MISS' in S_: a+='+miss'
  acts.append(a)
twice=sum(1 for i in range(1,len(acts)) if acts[i].startswith('HB') and acts[i-1].startswith('HB') and 'miss' not in acts[i-1])
check("P1-BAT-009 King's Rock never lets Hyper Beam skip its recharge",twice==0 and sum(a.startswith('RECHARGE') for a in acts)>10,f"{len(acts)} turns, repeats={twice}, recharges={sum(a.startswith('RECHARGE') for a in acts)}")
