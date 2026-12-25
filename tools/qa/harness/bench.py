"""Battle benchmarks with legitimate teams (Phase 1.11.1).

bench(...) fights one trainer party of the ROM and returns what happened. The
battle engine, AI, items and experience are the game's own; only the team and
the opponent are chosen by the test. Any trainer can be fought from the same
place: the class and ID are replaced as the battle starts (InitEnemy).

The player attacks with the move of the best expected damage, uses no items
and never switches by choice. Policies:
  basic    sends its Pokemon in party order
  matchup  leads with, and replaces a fainted Pokemon by, the best matchup
"""
import math,sys
from capture_lib import *
sys.path.insert(0,os.path.join(ROOT,'tools','balance'))
import johto as J
R_=J.R; W_=J.W
MV={n:i for n,i in R_.consts('constants/move_constants.asm')}; MVN={i:n for n,i in MV.items()}
CLASSID={c:i for i,c in enumerate(re.findall(r'^\s*trainerclass (\w+)',W_.read('constants/trainer_constants.asm'),re.M))}
EFF={}
for a,b,c in re.findall(r'^\s*db (\w+),\s*(\w+),\s*(SUPER_EFFECTIVE|NOT_VERY_EFFECTIVE|NO_EFFECT)',W_.read('data/types/type_matchups.asm'),re.M):
  EFF[a,b]={'SUPER_EFFECTIVE':2,'NOT_VERY_EFFECTIVE':.5,'NO_EFFECT':0}[c]
def eff(mt,sp):
  e=1
  for t in dict.fromkeys(R_.BASE[sp]['types']): e*=EFF.get((mt,t),1)
  return e
STATS,PP={},{}
for f in os.listdir(f'{ROOT}/data/pokemon/base_stats'):
  t=W_.read('data/pokemon/base_stats/'+f)
  STATS[re.search(r'db (\w+) ; \d+',t).group(1)]=[int(x) for x in re.search(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\n',t).groups()]
for m,pp in re.findall(r'^\s*move (\w+),\s*\w+,\s*\d+,\s*\w+,\s*\d+,\s*(\d+)',W_.read('data/moves/moves.asm'),re.M): PP[m]=int(pp)
DV=(11,10,11,10); HPDV=(DV[0]&1)<<3|(DV[1]&1)<<2|(DV[2]&1)<<1|DV[3]&1
def stat_exp(L): return 100*L   # about 55 per Pokemon beaten, two battles per level
def stats(sp,L):
  bonus=math.ceil(math.sqrt(stat_exp(L)))//4; f=lambda b,dv:((b+dv)*2+bonus)*L//100
  b=STATS[sp]; return [f(b[0],HPDV)+L+10]+[f(x,dv)+5 for x,dv in zip(b[1:],(DV[0],DV[1],DV[2],DV[3],DV[3]))]
def form(sp,L):
  """Evolved by level only: stones, items and friendship are up to the player."""
  while True:
    up=[e for e in R_.EVOS.get(sp,[]) if e[0]=='EVOLVE_LEVEL' and int(e[1])<=L]
    if not up: return sp
    sp=up[0][2]
def power(m,sp):
  d=R_.MOVES[m]; p=R_.FIXED.get(m,d['power']); 
  if d['effect'] in ('EFFECT_MULTI_HIT','EFFECT_POISON_MULTI_HIT'): p*=3
  special=d['type'] in ('FIRE','WATER','GRASS','ELECTRIC','PSYCHIC_TYPE','ICE','DRAGON','DARK')
  return p*d['acc']/100*(1.5 if d['type'] in R_.BASE[sp]['types'] else 1)*STATS[sp][4 if special else 1]/100*(.5 if m in ('HYPER_BEAM',) else 1)
def moves(sp,L):
  """The best four attacks learned by level (and TAUGHT): strongest of each type first."""
  known,s,top=set(TAUGHT.get(sp,())),sp,L
  while s:
    known|={m for l,m in R_.LEARN[s] if l<=top}; pre=R_.PRE.get(s)
    for e in R_.EVOS.get(pre,[]):   # an earlier form learns moves only until it evolves
      if e[2]==s and e[0]=='EVOLVE_LEVEL': top=min(top,int(e[1]))
    s=pre
  atk=sorted((m for m in known if R_.MOVES[m]['power']>1 or m in R_.FIXED) ,key=lambda m:(-power(m,sp),m))
  atk=[m for m in atk if m not in R_.NEVER]
  out=[]
  for m in atk:
    if R_.MOVES[m]['type'] not in [R_.MOVES[x]['type'] for x in out]: out.append(m)
  out=(out+[m for m in atk if m not in out])[:4]
  out+=sorted(m for m in known if m not in out)[:4-len(out)]
  return out
# TMs a player can have at each leader (one copy of each): given by the story, on
# the way, or sold in Goldenrod City. HMs may be known by every Pokemon that can.
LEADERS=['FALKNER','BUGSY','WHITNEY','MORTY','CHUCK','JASMINE','PRYCE','CLAIR','WILL']   # WILL: the whole League
NEW_TMS=dict(BUGSY=['MUD_SLAP'],WHITNEY=['FURY_CUTTER','HEADBUTT','ROLLOUT','DIG','FIRE_PUNCH','ICE_PUNCH','THUNDERPUNCH'],
 MORTY=['ROCK_SMASH'],CHUCK=['SHADOW_BALL'],PRYCE=['DYNAMICPUNCH','IRON_TAIL','THIEF'],CLAIR=['ICY_WIND','SLUDGE_BOMB'],WILL=['DRAGONBREATH','EARTHQUAKE'])
NEW_HMS=dict(WHITNEY=['CUT'],MORTY=['SURF'],CHUCK=['STRENGTH'],PRYCE=['FLY'],CLAIR=['WHIRLPOOL','WATERFALL'])
def available(new,leader): return [x for l in LEADERS[:LEADERS.index(leader)+1 if leader in LEADERS else None] for x in new.get(l,[])]
TAUGHT={}
def teach(team,leader):
  """Give each TM available at this leader to the Pokemon of the team that gains the most from it."""
  TAUGHT.clear(); types=sorted({b for _,b in EFF})
  cover=lambda sp,L:sum(max([power(m,sp)*EFF.get((R_.MOVES[m]['type'],t),1) for m in moves(sp,L)] or [0]) for t in types)
  for sp,_ in team: TAUGHT[sp]=[h for h in available(NEW_HMS,leader) if h in R_.BASE[sp]['tm']]
  for tm in available(NEW_TMS,leader):
    gain=[]
    for sp,L in team:
      if tm not in R_.BASE[sp]['tm']: continue
      old=cover(sp,L); TAUGHT[sp].append(tm); gain.append((cover(sp,L)-old,sp)); TAUGHT[sp].pop()
    if gain and max(gain)[0]>0: TAUGHT[max(gain)[1]].append(tm)
def set_team(p,team,item=0):
  m=p.memory; give_test_mon(p)
  for s,(sp,L,*x) in enumerate(team):
    if s: own_mon(p,s,sp,L)
    b=SYM['wPartyMon1']+48*s; m[b]=MONID[sp]; m[SYM['wPartySpecies']+s]=MONID[sp]; m[b+1]=item
    mv=moves(sp,L)
    for k in range(4): m[b+2+k]=MV[mv[k]] if k<len(mv) else 0; m[b+23+k]=PP[mv[k]] if k<len(mv) else 0
    m[b+6]=m[SYM['wPlayerID']]; m[b+7]=m[SYM['wPlayerID']+1]
    e=x[0] if x else J.exp_at(sp,L)
    for k in range(3): m[b+8+k]=e>>(16-8*k)&255
    se=stat_exp(L)
    for k in range(5): m[b+11+2*k]=se>>8; m[b+12+2*k]=se&255
    m[b+21]=DV[0]<<4|DV[1]; m[b+22]=DV[2]<<4|DV[3]; m[b+27]=100; m[b+31]=L; m[b+32]=0
    st=stats(sp,L)
    for k,v in enumerate([st[0]]+st): m[b+34+2*k]=v>>8; m[b+35+2*k]=v&255
  m[SYM['wPartyCount']]=len(team); m[SYM['wPartySpecies']+len(team)]=255
  w(p,'wOptions',r(p,'wOptions')&~7|1|1<<6)   # fast text, battle style SET
def matchup(sp,L,foe):
  best=max([power(m,sp)*eff(R_.MOVES[m]['type'],foe) for m in moves(sp,L)] or [0])
  return best/max(.5,max(eff(t,sp) for t in R_.BASE[foe]['types']))
def hp(p,s): b=SYM['wPartyMon1']+48*s; return p.memory[b+34]<<8|p.memory[b+35],p.memory[b+36]<<8|p.memory[b+37]
ADDR={}
for l in open(SYMPATH):
  q=l.split()
  if len(q)==2 and re.match(r'[0-9a-f]+:[4-7]',q[0]): b,a=q[0].split(':'); ADDR[q[1]]=(int(b,16),int(a,16))
def bench(tid,team,seed=0,policy='basic',badges=0,share=None,watch=(),kanto=0):
  """Fight PARTY[tid]. team: [(species, level[, exp])]. Returns a dict.

  watch: routines whose calls are counted, in 'seen'."""
  foes=J.party(tid)
  if policy=='matchup': team=sorted(team,key=lambda t:-matchup(t[0],t[1],foes[0][1]))
  p=base(hour=12); set_team(p,team); m=p.memory
  w(p,'wJohtoBadges',(1<<badges)-1); w(p,'wKantoBadges',(1<<kanto)-1)
  if share is not None: w(p,'wPartyExpShareOption',{0:1,25:2,50:3,100:4,60:5}[share])
  for _ in range(seed*7): p.tick(1)
  end=[]
  def init(_): w(p,'wOtherTrainerClass',CLASSID[tid[0]]); w(p,'wOtherTrainerID',J.IDS[tid[0]].index(tid[1])+1)
  def over(_):
    if end: return
    c=r(p,'wCurBattleMon'); h=[list(hp(p,s)) for s in range(len(team))]; h[c][0]=m[SYM['wBattleMonHP']]<<8|m[SYM['wBattleMonHP']+1]
    xp=[int.from_bytes(bytes(m[SYM['wPartyMon1']+48*s+8+k] for k in range(3)),'big') for s in range(len(team))]
    end.append(dict(result=r(p,'wBattleResult')&15,hp=h,exp=xp,foes=r(p,'wOTPartyCount')))
  def send(_):
    if policy!='matchup': return
    foe=MON.get(r(p,'wEnemyMonSpecies')); alive=[s for s in range(len(team)) if hp(p,s)[0]]
    if foe and alive: w(p,'wCurPartyMon',max(alive,key=lambda s:matchup(team[s][0],team[s][1],foe)))
  p.hook_register(*ADDR['InitEnemy'],init,None); p.hook_register(*ADDR['ExitBattle'],over,None)
  p.hook_register(*ADDR['ForcePlayerMonChoice.send_out_pokemon'],send,None)
  w(p,'wRepelEffect',250); warp(p,'VIOLET_GYM',5,2); press(p,'up'); press(p,'a',wait=60)
  seen={}
  for x in watch: p.hook_register(*ADDR[x],lambda x:seen.__setitem__(x,seen.get(x,0)+1),x)
  turns=0
  for _ in range(2500):
    if end: break
    t=screen_text(p)
    if 'FIGHT' in t and 'RUN' in t:
      turns+=1; me=team[r(p,'wCurBattleMon')][0]; me=MON.get(r(p,'wBattleMonSpecies'),me); foe=MON.get(r(p,'wEnemyMonSpecies')); best=(-1,0)
      for k in range(4):
        mv=MVN.get(m[SYM['wBattleMonMoves']+k],'NO_MOVE')
        if mv=='NO_MOVE' or (r(p,'wPlayerDisableCount') and MV[mv]==r(p,'wDisabledMove')) or not m[SYM['wBattleMonPP']+k]&63: continue
        sc=power(mv,me)*(eff(R_.MOVES[mv]['type'],foe) if foe else 1)
        if sc>best[0]: best=(sc,k)
      w(p,'wCurMoveNum',best[1]); press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=20); press(p,'a',wait=40)
    elif 'no will' in t: press(p,'b',wait=20); press(p,'down',wait=20)
    elif 'Stop' in t: press(p,'a',wait=20)   # "Stop learning": a level gained never costs a move
    elif 'forg' in t or 'learn' in t or 'Which move' in t: press(p,'b',wait=20)
    else: press(p,'a',wait=20)
  p.stop(save=False)
  if not end: return dict(win=None,turns=turns,seen=seen)
  e=end[0]
  win=e['result']==0 and any(h[0] for h in e['hp'])
  return dict(win=win,turns=turns,fainted=sum(h[0]==0 for h in e['hp']),hp_left=round(100*sum(h[0] for h in e['hp'])/sum(h[1] for h in e['hp'])),exp=e['exp'],hp=e['hp'],foes=e['foes'],order=[t[0] for t in team],seen=seen)
