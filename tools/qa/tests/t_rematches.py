# Phase 1.11.12: the Pokegear rematches. Usage: t_rematches.py <harness> data
#                                             t_rematches.py <harness> PART/PARTS
# data: the scripts and parties of the 24 trainers, read from the source: every
#       team can be reached, each one is stronger than the one before, and the
#       levels fit the moment of the story that unlocks them.
# parts: in the game, for each trainer: a save that was already at the last team
#       fights it once more and then gets the team for 16 badges; with 15 badges
#       it keeps the last one. The gifts of the last team are not lost.
import sys;sys.path.insert(0,sys.argv[1])
from lib import *
import glob
sys.path.insert(0,os.path.join(ROOT,'tools','balance'))
import regions as G, johto as J, world as W
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
# player level the model expects (explorer, 50%) when each condition can first be true
LEVEL=dict(ENGINE_FLYPOINT_GOLDENROD=29,ENGINE_FLYPOINT_ECRUTEAK=34,ENGINE_FLYPOINT_OLIVINE=38,ENGINE_FLYPOINT_CIANWOOD=45,ENGINE_FLYPOINT_MAHOGANY=49,
 ENGINE_FLYPOINT_LAKE_OF_RAGE=50,EVENT_CLEARED_ROCKET_HIDEOUT=53,EVENT_CLEARED_RADIO_TOWER=59,ENGINE_FLYPOINT_BLACKTHORN=59,EVENT_BEAT_ELITE_FOUR=68,
 EVENT_RESTORED_POWER_TO_KANTO=72,NUM_BADGES=87)
cur=G.current(); R=[]
for f in sorted(glob.glob(f'{ROOT}/maps/*.asm')):
  s=open(f).read()
  for m in re.finditer(r'^(Trainer\w+):\n\ttrainer (\w+), (\w+), (EVENT_\w+)(.*?)(?=^Trainer\w+:|\Z)',s,re.S|re.M):
    v=re.search(r'\treadmem (w\w+FightCount)\n((?:\tifequal \d+, \.\w+\n)+)(.*)',m[5],re.S)
    if not v: continue
    order=[(int(a),b) for a,b in re.findall(r'ifequal (\d+), \.(\w+)',v[2])]
    gate=dict(re.findall(r'\.(Fight\d):[^\n]*\n\t(?:checkevent|checkflag|readvar VAR_BADGES\n\tifequal) (\w+)',v[3]))
    load={a:(c,i,int(n) if n else None) for a,c,i,n in re.findall(r'\.(LoadFight\d):\n\tloadtrainer (\w+), (\w+)\n\tstartbattle\n\treloadmapafterbattle\n(?:\tloadmem \w+, (\d+)\n)?',v[3])}
    x,y,hide=re.search(rf'object_event\s+(\d+),\s*(\d+),.*{m[1]}, (\S+)',s).groups()
    R.append(dict(name=v[1][1:-10],var=v[1],map=W.CONST[os.path.basename(f)[:-4]],at=(int(x),int(y)),event=m[4],hide=hide,order=order,gate=gate,load=load))
key=lambda c,i: cur[G.key((c,i))][1]
if sys.argv[2]=='data':
  check('24 trainers have rematch scripts',len(R)==24,' '.join(t['name'] for t in R))
  bad=[]
  for t in R:
    N=len(t['load'])-1
    if t['order']!=[(k,f'Fight{k}') for k in range(N,0,-1)]+[(0,'LoadFight0')] or [t['load'][f'LoadFight{k}'][2] for k in range(N+1)]!=[*range(1,N+1),None] or t['gate'].get(f'Fight{N}')!='NUM_BADGES': bad.append((t['name'],t['order'],t['load']))
  check('each fight leads to the next one, up to the team for 16 badges',not bad,str(bad[:1]))
  bad=[]; weak=[]; rows=[]
  for t in R:
    N=len(t['load'])-1; prev=max(l for l,*_ in key(*t['load']['LoadFight0'][:2]))
    for k in range(1,N+1):
      ms=key(*t['load'][f'LoadFight{k}'][:2]); a=max(l for l,*_ in ms); g=a-LEVEL[t['gate'][f'Fight{k}']]; rows.append(g)
      if a<=prev: weak.append((t['name'],k,prev,a))
      if not -4<=g<=1: bad.append((t['name'],k,g))
      prev=a
  check('each team has a higher level than the one before',not weak,str(weak))
  check('teams are at most 4 levels below the player who unlocks them, and at most 1 above',not bad,f'{len(rows)} teams, {min(rows)} to {max(rows)}; {bad}')
  sys.exit()
from capture_lib import *
import bench as B
part,parts=map(int,sys.argv[2].split('/'))
def r(p,sym,off=0):
  """Read from WRAM bank 1: battle animations switch the bank for many frames."""
  a=SYM[sym]+off; return p.memory[1,a] if 0xd000<=a<0xe000 else p.memory[a]
def spot(t):
  """A free tile next to the trainer, and the key that faces it."""
  m=W.Map(t['map']); x,y=t['at']; busy={(int(a),int(b)) for a,b in re.findall(r'object_event\s+(\d+),\s*(\d+)',m.src)}|{(int(a),int(b)) for a,b in re.findall(r'(?:warp|coord)_event\s+(\d+),\s*(\d+)',m.src)}
  for dx,dy,k in ((0,1,'up'),(0,-1,'down'),(-1,0,'right'),(1,0,'left')):
    a,b=x+dx,y+dy
    if 0<=b<m.h and 0<=a<m.w and (a,b) not in busy and W.PERM[m.c[b][a]]=='LAND' and not (0xa0<=m.c[b][a]<0xb8): return a,b,k
def run(t,count,badges):
  """Talk to the trainer when the rematch is ready. Returns (party, count after, ready flag after)."""
  p=base(hour=12); B.set_team(p,[('MEWTWO',100)]); m=p.memory; w(p,'wRepelEffect',250)
  for o in range(34,48,2): m[SYM['wPartyMon1']+o]=3; m[SYM['wPartyMon1']+o+1]=0xe7
  for e in ('EVENT_RESTORED_POWER_TO_KANTO','EVENT_BEAT_ELITE_FOUR','EVENT_CLEARED_RADIO_TOWER','EVENT_CLEARED_ROCKET_HIDEOUT',t['event']): setevent(p,e)
  if t['hide']!='-1': setevent(p,t['hide'],False)   # Joey is on the route after the Mystery Egg
  w(p,'wJohtoBadges',0xff); w(p,'wKantoBadges',0xff if badges==16 else 0x7f)
  x,y,k=spot(t); warp(p,t['map'],x,y); i=[l.split(';')[1].strip() for l in open(f'{ROOT}/data/events/engine_flags.asm') if 'wDailyRematchFlags' in l].index(t['name'].lower())
  a=SYM['wDailyRematchFlags']+i//8; m[a]|=1<<i%8; w(p,t['var'],count); press(p,k); press(p,'a',wait=60); seen=None; calm=0; gift=''
  for _ in range(2500):
    s=screen_text(p)
    if r(p,'wBattleMode') and 'FIGHT' in s:
      if not seen: seen=[(m[SYM['wOTPartyMon1']+48*j+31],MON.get(m[SYM['wOTPartyMon1']+48*j])) for j in range(r(p,'wOTPartyCount'))]
      w(p,'wCurMoveNum',0); press(p,'a',wait=20)
    if seen and not r(p,'wBattleMode') and 'received' in s: gift=' '.join(s.split())
    calm=calm+1 if seen and not r(p,'wBattleMode') and not r(p,'wScriptMode') else 0
    if calm>=6: break
    press(p,'b' if calm else 'a',wait=20)
  c=r(p,t['var']); f=(m[1,a] if a>=0xd000 else m[a])>>i%8&1; p.stop(save=False); return seen,c,f,gift
for t in R[part-1::parts]:
  N=len(t['load'])-1; team=lambda k:[(l,s) for l,s,*_ in key(*t['load'][f'LoadFight{k}'][:2])]
  a=run(t,N-1,16); b=run(t,N,16); c=run(t,N,15)
  check(f"{t['name']}: from the last team of 1.10.0 to the one for 16 badges",a[0]==team(N-1) and a[1]==N and not a[2] and b[0]==team(N) and b[1]==N and not b[2],f'{a[:3]} {b[:3]}')
  check(f"{t['name']}: with 15 badges it keeps the team before",c[0]==team(N-1) and c[1]==N and not c[2],f'{c[:3]}')
  src=W.Map(t['map']).src; q=src[src.index(f"\treadmem {t['var']}\n"):]; q=q[q.index('.LastFightDone:'):]; q=q[:q.index('\n\n')]
  if 'verbosegiveitem' in q: check(f"{t['name']}: gives the gift after either team",bool(a[3]) and bool(b[3]),f'{a[3]!r} {b[3]!r}')
