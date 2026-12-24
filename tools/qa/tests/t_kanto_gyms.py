# Phase 1.8.2: Kanto gyms.
# 1. Data: only the Kanto gym parties changed against the Phase 1.8.1 data
#    (Red, the Elite Four, the rival and Johto untouched); leaders have six
#    Pokemon with the ace at the target level (above every Kanto route reachable
#    before that gym, Phase 1.8.4; was: above every Kanto route
#    trainer), of the gym's type (Blue excepted); gym trainers sit 3-8 levels
#    below their leader; every move is legal and every Pokemon evolved.
# 2. ROM: ReadTrainerParty loads each rebalanced party exactly as written.
# 3. Real battles: a gym trainer and a leader (Pewter Gym) are fought to the
#    end: right party, win, defeat flag and experience.
import sys,os,re,random;sys.path.insert(0,sys.argv[1])
from callharness import BANKSYM
from capture_lib import *
import importlib.util
_s=importlib.util.spec_from_file_location('kanto_gyms_rebalance',os.path.join(ROOT,'tools','kanto_gyms','rebalance.py'))
G_=importlib.util.module_from_spec(_s); _s.loader.exec_module(G_)
G=G_
RB_=G.R

def blocks(src):
  out={}
  for m in re.finditer(r'\t; (\w+) \((\d+)\)\n\tdb "([^"]*)@", (\w+)\n(.*?)\tdb -1 ; end\n',src,re.S):
    mons=[]
    for l in m.group(5).strip('\n').split('\n'):
      f=[x.strip() for x in l.strip()[3:].split(',')]; t=m.group(4)
      mon=dict(level=int(f[0]),species=f[1],item='NO_ITEM',moves=[])
      if t in ('TRAINERTYPE_ITEM','TRAINERTYPE_ITEM_MOVES'): mon['item']=f[2]
      if t=='TRAINERTYPE_MOVES': mon['moves']=f[2:6]
      if t=='TRAINERTYPE_ITEM_MOVES': mon['moves']=f[3:7]
      mons.append(mon)
    out[(m.group(1),int(m.group(2)))]=dict(name=m.group(3),kind=m.group(4),mons=mons,text=m.group(0))
  return out
cur=blocks(open(f'{ROOT}/data/trainers/parties.asm').read())
targets=[]
for mapname,(typ,leader,ace,team) in G.GYMS.items():
  targets.append((mapname,'leader',typ,ace,leader[0],RB_.CLASS_IDS[leader[0]].index(leader[1])+1,leader[1]))
  for cls,tid in G.gym_trainers(mapname):
    targets.append((mapname,'trainer',typ,ace,cls,RB_.CLASS_IDS[cls].index(tid)+1,tid))
tkeys={(c,n) for *_,c,n,_ in targets}
check('8 leaders and 20 gym trainers are rebalanced',len(targets)==28 and sum(t[1]=='leader' for t in targets)==8,len(targets))

# ---- 1. data: compare with the Phase 1.8.1 parties (git BASE_REV + route rewrite = HEAD of 1.8.1 work)
import subprocess
old_src=subprocess.run(['git','show',f'{RB_.BASE_REV}:data/trainers/parties.asm'],cwd=ROOT,capture_output=True,text=True).stdout
old=blocks(old_src)
route_keys=set()
for mapname in RB_.ROUTES:
  for cls,tid in re.findall(r'^\s*trainer (\w+), (\w+),',open(f'{ROOT}/maps/{mapname}.asm').read(),re.M):
    route_keys.add((cls,RB_.CLASS_IDS[cls].index(tid)+1))
changed={k for k in cur if k in old and cur[k]['text']!=old[k]['text']}
sys.path.insert(0,os.path.join(ROOT,'tools','balance')); import regions as REG_  # Johto trainers changed on purpose by series 1.11
changed-=REG_.all_keys()
check('only Kanto gym and route trainers changed (Red, Elite Four, rival, Johto untouched)',changed<=tkeys|route_keys and set(old)<=set(cur) and tkeys<=changed,f'other={sorted(changed-tkeys-route_keys)[:5]} unchanged gyms={sorted(tkeys-changed)[:5]}')
red=[k for k in cur if k[0]=='RED']
check('Red is unchanged',red and all(cur[k]['text']==old[k]['text'] for k in red),red)
ORDER=['early','intermediate','advanced']
def route_max_before(mapname):
  # strongest route trainer reachable before this gym (Phase 1.8.4 tiers)
  tiers=ORDER[:ORDER.index(G.ROUTE_TIER_BEFORE[mapname])+1]
  maps=[m for m,(t,_,_) in RB_.ROUTES.items() if t in tiers]
  ks=[(c,RB_.CLASS_IDS[c].index(t)+1) for m in maps for c,t in re.findall(r'^\s*trainer (\w+), (\w+),',open(f'{ROOT}/maps/{m}.asm').read(),re.M)]
  return max(x['level'] for k in ks for x in cur[k]['mons'])
for mapname,role,typ,ace,cls,n,tid in targets:
  b=cur[(cls,n)]; lv=[x['level'] for x in b['mons']]
  bad_moves=[(x['species'],m) for x in b['mons'] for m in x['moves'] if m!='NO_MOVE' and m not in RB_.legal_moves(x['species'],x['level'])]
  unevolved=[x['species'] for x in b['mons'] if any(e[0]=='EVOLVE_LEVEL' and x['level']>=int(e[1]) for e in RB_.EVOS.get(x['species'],[]))]
  items=[x['item'] for x in b['mons'] if x['item']!='NO_ITEM']
  ok=not bad_moves and not unevolved and len(items)==len(lv) and all(len([m for m in x['moves'] if m!='NO_MOVE'])>=2 for x in b['mons'])
  if role=='leader':
    offtype=[x['species'] for x in b['mons'] if typ and typ not in RB_.BASE[x['species']]['types']]
    rmax=route_max_before(mapname)
    ok=ok and len(lv)==6 and lv[-1]==ace==max(lv) and ace>rmax and min(lv)>=ace-5 and not offtype
    detail=f'levels={lv} routes reachable before: up to {rmax} off-type={offtype}'
  else:
    newmons=b['mons'][:len(b['mons'])-len(old[(cls,n)]['mons'])]
    offtype=[x['species'] for x in newmons if typ and typ not in RB_.BASE[x['species']]['types']]
    ok=ok and ace-10<=min(lv) and max(lv)<=ace-3 and len(old[(cls,n)]['mons'])<=len(lv)<=max(4,len(old[(cls,n)]['mons'])) and not offtype
    detail=f'levels={lv} added off-type={offtype}'
  check(f'{mapname} {cls} {b["name"]}: {role} party is valid',ok,f'{detail} items={items} illegal={bad_moves} unevolved={unevolved}')

# ---- 2. ROM: ReadTrainerParty for each rebalanced trainer
pb=base(); wild_battle(pb); m=pb.memory; rf=pb.register_file
stub=SYM['wStringBuffer4']; flag=stub+40; done=[False]
RB,RA=BANKSYM['Reset']
code=[0xFB,0xFA,flag&255,flag>>8,0xA7,0x28,0xFA,0xAF,0xEA,flag&255,flag>>8,0xCD,0,0,0xC3,RA&255,RA>>8]
for i,x in enumerate(code): m[stub+i]=x
m[flag]=0
def hk(c): done[0]=True; pb.register_file.SP=pb.register_file.SP; pb.register_file.PC=stub+1
pb.hook_register(RB,RA,hk,None); rf.PC=stub+1
for _ in range(3): pb.tick(1)
bank,addr=BANKSYM['ReadTrainerParty']
CLS={c:i for i,c in enumerate(RB_.CLASS_IDS)}   # TRAINER_NONE is class 0
MV={n:i for n,i in RB_.consts('constants/move_constants.asm')}
bad=[]
for mapname,role,typ,ace,cls,n,tid in targets:
  w(pb,'wBattleMode',2); w(pb,'wOtherTrainerClass',CLS[cls]); w(pb,'wOtherTrainerID',n); w(pb,'wInBattleTowerBattle',0); w(pb,'wLinkMode',0)
  m[stub+12]=addr&255; m[stub+13]=addr>>8; m[0x2000]=bank; m[SYM['hROMBank']]=bank
  done[0]=False; m[flag]=1
  for f in range(120):
    pb.tick(1)
    if done[0]: break
  got=[]
  for i in range(r(pb,'wOTPartyCount')):
    o=SYM['wOTPartyMon1']+48*i
    got.append((MON.get(m[o]),m[o+31],m[o+1],[m[o+2+k] for k in range(4)]))
  want=[(x['species'],x['level'],ITEM.get(x['item'],0) if x['item']!='NO_ITEM' else 0,[MV[mm] for mm in x['moves']]) for x in cur[(cls,n)]['mons']]
  if got!=want: bad.append((cls,tid,got[:1],want[:1]))
check('ReadTrainerParty loads every rebalanced party as written',done[0] and not bad,f'{len(targets)-len(bad)}/{len(targets)} match; first mismatch={bad[:1]}')

# ---- 3. real battles
def battle(mapc,x,y,face,cls,tid,flag_name):
  p=base(hour=12); give_test_mon(p); strong(p,999)
  # a level 90 Pokemon (one battle cannot level it up, which would recompute
  # its stats) with 999 in every stat, so it wins every battle
  b=SYM['wPartyMon1']; p.memory[b+31]=90
  n_=90; e=int(1.2*n_**3-15*n_**2+100*n_-140); p.memory[b+8]=e>>16; p.memory[b+9]=(e>>8)&255; p.memory[b+10]=e&255
  for o in range(34,48,2): p.memory[b+o]=3; p.memory[b+o+1]=0xe7
  w(p,'wRepelEffect',250); warp(p,mapc,x,y); press(p,face); press(p,'a',wait=60)
  for _ in range(80):   # wait for the battle menu (WRAM bank reads are unreliable during the transition)
    if 'FIGHT' in screen_text(p): break
    press(p,'b',wait=40)
  n=RB_.CLASS_IDS[cls].index(tid)+1; want=[x['species'] for x in cur[(cls,n)]['mons']]
  seen=[MON.get(p.memory[SYM['wOTPartySpecies']+i]) for i in range(r(p,'wOTPartyCount'))]
  exp0=p.memory[b+8]<<16|p.memory[b+9]<<8|p.memory[b+10]
  res=None; calm=0
  for _ in range(700):   # attack whenever the FIGHT menu is up, otherwise advance the text
    if r(p,'wBattleMode'):   # a six-Pokemon leader outlasts even 999 stats through Toxic: keep the test Pokemon healthy
      for k in range(2): p.memory[SYM['wBattleMonHP']+k]=p.memory[SYM['wBattleMonMaxHP']+k]
      p.memory[SYM['wBattleMonStatus']]=0; p.memory[SYM['wPlayerToxicCount']]=0
      for k in range(4): p.memory[SYM['wBattleMonPP']+k]=20
    if 'FIGHT' in screen_text(p): press(p,'a',wait=30); press(p,'a',wait=120)
    else: press(p,'b',wait=30)
    over=getevent(p,flag_name) and r(p,'wBattleMode')==0 and 'FIGHT' not in screen_text(p)
    calm=calm+1 if over else 0
    if calm>=5: res=0; break
  if 'whited out' in screen_text(p): res='lost'
  exp1=p.memory[b+8]<<16|p.memory[b+9]<<8|p.memory[b+10]
  check(f'real battle {mapc} {cls} {tid}: party, win, defeat flag, experience',seen==want and res==0 and getevent(p,flag_name) and exp1>exp0,
        f'party={seen} result={res} flag={getevent(p,flag_name)} exp +{exp1-exp0} screen={screen_text(p)[:80]!r}')
battle('PEWTER_GYM',3,5,'left','CAMPER','JERRY','EVENT_BEAT_CAMPER_JERRY')
battle('PEWTER_GYM',5,2,'up','BROCK','BROCK1','EVENT_BEAT_BROCK')
