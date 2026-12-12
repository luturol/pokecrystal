# Phase 1.9.1: party-wide experience.
# Real battles in the emulator; after each one the experience of every party
# slot is compared with values computed here, independently, from the
# Generation II rules (base exp / participants * level / 7, then x1.5 for a
# traded Pokemon, a trainer battle and a Lucky Egg, in that order, each
# rounded down) and the Phase 1.9.1 rule (non-participants get
# PARTY_EXP_SHARE_PERCENT of the sole-participant amount, rounded down).
import sys,os,re;sys.path.insert(0,sys.argv[1])
from capture_lib import *
sys.path.insert(0,os.path.join(ROOT,'tools','kanto_trainers'))
import rebalance as RB_
PCT=int(re.search(r'DEF PARTY_EXP_SHARE_PERCENT EQU (\d+)',open(f'{ROOT}/constants/battle_constants.asm').read()).group(1))
GROWTH={}; BASEXP={}; STATS={}
for f in os.listdir(f'{ROOT}/data/pokemon/base_stats'):
  t=open(f'{ROOT}/data/pokemon/base_stats/{f}').read(); sp=re.search(r'db (\w+) ; \d+',t).group(1)
  GROWTH[sp]=re.search(r'db (GROWTH_\w+)',t).group(1); BASEXP[sp]=int(re.search(r'db (\d+) ; base exp',t).group(1))
  STATS[sp]=[int(x) for x in re.search(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\n',t).groups()]
def exp_at(sp,n):
  g=GROWTH[sp]
  if g=='GROWTH_FAST': return 4*n**3//5
  if g=='GROWTH_MEDIUM_SLOW': return int(6*n**3/5-15*n**2+100*n-140)
  if g=='GROWTH_SLOW': return 5*n**3//4
  if g=='GROWTH_SLIGHTLY_FAST': return 4*n**3//5  # not used by these species
  return n**3
def boost(e): return (e+(e>>1))&0xffff
def reward(base,L,n,traded,trainer,lucky):
  e=(base//n)*L//7
  if traded: e=boost(e)
  if trainer: e=boost(e)
  if lucky: e=boost(e)
  return e
def gexp(p,s): b=SYM['wPartyMon1']+48*s; return p.memory[b+8]<<16|p.memory[b+9]<<8|p.memory[b+10]
def sexp(p,s): b=SYM['wPartyMon1']+48*s; return [p.memory[b+11+2*k]<<8|p.memory[b+12+2*k] for k in range(5)]
MOVEID={n:i for n,i in RB_.consts('constants/move_constants.asm')}
LUCKY=ITEM['LUCKY_EGG']; SHARE=ITEM['EXP_SHARE']
def setup(p,mons):
  """mons: list of dict(sp, L, item=None, traded=False, hp=None, egg=False); slot 0 is the lead."""
  m=p.memory; give_test_mon(p); strong(p,999)
  for s,d in enumerate(mons):
    if s: own_mon(p,s,d['sp'],d['L'])
    b=SYM['wPartyMon1']+48*s
    m[b]=MONID[d['sp']]; m[b+31]=d['L']; m[b+1]=ITEM[d['item']] if d.get('item') else 0
    e=exp_at(d['sp'],d['L']+1)-1 if d.get('near_next') else exp_at(d['sp'],d['L']); m[b+8]=e>>16; m[b+9]=(e>>8)&255; m[b+10]=e&255
    for k in range(10): m[b+11+k]=0
    if d.get('moves'):
      for k,mv in enumerate(d['moves']+[0]*(4-len(d['moves']))): m[b+2+k]=MOVEID[mv] if mv else 0
    if s:
      for o in range(36,48,2): m[b+o]=0; m[b+o+1]=60
      hp=60 if d.get('hp') is None else d['hp']; m[b+34]=0; m[b+35]=hp
    if d.get('traded'): m[b+6]^=0xff
    m[SYM['wPartySpecies']+s]=0xfd if d.get('egg') else MONID[d['sp']]   # EGG
  if mons[0]['L']!=100:
    b=SYM['wPartyMon1']; m[b+31]=mons[0]['L']; e=exp_at(mons[0]['sp'],mons[0]['L']); m[b+8]=e>>16; m[b+9]=(e>>8)&255; m[b+10]=e&255
  m[SYM['wPartyCount']]=len(mons); m[SYM['wPartySpecies']+len(mons)]=0xff
  w(p,'wOptions',r(p,'wOptions')|(1<<6)|(1<<7))
def finish_battle(p):
  for _ in range(400):
    t=screen_text(p)
    if 'FIGHT' in t and 'RUN' in t: w(p,'wCurMoveNum',0); press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=20); press(p,'a',wait=60)
    else: press(p,'a',wait=30)
    if r(p,'wBattleMode')==0 and 'FIGHT' not in screen_text(p) and r(p,'wMapStatus')==2:
      for _ in range(10): press(p,'a',wait=30)
      if r(p,'wBattleMode')==0: return True
  return False
def wild(mons,participants=None,label='',enemy=None):
  p=base(hour=12); setup(p,mons); w(p,'wRepelEffect',0); warp(p,'ROUTE_32',18,16)
  d=['up','down'];k=0
  while k<3000:
    press(p,d[k%2],hold=16,wait=4);k+=1
    if 'FIGHT' in screen_text(p): break
    if r(p,'wBattleMode'):
      for _ in range(30):
        if 'FIGHT' in screen_text(p): break
        press(p,'b',wait=30)
      break
  if enemy:   # replace the wild Pokemon (species, level, base experience), 1 HP left
    w(p,'wEnemyMonSpecies',MONID[enemy[0]]); w(p,'wTempEnemyMonSpecies',MONID[enemy[0]]); w(p,'wEnemyMonLevel',enemy[1]); w(p,'wEnemyMonBaseExp',BASEXP[enemy[0]])
    h=SYM['wEnemyMonHP']; p.memory[h]=0; p.memory[h+1]=1
  sp=MON.get(r(p,'wEnemyMonSpecies')); L=r(p,'wEnemyMonLevel')
  if participants is not None:
    v=0
    for s in participants: v|=1<<s
    w(p,'wBattleParticipantsNotFainted',v)
  e0=[gexp(p,s) for s in range(len(mons))]; s0=[sexp(p,s) for s in range(len(mons))]
  ok=finish_battle(p)
  e1=[gexp(p,s) for s in range(len(mons))]; s1=[sexp(p,s) for s in range(len(mons))]
  return dict(p=p,enemy=(sp,L),ok=ok,gain=[b-a for a,b in zip(e0,e1)],stat=[[b-a for a,b in zip(x,y)] for x,y in zip(s0,s1)],start=e0)
def expected(mons,enemy,participants=(0,),trainer=False):
  sp,L=enemy; base=BASEXP[sp]; holders=[s for s,d in enumerate(mons) if d.get('item')=='EXP_SHARE' and d.get('hp',1)!=0 and not d.get('egg')]
  out=[0]*len(mons); half=base>>1 if holders else base
  for s in participants:
    d=mons[s]; out[s]+=reward(half,L,len(participants),d.get('traded'),trainer,d.get('item')=='LUCKY_EGG')
  for s in holders:
    d=mons[s]; out[s]+=reward(half,L,len(holders),d.get('traded'),trainer,d.get('item')=='LUCKY_EGG')
  got=set(participants)|set(holders)
  for s,d in enumerate(mons):
    if s in got or d.get('egg') or d.get('hp')==0 or d['L']>=100: continue
    out[s]=reward(base,L,1,d.get('traded'),trainer,d.get('item')=='LUCKY_EGG')*PCT//100
  for s,d in enumerate(mons):   # capped at the level 100 experience
    cap=exp_at(d['sp'],100)-(exp_at(d['sp'],d['L']+1)-1 if d.get('near_next') else exp_at(d['sp'],d['L']))
    out[s]=min(out[s],cap) if d['L']<100 else 0
  return out
def run(label,mons,participants=(0,),stat_check=True,enemy=None):
  r_=wild(mons,participants if participants!=(0,) else None,label,enemy)
  want=expected(mons,r_['enemy'],participants)
  ok=r_['ok'] and r_['gain']==want
  if stat_check:   # stat experience only for participants and Exp. Share holders
    sharers=set(participants)|{s for s,d in enumerate(mons) if d.get('item')=='EXP_SHARE'}
    ok=ok and all((any(x) if s in sharers and mons[s].get('hp',1)!=0 and mons[s]['L']<=100 else not any(x)) for s,x in enumerate(r_['stat']) if not mons[s].get('egg'))
  check(f'{label}: experience of every slot is exact',ok,f'enemy={r_["enemy"]} got={r_["gain"]} expected={want}')
  return r_

LEAD=dict(sp='FERALIGATR',L=40)
run('one Pokemon in the party',[LEAD])
r6=run('six Pokemon: lead + five passive (one traded, one with a Lucky Egg)',
       [LEAD,dict(sp='PIDGEY',L=12),dict(sp='RATTATA',L=20,traded=True),dict(sp='SENTRET',L=15,item='LUCKY_EGG'),
        dict(sp='SPINARAK',L=30),dict(sp='HOOTHOOT',L=25)])
run('fainted Pokemon, Egg and level 100 get nothing',
    [LEAD,dict(sp='PIDGEY',L=12,hp=0),dict(sp='TOGEPI',L=5,egg=True),dict(sp='RATTATA',L=100),dict(sp='SENTRET',L=15)])
run('two participants split, the rest passive',[LEAD,dict(sp='PIDGEY',L=12),dict(sp='RATTATA',L=20),dict(sp='SENTRET',L=15)],participants=(0,1))
run('original Exp. Share: holder keeps its share, no passive on top',
    [LEAD,dict(sp='PIDGEY',L=12,item='EXP_SHARE'),dict(sp='RATTATA',L=20)])
# level-ups, move learning and evolution of a passive Pokemon
res=run('passive Pokemon with several level-ups (traded level 2 Clefairy with a Lucky Egg)',
      [LEAD,dict(sp='CLEFAIRY',L=2,traded=True,item='LUCKY_EGG',moves=['POUND','GROWL'])])
p=res['p']; b=SYM['wPartyMon1']+48; lv=p.memory[b+31]; mv=[p.memory[b+2+k] for k in range(4)]
check('passive Pokemon gains two levels at once and learns its level 4 move',lv==4 and MOVEID['ENCORE'] in mv,f'level {lv} moves={mv}')
res=run('passive Pidgey one point from level 18',[LEAD,dict(sp='PIDGEY',L=17,near_next=True)])
check('passive Pidgey reached level 18 and evolved into Pidgeotto after the battle',MON.get(res['p'].memory[SYM['wPartyMon1']+48])=='PIDGEOTTO',f'{MON.get(res["p"].memory[SYM["wPartyMon1"]+48])} level {res["p"].memory[SYM["wPartyMon1"]+48+31]}')
res=run('passive level 99 Pokemon one point from level 100: capped at level 100',[LEAD,dict(sp='RATTATA',L=99,near_next=True)])
check('level 99 Pokemon reached level 100 and its experience stops at the level 100 value',res['p'].memory[SYM['wPartyMon1']+48+31]==100 and gexp(res['p'],1)==exp_at('RATTATA',100),f'level {res["p"].memory[SYM["wPartyMon1"]+48+31]} exp {gexp(res["p"],1)}')
res=run('passive Pokemon with four moves learns a fifth (move replacement)',[LEAD,dict(sp='CLEFAIRY',L=7,near_next=True,moves=['POUND','GROWL','ENCORE','DOUBLESLAP'])])
mv=[res['p'].memory[SYM['wPartyMon1']+48+2+k] for k in range(4)]
check('the replacement prompt was answered and Sing replaced a move',res['p'].memory[SYM['wPartyMon1']+48+31]==8 and MOVEID['SING'] in mv,f'moves={mv}')
run('largest amounts: level 100 Chansey (base 255), traded passive Pokemon with a Lucky Egg',
    [LEAD,dict(sp='RATTATA',L=50,traded=True,item='LUCKY_EGG'),dict(sp='PIDGEY',L=50)],enemy=('CHANSEY',100))
# trainer battle with two opposing Pokemon (Route 6 Pokefan Rex)
p=base(hour=12); mons=[dict(sp='FERALIGATR',L=40),dict(sp='PIDGEY',L=12),dict(sp='RATTATA',L=20,traded=True)]; setup(p,mons)
w(p,'wRepelEffect',250); warp(p,'ROUTE_6',8,12); press(p,'right'); press(p,'a',wait=60)
for _ in range(80):
  if 'FIGHT' in screen_text(p): break
  press(p,'b',wait=40)
foes=[(MON.get(p.memory[SYM['wOTPartyMon1']+48*i]),p.memory[SYM['wOTPartyMon1']+48*i+31]) for i in range(r(p,'wOTPartyCount'))]
e0=[gexp(p,s) for s in range(3)]
ok=finish_battle(p)
gain=[gexp(p,s)-a for s,a in enumerate(e0)]
want=[0,0,0]
for f in foes:
  for s,v in enumerate(expected(mons,f,trainer=True)): want[s]+=v
check('trainer battle against two Pokemon: trainer bonus and a share per opponent',ok and gain==want,f'foes={foes} got={gain} expected={want}')
