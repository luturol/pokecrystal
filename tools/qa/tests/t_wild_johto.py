# Phases 1.7.1 and 1.7.2: extra Johto wild encounters, including baby Pokemon.
# 1. Sampling: ChooseWildEncounter (the game's own routine) is called many
#    times per map and time of day; the species/level distribution must match
#    data/wild/johto_grass.asm, and the requested species, rates, levels and
#    times must be there.
# 2. Real play: on each modified map the player walks in grass (or on a cave
#    floor) until a wild battle starts; the Pokemon must come from that map's
#    table for that time of day.
import sys,re,math,random;sys.path.insert(0,sys.argv[1])
from callharness import BANKSYM
from capture_lib import *
N=int(sys.argv[2]) if len(sys.argv)>2 else 4000
TIMES=['morn','day','nite']; HOURS={'morn':8,'day':12,'nite':22}
RATES=[30,30,20,10,5,4,1]

def tables():
  t={}; cur=None
  for l in open(f'{ROOT}/data/wild/johto_grass.asm'):
    m=re.match(r'\s*def_grass_wildmons (\w+)',l)
    if m: cur=m.group(1); t[cur]=[]; continue
    m=re.match(r'\s*db (\d+), (\w+)$',l)
    if m and cur: t[cur].append((m.group(2),int(m.group(1))))
  return t
T=tables()
def expected(mapc,time):
  d={}
  for k,(sp,lv) in enumerate(T[mapc][TIMES.index(time)*7:TIMES.index(time)*7+7]): d[(sp,lv)]=d.get((sp,lv),0)+RATES[k]
  return d

# requested design: map, times, species, rate %, level per time
SPEC=[('NATIONAL_PARK','all','PIKACHU',5,(12,14,15)),
      ('MOUNT_MORTAR_1F_OUTSIDE','all','CLEFAIRY',5,(15,16,18)),
      ('ROUTE_36','nite','HOUNDOUR',10,(14,)),
      ('ROUTE_37','nite','MURKROW',10,(16,)),
      ('BURNED_TOWER_1F','all','SLUGMA',10,(14,15,16)),
      ('ROUTE_34','all','GRIMER',10,(12,13,15)),
      ('ROUTE_38','all','ELECTABUZZ',5,(16,17,18)),
      ('BURNED_TOWER_1F','all','MAGMAR',5,(15,16,17)),
      ('ROUTE_39','all','CHANSEY',1,(15,16,17)),
      ('DARK_CAVE_BLACKTHORN_ENTRANCE','all','LARVITAR',5,(20,22,25)),
      ('BURNED_TOWER_B1F','nite','MISDREAVUS',5,(15,)),
      # Phase 1.7.2: baby Pokemon (rate per time of day where it differs)
      ('ROUTE_36','all','PICHU',5,(5,6,8)),
      ('MOUNT_MORTAR_1F_INSIDE','all','CLEFFA',5,(5,6,8)),
      ('ROUTE_34','all','IGGLYBUFF',5,(5,6,8)),
      ('ROUTE_35','all','TOGEPI',5,(5,6,8)),
      ('MOUNT_MORTAR_B1F','all','TYROGUE',5,(10,11,12)),
      ('ICE_PATH_1F','all','SMOOCHUM',5,(15,16,18)),
      ('ROUTE_39','all','ELEKID',5,(10,11,12)),
      ('BURNED_TOWER_B1F','all','MAGBY',(5,5,4),(10,11,12))]
MAPS_MOD=sorted({s[0] for s in SPEC})
import os
if os.environ.get('QA_WILD_MAPS'): MAPS_MOD=os.environ['QA_WILD_MAPS'].split(',')

# ---- 1. sampling with a WRAM idle loop (see t_shiny.py)
pb=base(); m=pb.memory; rf=pb.register_file
for k in ('wRoamMon1','wRoamMon2','wRoamMon3'): w(pb,k+'MapGroup',0xff); w(pb,k+'MapNumber',0xff)
w(pb,'wSwarmFlags',0)
stub=SYM['wStringBuffer4']; flag=stub+40; done=[False]
RB,RA=BANKSYM['Reset']
delay=stub+41
# idle loop; on a flag: wait a random number of rDIV ticks (so each call sees
# a different divider phase, as in real play), call the routine, return here
code=[0xFB,0xFA,flag&255,flag>>8,0xA7,0x28,0xFA,0xAF,0xEA,flag&255,flag>>8,
      0xFA,delay&255,delay>>8,0xA7,0x28,0x08,0x0E,0x10,0x0D,0x20,0xFD,0x3D,0x20,0xF8,
      0xCD,0,0,0xC3,RA&255,RA>>8]
for i,x in enumerate(code): m[stub+i]=x
m[flag]=0
def hk(c): done[0]=True; pb.register_file.PC=stub+1
pb.hook_register(RB,RA,hk,None); rf.PC=stub+1
for _ in range(3): pb.tick(1)
bank,addr=BANKSYM['ChooseWildEncounter']
GB,GA=BANKSYM['ChooseWildEncounter.got_it']; GA+=1; SLOT=[None]  # after 'ld c, [hl]'
def ghk(c): SLOT[0]=pb.register_file.C//2
pb.hook_register(GB,GA,ghk,None)
R=random.Random(1)
def sample(mapc,time):
  g,n=MAPS[mapc]; cnt={}
  for _ in range(N):
    w(pb,'wMapGroup',g); w(pb,'wMapNumber',n); w(pb,'wTimeOfDay',TIMES.index(time))
    m[SYM['hRandomAdd']]=R.randrange(256); m[SYM['hRandomSub']]=R.randrange(256)
    m[stub+26]=addr&255; m[stub+27]=addr>>8; m[delay]=R.randrange(256); m[0x2000]=bank; m[SYM['hROMBank']]=bank
    done[0]=False; m[flag]=1
    SLOT[0]=None
    for f in range(60):
      pb.tick(1)
      if done[0]: break
    key=(SLOT[0],MON.get(r(pb,'wTempWildMonSpecies')),r(pb,'wCurPartyLevel')); cnt[key]=cnt.get(key,0)+1
  return cnt
OBS={}; HIST=[0]*7
for mapc in MAPS_MOD:
  for t in TIMES:
    obs=sample(mapc,t); OBS[(mapc,t)]=obs
    table=T[mapc][TIMES.index(t)*7:TIMES.index(t)*7+7]
    wrong=[(k,v) for k,v in obs.items() if k[0] is None or (k[1],k[2])!=table[k[0]]]
    seen=sorted({k[0] for k in obs if k[0] is not None})
    for k,v in obs.items():
      if k[0] is not None: HIST[k[0]]+=v
    check(f'{mapc} {t}: every slot gives the species and level of the table',not wrong and seen==list(range(7)),f'slots seen={seen} wrong={wrong[:3]}')
tot=sum(HIST)
print('INFO slot frequencies measured by this sampler (table: 30 30 20 10 5 4 1):',' '.join(f'{h/tot*100:.1f}' for h in HIST))
def rate_of(mapc,t,sp):
  table=T[mapc][TIMES.index(t)*7:TIMES.index(t)*7+7]
  return sum(RATES[k] for k,(s_,l) in enumerate(table) if s_==sp),sorted({l for (s_,l) in table if s_==sp})
for mapc,times,sp,rate,lv in SPEC:
  for t in TIMES:
    got,levels=rate_of(mapc,t,sp)
    seen=sum(v for k,v in OBS[(mapc,t)].items() if k[1]==sp)
    if times=='all' or times==t:
      want_lv=lv[TIMES.index(t)] if len(lv)>1 else lv[0]
      want=rate[TIMES.index(t)] if isinstance(rate,tuple) else rate
      check(f'{sp} on {mapc} at {t}: {want}%, level {want_lv}',got==want and levels==[want_lv] and seen>0,f'table rate {got}%, levels {levels}, met {seen}/{N} in sampling')
    else:
      check(f'{sp} not on {mapc} at {t}',got==0 and seen==0,f'table rate {got}%, met {seen}/{N}')
# every species of the original tables is still on the same map at the same time
ORIG={'NATIONAL_PARK':{'morn':['CATERPIE','WEEDLE'],'day':['CATERPIE','WEEDLE'],'nite':['VENONAT']},
      'MOUNT_MORTAR_1F_OUTSIDE':{t:['GEODUDE','RATICATE'] for t in TIMES},
      'ROUTE_36':{'nite':['VULPIX','HOOTHOOT','GASTLY']},'ROUTE_37':{'nite':['STANTLER','ARIADOS']},
      'BURNED_TOWER_1F':{t:['ZUBAT','RATTATA','RATICATE'] for t in TIMES},'BURNED_TOWER_B1F':{t:['KOFFING'] for t in TIMES},
      'ROUTE_34':{t:['JIGGLYPUFF','DITTO'] for t in TIMES},'ROUTE_38':{'morn':['TAUROS','MILTANK'],'day':['TAUROS','MILTANK'],'nite':['MEOWTH']},
      'ROUTE_39':{'morn':['MILTANK'],'day':['MILTANK'],'nite':['MEOWTH']},
      'ROUTE_35':{t:['ABRA','DITTO','YANMA'] for t in TIMES},
      'MOUNT_MORTAR_1F_INSIDE':{'morn':['ZUBAT','GOLBAT'],'day':['ZUBAT','GOLBAT'],'nite':['MARILL','GOLBAT']},
      'MOUNT_MORTAR_B1F':{t:['GEODUDE','RATICATE'] for t in TIMES},'ICE_PATH_1F':{t:['GOLBAT'] for t in TIMES},
      'DARK_CAVE_BLACKTHORN_ENTRANCE':{'morn':['TEDDIURSA','GOLBAT'],'day':['URSARING'],'nite':['WOBBUFFET']}}
for mapc,d in ORIG.items():
  for t,sps in d.items():
    have={k[1] for k in OBS[(mapc,t)]}
    check(f'{mapc} {t}: displaced species still appear',all(s in have for s in sps),f'missing={[s for s in sps if s not in have]}')

# no species that was in Johto's grass and cave tables in the baseline release is lost
import os
base_rom=os.environ.get('QA_BASE_ROM')
if base_rom and os.path.exists(os.path.join(os.path.dirname(base_rom),'data','wild','johto_grass.asm')):
  def species(path): return {m.group(1) for m in re.finditer(r'\tdb \d+, (\w+)\n',open(path).read())}
  lost=species(os.path.join(os.path.dirname(base_rom),'data','wild','johto_grass.asm'))-species(f'{ROOT}/data/wild/johto_grass.asm')
  check('every species of the baseline Johto tables is still in a Johto table',not lost,f'lost={sorted(lost)}')

# ---- 2. real play: walk until a wild battle starts
import os
def steps(mapname,ts,grass):
  """Vertical pairs of steps where encounters happen (grass, or cave floor)."""
  sys.path.insert(0,f'{ROOT}/tools/kanto_caves'); import gen2
  b,wd,ht=gen2.load_map(mapname); coll=gen2.load_coll(ts)
  def cl(x,y):
    blk=b[(y//2)*wd+(x//2)]; return coll[blk][(y%2)*2+(x%2)]
  want='TALL_GRASS' if grass else 'FLOOR'
  return [(x,y) for y in range(2*ht-1) for x in range(2*wd) if cl(x,y)==want and cl(x,y+1)==want]
WALK={'NATIONAL_PARK':('NationalPark','park',True),'MOUNT_MORTAR_1F_OUTSIDE':('MountMortar1FOutside','dark_cave',False),
      'ROUTE_36':('Route36','johto',True),'ROUTE_37':('Route37','johto',True),'BURNED_TOWER_1F':('BurnedTower1F','tower',False),
      'BURNED_TOWER_B1F':('BurnedTowerB1F','cave',False),'ROUTE_34':('Route34','johto_modern',True),
      'ROUTE_38':('Route38','johto',True),'ROUTE_39':('Route39','johto',True),
      'DARK_CAVE_BLACKTHORN_ENTRANCE':('DarkCaveBlackthornEntrance','dark_cave',False),
      'ROUTE_35':('Route35','johto',True),'MOUNT_MORTAR_1F_INSIDE':('MountMortar1FInside','dark_cave',False),
      'MOUNT_MORTAR_B1F':('MountMortarB1F','dark_cave',False),'ICE_PATH_1F':('IcePath1F','ice_path',False)}
for mapc in MAPS_MOD:
  t='nite' if mapc in ('ROUTE_36','ROUTE_37','BURNED_TOWER_B1F') else 'day'
  name,ts,grass=WALK[mapc]; cands=steps(name,ts,grass); R.shuffle(cands); met=None; tried=0
  for (x,y) in cands[:12]:
    tried+=1
    p=base(hour=HOURS[t]); give_test_mon(p); strong(p)
    for k in ('wRoamMon1','wRoamMon2','wRoamMon3'): w(p,k+'MapGroup',0xff); w(p,k+'MapNumber',0xff)
    w(p,'wBurnedTower1FSceneID',2); w(p,'wBurnedTowerB1FSceneID',1)   # story scenes already seen
    w(p,'wRepelEffect',0); warp(p,mapc,x,y)
    if (r(p,'wXCoord'),r(p,'wYCoord'))!=(x,y): continue
    d=['down','up']
    for k in range(400):
      press(p,d[k%2],hold=16,wait=4)
      if r(p,'wBattleMode'):
        p.tick(400)
        if r(p,'wBattleMode')==1: met=(enemy(p),TIMES[r(p,'wTimeOfDay')] if r(p,'wTimeOfDay')<3 else None)
        break   # a trainer saw us: try another spot
    if met: break
  ok=met is not None and met[1]==t and (met[0][0],met[0][1]) in expected(mapc,t)
  check(f'real encounter on {mapc} at {t} comes from its table',ok,f'met={met} after {tried} spot(s)')
