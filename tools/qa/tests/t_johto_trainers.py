# Series 1.11: the rebalanced Johto trainers (tools/balance/regions.py).
# 1. Data: only the trainers of the finished phases changed since 1.10.0, and
#    their parties follow the rules (legal moves, an attack for every Pokemon,
#    no early evolutions, no repeated species, the size approved for leaders).
# 2. Levels: each trainer is near the level the model expects of the player.
# 3. Game: each leader and one gym trainer, met in their own map: the right
#    party appears, a win gives the badge and sets the flag, a defeat does not
#    and the leader can be challenged again.
# Whether the battles are fair is measured by the slow t_johto_* benchmarks.
import sys;sys.path.insert(0,sys.argv[1])
from bench import *
import regions as G
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
old,new=G.before(),G.current()
diff={k for k in new if old.get(k)!=new[k]}; keys=G.all_keys()
check('only the trainers of finished phases changed',diff<=keys and set(old)<=set(new),f'{len(diff)} changed; others: {sorted(diff-keys)[:5]}')
check('trainers keep their names and numbers',all(new[k][0]==old[k][0] for k in old))
bad={t:x for p in G.REGIONS for t in G.trainers(p) for x in [G.problems(t)] if x}
check('every party follows the rules',not bad,f'{len(keys)} parties; {bad}')
for p,(title,leg,ld,size,_) in G.REGIONS.items():
  if ld: check(f'{p}: {ld[0]} has {size} Pokemon',len(new[G.key(ld)][1])==size)
  gaps={}
  J.play('complete',J.CANON,'Cyndaquil',6,50,each=lambda l,t,mc,ps:gaps.__setitem__(t,J.ace(t)-J.avg([x for _,x in ps])))
  g={t:round(gaps[t]) for t in G.trainers(p) if t in gaps}
  check(f'{p}: trainers are at most 5 levels below the explorer at 50%, and at most 2 above',g and all(-5<=v<=2 for v in g.values()),f'{ {t[1]:v for t,v in g.items()} }')
check('docs/JOHTO_TRAINERS.md is up to date',open(f'{ROOT}/docs/JOHTO_TRAINERS.md').read()==G.document(),'run tools/balance/regions.py')

# leader: (map, x, y in front, badge flag bit, event), gym trainer: (class, id, map, x, y, facing, event)
GAME={'1.11.3':(('VIOLET_GYM',5,2,0,'EVENT_BEAT_FALKNER'),('BIRD_KEEPER','ROD','VIOLET_GYM',6,6,'right','EVENT_BEAT_BIRD_KEEPER_ROD')),
 '1.11.4':(('AZALEA_GYM',5,8,1,'EVENT_BEAT_BUGSY'),('BUG_CATCHER','AL','AZALEA_GYM',8,9,'up','EVENT_BEAT_BUG_CATCHER_AL')),
 '1.11.5':(('GOLDENROD_GYM',8,4,2,'EVENT_BEAT_WHITNEY'),('LASS','CARRIE','GOLDENROD_GYM',10,13,'left','EVENT_BEAT_LASS_CARRIE')),
 '1.11.6':(('ECRUTEAK_GYM',5,2,3,'EVENT_BEAT_MORTY'),('SAGE','PING','ECRUTEAK_GYM',4,13,'left','EVENT_BEAT_SAGE_PING'))}
def meet(mapc,x,y,face,ev,strong_):
  p=base(hour=12); set_team(p,[('PIDGEY',90 if strong_ else 3)]); m=p.memory
  if strong_:
    for o in range(34,48,2): m[SYM['wPartyMon1']+o]=3; m[SYM['wPartyMon1']+o+1]=0xe7
  w(p,'wEcruteakGymSceneID',1)   # Morty is back from the Burned Tower
  w(p,'wRepelEffect',250); warp(p,mapc,x,y); press(p,face); press(p,'a',wait=60); seen=None; lost=False
  for i in range(3000):   # sleep can make a battle long
    t=screen_text(p)
    if r(p,'wBattleMode') and r(p,'wOTPartyCount') and not seen and 'FIGHT' in t:
      seen=[(m[SYM['wOTPartyMon1']+48*k+31],MON.get(m[SYM['wOTPartyMon1']+48*k])) for k in range(r(p,'wOTPartyCount'))]
    if seen and not r(p,'wBattleMode'):
      if getevent(p,ev): break
      lost=lost or 'whited' in t or not strong_
    if lost and not r(p,'wScriptMode') and not r(p,'wBattleMode') and i>200: break
    if 'FIGHT' in t: w(p,'wCurMoveNum',0); press(p,'a',wait=20)
    press(p,'a',wait=20)
  for _ in range(40): press(p,'b',wait=20)
  return p,seen
for p_,(l,g) in GAME.items():
  ld=G.REGIONS[p_][2]; want=[(a,b) for a,b,_,_ in new[G.key(ld)][1]]
  p,seen=meet(l[0],l[1],l[2],'up',l[4],True)
  if ld[0]=='WHITNEY':   # she cries: walk away until Bridget speaks, then talk to her again
    cried=not r(p,'wJohtoBadges')>>l[3]&1
    press(p,'down',hold=16,wait=20)
    for _ in range(30): press(p,'a',wait=30)
    for _ in range(2): press(p,'up',hold=16,wait=30)
    for _ in range(80):
      if r(p,'wJohtoBadges')>>l[3]&1 and not r(p,'wScriptMode'): break
      press(p,'a',wait=40)
    check('WHITNEY: no badge while she cries',cried)
  check(f'{ld[0]}: the new party appears and a win gives the badge',seen==want and getevent(p,l[4]) and r(p,'wJohtoBadges')>>l[3]&1,f'{seen}')
  p,seen=meet(l[0],l[1],l[2],'up',l[4],False)
  check(f'{ld[0]}: a defeat gives no badge and leaves the leader to challenge again',seen==want and not getevent(p,l[4]) and not r(p,'wJohtoBadges')>>l[3]&1,f'{seen}')
  p,seen=meet(*g[2:6],g[6],True); want=[(a,b) for a,b,_,_ in new[G.key(g[:2])][1]]
  check(f'{g[1]}: the new party appears and the flag is set',seen==want and getevent(p,g[6]),f'{seen}')
