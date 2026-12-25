# Phase 1.11.11: the three trainers of Jasmine's gym.
# 1. Walking from the door: each one stops the player once, with its party.
# 2. After that they only talk, and a defeat leaves the trainer to fight again.
# 3. Beating Jasmine first marks them as beaten, as in the other gyms.
# 4. Battery saves of the previous release made inside the gym, before and after
#    the badge: the player stands where it was, and the trainers can be fought.
import sys;sys.path.insert(0,sys.argv[1])
from saves import *
import bench as B
import regions as G
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
T=[('SAILOR','FERRIS',11),('LASS','MARTA',8),('SUPER_NERD','ROSWELL',7)]   # row where each one sees the player
EVT=lambda t: f'EVENT_BEAT_{t[0]}_{t[1]}'
PARTY={t:[(l,s) for l,s,_,_ in G.current()[G.key(t[:2])][1]] for t in T}
def strong_team(p,level=95):
  B.set_team(p,[('MEWTWO',level)]); m=p.memory
  if level>50:
    for o in range(34,48,2): m[SYM['wPartyMon1']+o]=3; m[SYM['wPartyMon1']+o+1]=0xe7
def start(gone=True):
  p=base(hour=12); strong_team(p); w(p,'wRepelEffect',250); setevent(p,'EVENT_OLIVINE_GYM_JASMINE',False); return p
def pos(p): return r(p,'wXCoord'),r(p,'wYCoord')
def enemy_team(p): return [(p.memory[SYM['wOTPartyMon1']+48*k+31],MON.get(p.memory[SYM['wOTPartyMon1']+48*k])) for k in range(r(p,'wOTPartyCount'))]
def fight(p):
  """A battle that is starting, to its end. Returns the enemy party."""
  seen=None; out=0
  for _ in range(1500):
    t=screen_text(p)
    if 'FIGHT' in t:
      if not seen: seen=enemy_team(p)
      w(p,'wCurMoveNum',0); press(p,'a',wait=20)
    out=out+1 if seen and not r(p,'wBattleMode') and 'FIGHT' not in t else 0
    if out>=6: break
    press(p,'a',wait=20)
  for _ in range(25): press(p,'b',wait=20)
  return seen
def walk_up(p,to):
  """Walk up to a row. Returns the battles: [(row, party)]."""
  met=[]
  for _ in range(120):
    if pos(p)[1]<=to and not r(p,'wScriptMode'): break
    y=pos(p)[1]; press(p,'up',hold=16,wait=12)
    if r(p,'wScriptMode') or r(p,'wBattleMode'): met.append((pos(p)[1],fight(p)))
  return met
def talk(p,x,y,face):
  warp(p,'OLIVINE_GYM',x,y); press(p,face); press(p,'a',wait=60); t=''
  for _ in range(6): t+=' '+screen_text(p); press(p,'a',wait=60)
  for _ in range(6): press(p,'b',wait=20)
  return ' '.join(t.split())

p=start(); warp(p,'OLIVINE_GYM',4,14); met=walk_up(p,4)
check('walking in, each trainer stops the player once with its party',met==[(t[2],PARTY[t]) for t in T],str(met))
check('their events are set',all(getevent(p,EVT(t)) for t in T))
check('the way to Jasmine is open',pos(p)==(4,4),str(pos(p)))
warp(p,'OLIVINE_GYM',5,14); check('beaten trainers do not fight again',walk_up(p,4)==[],str(pos(p)))
for t,at,words in ((T[0],(4,11,'left'),'METAL COAT'),(T[1],(6,8,'right'),'SCYTHER'),(T[2],(4,7,'left'),'ground')):
  x=talk(p,*at); check(f'{t[1]} talks after the battle',words in x and not r(p,'wBattleMode'),x[:160])
p.stop(save=False)
p=start(); strong_team(p,3); w(p,'wJohtoBadges',0); warp(p,'OLIVINE_GYM',4,13); walk_up(p,11)
check('a defeat leaves the trainer to fight again',not getevent(p,EVT(T[0])) and (r(p,'wMapGroup'),r(p,'wMapNumber'))!=MAPS['OLIVINE_GYM'],f'at {(r(p,"wMapGroup"),r(p,"wMapNumber"))}')
p.stop(save=False)
p=start(); warp(p,'OLIVINE_GYM',5,4); press(p,'up'); press(p,'a',wait=60); seen=fight(p)
for _ in range(30): press(p,'a',wait=30)
for _ in range(10): press(p,'b',wait=20)
check('beating Jasmine first marks them as beaten',getevent(p,'EVENT_BEAT_JASMINE') and getevent(p,'EVENT_GOT_TM23_IRON_TAIL') and all(getevent(p,EVT(t)) for t in T),str(seen))
p.stop(save=False)

BASE=os.environ.get('QA_BASE_ROM'); BSTATE=os.environ.get('QA_BASE_STATE')
if BASE:
  for badge in (False,True):
    who='with the badge' if badge else 'before the badge'
    old=emu(BASE,f'gym_old{int(badge)}'); p=open_rom(old); p.load_state(open(BSTATE,'rb')); strong_team(p); w(p,'wRepelEffect',250)
    setevent(p,'EVENT_OLIVINE_GYM_JASMINE',False)
    if badge: setevent(p,'EVENT_BEAT_JASMINE'); setevent(p,'EVENT_GOT_TM23_IRON_TAIL'); w(p,'wJohtoBadges',0x3f)
    warp(p,'OLIVINE_GYM',4,13); want=(party(p),pos(p),r(p,'wJohtoBadges'),r(p,'wMoney')); do_save(p); p.stop(save=True)
    new=emu(ROMPATH,f'gym_new{int(badge)}'); shutil.copy(old+'.ram',new+'.ram')
    if os.path.exists(old+'.rtc'): shutil.copy(old+'.rtc',new+'.rtc')
    p=open_rom(new); boot_continue(p); got=(party(p),pos(p),r(p,'wJohtoBadges'),r(p,'wMoney'))
    check(f'save made in the gym {who}: loads in the same place',got==want and (r(p,'wMapGroup'),r(p,'wMapNumber'))==MAPS['OLIVINE_GYM'],f'{got}')
    check(f'save made in the gym {who}: the new events are clear',not any(getevent(p,EVT(t)) for t in T))
    met=walk_up(p,4); check(f'save made in the gym {who}: walking on works',pos(p)[1]==4,f'{pos(p)}, met on the spot: {[a for a,_ in met]}')
    warp(p,'OLIVINE_CITY',10,24); warp(p,'OLIVINE_GYM',4,14); met+=walk_up(p,4)
    check(f'save made in the gym {who}: the three trainers can be fought',sorted(a for a,_ in met)==sorted(t[2] for t in T) and all(getevent(p,EVT(t)) for t in T),str([a for a,_ in met]))
    if badge:
      x=talk(p,5,4,'up'); check('Jasmine still talks after the badge','good luck' in x and not r(p,'wBattleMode'),x[:120])
    do_save(p); p.stop(save=True); p=open_rom(new); boot_continue(p)
    check(f'save made in the gym {who}: saved again and reloaded',party(p)==want[0] and all(getevent(p,EVT(t)) for t in T))
    p.stop(save=False)
