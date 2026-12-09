# Phase 1.8.3: Elite Four rematch teams with all 16 badges.
# 1. Data: the original League teams are unchanged; each rematch team has six
#    Pokemon in its level range, held items and legal moves; Lance has Kingdra.
# 2. ROM: ReadTrainerParty loads the ten League parties as written.
# 3. Real play: the whole League is played from the Indigo Plateau Pokemon
#    Center (which resets the challenge) to the Hall of Fame: with 15 badges
#    the original teams appear, with 16 the rematch teams, and a second run
#    with 16 badges shows that the rematch can be repeated. Every run must add
#    a Hall of Fame entry.
import sys,os,re;sys.path.insert(0,sys.argv[1])
from callharness import BANKSYM
from capture_lib import *
sys.path.insert(0,os.path.join(ROOT,'tools','kanto_trainers'))
import rebalance as RB_   # game data parsers (learnsets, TM/HM, evolutions)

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
    out[(m.group(1),int(m.group(2)))]=dict(name=m.group(3),mons=mons,text=m.group(0))
  return out
cur=blocks(open(f'{ROOT}/data/trainers/parties.asm').read())
LEAGUE=[('WILL',(68,72)),('KOGA',(69,73)),('BRUNO',(70,74)),('KAREN',(71,75)),('CHAMPION',(73,77))]
ROCK_SLIDE_OK={'STEELIX','MACHAMP','AERODACTYL'}   # Rock Slide as in the original League teams (Gen I TM)

# ---- 1. data
base_rom=os.environ.get('QA_BASE_ROM')
base_src=os.path.join(os.path.dirname(base_rom),'data','trainers','parties.asm') if base_rom else None
if base_src and os.path.exists(base_src):
  old=blocks(open(base_src).read())
  check('original League teams are unchanged',all(cur[(c,1)]['text']==old[(c,1)]['text'] for c,_ in LEAGUE))
for cls,(lo,hi) in LEAGUE:
  t=cur.get((cls,2)); mons=t['mons'] if t else []
  lv=[x['level'] for x in mons]
  bad=[(x['species'],mv) for x in mons for mv in x['moves'] if mv!='NO_MOVE' and mv not in RB_.legal_moves(x['species'],x['level'])
       and not (mv=='ROCK_SLIDE' and x['species'] in ROCK_SLIDE_OK)]
  ok=t and len(mons)==6 and min(lv)==lo and max(lv)==hi and all(x['item']!='NO_ITEM' for x in mons) and not bad \
     and all(len([m for m in x['moves'] if m!='NO_MOVE'])==4 for x in mons)
  check(f'{cls} rematch: six Pokemon at {lo}-{hi}, held items, four legal moves each',ok,f'levels={lv} illegal={bad}')
check("Lance's rematch team includes Kingdra",any(x['species']=='KINGDRA' for x in cur[('CHAMPION',2)]['mons']))

# ---- 2. ROM
pb=base(); wild_battle(pb); m=pb.memory; rf=pb.register_file
stub=SYM['wStringBuffer4']; flag=stub+40; done=[False]
RB,RA=BANKSYM['Reset']
code=[0xFB,0xFA,flag&255,flag>>8,0xA7,0x28,0xFA,0xAF,0xEA,flag&255,flag>>8,0xCD,0,0,0xC3,RA&255,RA>>8]
for i,x in enumerate(code): m[stub+i]=x
m[flag]=0
def hk(c): done[0]=True; pb.register_file.PC=stub+1
pb.hook_register(RB,RA,hk,None); rf.PC=stub+1
for _ in range(3): pb.tick(1)
bank,addr=BANKSYM['ReadTrainerParty']
CLS={c:i for i,c in enumerate(RB_.CLASS_IDS)}
MV={n:i for n,i in RB_.consts('constants/move_constants.asm')}
bad=[]
for cls,_ in LEAGUE:
  for n in (1,2):
    w(pb,'wBattleMode',2); w(pb,'wOtherTrainerClass',CLS[cls]); w(pb,'wOtherTrainerID',n); w(pb,'wInBattleTowerBattle',0); w(pb,'wLinkMode',0)
    m[stub+12]=addr&255; m[stub+13]=addr>>8; m[0x2000]=bank; m[SYM['hROMBank']]=bank
    done[0]=False; m[flag]=1
    for f in range(120):
      pb.tick(1)
      if done[0]: break
    got=[]
    for i in range(r(pb,'wOTPartyCount')):
      o=SYM['wOTPartyMon1']+48*i; got.append((MON.get(m[o]),m[o+31],m[o+1],[m[o+2+k] for k in range(4)]))
    want=[(x['species'],x['level'],ITEM.get(x['item'],0) if x['item']!='NO_ITEM' else 0,[MV[mm] for mm in x['moves']]) for x in cur[(cls,n)]['mons']]
    if got!=want: bad.append((cls,n,got[:1],want[:1]))
check('ReadTrainerParty loads the ten League parties as written',not bad,bad[:1])

# ---- 3. real play
def team(p):
  """Six level 100 Pokemon with 999 in every stat and Surf with 24 PP."""
  give_test_mon(p)
  for s in range(1,6): own_mon(p,s,'FERALIGATR',100)
  for s in range(6):
    b=SYM['wPartyMon1']+48*s; p.memory[b+31]=100
    for o in range(34,48,2): p.memory[b+o]=3; p.memory[b+o+1]=0xe7
    p.memory[b+2]=MV['SURF']; p.memory[b+3]=p.memory[b+4]=p.memory[b+5]=0; p.memory[b+23]=0xC0|24
    p.memory[b+32]=0
  w(p,'wOptions',r(p,'wOptions')|(1<<6)|(1<<7))   # battle style SET (no switch question), animations off
def hof_wins(p):
  bnk,adr=BANKSYM['sHallOfFame']; return p.memory[bnk,adr]
def walk(p,d,n=1):
  for _ in range(n): press(p,d,hold=16,wait=8)
def fight(p,event):
  """Advance text and attack until the defeat flag is set and the battle is over."""
  seen=None; calm=0
  for _ in range(600):
    t=screen_text(p)
    if 'FIGHT' in t:
      if seen is None: seen=[MON.get(p.memory[SYM['wOTPartySpecies']+i]) for i in range(r(p,'wOTPartyCount'))]
      press(p,'a',wait=30); press(p,'a',wait=120)
    else: press(p,'a',wait=30)
    over=getevent(p,event) and r(p,'wBattleMode')==0 and 'FIGHT' not in screen_text(p)
    calm=calm+1 if over else 0
    if calm>=4: break
  return seen,getevent(p,event)
ROOMS=[('WILLS_ROOM','WILL','EVENT_BEAT_ELITE_4_WILL'),('KOGAS_ROOM','KOGA','EVENT_BEAT_ELITE_4_KOGA'),
       ('BRUNOS_ROOM','BRUNO','EVENT_BEAT_ELITE_4_BRUNO'),('KARENS_ROOM','KAREN','EVENT_BEAT_ELITE_4_KAREN')]
def league(p,label,n):
  """One full challenge; n = expected team (1 or 2). The walk between doors is
  replaced by warps to the next room; every battle, room script, Lance's scene,
  the Hall of Fame and the reset in the Pokemon Center run for real."""
  wins0=hof_wins(p); results=[]
  warp(p,'INDIGO_PLATEAU_POKECENTER_1F',14,4); p.tick(60)      # map callback resets the challenge
  for mapc,cls,ev in ROOMS:
    warp(p,mapc,5,17); p.tick(60)                                # the room's entrance
    for _ in range(60):                                          # entry scene, then up to the member
      if r(p,'wYCoord')==8 and r(p,'wXCoord')==5: break
      walk(p,'up' if r(p,'wXCoord')==5 else ('right' if r(p,'wXCoord')<5 else 'left')); press(p,'b',wait=20)
    press(p,'up'); press(p,'a',wait=60)
    seen,beat=fight(p,ev); want=[x['species'] for x in cur[(cls,n)]['mons']]
    results.append((cls,seen==want and beat,seen))
    for _ in range(15): press(p,'b',wait=40)                    # rest of the member's speech
  # Lance: walking in triggers his scene; after the battle the game goes to the Hall of Fame
  warp(p,'LANCES_ROOM',5,9); p.tick(60)
  for _ in range(40):
    if 'FIGHT' in screen_text(p): break
    walk(p,'up'); press(p,'b',wait=20)
  seen,beat=fight(p,'EVENT_BEAT_CHAMPION_LANCE'); want=[x['species'] for x in cur[('CHAMPION',n)]['mons']]
  results.append(('CHAMPION',seen==want and beat,seen))
  for _ in range(400):                                           # Hall of Fame, save, warp home
    press(p,'a',wait=40)
    if hof_wins(p)!=wins0 and r(p,'wMapStatus')==2 and (r(p,'wMapGroup'),r(p,'wMapNumber')) not in (MAPS['HALL_OF_FAME'],MAPS['LANCES_ROOM']): break
  for cls,ok,seen in results:
    check(f'{label}: {cls} uses the {"rematch" if n==2 else "original"} team and is beaten',ok,seen)
  check(f'{label}: Hall of Fame entry added',hof_wins(p)==(wins0+1)&0xff,f'{wins0} -> {hof_wins(p)}')

p=base(hour=12); team(p)
for e in ('EVENT_BEAT_ELITE_FOUR','EVENT_BEAT_ELITE_4_WILL'): setevent(p,e,e=='EVENT_BEAT_ELITE_FOUR')
w(p,'wJohtoBadges',0xff); w(p,'wKantoBadges',0x7f)               # 15 badges
league(p,'15 badges',1)
p=base(hour=12); team(p); setevent(p,'EVENT_BEAT_ELITE_FOUR')
w(p,'wJohtoBadges',0xff); w(p,'wKantoBadges',0xff)               # 16 badges
league(p,'16 badges',2)
team(p); league(p,'16 badges, second challenge',2)
