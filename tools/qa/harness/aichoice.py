"""How often a trainer picks each move (Phase 1.11.2).

Case(...) prepares a battle state and choices(...) calls the game's own
AIChooseMove many times on it, with the scoring layers of a trainer class.
"""
import io
from collections import Counter
from callharness import *
import bench as B
P=None; READY=None
def ready():
  """A trainer battle at its first menu: two level 25 Pokemon with real stats."""
  global P,READY
  if READY: return
  P=base(hour=12); B.set_team(P,[('PIDGEOTTO',25),('QUILAVA',25)])
  init=lambda _:(w(P,'wOtherTrainerClass',B.CLASSID['WHITNEY']),w(P,'wOtherTrainerID',1))
  P.hook_register(*B.ADDR['InitEnemy'],init,None)
  w(P,'wRepelEffect',250); warp(P,'VIOLET_GYM',5,2); press(P,'up'); press(P,'a',wait=60)
  for _ in range(200):
    if 'FIGHT' in screen_text(P): break
    press(P,'a',wait=20)
  P.hook_deregister(*B.ADDR['InitEnemy']); READY=io.BytesIO(); P.save_state(READY)
TY={}; k=0
for l in open(f'{ROOT}/constants/type_constants.asm'):
  m=re.match(r'\s*const_next (\w+)',l)
  if m: k=int(m.group(1)) if m.group(1).isdigit() else k; continue
  m=re.match(r'\s*const (\w+)',l)
  if m: TY[m.group(1)]=k; k+=1
def pair(p,sym,v): a=SYM[sym]; p.memory[a]=v>>8; p.memory[a+1]=v&255
def choices(cls,moves,enemy='MILTANK',player='PIDGEOTTO',level=25,ehp=1.0,php=1.0,turn=0,pturn=None,pstatus=0,estatus=0,set_={},n=60):
  """Fraction of n decisions for each move. turn: turns the enemy (and the
  player, unless pturn) has already had on the field."""
  ready(); out=Counter()
  for s in range(n):
    READY.seek(0); P.load_state(READY); P.tick(1+s%7); m=P.memory
    for i in range(s): pass
    m[SYM['hRandomAdd']]=(s*73+11)&255; m[SYM['hRandomSub']]=(s*151+7)&255
    w(P,'wTrainerClass',B.CLASSID[cls]); w(P,'wOtherTrainerClass',B.CLASSID[cls]); w(P,'wBattleMode',2)
    for side,sp,hp_,st in (('wEnemyMon',enemy,ehp,estatus),('wBattleMon',player,php,pstatus)):
      v=B.stats(sp,level); t=B.R_.BASE[sp]['types']
      w(P,side+'Species',MONID[sp]); w(P,side+'Level',level); w(P,side+'Type1',TY[t[0]]); w(P,side+'Type2',TY[t[1]]); w(P,side+'Status',st)
      pair(P,side+'HP',max(1,int(v[0]*hp_))); pair(P,side+'MaxHP',v[0])
      for k_,x in zip(('Attack','Defense','Speed','SpclAtk','SpclDef'),v[1:]): pair(P,side+k_,x)
    for i in range(4):
      mv=moves[i] if i<len(moves) else None
      w(P,'wEnemyMonMoves',B.MV[mv] if mv else 0,i); w(P,'wEnemyMonPP',B.PP[mv] if mv else 0,i)
    w(P,'wEnemyTurnsTaken',turn); w(P,'wPlayerTurnsTaken',turn if pturn is None else pturn)
    for k_,v in set_.items(): w(P,k_,v)
    x=call(P,'AIChooseMove',ei=True,max_frames=240,snap=(('wCurEnemyMove',1),))
    out[B.MVN[x['wCurEnemyMove'][0]] if x.get('returned') is not False else 'NO ANSWER']+=1
  return {k_:v/n for k_,v in out.items()}
