# Phase 1.8.4: gameplay balance of the post-Elite Four progression.
# Real battles in the emulator against Kanto Gym Leaders and the Elite Four
# rematch, with legitimate player teams:
#  - six Pokemon of species a Crystal player can have at that point, no
#    legendaries, at the level the experience model expects (docs/BALANCE.md);
#  - stats from the Generation II formula (base stats, DVs 11/10/11/10, stat
#    experience growing with level), legal moves for that level, full HP/PP;
#  - the player picks the move with the best expected damage (type chart,
#    STAB, accuracy), sends the next healthy Pokemon when one faints, and uses
#    no items (so results are a lower bound for a real player).
# Usage: t_balance.py <harness> [scenario,...] [seeds]
# hp_left and fainted are read when a won battle ends (party RAM is only up to
# date then); a lost battle counts as 0% with all six fainted.
# Prints one RESULT line per battle and checks only that every battle ran to
# an end; whether the results are acceptable is judged in docs/BALANCE.md.
import sys,os,re,math,json;sys.path.insert(0,sys.argv[1])
from capture_lib import *
sys.path.insert(0,os.path.join(ROOT,'tools','kanto_trainers'))
import rebalance as RB_
MV={n:i for n,i in RB_.consts('constants/move_constants.asm')}
MVN={i:n for n,i in MV.items()}
TYPES={}
for n,i in RB_.consts('constants/type_constants.asm'): TYPES[n]=i
EFF={}
for l in open(f'{ROOT}/data/types/type_matchups.asm'):
  m=re.match(r'\s*db (\w+),\s*(\w+),\s*(\w+)',l)
  if m and m.group(3) in ('SUPER_EFFECTIVE','NOT_VERY_EFFECTIVE','NO_EFFECT'):
    EFF[(m.group(1),m.group(2))]={'SUPER_EFFECTIVE':2,'NOT_VERY_EFFECTIVE':0.5,'NO_EFFECT':0}[m.group(3)]
def eff(mt,defender):
  e=1
  for t in dict.fromkeys(RB_.BASE[defender]['types']): e*=EFF.get((mt,t),1)
  return e
GROWTH={}
for f in os.listdir(f'{ROOT}/data/pokemon/base_stats'):
  t=open(f'{ROOT}/data/pokemon/base_stats/{f}').read()
  GROWTH[re.search(r'db (\w+) ; \d+',t).group(1)]=re.search(r'db (GROWTH_\w+)',t).group(1)
def exp_at(sp,n):
  g=GROWTH[sp]
  if g=='GROWTH_FAST': return 4*n**3//5
  if g=='GROWTH_MEDIUM_SLOW': return int(6*n**3/5-15*n**2+100*n-140)
  if g=='GROWTH_SLOW': return 5*n**3//4
  return n**3
STATS={}
for f in os.listdir(f'{ROOT}/data/pokemon/base_stats'):
  t=open(f'{ROOT}/data/pokemon/base_stats/{f}').read()
  sp=re.search(r'db (\w+) ; \d+',t).group(1)
  STATS[sp]=[int(x) for x in re.search(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\n',t).groups()]  # hp atk def spd sat sdf
DV=dict(atk=11,df=10,spd=11,spc=10)
HPDV=((DV['atk']&1)<<3)|((DV['df']&1)<<2)|((DV['spd']&1)<<1)|(DV['spc']&1)
def calc(sp,L,se):
  b=STATS[sp]; bonus=math.ceil(math.sqrt(se))//4
  f=lambda base,dv: ((base+dv)*2+bonus)*L//100
  hp=f(b[0],HPDV)+L+10
  return [hp,f(b[1],DV['atk'])+5,f(b[2],DV['df'])+5,f(b[3],DV['spd'])+5,f(b[4],DV['spc'])+5,f(b[5],DV['spc'])+5]

TEAMS={'A':['FERALIGATR','AMPHAROS','ESPEON','MACHAMP','PIDGEOT','VILEPLUME'],
       'B':['TYPHLOSION','LAPRAS','ALAKAZAM','HERACROSS','DONPHAN','GENGAR']}
def set_team(p,team,L):
  m=p.memory; give_test_mon(p)
  for s,sp in enumerate(team):
    if s: own_mon(p,s,sp,L)
    b=SYM['wPartyMon1']+48*s
    m[b]=MONID[sp]; m[SYM['wPartySpecies']+s]=MONID[sp]; m[b+1]=0
    moves=RB_.moveset(sp,L)
    for k,mv in enumerate(moves): m[b+2+k]=MV[mv]
    for k,mv in enumerate(moves):
      pp=next((int(x) for x in [re.search(rf'move {mv},\s*\w+,\s*\d+,\s*\w+,\s*\d+,\s*(\d+)',MOVESRC).group(1)]) ,0) if mv!='NO_MOVE' else 0
      m[b+23+k]=pp
    e=exp_at(sp,L); m[b+8]=e>>16; m[b+9]=(e>>8)&255; m[b+10]=e&255
    se=min(65535,400*L)
    for k in range(5): m[b+11+2*k]=se>>8; m[b+12+2*k]=se&255
    m[b+21]=(DV['atk']<<4)|DV['df']; m[b+22]=(DV['spd']<<4)|DV['spc']
    m[b+27]=255; m[b+31]=L; m[b+32]=0
    st=calc(sp,L,se)
    for k,v in enumerate([st[0],st[0]]+st[1:]): m[b+34+2*k]=v>>8; m[b+35+2*k]=v&255
  m[SYM['wPartyCount']]=len(team); m[SYM['wPartySpecies']+len(team)]=0xff
  w(p,'wOptions',r(p,'wOptions')|(1<<6))          # battle style SET, as most players use
MOVESRC=open(f'{ROOT}/data/moves/moves.asm').read()
def best_slot(p,team):
  cur=r(p,'wCurBattleMon'); me=team[cur]; foe=MON.get(r(p,'wEnemyMonSpecies'))
  best=(-1,0)
  for k in range(4):
    mv=MVN.get(p.memory[SYM['wBattleMonMoves']+k],'NO_MOVE'); pp=p.memory[SYM['wBattleMonPP']+k]&0x3f
    if mv=='NO_MOVE' or pp==0: continue
    d=RB_.MOVES[mv]; pw=RB_.FIXED.get(mv,d['power'])
    if d['effect'] in ('EFFECT_MULTI_HIT','EFFECT_POISON_MULTI_HIT'): pw*=3
    sc=pw*d['acc']/100*(1.5 if d['type'] in RB_.BASE[me]['types'] else 1)*(eff(d['type'],foe) if foe else 1)
    if mv in ('HYPER_BEAM',): sc*=0.6
    if pw==0: sc=0.01
    if sc>best[0]: best=(sc,k)
  return best[1]
WORST=[0,1.0]
def fight(p,team,won):
  turns=0; WORST[0]=0; WORST[1]=1.0
  for it in range(1500):
    hp,mx,fainted=party_state(p,team)
    if mx: WORST[0]=max(WORST[0],fainted); WORST[1]=min(WORST[1],hp/mx)
    t=screen_text(p)
    if won(p) and r(p,'wBattleMode')==0 and 'FIGHT' not in t: return True,turns
    if 'whited out' in t or 'out of useable' in t or (mx and fainted==len(team)): return False,turns   # lost: every Pokemon fainted
    if 'FIGHT' in t and 'RUN' in t:
      turns+=1
      w(p,'wCurMoveNum',best_slot(p,team))
      press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=20); press(p,'a',wait=60)
    elif 'no will' in t: press(p,'b',wait=20); press(p,'down',wait=20)
    elif 'Choose a' in t or 'SWITCH' in t or 'Which' in t: press(p,'a',wait=30)
    else: press(p,'a',wait=30)
  return None,turns
def party_state(p,team):
  hp=sum(p.memory[SYM['wPartyMon1']+48*s+34]<<8|p.memory[SYM['wPartyMon1']+48*s+35] for s in range(len(team)))
  mx=sum(p.memory[SYM['wPartyMon1']+48*s+36]<<8|p.memory[SYM['wPartyMon1']+48*s+37] for s in range(len(team)))
  fainted=sum((p.memory[SYM['wPartyMon1']+48*s+34]<<8|p.memory[SYM['wPartyMon1']+48*s+35])==0 for s in range(len(team)))
  return hp,mx,fainted

KB={'BROCK':0,'MISTY':1,'LT_SURGE':2,'ERIKA':3,'JANINE':4,'SABRINA':5,'BLAINE':6,'BLUE':7}
# leader: (map, x, y to talk from, facing)
LEADERS={'LT_SURGE':('VERMILION_GYM',5,3,'up'),'MISTY':('CERULEAN_GYM',5,4,'up'),'ERIKA':('CELADON_GYM',5,4,'up'),
         'SABRINA':('SAFFRON_GYM',9,9,'up'),'BLAINE':('SEAFOAM_GYM',5,3,'up'),'BROCK':('PEWTER_GYM',5,2,'up'),
         'BLUE':('VIRIDIAN_GYM',5,4,'up'),'JANINE':('FUCHSIA_GYM',2,10,'left')}
E4=[('WILLS_ROOM','EVENT_BEAT_ELITE_4_WILL'),('KOGAS_ROOM','EVENT_BEAT_ELITE_4_KOGA'),('BRUNOS_ROOM','EVENT_BEAT_ELITE_4_BRUNO'),
    ('KARENS_ROOM','EVENT_BEAT_ELITE_4_KAREN')]
def battle_leader(name,teamkey,L,seed):
  mapc,x,y,face=LEADERS[name]
  p=base(hour=12); set_team(p,TEAMS[teamkey],L)
  w(p,'wJohtoBadges',0xff); w(p,'wKantoBadges',0 if name!='BLUE' else 0x7f)
  for _ in range(seed): p.tick(1)
  setevent(p,'EVENT_VIRIDIAN_GYM_BLUE',False); setevent(p,'EVENT_TRAINERS_IN_CERULEAN_GYM',False)   # leaders present
  w(p,'wRepelEffect',250); warp(p,mapc,x,y); press(p,face); press(p,'a',wait=60)
  bit=KB[name]
  ok,turns=fight(p,TEAMS[teamkey],lambda q: r(q,'wKantoBadges')>>bit&1)
  return ok,turns,(party_state(p,TEAMS[teamkey]) if ok else (0,100,len(TEAMS[teamkey])))
def battle_e4(member,teamkey,L,seed):
  p=base(hour=12); set_team(p,TEAMS[teamkey],L)
  w(p,'wJohtoBadges',0xff); w(p,'wKantoBadges',0xff); setevent(p,'EVENT_BEAT_ELITE_FOUR')
  for _ in range(seed): p.tick(1)
  rooms=dict(E4); rooms['LANCES_ROOM']='EVENT_BEAT_CHAMPION_LANCE'
  mapc=member; ev=rooms[member]
  if mapc=='LANCES_ROOM':
    warp(p,mapc,5,9); p.tick(60)
    for _ in range(40):
      if 'FIGHT' in screen_text(p): break
      press(p,'up',hold=16,wait=8); press(p,'b',wait=20)
  else:
    warp(p,mapc,5,17); p.tick(60)
    for _ in range(60):
      if r(p,'wYCoord')==8 and r(p,'wXCoord')==5: break
      press(p,'up' if r(p,'wXCoord')==5 else 'right',hold=16,wait=8); press(p,'b',wait=20)
    press(p,'up'); press(p,'a',wait=60)
  ok,turns=fight(p,TEAMS[teamkey],lambda q: getevent(q,ev))
  return ok,turns,(party_state(p,TEAMS[teamkey]) if ok else (0,100,len(TEAMS[teamkey])))

SCEN=json.loads(os.environ.get('QA_BALANCE','null') or 'null') or [
  # (label, kind, opponent, team, player level)
  ('Lt. Surge, gym taken first', 'leader','LT_SURGE','A',67), ('Lt. Surge, gym taken first', 'leader','LT_SURGE','B',67),
  ('Misty, early', 'leader','MISTY','A',67), ('Misty, early', 'leader','MISTY','B',67),
  ('Erika, early', 'leader','ERIKA','A',69), ('Erika, early', 'leader','ERIKA','B',69),
  ('Sabrina, early', 'leader','SABRINA','A',69), ('Sabrina, early', 'leader','SABRINA','B',69),
  ('Janine, after the intermediate routes','leader','JANINE','A',74), ('Janine, after the intermediate routes','leader','JANINE','B',74),
  ('Blaine, late', 'leader','BLAINE','A',77), ('Brock, late', 'leader','BROCK','B',76),
  ('Blue, last gym', 'leader','BLUE','A',78), ('Blue, last gym', 'leader','BLUE','B',78),
  ('Will rematch', 'e4','WILLS_ROOM','A',80), ('Karen rematch','e4','KARENS_ROOM','B',81),
  ('Lance rematch', 'e4','LANCES_ROOM','A',81), ('Lance rematch','e4','LANCES_ROOM','B',81)]
only=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else None
seeds=int(sys.argv[3]) if len(sys.argv)>3 else 2
ran=0
for label,kind,opp,team,L in SCEN:
  if only and opp not in only: continue
  for sd in range(seeds):
    ok,turns,(hp,mx,fainted)=(battle_leader if kind=='leader' else battle_e4)(opp,team,L,sd*7)
    print(f'RESULT {json.dumps(dict(label=label,opp=opp,team=team,level=L,seed=sd,win=ok,turns=turns,hp_left=round(hp/mx*100) if mx else 0,fainted=fainted))}',flush=True)
    ran+=1
    check(f'{label}: team {team} at {L} vs {opp} (seed {sd}) ran to an end',ok is not None,f'win={ok} turns={turns} fainted={fainted} hp left={round(hp/mx*100) if mx else 0}%')
