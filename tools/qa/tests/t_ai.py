# Trainer AI fixes of Phase 1.5.5: AI routines called with prepared battle RAM.
import sys,io,re;sys.path.insert(0,sys.argv[1])
from callharness import *
from capture_lib import wild_battle
MV={};k=0
for l in open(f'{ROOT}/constants/move_constants.asm'):
  m=re.match(r'\s*const (\w+)',l)
  if m: MV[m.group(1)]=k; k+=1
TY={}
k=0
for l in open(f'{ROOT}/constants/type_constants.asm'):
  m=re.match(r'\s*const (\w+)',l); m2=re.match(r'\s*const_def\s*(\d+)?',l); mn=re.match(r'\s*const_next (\d+)',l)
  if mn: k=int(mn.group(1)); continue; m3=re.match(r'DEF (\w+) EQU const_value',l)
  if m2: k=int(m2.group(1) or 0)
  elif m: TY[m.group(1)]=k; k+=1
out=[]
pb=base(); wild_battle(pb); buf=io.BytesIO(); pb.save_state(buf); P=new()
def fresh(seed=0):
  buf.seek(0); P.load_state(buf)
  for _ in range(seed): P.tick(1)
  return P
def setup(p,moves,trainer=True):
  m=p.memory
  if trainer: w(p,'wBattleMode',2)
  for i in range(4): w(p,'wEnemyMonMoves',MV[moves[i]] if i<len(moves) else 0,i)
  for i in range(4): w(p,'wEnemyAIMoveScores',20,i)
SC=('wEnemyAIMoveScores',4)
def stat(name,fn,n=30):
  res=[tuple(fn(s)) for s in range(n)]
  from collections import Counter
  out.append(f'{name}: '+', '.join(f'{k}x{v}' for k,v in sorted(Counter(res).items())))
# AI-002 Nightmare vs paralysis (AI_Basic)
for st,l in ((1<<6,'PAR'),(2,'SLP'),(0,'none')):
  p=fresh(); setup(p,['NIGHTMARE','TACKLE']); w(p,'wBattleMonStatus',st); w(p,'wPlayerSubStatus1',0)
  out.append(f"AI002/nightmare/{l}: scores={call(p,'AI_Basic',snap=(SC,))[SC[0]][:2]}")
# AI-003 Future Sight pending
for c in (0,3):
  p=fresh(); setup(p,['FUTURE_SIGHT','TACKLE']); w(p,'wEnemyFutureSightCount',c); w(p,'wEnemyScreens',0)
  out.append(f"AI003/futuresight/count{c}: scores={call(p,'AI_Basic',snap=(SC,))[SC[0]][:2]}")
# AI-001 Sunny Day with Solar Beam / Flamethrower / none
for mv in ('SOLARBEAM','FLAMETHROWER','TACKLE'):
  def f(s,mv=mv):
    p=fresh(s); setup(p,['SUNNY_DAY',mv]); w(p,'wBattleMonType1',TY['NORMAL']); w(p,'wBattleMonType2',TY['NORMAL'])
    m=p.memory; b=SYM['wBattleMonHP']; m[b]=0;m[b+1]=100;m[b+2]=0;m[b+3]=100
    return call(p,'AI_Smart',max_frames=300,snap=(SC,))[SC[0]][:1]
  stat(f'AI001/sunnyday+{mv}',f)
# AI-006 Mean Look: enemy toxic vs player toxic
for es,ps,l in ((1,0,'enemy_toxic'),(0,1,'player_toxic')):
  def f(s,es=es,ps=ps):
    p=fresh(s); setup(p,['MEAN_LOOK','TACKLE']); w(p,'wEnemySubStatus5',es); w(p,'wPlayerSubStatus5',ps); w(p,'wPlayerSubStatus1',0)
    w(p,'wPartyCount',2); m=p.memory; b=SYM['wPartyMon2']; m[b]=1; m[b+34]=0; m[b+35]=50
    return call(p,'AI_Smart',max_frames=300,snap=(SC,))[SC[0]][:1]
  stat(f'AI006/meanlook/{l}',f)
# AI-006 Conversion2 after the player used Ember against a Grass enemy / before any move
for last,l in (('EMBER','ember_vs_grass'),(None,'no_move_yet')):
  def f(s,last=last):
    p=fresh(s); setup(p,['CONVERSION2','TACKLE']); w(p,'wLastPlayerMove',MV[last] if last else 0)
    w(p,'wEnemyMonType1',TY['GRASS']); w(p,'wEnemyMonType2',TY['GRASS'])
    return call(p,'AI_Smart',max_frames=300,snap=(SC,))[SC[0]][:1]
  stat(f'AI006/conversion2/{l}',f)
# AI-008 Cautious: two residual moves
def f(s):
  p=fresh(s); setup(p,['LEECH_SEED','THUNDER_WAVE','TACKLE']); w(p,'wEnemyTurnsTaken',1)
  return call(p,'AI_Cautious',max_frames=300,snap=(SC,))[SC[0]][:3]
stat('AI008/cautious',f,60)
# AI-005 CheckTypeMatchup with a=FIRE against Grass while the current move is Normal
p=fresh(); w(p,'hBattleTurn',1); w(p,'wEnemyMoveStruct',TY['NORMAL'],3)
m=p.memory; m[SYM['wBaseType']]=TY['GRASS']; m[SYM['wBaseType']+1]=TY['GRASS']
r_=call(p,'CheckTypeMatchup',regs={'A':TY['FIRE'],'HL':SYM['wBaseType']},snap=(('wTypeMatchup',1),))
out.append(f"AI005/CheckTypeMatchup(FIRE vs GRASS): matchup={r_['wTypeMatchup'][0]} (10=neutral, 20=super)")
# AI-004 AI_HealStatus: confusion, Nightmare, paralysis speed
p=fresh(); m=p.memory; w(p,'wBattleMode',2); w(p,'wCurOTMon',0)
w(p,'wEnemyMonStatus',1<<6); w(p,'wEnemyConfuseCount',3); w(p,'wEnemySubStatus3',1<<7); w(p,'wEnemySubStatus1',1)
sp=(m[SYM['wEnemyStats']+4]<<8)|m[SYM['wEnemyStats']+5]; q=max(sp//4,1); m[SYM['wEnemyMonSpeed']]=q>>8; m[SYM['wEnemyMonSpeed']+1]=q&255
r_=call(p,'AI_HealStatus',max_frames=300,snap=(('wEnemySubStatus3',1),('wEnemySubStatus1',1),('wEnemyConfuseCount',1),('wEnemyMonSpeed',2)))
out.append(f"AI004/healstatus: sub3={r_['wEnemySubStatus3'][0]:#x} sub1={r_['wEnemySubStatus1'][0]:#x} confuse={r_['wEnemyConfuseCount'][0]} speed {q}->{r_['wEnemyMonSpeed'][0]<<8|r_['wEnemyMonSpeed'][1]} (unparalyzed {sp})")
# AI-004 AI_TryItem pointer never reaches the base reward
hits=[]
p=fresh(); w(p,'wBattleMode',2); w(p,'wInBattleTowerBattle',0); w(p,'wEnemyTrainerItem1',0); w(p,'wEnemyTrainerItem2',ITEM['FULL_RESTORE'])
w(p,'wEnemyTrainerBaseReward',ITEM['X_SPEED']); w(p,'wTrainerClass',1); w(p,'wOTPartyCount',1)
reads=set()
def hk(c): reads.add(p.register_file.D<<8|p.register_file.E)
b,a=BANKSYM['AI_TryItem.loop']; a+=3; p.hook_register(b,a,hk,None)
call(p,'AI_TryItem',max_frames=600,press_a=True)
p.hook_deregister(b,a)
out.append(f"AI004/tryitem: de at loop reads item2 slot as item1 (so item2+1 = base reward is checked)={SYM['wEnemyTrainerItem1']+1 in reads}  ({sorted(hex(x) for x in reads)})")
# AI-010 wild Teleport: enemy level 5 vs player level 100
def f(s):
  p=fresh(s); w(p,'hBattleTurn',1); w(p,'wBattleMode',1); w(p,'wCurPartyLevel',5); w(p,'wBattleMonLevel',100); w(p,'wForcedSwitch',0)
  r_=call(p,'BattleCommand_Teleport',max_frames=600,press_a=True,snap=(('wForcedSwitch',1),))
  return ('fled' if r_['wForcedSwitch'][0] else 'failed',)
stat('AI010/teleport L5 vs L100',f,40)
import re as _re
L={x.split(':')[0]:x for x in out}
def has(k,sub): return sub in L.get(k,'')
check('P2-AI-002 Nightmare discouraged against a paralyzed player',has('AI002/nightmare/PAR','[30, 20]'),L.get('AI002/nightmare/PAR'))
check('P2-AI-002 Nightmare kept against a sleeping player',has('AI002/nightmare/SLP','[20, 20]'),L.get('AI002/nightmare/SLP'))
check('P2-AI-003 Future Sight discouraged while pending',has('AI003/futuresight/count3','[30, 20]'),L.get('AI003/futuresight/count3'))
check('P2-AI-001 Sunny Day encouraged with Solar Beam',has('AI001/sunnyday+SOLARBEAM','(19,)') and not has('AI001/sunnyday+SOLARBEAM','(23,)'),L.get('AI001/sunnyday+SOLARBEAM'))
check('P2-AI-006 Mean Look not encouraged by its own poison',not has('AI006/meanlook/enemy_toxic','(17,)'),L.get('AI006/meanlook/enemy_toxic'))
check("P2-AI-006 Mean Look encouraged by the player's poison",has('AI006/meanlook/player_toxic','(17,)'),L.get('AI006/meanlook/player_toxic'))
check('P2-AI-006 Conversion2 encouraged after a super effective player move',has('AI006/conversion2/ember_vs_grass','(19,)'),L.get('AI006/conversion2/ember_vs_grass'))
# Each residual move is discouraged 90% of the time, so (20, 20, 20) is possible
# (1%). The bug never discouraged the second move together with the first.
_both=re.search(r'\(21, 21, 20\)x(\d+)',L.get('AI008/cautious',''))
check('P2-AI-008 Cautious AI checks every residual move',_both and int(_both.group(1))>=36,L.get('AI008/cautious'))
check('P2-AI-005 CheckTypeMatchup uses the type passed in a',has('AI005/CheckTypeMatchup(FIRE vs GRASS)','matchup=20'),L.get('AI005/CheckTypeMatchup(FIRE vs GRASS)'))
m_=_re.search(r'sub3=(\S+) sub1=(\S+) confuse=(\d+) speed \d+->(\d+) \(unparalyzed (\d+)\)',L.get('AI004/healstatus',''))
check('P2-AI-004 Full Heal cures confusion and Nightmare and restores Speed',m_ and m_.group(1)=='0x0' and m_.group(2)=='0x0' and m_.group(3)=='0' and m_.group(4)==m_.group(5),L.get('AI004/healstatus'))
check('P2-AI-004 item loop never reaches the base reward',has('AI004/tryitem','=False'),L.get('AI004/tryitem'))
check('P2-AI-010a a much weaker wild Pokemon does not always Teleport away',has('AI010/teleport L5 vs L100','failed') and has('AI010/teleport L5 vs L100','fled'),L.get('AI010/teleport L5 vs L100'))
