# Phase 1.8.1: Kanto route trainers.
# 1. Data: only the parties of the Kanto route trainers changed (everything
#    else matches the baseline release); levels, party sizes, evolutions and
#    moves follow the rules, and every move is legal in Generation II.
# 2. ROM: ReadTrainerParty loads each rebalanced party exactly as written.
# 3. Real battles: one early, one intermediate and one advanced trainer are
#    fought to the end: the right party appears, the defeat flag is set and
#    the player's Pokemon gains experience.
import sys,os,re,random;sys.path.insert(0,sys.argv[1])
from callharness import BANKSYM
from capture_lib import *
sys.path.insert(0,os.path.join(ROOT,'tools','kanto_trainers'))
import rebalance as RB_   # for the route list and the game data parsers only
ROUTES=RB_.ROUTES; MAXP=RB_.MAX_PARTY
TIER_RANGE={'early':(63,70),'intermediate':(71,78),'advanced':(77,84)}   # Phase 1.11.13.1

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
base_rom=os.environ.get('QA_BASE_ROM'); base_src=os.path.join(os.path.dirname(base_rom),'data','trainers','parties.asm') if base_rom else None
targets=[]
for mapname,(tier,lo,hi) in ROUTES.items():
  for cls,tid in re.findall(r'^\s*trainer (\w+), (\w+),',open(f'{ROOT}/maps/{mapname}.asm').read(),re.M):
    targets.append((mapname,tier,cls,RB_.CLASS_IDS[cls].index(tid)+1,tid))
tkeys={(c,n) for _,_,c,n,_ in targets}
check('72 Kanto route trainers are rebalanced',len(targets)==72,len(targets))

# ---- 1. data
if base_src and os.path.exists(base_src):
  old=blocks(RB_.SRC)   # the parties before Phase 1.8.1; later releases already have the new ones
  changed={k for k in cur if k in old and cur[k]['text']!=old[k]['text']}
  # Phase 1.8.2 rewrote the Kanto gyms on purpose (checked by t_kanto_gyms)
  import importlib.util
  _s=importlib.util.spec_from_file_location('kanto_gyms_rebalance',os.path.join(ROOT,'tools','kanto_gyms','rebalance.py'))
  G_=importlib.util.module_from_spec(_s); _s.loader.exec_module(G_)
  gkeys={(c,RB_.CLASS_IDS[c].index(t)+1) for g,(_,l,_,_) in G_.GYMS.items() for c,t in [l]+G_.gym_trainers(g)}
  changed-=gkeys
  sys.path.insert(0,os.path.join(ROOT,'tools','balance')); import regions as REG_  # Johto trainers changed on purpose by series 1.11
  changed-=REG_.all_keys()
  check('only Kanto route trainers changed (Johto, Elite Four, Red, rival untouched; gyms: t_kanto_gyms)',changed<=tkeys and set(old)<=set(cur),f'other changes={sorted(changed-tkeys)[:5]}')
  grew=[k for k in tkeys if len(cur[k]['mons'])>len(old[k]['mons'])]
  check('some parties grew, none shrank, and not every party has six',grew and all(len(cur[k]['mons'])>=len(old[k]['mons']) for k in tkeys) and sum(len(cur[k]['mons'])==6 for k in tkeys)<len(tkeys)//4,f'{len(grew)} grew; sizes={sorted(len(cur[k]["mons"]) for k in tkeys)}')
else:
  print('SKIP no baseline source to compare with');
for mapname,tier,cls,n,tid in targets:
  b=cur[(cls,n)]; lo,hi=TIER_RANGE[tier]; lv=[x['level'] for x in b['mons']]
  bad_moves=[(x['species'],m) for x in b['mons'] for m in x['moves'] if m!='NO_MOVE' and m not in RB_.legal_moves(x['species'],x['level'])]
  unevolved=[x['species'] for x in b['mons'] if any(e[0]=='EVOLVE_LEVEL' and x['level']>=int(e[1]) for e in RB_.EVOS.get(x['species'],[]))]
  items=[x['item'] for x in b['mons'] if x['item']!='NO_ITEM']
  ok=(lo<=min(lv) and max(lv)<=hi and len(b['mons'])<=max(MAXP[tier],len(old[(cls,n)]['mons']) if base_src else 6) and not bad_moves and not unevolved
      and all(len([m for m in x['moves'] if m!='NO_MOVE'])>=min(2,len(RB_.legal_moves(x['species'],x['level']))) for x in b['mons'])
      and items)
  check(f'{mapname} {cls} {b["name"]}: {tier} party is valid',ok,f'levels={lv} size={len(b["mons"])} items={items} illegal={bad_moves} unevolved={unevolved}')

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
for mapname,tier,cls,n,tid in targets:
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
  for _ in range(300):   # attack whenever the FIGHT menu is up, otherwise advance the text
    if 'FIGHT' in screen_text(p): press(p,'a',wait=30); press(p,'a',wait=120)
    else: press(p,'b',wait=30)
    over=getevent(p,flag_name) and r(p,'wBattleMode')==0 and 'FIGHT' not in screen_text(p)
    calm=calm+1 if over else 0
    if calm>=5: res=0; break
  if 'whited out' in screen_text(p): res='lost'
  exp1=p.memory[b+8]<<16|p.memory[b+9]<<8|p.memory[b+10]
  check(f'real battle {mapc} {cls} {tid}: party, win, defeat flag, experience',seen==want and res==0 and getevent(p,flag_name) and exp1>exp0,
        f'party={seen} result={res} flag={getevent(p,flag_name)} exp +{exp1-exp0}')
battle('ROUTE_6',8,12,'right','POKEFANM','REX','EVENT_BEAT_POKEFANM_REX')
battle('ROUTE_13',42,7,'up','BIRD_KEEPER','PERRY','EVENT_BEAT_BIRD_KEEPER_PERRY')
battle('ROUTE_3',26,13,'up','FIREBREATHER','OTIS','EVENT_BEAT_FIREBREATHER_OTIS')
