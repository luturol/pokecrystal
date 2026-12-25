# Phase 1.11.1: battle benchmarks of the Johto campaign, with the parties the
# progression model (tools/balance/johto.py) expects at each point.
# Usage: t_johto_balance.py <harness> playthrough
#        t_johto_balance.py <harness> leader NAME PART/PARTS
#        t_johto_balance.py <harness> trainers PART/PARTS
#        t_johto_balance.py <harness> sample NAME SHARE TMS PART/PARTS   (see tools/balance/sample.py)
# "playthrough" checks the model against the game: it repeats the reported
# playthrough (Pidgey from level 8 through Sprout Tower, then Falkner) with
# the game's own experience. The other two are slow: they print one RESULT
# line per battle for tools/balance/bench_report.py and check only that every
# battle ran to an end. Whether the results are good is judged in
# docs/BALANCE.md, not here.
import sys,json;sys.path.insert(0,sys.argv[1])
from bench import *
mode=sys.argv[2]
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
def lv(sp,e):
  n=2
  while n<100 and J.exp_at(sp,n+1)<=e: n+=1
  return n
evolved=lambda ps:[(form(s,l),l) for s,l in ps]
BADGES=dict(FALKNER=0,BUGSY=1,WHITNEY=2,MORTY=3,CHUCK=4,JASMINE=5,PRYCE=6,CLAIR=7)

LEAGUE=('WILL','KOGA','BRUNO','KAREN','CHAMPION')
def in_league(name,ps,share):
  """The team when it meets this member: the battles before it, in a row, give experience too."""
  before=LEAGUE[:LEAGUE.index(name)] if name in LEAGUE else (); n=len(ps)
  x=sum((lambda e:e+e//2)(R_.BASE[s]['exp']*l//7) for m_ in before for l,s in J.party((m_,J.IDS[m_][0])))*(1+(n-1)*share/100)/n
  if x: ps=[(s,min(100,lv(s,J.exp_at(s,l)+int(x)))) for s,l in ps]
  return ps

if mode=='playthrough':
  # the model in the game: exact experience of the party share, every setting
  for share in J.SHARES:
    t=('SAGE','LI'); r_=bench(t,[('PIDGEY',13),('QUILAVA',16)],0,share=share)
    full=sum((lambda e:e+e//2)(R_.BASE[s]['exp']*l//7) for l,s in J.party(t))
    part=sum((lambda e:e+e//2)(R_.BASE[s]['exp']*l//7)*share//100 for l,s in J.party(t))
    got=[r_['exp'][0]-J.exp_at('PIDGEY',13),r_['exp'][1]-J.exp_at('QUILAVA',16)]
    check(f'party share {share}%: the game gives the experience of the model',r_['win'] and got==[full,part],f'{got} expected {[full,part]}')
  # the reported playthrough: Party EXP 50%, Pidgey fights all of Sprout Tower.
  # In 1.10.0 it went from level 8 to 13 and then beat Falkner alone (6 of 6).
  pidgey,quil=J.exp_at('PIDGEY',8),J.exp_at('QUILAVA',14); log=[]; want=[pidgey,quil]
  for t in [('SAGE',n) for n in ('CHOW','NICO','EDMOND','JIN','TROY','NEAL','LI')]:
    for l,s in J.party(t):
      e=R_.BASE[s]['exp']*l//7; e+=e//2; want=[want[0]+e,want[1]+e*50//100]
    for seed in range(20):   # Pidgey alone in front: a battle it does not finish by itself is tried again
      r_=bench(t,[('PIDGEY',lv('PIDGEY',pidgey),pidgey),(form('CYNDAQUIL',lv('QUILAVA',quil)),lv('QUILAVA',quil),quil)],seed,share=50)
      if r_['win'] and r_['hp'][0][0]: break
    pidgey,quil=r_['exp']; log.append(f"{t[1]} {lv('PIDGEY',pidgey)}")
  check('Sprout Tower gives Pidgey and the starter the experience of the model',[pidgey,quil]==want,'; '.join(log)+f"; Quilava {lv('QUILAVA',quil)}; {[pidgey,quil]} expected {want}")
  check('the model is deterministic',J.play('explorer',J.CANON,'Totodile',6,50)==J.play('explorer',J.CANON,'Totodile',6,50))
  for L in (13,14):
    rs=[bench(('FALKNER','FALKNER1'),[('PIDGEY',L)],s) for s in range(6)]; won=sum(bool(x['win']) for x in rs)
    print('RESULT',json.dumps(dict(kind='solo_falkner',level=L,wins=won,runs=6)))
    check(f'Falkner is not beaten by a level {L} Pidgey alone, as he was in 1.10.0',won<=1 and all(x['win'] is not None for x in rs),f'{won}/6 won')

def say(kind,leg,opp,cfg,pol,team,seed,x):
  print('RESULT',json.dumps(dict(kind=kind,leg=leg,opp=opp,cfg=cfg,policy=pol,team=[f'{l} {s}' for s,l in team],level=round(sum(l for _,l in team)/len(team),1),seed=seed,
        **{k:x.get(k) for k in ('win','turns','fainted','hp_left','foes')})),flush=True)

if mode=='leader':
  part,parts=map(int,sys.argv[4].split('/'))
  for name in [sys.argv[3]]:
    leg='WILL' if name in LEAGUE else name; tid=(name,J.IDS[name][0]); b=BADGES.get(name,8); bad=n=0
    def at(profile,share,team):
      out={}; J.play(profile,J.CANON,team,6,share,at=lambda ld,ps:out.setdefault(ld,ps)); return evolved(in_league(name,out[leg],share))
    jobs=[]
    for t in J.TEAMS:
      ref=at('explorer',50,t)
      jobs+=[('explorer 50%',pol,ref,s) for pol in ('basic','matchup') for s in range(4)]
      jobs+=[(f'{pr} {sh}%','matchup',at(pr,sh,t),s) for pr,sh in (('necessary',50),('explorer',0),('explorer',25),('explorer',100)) for s in range(2)]
      jobs+=[('alone','basic',[mon],0) for mon in ref]
    for cfg,pol,team,s in jobs[part-1::parts]:
      x=bench(tid,team,s,pol,b); say('leader',leg,name,cfg,pol,team,s,x); n+=1; bad+=x['win'] is None
    check(f'{name} {part}/{parts}: every battle ran to an end',not bad,f'{n} battles')

if mode=='sample':   # 12 battles with each team: a better sample of one leader
  name,share,tms=sys.argv[3],int(sys.argv[4]),sys.argv[5]=='1'; part,parts=map(int,sys.argv[6].split('/')); jobs=[]
  for t in J.TEAMS:
    o={}; J.play('explorer',J.CANON,t,6,share,at=lambda ld,ps:o.setdefault(ld,ps)); jobs+=[(t,evolved(in_league(name,o['WILL' if name in LEAGUE else name],share)),s) for s in range(12)]
  for t,team,s in jobs[part-1::parts]:
    if tms: teach(team,name)
    x=bench((name,J.IDS[name][0]),team,s,'matchup',BADGES.get(name,8)); say('sample',t,name,f'explorer {share}%','matchup',team,s,x)

if mode=='trainers':
  part,parts=map(int,sys.argv[3].split('/')); bad=n=0
  for t in J.TEAMS:
    seen=[]; J.play('complete',J.CANON,t,6,50,each=lambda ld,tid,mc,ps:seen.append((ld,tid,mc,evolved(ps))))
    for i,(ld,tid,mc,team) in enumerate(seen):
      if i%parts!=part-1: continue
      x=bench(tid,team,i%5,'basic',BADGES.get(ld,8)); say('trainer',ld,' '.join(tid),'explorer 50%','basic',team,i%5,x); n+=1; bad+=x['win'] is None
  check(f'trainers {part}/{parts}: every battle ran to an end',not bad and n,f'{n} battles')
