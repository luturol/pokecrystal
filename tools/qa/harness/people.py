# Talking to people in the maps: stand next to somebody, read everything, answer.
import sys
from jlib import *
sys.path.insert(0,os.path.join(ROOT,'tools','balance'))
import world as W
SPRITE={n:i for i,n in enumerate(l.split()[1][7:] for l in open(f'{ROOT}/constants/sprite_constants.asm') if re.match(r'\s*const SPRITE_',l))}   # up to the first gap
rd=lambda p,s,o=0: p.memory[1,SYM[s]+o] if SYM[s]>=0xd000 else p.memory[SYM[s]+o]
def flag(p,e): i=EV[e]; return bool(rd(p,'wEventFlags',i//8)>>(i%8)&1)
def start(kanto=0,events=(),clear=()):
  p=base(hour=12); w(p,'wOptions',r(p,'wOptions')&~7|1|1<<6); w(p,'wRepelEffect',250); w(p,'wJohtoBadges',255); w(p,'wKantoBadges',kanto)
  for e in events: setevent(p,e)
  for e in clear: setevent(p,e,False)
  return p
def sprites(p):
  st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st; return [p.memory[1,st+ln*k] for k in range(13) if p.memory[1,st+ln*k]]
def read(p,yes=False):
  words=[]; idle=0
  for n in range(900):
    p.tick(6); t=' '.join(screen_text(p).split())
    if t and (not words or words[-1]!=t): words.append(t)
    p.button('a' if yes and 'YES' in t else 'b',3); idle=idle+1 if not rd(p,'wScriptMode') else 0
    if idle==2 and words: break
  p.tick(20); return ' '.join(words)
def say(p,mapc,script,far=False,yes=False):
  """Stand next to the person with this script and talk. far: over a counter."""
  m=W.Map(mapc); x,y=map(int,re.search(rf'object_event\s+(\d+),\s*(\d+),.*, {script}, ',m.src).groups()); d=2 if far else 1
  busy={(int(a),int(b)) for a,b in re.findall(r'object_event\s+(\d+),\s*(\d+)',m.src)}
  for dx,dy,f in ((0,d,'up'),(-d,0,'right'),(d,0,'left'),(0,-d,'down')):
    a,b=x+dx,y+dy
    if 0<=b<m.h and 0<=a<m.w and (a,b) not in busy and W.PERM[m.c[b][a]]=='LAND':
      warp(p,mapc,a,b); press(p,f); press(p,'a',wait=4)
      if rd(p,'wScriptMode') or 'wTilemap' and p.memory[SYM['wTilemap']+12*20]==0x79: return read(p,yes)
      p.tick(12)
      if rd(p,'wScriptMode'): return read(p,yes)
  return ''
def free(p):
  a=(rd(p,'wXCoord'),rd(p,'wYCoord'))
  for d in ('down','up','left','right'):
    press(p,d,hold=20,wait=20)
    if (rd(p,'wXCoord'),rd(p,'wYCoord'))!=a: return True
  return False
