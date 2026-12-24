# Phase 1.10.2: types on the Pokedex entry page, for caught Pokemon only.
# Argument: 1-4 = a quarter of the 251 Pokemon each; 5 = the other screens.
# Every frame is checked: a cell may have the tag's attribute only while it
# holds a tag tile. The tag is compared pixel by pixel with gfx/battle.
import sys,re;sys.path.insert(0,sys.argv[1])
PART=int(sys.argv[2])
from callharness import BANKSYM
from capture_lib import *
from PIL import Image
G=f'{ROOT}/gfx/battle/'
BIG=Image.open(G+'type_tags.png').convert('L'); SMALL=Image.open(G+'type_tags_small.png').convert('L')
COL=[tuple(int(x) for x in re.findall(r'\d+',l.split(';')[0])) for l in open(G+'type_tags.pal') if 'RGB' in l]
TYPE={};k=0
for l in open(f'{ROOT}/constants/type_constants.asm'):
  m=re.match(r'\s*const_next (\d+)',l)
  if m: k=int(m.group(1))
  m=re.match(r'\s*const (\w+)',l)
  if m: TYPE[m.group(1)]=k; k+=1
# the types as written in the base stats, in Pokedex order
BASE=[]
for f in re.findall(r'INCLUDE "(data/pokemon/base_stats/\w+\.asm)"',open(f'{ROOT}/data/pokemon/base_stats.asm').read()):
  BASE.append(tuple(TYPE[x] for x in re.search(r'db (\w+), (\w+) ; type',open(f'{ROOT}/{f}').read()).groups()))
X,Y,ATTR=9,1,0x0a
BLACK=(0,0,0)
def expected(t1,t2):
  i=lambda t: t if t<10 else t-10
  g=[[BLACK]*32 for _ in range(8)]; w_=24 if t1==t2 else 32
  for y in range(7):
    for x in range(w_):
      if y in (0,6) and x in (0,w_-1): continue
      t=t1 if t1==t2 or x<16 else t2
      ink=(BIG.getpixel((x,8*i(t)+y)) if t1==t2 else SMALL.getpixel((x%16,8*i(t)+y)))<128
      g[y][x]=BLACK if ink else COL[i(t)]
  return g
def ok(p,n,scx=5):
  im=p.screen.image.convert('RGB'); e=expected(*BASE[n-1]) if n else [[BLACK]*32]*8
  return all(tuple(v>>3 for v in im.getpixel((X*8-scx+i,Y*8+j)))==e[j][i] for j in range(8) for i in range(32))
class Watch:
  def __init__(s,p): s.p=p; s.bad=[]; s.seen=0; s.frames=0
  def __getattr__(s,k): return getattr(s.p,k)
  def tick(s,n=1,*a,**k):
    for _ in range(n):
      r_=s.p.tick(1); m=s.p.memory; s.frames+=1
      if not m[0xff40]&0x80: continue
      c=[(m[0,0x9800+Y*32+X+i],m[1,0x9800+Y*32+X+i]) for i in range(4)]
      s.seen+=any(a_==ATTR for _,a_ in c)
      if any(a_==ATTR and not 0xc6<=t<0xca for t,a_ in c):
        x0=max(0,X*8-m[0xff43])
        if len(s.p.screen.image.convert('RGB').crop((x0,Y*8,x0+32,Y*8+8)).getcolors())>1:
          if not s.bad: s.p.screen.image.save(f'{OUT}/bad.png')
          s.bad.append((s.frames,[(hex(t),hex(a_)) for t,a_ in c]))
    return r_
def start(caught=True,seen=True):
  p=Watch(base(hour=12)); m=p.memory
  for i in range(32): m[SYM['wPokedexSeen']+i]=0xff if seen else 0; m[SYM['wPokedexCaught']+i]=0xff if caught else 0
  m[SYM['wStatusFlags']]|=1; w(p,'wLastDexMode',1)   # Pokedex owned; numeric order
  return p
def open_dex(p):
  press(p,'start',wait=40)
  for _ in range(10):
    m=p.memory; b=SYM['wTilemap']; rows=screen_text(p).split('\n'); y=next((y for y in range(18) for x in range(20) if m[b+20*y+x]==0xed),None)
    if y is not None and 'DEX' in rows[y]: break
    press(p,'down',wait=10)
  press(p,'a',wait=120)
def goto(p,n):
  for _ in range((n-1)//7): press(p,'right',wait=12)
  for _ in range((n-1)%7): press(p,'down',wait=12)
def entry(p,n): goto(p,n); press(p,'a',wait=130)

if PART<5:
  lo=1+(PART-1)*63; hi=min(251,lo+62); p=start(); open_dex(p); entry(p,lo); bad=[]
  for n in range(lo,hi+1):
    for _ in range(60):   # wait for the palettes
      if r(p,'wTempSpecies')==n and ok(p,n): break
      p.tick(3)
    if not(r(p,'wTempSpecies')==n and ok(p,n)): bad.append((n,MON[n],r(p,'wTempSpecies'))); shot(p,f'bad_{MON[n]}')
    for _ in range(8 if n<hi else 0):   # the screen ignores buttons while it loads
      press(p,'down',hold=4,wait=8)
      for _ in range(20):
        if r(p,'wTempSpecies')!=n: break
        p.tick(3)
      if r(p,'wTempSpecies')!=n: break
  check(f'Pokemon {lo}-{hi} show their types',not bad and len(BASE)==251,f'{hi-lo+1-len(bad)}/{hi-lo+1} bad={bad[:5]}')
  check('no frame with wrong tag tiles',not p.bad and p.seen,f'{p.bad[:2]} tags up for {p.seen} frames')
else:
  V=lambda p: [p.memory[1,a] for a in range(0x8000,0x9800)]   # VRAM bank 1 tiles
  p=start(); w(p,'wRepelEffect',250); warp(p,'GOLDENROD_CITY',20,20); p.tick(60); before=V(p)   # a map that fills VRAM with sprites
  spr=sorted(m_ for m_ in range(0x80) if any(before[0x800+16*m_:0x810+16*m_]))
  open_dex(p); entry(p,130); shot(p,'dual'); check('two types (Gyarados)',ok(p,130))
  press(p,'a',wait=60); shot(p,'page2'); check('page 2 keeps the tag',ok(p,130)); press(p,'a',wait=60); check('back on page 1',ok(p,130))
  press(p,'right',wait=15); press(p,'a',wait=200); shot(p,'area'); press(p,'b',wait=200); shot(p,'after_area'); check('after AREA',ok(p,130))
  press(p,'right',wait=15); press(p,'a',wait=90); check('after CRY',ok(p,130))
  press(p,'right',wait=15); press(p,'a',wait=200); shot(p,'print')
  for _ in range(12):
    press(p,'b',hold=20,wait=60)
    if ok(p,130): break
  shot(p,'after_print'); check('after PRNT (no printer, canceled)',ok(p,130))
  press(p,'b',wait=150); shot(p,'list')
  for _ in range(3): press(p,'b',wait=150)
  p.tick(200); shot(p,'map'); after=V(p)
  diff=[hex(0x8000+i) for i in range(0x1600) if before[i]!=after[i] and not 0x1000<=i]
  check('the overworld sprites in VRAM are intact after closing the Pokedex',not diff and any(before[0xc60:0xca0]),f'{len(spr)} walking tiles loaded, changed: {diff[:4]}')
  check('no frame with wrong tag tiles',not p.bad and p.seen,f'{p.bad[:2]} {p.seen}')
  p=start(caught=False); open_dex(p); entry(p,130); shot(p,'seen_only'); check('a Pokemon that was only seen shows no type',ok(p,None) and 'GYARADOS' in screen_text(p))
  # caught and seen next to each other: the tag must go away
  m=p.memory; m[SYM['wPokedexCaught']+16]=0x02; press(p,'down',wait=130); press(p,'up',wait=130); check('it shows once caught',ok(p,130)); press(p,'down',wait=130); check('the next one, only seen, shows none',ok(p,None) and r(p,'wTempSpecies')==131)
  check('no frame with wrong tag tiles, mixed entries',not p.bad,p.bad[:2])
  # the page shown after a capture
  p=start(caught=False); set_mon(p,0,'FERALIGATR',50); strong(p); wild_battle(p); throw(p,'MASTER_BALL'); got=None
  for _ in range(300):
    p.tick(10)
    t=screen_text(p)
    if 'HT' in t and 'WT' in t: p.tick(150); got=r(p,'wTempSpecies'); break
    if p.frame_count%40<10: p.button('b',4)
  shot(p,'new_entry'); check('the new entry after a capture shows the types',got and ok(p,got),MON.get(got))
  press(p,'a',wait=60); check('and on its page 2',got and ok(p,got)); shot(p,'new_entry_2')
  for _ in range(40): press(p,'b',wait=40)
  p.tick(200); shot(p,'map_after_capture'); check('back on the map',r(p,'wBattleMode')==0 and r(p,'wPartyCount')==2,party(p)); check('no frame with wrong tag tiles after a capture',not p.bad,p.bad[:2])
  # a Game Corner prize opens the same page from the map
  p=start(caught=False); w(p,'wRepelEffect',250); give_test_mon(p); strong(p); give_key(p,'COIN_CASE'); w(p,'wCoins',9999>>8); w(p,'wCoins',9999&255,1)
  warp(p,'GOLDENROD_GAME_CORNER',18,3); p.tick(60); before=V(p); press(p,'up',wait=20); press(p,'a',wait=60); got=None
  for _ in range(120):
    t=screen_text(p)
    if 'HT' in t and 'WT' in t: p.tick(150); got=r(p,'wTempSpecies'); shot(p,'prize_entry'); break
    press(p,'a',wait=25)
  check('a Game Corner prize shows its types',got and ok(p,got),MON.get(got))
  for _ in range(30): press(p,'b',wait=40)
  p.tick(120); after=V(p); shot(p,'after_prize'); diff=[hex(0x8000+i) for i in range(0x1000) if before[i]!=after[i]]
  check('the overworld sprites are intact after the prize',not diff and r(p,'wPartyCount')==2 and any(before[0xc60:0xca0]),(diff[:4],party(p),any(before[0xc60:0xca0])))
  check('no frame with wrong tag tiles after the prize',not p.bad,p.bad[:2])
