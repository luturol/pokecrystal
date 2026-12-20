import sys,io;sys.path.insert(0,sys.argv[1])
from callharness import *
from capture_lib import wild_battle
TAG=SUFFIX; out=[]
pb=base(); wild_battle(pb); buf=io.BytesIO(); pb.save_state(buf); P=new()
def fresh():
  buf.seek(0); P.load_state(buf); return P
def hp(res,sym): return res[sym][0]<<8|res[sym][1]
# Belly Drum: HP below and above half
for cur,label in ((100,'below_half'),(300,'full')):
  p=fresh(); m=p.memory; w(p,'hBattleTurn',0); w(p,'wAttackMissed',0)
  b=SYM['wBattleMonHP']; m[b]=cur>>8; m[b+1]=cur&255; m[b+2]=1; m[b+3]=44
  m[SYM['wPlayerAtkLevel']]=7
  r_=call(p,'BattleCommand_BellyDrum',max_frames=1500,press_a=True,snap=(('wPlayerAtkLevel',1),('wBattleMonHP',2)))
  a,h=r_['wPlayerAtkLevel'][0],hp(r_,'wBattleMonHP')
  if label=='full': check('P1-BAT-002 Belly Drum at full HP: HP halved, Attack raised',h==cur//2 and a>7,f'stage 7->{a} hp {cur}->{h}')
  else: check('P1-BAT-002 Belly Drum below half HP fails: no Attack, no HP',h==cur and a==7,f'stage 7->{a} hp {cur}->{h}')
# Berserk Gene: previous confusion count 0 (= 256 turns) and 7
for prev in (0,7):
  counts=[]
  for k in range(6):
    p=fresh(); m=p.memory
    m[SYM['wPartyMon1']+1]=ITEM['BERSERK_GENE']; w(p,'wBattleMonItem',ITEM['BERSERK_GENE']); w(p,'wCurBattleMon',0)
    m[SYM['wOTPartyMon1']+1]=0; w(p,'wPlayerConfuseCount',prev)
    for _ in range(k): p.tick(1)
    r_=call(p,'HandleBerserkGene',max_frames=1500,press_a=True,snap=(('wPlayerConfuseCount',1),))
    counts.append(r_['wPlayerConfuseCount'][0])
  check(f'P1-BAT-005 Berserk Gene confusion lasts 2-5 turns (previous count {prev})',all(2<=c<=5 for c in counts),counts)
# PRZ/BRN on a switched-in trainer Pokemon (LoadEnemyMon, trainer battle).
# Class 1 (Falkner): DVs 9/10/7/7. Class 0 has none and reads past the table.
for st,label in ((1<<6,'PAR'),(1<<4,'BRN'),(0,'none')):
  p=fresh(); m=p.memory; w(p,'wBattleMode',2); w(p,'wOtherTrainerClass',1); w(p,'wCurOTMon',0); w(p,'wOTPartyCount',1)
  o=SYM['wOTPartyMon1']
  for i in range(48): m[o+i]=0
  m[o]=MONID['PIDGEY']; m[o+31]=20; m[o+32]=st; m[o+34]=0; m[o+35]=50; m[o+36]=0; m[o+37]=50
  for i,v in enumerate((100,100,100,100,100)): m[o+38+2*i]=0; m[o+39+2*i]=v
  w(p,'wTempEnemyMonSpecies',MONID['PIDGEY']); w(p,'wCurPartySpecies',MONID['PIDGEY']); w(p,'wCurPartyLevel',20)
  r_=call(p,'LoadEnemyMon',max_frames=300,snap=(('wEnemyMonAttack',2),('wEnemyMonSpeed',2),('wEnemyMonStatus',1)))
  at,sp=hp(r_,'wEnemyMonAttack'),hp(r_,'wEnemyMonSpeed'); want={'PAR':(26,7),'BRN':(13,30),'none':(26,30)}[label]
  check(f'P1-BAT-008 switched-in {label} Pokemon gets its stat drop',(at,sp)==want and r_.get('returned',True),f'attack={at} speed={sp} expected {want}')
