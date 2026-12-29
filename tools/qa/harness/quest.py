# Playing a quest from start to end: walk, talk, fight and read.
from people import *
from collections import deque
def team(p,win):
  m=p.memory; b=SYM['wPartyMon1']; hp=900 if win else 1; own_mon(p,0,'LUGIA' if win else 'PIDGEY',100 if win else 2)
  for i in range(34,48,2): m[b+i]=hp>>8; m[b+i+1]=hp&255
  if not win: m[b+42]=m[b+43]=m[b+44]=m[b+45]=0
  m[b+2]=0x39; m[b+23]=30; m[b+3]=0x3a; m[b+24]=30; m[b+32]=0   # Surf, Ice Beam
def play(p,snap=None):
  """Fight and read until the player is free. Returns the text, the battles fought, and if the player blacked out."""
  words=[]; idle=0; fights=[]; inside=False; whited=False; m=p.memory
  for n in range(4000):
    p.tick(6); t=' '.join(screen_text(p).split()); mode=rd(p,'wBattleMode')
    if t and (not words or words[-1]!=t): words.append(t)
    if snap and snap in t: shot(p,'quest_'+snap.split()[0])
    if 'FIGHT' in t and 'RUN' in t:
      if not inside: inside=True; fights.append([(MON.get(rd(p,'wOTPartySpecies',k)),rd(p,'wOTPartyMon1',48*k+31)) for k in range(rd(p,'wOTPartyCount'))])
      m[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
    else: p.button('a' if inside and n%2 else 'b',3)
    if inside and not mode and not rd(p,'wScriptMode') and 'FIGHT' not in t: inside=False
    whited=whited or 'whited' in t
    idle=idle+1 if not mode and not rd(p,'wScriptMode') else 0
    if idle>25: break
  return ' '.join(words),fights,whited
def go(p,mapc,x,y,face,**k): warp(p,mapc,x,y); press(p,face); press(p,'a',wait=4); return play(p,**k)

class Grid:
  """What can be walked in a map. changes: {(x, y of the block in steps): block}, as changeblock."""
  def __init__(s,mapc,changes={}):
    s.m=W.Map(mapc); s.c=[list(l) for l in s.m.c]
    if changes:
      ts=re.search(rf'^\tmap {s.name(mapc)}, TILESET_(\w+)',open(f'{ROOT}/data/maps/maps.asm').read(),re.M).group(1).lower()
      coll=re.findall(r'tilecoll (\w+), (\w+), (\w+), (\w+)',open(f'{ROOT}/data/tilesets/{ts}_collision.asm').read())
      for (x,y),b in changes.items():
        for k in range(4): s.c[y+k//2][x+k%2]=0 if coll[b][k]=='FLOOR' else 0x72 if coll[b][k] in ('LADDER','STAIRCASE') else 0x7b if coll[b][k]=='CAVE' else 7
    s.warps=[(int(a),int(b)) for a,b in re.findall(r'warp_event\s+(\d+),\s*(\d+)',s.m.src)]
    s.objects=[(int(a),int(b),l,e) for a,b,l,e in re.findall(r'object_event\s+(\d+),\s*(\d+),.*, (\w+), (\S+)',s.m.src)]
  @staticmethod
  def name(mapc): return next(f[:-4] for f in os.listdir(f'{ROOT}/maps') if f.endswith('.asm') and re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])','_',f[:-4]).upper().replace('_B_','_B').replace('B1_F','B1F').replace('B2_F','B2F').replace('B3_F','B3F')==mapc)
  def free(s,x,y,busy=()): return 0<=y<s.m.h and 0<=x<s.m.w and W.PERM[s.c[y][x]]=='LAND' and (x,y) not in busy
  def flood(s,start,busy=()):
    """{cell: the cell before it}. A warp ends a path: it cannot be crossed."""
    prev={start:None}; q=deque([start])
    while q:
      a=q.popleft()
      if a in s.warps and a!=start: continue
      for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
        n=(a[0]+dx,a[1]+dy)
        if n not in prev and s.free(*n,busy): prev[n]=a; q.append(n)
    return prev
def people_at(p):
  st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st
  return {(p.memory[1,st+ln*k+0x10]-4,p.memory[1,st+ln*k+0x11]-4) for k in range(12) if p.memory[1,st+ln*k]}
def here(p): return (rd(p,'wMapGroup'),rd(p,'wMapNumber'))
def walk(p,mapc,to,changes={}):
  """Walk there from where the player is, fighting whoever stops them. Returns the text and the battles."""
  text='';fights=[]
  for _ in range(200):
    at=(rd(p,'wXCoord'),rd(p,'wYCoord'))
    if at==to and at in Grid(mapc,changes).warps: p.tick(200)
    if here(p)!=MAPS[mapc] or at==to: return text,fights
    prev=Grid(mapc,changes).flood(at,people_at(p)); assert to in prev,(mapc,at,to,people_at(p))
    c=to
    while prev[c]!=at: c=prev[c]
    d={(0,1):'down',(0,-1):'up',(1,0):'right',(-1,0):'left'}[(c[0]-at[0],c[1]-at[1])]
    press(p,d,hold=4,wait=4); press(p,d,hold=12,wait=14)
    if rd(p,'wScriptMode') or rd(p,'wBattleMode'): t,f,l=play(p); text+=t; fights+=f
    if here(p)!=MAPS[mapc]: p.tick(120)
  raise AssertionError((mapc,'too long',at,to))
