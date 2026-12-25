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
# the Kanto route and gym trainers, raised in Phase 1.11.13: t_kanto_trainers, t_kanto_gyms
import curve as C_
keys|={k for m in [*C_.R.ROUTES,*C_.G.GYMS] for k in C_.trainers(m)}
check('only the trainers of finished phases changed',diff<=keys and set(old)<=set(new),f'{len(diff)} changed; others: {sorted(diff-keys)[:5]}')
# Every trainer of the maps was reviewed: a battle started by a script is as easy to
# miss as the three that Phase 1.11.14 found at their old levels.
SAME={('RIVAL1','RIVAL1_1_CHIKORITA'),('RIVAL1','RIVAL1_1_CYNDAQUIL'),('RIVAL1','RIVAL1_1_TOTODILE'),   # one starter each, at level 5
 ('SUPER_NERD','STAN'),   # not placed on the map
 ('CAL','CAL2')}          # only a stand-in: his party comes from the Mystery Gift
used={(c,i) for f in os.listdir(f'{ROOT}/maps') if f.endswith('.asm') for c,i in re.findall(r'^\s*(?:trainer|loadtrainer) (\w+), (\w+)',open(f'{ROOT}/maps/{f}').read(),re.M) if i in J.IDS.get(c,[])}
left={t for t in used if old.get(G.key(t))==new[G.key(t)]}
check('no trainer of the maps was left at the level of 1.10.0',left==SAME,f'{len(used)} trainers; left: {sorted(left-SAME)}')
check('trainers keep their names and numbers',all(new[k][0]==old[k][0] for k in old))
bad={t:x for p in G.REGIONS for t in G.trainers(p) for x in [G.problems(t)] if x}
check('every party follows the rules',not bad,f'{len(keys)} parties; {bad}')
for p,(title,lds,_) in G.REGIONS.items():
  for c,i,size in lds: check(f'{p}: {c} has {size} Pokemon',len(new[G.key((c,i))][1])==size)
  gaps={}
  J.play('complete',J.CANON,'Cyndaquil',6,50,each=lambda l,t,mc,ps:gaps.__setitem__(t,J.ace(t)-J.avg([x for _,x in ps])))
  g={t:round(gaps[t]) for t in G.trainers(p) if t in gaps}
  if not g: continue   # the rematches: see t_rematches
  check(f'{p}: trainers are at most 5 levels below the explorer at 50%, and at most 2 above',g and all(-5<=v<=2 for v in g.values()),f'{ {t[1]:v for t,v in g.items()} }')
check('docs/JOHTO_TRAINERS.md is up to date',open(f'{ROOT}/docs/JOHTO_TRAINERS.md').read()==G.document(),'run tools/balance/regions.py')

# leader: (map, x, y in front, badge flag bit, event), gym trainer: (class, id, map, x, y, facing, event)
GAME={'FALKNER1':(('VIOLET_GYM',5,2,0,'EVENT_BEAT_FALKNER'),('BIRD_KEEPER','ROD','VIOLET_GYM',6,6,'right','EVENT_BEAT_BIRD_KEEPER_ROD')),
 'BUGSY1':(('AZALEA_GYM',5,8,1,'EVENT_BEAT_BUGSY'),('BUG_CATCHER','AL','AZALEA_GYM',8,9,'up','EVENT_BEAT_BUG_CATCHER_AL')),
 'WHITNEY1':(('GOLDENROD_GYM',8,4,2,'EVENT_BEAT_WHITNEY'),('LASS','CARRIE','GOLDENROD_GYM',10,13,'left','EVENT_BEAT_LASS_CARRIE')),
 'MORTY1':(('ECRUTEAK_GYM',5,2,3,'EVENT_BEAT_MORTY'),('SAGE','PING','ECRUTEAK_GYM',4,13,'left','EVENT_BEAT_SAGE_PING')),
 'CHUCK1':(('CIANWOOD_GYM',4,2,5,'EVENT_BEAT_CHUCK'),('BLACKBELT_T','YOSHI','CIANWOOD_GYM',3,12,'left','EVENT_BEAT_BLACKBELT_YOSHI')),
 'JASMINE1':(('OLIVINE_GYM',5,4,4,'EVENT_BEAT_JASMINE'),('SAILOR','HARRY','ROUTE_38',25,5,'left','EVENT_BEAT_SAILOR_HARRY')),
 'PRYCE1':(('MAHOGANY_GYM',5,4,6,'EVENT_BEAT_PRYCE'),('BOARDER','BRAD','MAHOGANY_GYM',5,10,'up','EVENT_BEAT_BOARDER_BRAD')),
 'CLAIR1':(('BLACKTHORN_GYM_1F',5,4,7,'EVENT_BEAT_CLAIR'),('COOLTRAINERM','PAUL','BLACKTHORN_GYM_1F',1,15,'up','EVENT_BEAT_COOLTRAINERM_PAUL'))}
def meet(mapc,x,y,face,ev,strong_):
  p=base(hour=12); set_team(p,[('PIDGEY',90 if strong_ else 3)]); m=p.memory
  if strong_:
    for o in range(34,48,2): m[SYM['wPartyMon1']+o]=3; m[SYM['wPartyMon1']+o+1]=0xe7
  setevent(p,'EVENT_OLIVINE_GYM_JASMINE',False)   # Jasmine is back from the lighthouse
  w(p,'wEcruteakGymSceneID',1)   # Morty is back from the Burned Tower
  w(p,'wRepelEffect',250); warp(p,mapc,x,y); press(p,face); press(p,'a',wait=60); seen=None; lost=False; out=0
  for i in range(3000):   # sleep can make a battle long
    t=screen_text(p)
    if r(p,'wBattleMode') and r(p,'wOTPartyCount') and not seen and 'FIGHT' in t:
      seen=[(m[SYM['wOTPartyMon1']+48*k+31],MON.get(m[SYM['wOTPartyMon1']+48*k])) for k in range(r(p,'wOTPartyCount'))]
    # animations switch the RAM bank and can make one reading wrong: the battle
    # is over when several in a row say so
    out=out+1 if seen and not r(p,'wBattleMode') and 'FIGHT' not in t else 0
    if out>=4:
      if getevent(p,ev): break
      lost=lost or 'whited' in t or not strong_
    if lost and not r(p,'wScriptMode') and not r(p,'wBattleMode') and i>200: break
    if 'FIGHT' in t: w(p,'wCurMoveNum',0); press(p,'a',wait=20)
    press(p,'a',wait=20)
  for _ in range(40): press(p,'b',wait=20)
  return p,seen
for p_,(l,g) in GAME.items():
  ld=next(t for q in G.REGIONS for t in G.leaders(q) if t[1]==p_); want=[(a,b) for a,b,_,_ in new[G.key(ld)][1]]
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
  late=ld[0]=='CLAIR'   # she gives the badge only after the Dragon's Den
  check(f'{ld[0]}: the new party appears and a win '+('sets the event, with the badge still to come' if late else 'gives the badge'),seen==want and getevent(p,l[4]) and bool(r(p,'wJohtoBadges')>>l[3]&1)!=late,f'{seen}')
  p,seen=meet(l[0],l[1],l[2],'up',l[4],False)
  check(f'{ld[0]}: a defeat gives no badge and leaves the leader to challenge again',seen==want and not getevent(p,l[4]) and not r(p,'wJohtoBadges')>>l[3]&1,f'{seen}')
  p,seen=meet(*g[2:6],g[6],True); want=[(a,b) for a,b,_,_ in new[G.key(g[:2])][1]]
  check(f'{g[1]}: the new party appears and the flag is set',seen==want and getevent(p,g[6]),f'{seen}')
