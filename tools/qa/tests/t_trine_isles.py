# Phase 2.14: the Trine Isles. Argument:
# MAPS    every place can be reached, with every puzzle; the sea goes from isle to isle
# PUZZLES the slopes, the ice and the shutters, step by step in the game
# STORY1  James in Olivine City, the keeper, the three birds and the guards
# STORY2  the station, the engine, the bells, Lugia, the gift and the way back
# TEAMS   the agents of an isle are strong against its bird, and no type comes twice
# WILD    what lives on the grass, the lava, the ice and the water
# RULES   a guardian cannot be caught, left or skipped; losing to one; a Poke Doll
# GATES   before Jasmine and after everything; the map of the Pokegear
# SAVE    a save made on each map; an older save
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from quest import *
NAMES={'TRINE_ISLES':'TrineIsles','TRINE_HOUSE':'TrineHouse','EMBER_ISLE':'EmberIsle','EMBER_CRATER':'EmberCrater','RIME_ISLE':'RimeIsle','RIME_LAKE':'RimeLake','SPARK_ISLE':'SparkIsle','SPARK_HEIGHTS':'SparkHeights','MERIDIAN_STATION':'MeridianStation','TIDE_SHRINE':'TideShrine'}
Grid.name=staticmethod(lambda m,old=Grid.name:NAMES.get(m) or old(m))
ISLES=('TRINE_ISLES','EMBER_ISLE','EMBER_CRATER','RIME_ISLE','RIME_LAKE','SPARK_ISLE','SPARK_HEIGHTS')
if not all(n in MAPS for n in NAMES): print('FAIL the Trine Isles are in this ROM | no such maps'); sys.exit()
SPRITE['MOLTRES']=0x9e; SPRITE['LUGIA']=0xa1; JAS='EVENT_BEAT_JASMINE'; BIRDS=('EVENT_CALMED_EMBER_BIRD','EVENT_CALMED_RIME_BIRD','EVENT_CALMED_SPARK_BIRD'); ENGINE='EVENT_STOPPED_TIDE_ENGINE'; BELLS='EVENT_RANG_THE_TIDE_BELLS'
AGENTS=('MARLO','AMOS','COLE','BRAM','OTTO','JORN')
COLL=W.COLL; HOP,ICE,UPW=COLL['HOP_DOWN'],COLL['ICE'],COLL['UP_WALL']; GATES={1:(18,24),2:(32,14),3:(42,30)}
def coll(m): return [list(l) for l in W.Map(m).c]
def opened(c,gates):
  for g in gates:
    x,y=GATES[g]
    for k in range(4): c[y+k//2][x+k%2]=COLL['GRASS_48']
  return c
def flood(c,start,busy=(),surf=True):
  """Every place where the player can stand still. Ledges go one way and ice is slid on."""
  h,w_=len(c),len(c[0]); prev={start:None}; q=deque([start])
  def can(x,y,dx,dy):
    a,b=x+dx,y+dy
    if not(0<=a<w_ and 0<=b<h) or (a,b) in busy: return False
    k=W.PERM[c[b][a]]
    if k=='WALL' or c[b][a]==0x27 or k=='WATER' and not surf: return False
    return not(dy==-1 and c[y][x]==UPW or dy==1 and c[b][a]==UPW)
  while q:
    x,y=q.popleft()
    for d,(dx,dy) in W.DIRS.items():
      if c[y][x]==HOP and dy==1: n=(x,y+2)
      elif can(x,y,dx,dy):
        n=(x+dx,y+dy)
        while c[n[1]][n[0]]==ICE and can(*n,dx,dy): n=(n[0]+dx,n[1]+dy)
      else: continue
      if n not in prev and n not in busy: prev[n]=((x,y),d.lower()); q.append(n)
  return prev
def way(prev,to):
  o=[]
  while prev[to]: to,d=prev[to]; o.append(d)
  return o[::-1]
def objects(m): return [(int(a),int(b),l,e) for a,b,l,e in re.findall(r'object_event\s+(\d+),\s*(\d+),.*, (\w+), (\S+)',W.Map(m).src)]
def texts(m,k): return [(int(a),int(b)) for a,b in re.findall(k+r'\s+(\d+),\s*(\d+)',W.Map(m).src)]
near=lambda c,p:any((c[0]+a,c[1]+b) in p for a,b in ((0,1),(0,-1),(1,0),(-1,0)))
at=lambda p:(rd(p,'wXCoord'),rd(p,'wYCoord'))
def go_on(p,steps,goal=None):
  """Press these directions, one stop at a time. Fights whoever stops the player."""
  text='';fights=[]
  for d in steps:
    a=at(p); m0=here(p); press(p,d,hold=4,wait=4)
    for _ in range(3):
      press(p,d,hold=10,wait=14)
      if at(p)!=a or here(p)!=m0: break
    for _ in range(90):
      b=at(p); p.tick(10)
      if at(p)==b: break
    if rd(p,'wScriptMode') or rd(p,'wBattleMode'): t,f,l=play(p); text+=t; fights+=f
  return text,fights
def follow(p,m,to,c=None,busy=True,tries=60):
  """Go to a place by the shortest way, surfing if needed, and plan again after every stop."""
  text='';fights=[]; c=c or coll(m)
  for _ in range(tries*6):
    a=at(p)
    if a==to: return text,fights
    pr=flood(c,a,people_at(p) if busy else ()); assert to in pr,(m,a,to)
    d=way(pr,to)[0]; x,y=a; dx,dy=W.DIRS[d.upper()]
    if W.PERM[c[y][x]]=='LAND' and 0<=y+dy<len(c) and 0<=x+dx<len(c[0]) and W.PERM[c[y+dy][x+dx]]=='WATER' and c[y][x]!=HOP:
      press(p,d,hold=3,wait=10); press(p,'a',wait=30); t=''
      for _ in range(60):
        t+=screen_text(p); press(p,'a',wait=14)
        if at(p)!=a: break
      p.tick(60); continue
    t,f=go_on(p,[d]); text+=t; fights+=f
  raise AssertionError((m,'too long',at(p),to))
if PART=='MAPS':
  for m in ISLES:
    c=opened(coll(m),(1,2,3) if m=='SPARK_HEIGHTS' else ()); ob=objects(m); busy={o[:2] for o in ob}
    st={'TRINE_ISLES':(24,42),'EMBER_ISLE':(50,22),'EMBER_CRATER':(26,47),'RIME_ISLE':(27,44),'RIME_LAKE':(27,47),'SPARK_ISLE':(3,24),'SPARK_HEIGHTS':(0,24)}[m]
    pr=flood(c,st,busy); lone=[o for o in ob if not near(o,pr)]; check(f'{m}: everybody and everything can be reached, past everybody',not lone,lone)
    lone=[b for b in texts(m,'bg_event') if not near(b,pr)]; check(f'{m}: everything can be read',not lone,lone)
    stand=[o for o in ob if W.PERM[c[o[1]][o[0]]]!='LAND']; check(f'{m}: they stand on land',not stand and len(busy)==len(ob),stand)
    trap=[n for n in list(pr)[::9] if st not in flood(c,n,busy)]; check(f'{m}: the player can always go back',not trap,trap[:5])
    ids=len(open(f'{ROOT}/maps/{NAMES[m]}.blk','rb').read()); check(f'{m}: the block file has the size of the map',ids==28*24,ids)
  # the sea between two isles must look the same with the tiles of either
  blk=lambda m:open(f'{ROOT}/maps/{NAMES[m]}.blk','rb').read(); cell=lambda m,x,y:blk(m)[y*28+x]
  bad=[(m,x,y) for m,xs,ys in (('TRINE_ISLES',range(3),range(24)),('TRINE_ISLES',range(25,28),range(24)),('TRINE_ISLES',range(28),range(3)),('EMBER_ISLE',range(25,28),range(24)),('SPARK_ISLE',range(3),range(24)),('RIME_ISLE',range(28),range(21,24))) for x in xs for y in ys if not 1<=cell(m,x,y)<=10]
  check('where two sets of tiles meet there is only open sea',not bad,bad[:5])
  w4=[open(f'{ROOT}/data/tilesets/{n}_isle{"s" if n=="trine" else ""}_metatiles.bin','rb').read() for n in ('trine','ember','rime','spark')]
  co=[re.findall(r'tilecoll ([^;]*)',open(f'{ROOT}/data/tilesets/{n}_isle{"s" if n=="trine" else ""}_collision.asm').read()) for n in ('trine','ember','rime','spark')]
  check('and its blocks are the same in the four sets',all(c[:11]==co[0][:11] for c in co) and all(len(a)%16==0 and len(a)//16==len(c)<=256 for a,c in zip(w4,co)),[len(c) for c in co])
  # cross every border in the game
  p=start(0,(JAS,)); team(p,True); w(p,'wPlayerState',4)
  for a,b,x,y,d,n in (('TRINE_ISLES','EMBER_ISLE',1,30,'left',3),('EMBER_ISLE','TRINE_ISLES',54,30,'right',3),('TRINE_ISLES','RIME_ISLE',30,1,'up',3),('RIME_ISLE','TRINE_ISLES',30,46,'down',3),('TRINE_ISLES','SPARK_ISLE',54,20,'right',3),('SPARK_ISLE','TRINE_ISLES',1,20,'left',3),('EMBER_ISLE','EMBER_CRATER',26,1,'up',3),('EMBER_CRATER','EMBER_ISLE',26,46,'down',3),('RIME_ISLE','RIME_LAKE',27,1,'up',3),('RIME_LAKE','RIME_ISLE',27,46,'down',3),('SPARK_ISLE','SPARK_HEIGHTS',54,24,'right',3),('SPARK_HEIGHTS','SPARK_ISLE',1,24,'left',3)):
    sea=W.PERM[coll(a)[y][x]]=='WATER'; w(p,'wPlayerState',4 if sea else 0); warp(p,a,x,y)
    if d!='zz': go_on(p,[d]*n); p.tick(60)
    ex=(x if d in('up','down') else (55-(n-2) if d=='left' else n-2), y if d in('left','right') else (47-(n-2) if d=='up' else n-2)); check(f'{a} -> {b}',here(p)==MAPS[b] and all(abs(u-v)<=(3 if (k==0)==(d in ('left','right')) else 0) for k,(u,v) in enumerate(zip(at(p),ex))) and rd(p,'wPlayerState')==(4 if sea else 0),(here(p),at(p),ex)); shot(p,f'{a}_{d}')
  p.stop(save=False)
elif PART=='PUZZLES':
  ev=(JAS,*('EVENT_BEAT_AGENT_'+a for a in AGENTS))
  p=start(0,ev); team(p,True); warp(p,'EMBER_CRATER',26,46)
  follow(p,'EMBER_CRATER',(28,11)); check('the slopes: from the shore to the bird of fire, on foot',at(p)==(28,11),at(p)); shot(p,'crater')
  c=coll('EMBER_CRATER'); led=[(x,y) for y in range(48) for x in range(56) if c[y][x]==HOP]; x,y=led[0]; warp(p,'EMBER_CRATER',x,y); go_on(p,['down']); ok=at(p)==(x,y+2); go_on(p,['up']); check('a ledge goes down and not up',ok and at(p)==(x,y+2),(at(p),(x,y)))
  solid_=[[0xff if v==HOP else v for v in l] for l in c]; check('and the way needs one',(28,11) not in flood([[7 if (x,y+1) in {(a,b+1) for a,b in led} else v for x,v in enumerate(l)] for y,l in enumerate(c)],(26,46)))
  warp(p,'RIME_LAKE',27,41); follow(p,'RIME_LAKE',(27,23)); check('the ice: from the south bank to the north bank, sliding',at(p)==(27,23),at(p))
  n=len(way(flood(coll('RIME_LAKE'),(27,40)),(27,24))); check('it takes a few slides',8<=n<=20,n)
  follow(p,'RIME_LAKE',(27,13)); check('then over the water to the bird of ice',at(p)==(27,13) and rd(p,'wPlayerState')==0,(at(p),rd(p,'wPlayerState'))); shot(p,'islet')
  out=flood(coll('RIME_LAKE'),(3,10)); check('the water of the lake is not reached from the sea',(27,13) not in {n for n in flood([[7 if v==ICE else v for v in l] for l in coll('RIME_LAKE')],(3,10))})
  warp(p,'SPARK_HEIGHTS',6,18); gate=lambda g:flag(p,f'EVENT_SPARK_HEIGHTS_GATE_{g}')
  def lever(x,y): warp(p,'SPARK_HEIGHTS',x,y); press(p,'up',hold=3,wait=10); press(p,'a',wait=4); a=read(p,yes=True); p.tick(60); return a
  def blocks(): return [p.memory[SYM['wOverworldMapBlocks']+(y//2+3)*34+x//2+3] for x,y in GATES.values()]
  b0=blocks(); check('at first only the second shutter is open',b0[0]==b0[2]!=b0[1],b0); shut=b0[0]
  a=lever(6,18); b=blocks(); check('lever A: shutters 1 and 2','LEVER A' in a and [v==shut for v in b]==[False,True,True],(a,b)); shot(p,'lever')
  lever(10,33); b=blocks(); check('then lever B: all three are open',shut not in b,b)
  warp(p,'SPARK_HEIGHTS',10,25); b=blocks(); follow(p,'SPARK_HEIGHTS',(48,19),opened(coll('SPARK_HEIGHTS'),(1,2,3))); check('and the way to the bird of thunder is free, also after coming back',shut not in b and at(p)==(48,19),(b,at(p)))
  warp(p,'SPARK_HEIGHTS',24,11); press(p,'up',hold=3,wait=10); press(p,'a',wait=4); read(p); check('no is an answer',shut not in blocks()); a=lever(24,11); b=blocks(); check('lever C: the second only',[v==shut for v in b]==[False,True,False],b)
  for g in ((),(1,),(2,),(3,),(1,2),(1,3),(2,3)): check(f'with shutters {g} open the bird cannot be reached',(48,19) not in flood(opened(coll('SPARK_HEIGHTS'),g),(0,24)))
  p.stop(save=False)
elif PART in('STORY1','STORY2'):
  p=start(0,(JAS,),clear=()); team(p,True); w(p,'wKantoBadges',0)
  if PART=='STORY1':
    warp(p,'OLIVINE_CITY',20,23); press(p,'right'); press(p,'a',wait=4); t=read(p); check('James: no is an answer','JASMINE' in t and 'Another day' in t and not flag(p,'EVENT_BEAT_SAILOR_JAMES') and free(p),t[-90:])
    warp(p,'OLIVINE_CITY',20,23); press(p,'right'); press(p,'a',wait=4); txt_='';f=[]
    for _ in range(300):
      t=' '.join(screen_text(p).split()); txt_+=t; press(p,'a',wait=8)
      if rd(p,'wBattleMode'): break
    t,f,l=play(p); check('James battles with his Donphan, the strongest of his four',f and f[0][-1][0]=='DONPHAN' and len(f[0])==4 and f[0][-1][1]==max(v for _,v in f[0]) and flag(p,'EVENT_BEAT_SAILOR_JAMES'),f)
    check('he tells of the isles and of Meridian','TRINE ISLES' in t and 'MERIDIAN' in t,t[-200:])
    warp(p,'OLIVINE_CITY',20,23); press(p,'right'); press(p,'a',wait=4); t=read(p,yes=True); p.tick(240); check('the boat: to the pier of the isles',here(p)==MAPS['TRINE_ISLES'] and at(p)==(24,42) and 'getting worse' in t,(here(p),at(p),t[-80:])); shot(p,'pier')
    follow(p,'TRINE_ISLES',(17,26)); go_on(p,['up']); p.tick(200); check('into the house of the keeper, on foot',here(p)==MAPS['TRINE_HOUSE'],here(p))
    w(p,'wPartyMon1HP',0,0); w(p,'wPartyMon1HP',5,1); warp(p,'TRINE_HOUSE',2,4); press(p,'up'); press(p,'a',wait=4); t=read(p); check('the keeper: the three birds, where they are, and a rest','west' in t and 'north' in t and 'east' in t and 'bell' in t and flag(p,'EVENT_MET_THE_KEEPER') and rd(p,'wPartyMon1HP')*256+rd(p,'wPartyMon1HP',1)==900,t[-100:])
    warp(p,'TRINE_ISLES',24,21); s=sprites(p).count(SPRITE['AGENT']); a=go(p,'TRINE_ISLES',24,21,'up')[0]; b=go(p,'TRINE_ISLES',41,39,'up')[0]; check('guards at the shrine and at the station',s==1 and 'shrine' in a and 'siphons' in b,(s,a,b))
    for m,x,y,f,name,ev,say_ in (('EMBER_CRATER',28,11,'up','MOLTRES',BIRDS[0],'OF FIRE'),('RIME_LAKE',27,13,'up','ARTICUNO',BIRDS[1],'OF ICE'),('SPARK_HEIGHTS',48,19,'up','ZAPDOS',BIRDS[2],'OF THUNDER')):
      warp(p,m,x,y); press(p,f); press(p,'a',wait=4); sp=None; lv=None; words=''
      for _ in range(600):
        words+=' '.join(screen_text(p).split())+' '; press(p,'b',wait=4)
        if rd(p,'wBattleMode') and 'FIGHT' in screen_text(p): sp=MON.get(rd(p,'wEnemyMonSpecies')); lv=rd(p,'wEnemyMonLevel'); shot(p,'battle_'+name); break
      t,_,_=play(p); last='last siphon' in ' '.join(t.split()) or 'last' in t; check(f'{name}, level 48, is calmed and flies away',sp==name and lv==48 and flag(p,ev) and say_ in t and free(p) and last==(name=='ZAPDOS'),(sp,lv,t[-160:]))
      warp(p,m,x,y+1); check(f'{name} is gone',{'MOLTRES':'MOLTRES','ARTICUNO':'ICE_BIRD','ZAPDOS':'THUNDER_BIRD'}[name] not in [k for k,v in SPRITE.items() if v in sprites(p)],sprites(p))
      check(f'{name}: nothing is caught, and the Pokedex only saw it',rd(p,'wPartyCount')==1)
    warp(p,'TRINE_HOUSE',2,4); press(p,'up'); press(p,'a',wait=4); t=read(p); check('the keeper sends the player to the station','station' in t,t[:120]); warp(p,'TRINE_ISLES',41,39); check('the guard of the station has left',SPRITE['AGENT'] not in sprites(p)); go_on(p,['up','up']); p.tick(200); check('and its door is open',here(p)==MAPS['MERIDIAN_STATION'],here(p))
  else:
    for e in (*BIRDS,'EVENT_BEAT_SAILOR_JAMES','EVENT_MET_THE_KEEPER'): setevent(p,e)
    a=go(p,'MERIDIAN_STATION',9,3,'up')[0]; check('the engine is guarded until Vesper loses','Hands off' in a and not flag(p,ENGINE),a)
    warp(p,'MERIDIAN_STATION',9,18); t,f=walk(p,'MERIDIAN_STATION',(9,6)); check('two agents on the way',flag(p,'EVENT_BEAT_AGENT_REED') and flag(p,'EVENT_BEAT_AGENT_PIKE') and len(f)==2,f)
    press(p,'up'); press(p,'a',wait=4); t,f,l=play(p); check('Vesper: six Pokemon',flag(p,'EVENT_BEAT_DIRECTOR_VESPER') and f and len(f[0])==6,f)
    warp(p,'MERIDIAN_STATION',9,3); press(p,'up'); press(p,'a',wait=4); a=read(p); check('the engine: no is an answer',not flag(p,ENGINE),a); press(p,'up'); press(p,'a',wait=4); a=read(p,yes=True); p.tick(200); s=sprites(p); check('then it is off, and Meridian leaves',flag(p,ENGINE) and 'closing its doors' in a and SPRITE['AGENT'] not in s and SPRITE['VESPER'] not in s and free(p),(a[-90:],s))
    for m,x,y in (('EMBER_ISLE',30,20),('EMBER_CRATER',28,25),('RIME_ISLE',28,20),('RIME_LAKE',26,21),('SPARK_ISLE',33,25),('SPARK_HEIGHTS',24,22),('TRINE_ISLES',24,21)): warp(p,m,x,y); check(f'{m}: no agents any more',SPRITE['AGENT'] not in sprites(p))
    go_on(p,['up','up']); p.tick(200); check('the shrine is open',here(p)==MAPS['TIDE_SHRINE'],here(p)); shot(p,'shrine')
    bell={'F':(6,11),'I':(13,11),'T':(9,10)}
    follow_bell=lambda x,y:follow(p,'TIDE_SHRINE',(x,y))
    ring_=lambda k:(follow_bell(*bell[k]),press(p,'up'),press(p,'a',wait=4),read(p,yes=True))[-1]
    a=ring_('F'); b=ring_('T'); c=ring_('T'); d=ring_('T'); e_=ring_('I'); check('wrong notes start the song again','fell' in a and 'listening' in b and 'fell' in c and 'listening' in d and 'fell' in e_ and not flag(p,BELLS),(a[-60:],c[-60:],e_[-60:]))
    for k in 'TFI': a=ring_(k); check(f'the song: {k}','listening' in a,a[-60:])
    follow_bell(*bell['T']); press(p,'up'); press(p,'a',wait=4); a='';seen=False
    for n in range(1500):
      p.tick(6); t=' '.join(screen_text(p).split()); a+=t+' '; p.button('a' if 'YES' in t else 'b',3)
      if SPRITE['LUGIA'] in sprites(p) and not seen: seen=True; p.tick(40); shot(p,'lugia')
      if n>300 and not rd(p,'wScriptMode') and flag(p,BELLS): break
    check('the fourth note calls Lugia, and the storm ends',seen and flag(p,BELLS) and 'storm is over' in a and SPRITE['LUGIA'] not in sprites(p) and free(p),a[-90:])
    warp(p,'TIDE_SHRINE',9,10); check('it does not come twice',SPRITE['LUGIA'] not in sprites(p)); a=ring_('F'); check('the bells rest','trembling' in a,a)
    warp(p,'TRINE_HOUSE',2,4); press(p,'up'); press(p,'a',wait=4); a=read(p); check('the keeper: a gift, and a word on the other Lugia','MYSTIC WATER' in a and 'CIANWOOD' in a and flag(p,'EVENT_GOT_THE_KEEPERS_GIFT'),a[:200]); press(p,'up'); press(p,'a',wait=4); b=read(p); check('only once','MYSTIC WATER' not in b,b[:90])
    setevent(p,'EVENT_FOUGHT_LUGIA'); press(p,'up'); press(p,'a',wait=4); b=read(p); check('she knows if the player met it','there are two' in b,b[:90])
    check('the Lugia and the birds to catch are untouched',not any(flag(p,e) for e in EV if re.match(r'EVENT_(CAUGHT|FOUGHT)_(MOLTRES|ARTICUNO|ZAPDOS)',e)))
    warp(p,'TRINE_ISLES',24,42); press(p,'right'); press(p,'a',wait=4); a=read(p,yes=True); p.tick(240); check('James takes the player back to Olivine City',here(p)==MAPS['OLIVINE_CITY'] and at(p)==(20,23) and free(p),(here(p),at(p)))
  p.stop(save=False)
elif PART=='TEAMS':
  src=open(f'{ROOT}/data/trainers/parties.asm').read(); g=src[src.index('AgentGroup:'):src.index('MeridianBossGroup:')]
  party_={n:re.findall(r'^\tdb (\d+), (\w+),',b,re.M) for n,b in re.findall(r'db "(\w+)@", TRAINERTYPE_\w+\n(.*?)\tdb -1',g,re.S)}
  def types(s):
    f=next(f for f in os.listdir(f'{ROOT}/data/pokemon/base_stats') if f[:-4].replace('_','').upper()==s.replace('_','')); return set(re.search(r'db (\w+), (\w+) ; type',open(f'{ROOT}/data/pokemon/base_stats/{f}').read()).groups())
  eff={}
  for a,d,e in re.findall(r'^\s*db (\w+),\s*(\w+),\s*(\w+)',open(f'{ROOT}/data/types/type_matchups.asm').read(),re.M): eff[a,d]={'SUPER_EFFECTIVE':2,'NOT_VERY_EFFECTIVE':.5,'NO_EFFECT':0}[e]
  plan={'MOLTRES':(('MARLO','WATER','EMBER_ISLE'),('AMOS','ELECTRIC','EMBER_CRATER')),'ARTICUNO':(('COLE','FIRE','RIME_ISLE'),('BRAM','STEEL','RIME_LAKE')),'ZAPDOS':(('OTTO','ROCK','SPARK_ISLE'),('JORN','ICE','SPARK_HEIGHTS'))}; seen=[]
  for b,l in plan.items():
    for n,t,m in l:
      mult=1
      for d in types(b): mult*=eff.get((t,d),1)
      check(f'{n} ({t}) is on {m}, and {t} is super effective on {b}',mult>=2 and any(o[2]==f'TrainerAgent{n.title()}' for o in objects(m)),mult)
      check(f'{n}: the whole team is {t}, and no Pokemon twice',len(party_[n])==4==len({s for _,s in party_[n]}) and all(t in types(s) for _,s in party_[n]),party_[n]); seen+=[s for _,s in party_[n]]
  check('no type and no Pokemon comes twice on the isles',len(set(seen))==24 and len({t for l in plan.values() for _,t,_ in l})==6,sorted(seen))
  p=start(0,(JAS,))
  for b,l in plan.items():
    for n,t,m in l:
      team(p,True); x,y=next(o[:2] for o in objects(m) if o[2]==f'TrainerAgent{n.title()}'); warp(p,m,x,y+1); press(p,'up'); press(p,'a',wait=4); a,f,_=play(p); check(f'{n} in the game',flag(p,f'EVENT_BEAT_AGENT_{n}') and f and [(s,str(v)) for s,v in f[0]]==[(s,v) for v,s in party_[n]],f)
  p.stop(save=False)
elif PART=='WILD':
  def tables(f): return {m:b for m,b in re.findall(r'def_\w+_wildmons (\w+)\n(.*?)end_\w+_wildmons',open(f'{ROOT}/data/wild/{f}.asm').read(),re.S)}
  G=tables('johto_grass'); S=tables('johto_water'); mons=lambda b:re.findall(r'db (\d+), (\w+)',b)
  check('every isle has Pokemon on land and in the water',all(m in G and m in S for m in ISLES))
  from collections import Counter
  p=start(0,(JAS,ENGINE)); own_mon(p,0,'LUGIA',100)
  for m,x,y,water in (('TRINE_ISLES',32,24,0),('EMBER_ISLE',25,18,0),('EMBER_CRATER',27,34,0),('RIME_ISLE',31,16,0),('RIME_LAKE',22,22,0),('RIME_LAKE',30,16,1),('SPARK_ISLE',36,18,0),('SPARK_HEIGHTS',10,24,0)):
    warp(p,m,x,y); w(p,'wPlayerState',4 if water else 0); warp(p,m,x,y); w(p,'wRepelEffect',0); got=Counter()
    for k in range(700):
      press(p,('left','right')[k//2%2],hold=8,wait=8)
      if rd(p,'wBattleMode'):
        p.tick(200); got[MON.get(rd(p,'wEnemyMonSpecies')),rd(p,'wEnemyMonLevel')]+=1
        if sum(got.values())==1: shot(p,f'wild_{m}_{water}')
        for _ in range(60):
          press(p,'b',wait=10)
          if 'RUN' in screen_text(p): press(p,'down',wait=6); press(p,'right',wait=6); press(p,'a',wait=30)
          if not rd(p,'wBattleMode'): break
        p.tick(60)
      if sum(got.values())>=5: break
    ok={(s,int(l)+k) for l,s in mons((S if water else G)[m]) for k in range(5 if water else 1)}; check(f'{m}{", on the water" if water else ""}: its own Pokemon appear',sum(got.values())>=3 and set(got)<=ok,dict(got))
  # the ground itself: no grass over the feet on lava rock and ice
  c=coll('EMBER_CRATER'); check('inside, the whole floor has Pokemon, without grass',sum(v==COLL['GRASS_48'] for l in c for v in l)>800 and not any(v==COLL['TALL_GRASS'] for l in c for v in l))
  p.stop(save=False)
elif PART=='RULES':
  def fight(p,m='EMBER_CRATER',x=28,y=11):
    warp(p,m,x,y); press(p,'up'); press(p,'a',wait=4)
    for _ in range(600):
      press(p,'b',wait=6)
      if 'FIGHT' in screen_text(p): p.tick(30); return
  def until(p,f,n=400):
    t=''
    for _ in range(n):
      t+=' '.join(screen_text(p).split())+' '; press(p,'b',wait=6)
      if f(): break
    return t
  p=start(0,(JAS,)); team(p,True); fight(p); press(p,'down',wait=8); press(p,'right',wait=8); press(p,'a',wait=20); t=until(p,lambda:'FIGHT' in screen_text(p),60); check('no running from a guardian',rd(p,'wBattleMode')==1 and 'escape' in t,t[:120]); p.stop(save=False)
  for it,what in (('ULTRA_BALL','ball'),('MASTER_BALL','master'),('POKE_DOLL','doll')):
    p=start(0,(JAS,)); team(p,True); b=SYM['wNumBalls']; 
    if it=='POKE_DOLL': set_items(p,[(it,2)])
    else: w(p,'wNumBalls',1); w(p,'wNumBalls',ITEM[it],1); w(p,'wNumBalls',2,2); w(p,'wNumBalls',0xff,3)
    w(p,'wLastPocket',0 if it=='POKE_DOLL' else 1); fight(p); press(p,'down',wait=8); press(p,'left',wait=8); press(p,'a',wait=60)
    for _ in range(4):
      if it=='POKE_DOLL' and rd(p,'wCurPocket')!=0 or it!='POKE_DOLL' and rd(p,'wCurPocket')!=1: press(p,'right',wait=30)
    press(p,'a',wait=30); press(p,'a',wait=30); t=until(p,lambda:'FIGHT' in screen_text(p) or not rd(p,'wBattleMode') and not rd(p,'wScriptMode'),400)
    if it=='POKE_DOLL': check('a Poke Doll ends the battle, but the bird is not calmed',not flag(p,BIRDS[0]) and not rd(p,'wBattleMode') and SPRITE['MOLTRES'] in sprites(p) and 'hums' in t and free(p),t[-160:])
    else: check(f'{it}: it does not reach the bird',rd(p,'wBattleMode')==1 and rd(p,'wPartyCount')==1 and not flag(p,BIRDS[0]) and 'hot' in t.lower() or 'wind' in t.lower() or 'blown' in t.lower(),t[:200])
    p.stop(save=False)
  p=start(0,(JAS,)); team(p,False); t,f,l=go(p,'EMBER_CRATER',28,11,'up'); check('lost to the bird: it stays',l and not flag(p,BIRDS[0])); warp(p,'EMBER_CRATER',28,12); check('and can be fought again',SPRITE['MOLTRES'] in sprites(p)); p.stop(save=False)
  p=start(0,(JAS,)); team(p,False); warp(p,'OLIVINE_CITY',20,23); press(p,'right'); press(p,'a',wait=4)
  for _ in range(300):
    press(p,'a',wait=8)
    if rd(p,'wBattleMode'): break
  t,f,l=play(p); check('lost to James: he asks again',l and not flag(p,'EVENT_BEAT_SAILOR_JAMES')); p.stop(save=False)
  p=start(0,(JAS,*BIRDS)); team(p,False); t,f,l=go(p,'MERIDIAN_STATION',9,6,'up'); check('lost to Vesper: she stays, and the engine runs',l and not flag(p,'EVENT_BEAT_DIRECTOR_VESPER')); p.stop(save=False)
elif PART=='GATES':
  p=start(0,(),clear=(JAS,)); warp(p,'OLIVINE_CITY',20,23); n=sprites(p).count(SPRITE['SAILOR']); setevent(p,JAS); warp(p,'OLIVINE_CITY',20,23); check('James comes after the badge of Jasmine, in an older save too',sprites(p).count(SPRITE['SAILOR'])==n+1,(n,sprites(p))); shot(p,'james')
  m=Grid('OLIVINE_CITY'); r0=set(m.flood((20,23))); r1=set(m.flood((20,23),{(21,23)})); check('he blocks nobody',r0-r1=={(21,23)},sorted(r0-r1)[:5])
  from callharness import BANKSYM
  LM=0x61
  w(p,'wPokegearFlags',0xff); warp(p,'RIME_ISLE',22,18); check('the place has its name',rd(p,'wCurLandmark')==LM,(rd(p,'wCurLandmark'),LM)); press(p,'start',wait=40)
  for _ in range(9):
    t=screen_text(p).split('\n'); y=next((i for i,l in enumerate(t) if 'GEAR' in l),None); x=t[y].index('GEAR') if y is not None else 0
    if y is not None and any(p.memory[SYM['wTilemap']+y*20+k]==0xed for k in range(x-4,x)): break
    press(p,'down',wait=10)
  press(p,'a',wait=150); press(p,'right',wait=90); shot(p,'gear'); cur=lambda:rd(p,'wPokegearMapCursorLandmark'); a=cur(); t0=screen_text(p); names=[]
  for _ in range(50): press(p,'down',wait=6); names.append(cur())
  check('the map of the Pokegear is that of Johto, and starts at the isles',a==LM and 'TRINE ISLES' in ' '.join(t0.split()) and all(1<=n<=0x2e for n in names),(a,t0,sorted(set(names))[-3:])); p.stop(save=False)
  p=start(0,(JAS,ENGINE,BELLS,'EVENT_BEAT_SAILOR_JAMES',*BIRDS)); a=go(p,'OLIVINE_CITY',20,23,'right')[0]; check('James, when the sea is calm','free of charge' in a,a)
  for m,x,y,f,ev in (('TRINE_ISLES',28,13,'up','EVENT_TRINE_ISLES_RARE_CANDY'),('EMBER_ISLE',33,37,'down','EVENT_EMBER_ISLE_PP_UP'),('EMBER_CRATER',46,35,'right','EVENT_EMBER_CRATER_FIRE_STONE'),('RIME_ISLE',40,26,'right','EVENT_RIME_ISLE_FULL_RESTORE'),('RIME_LAKE',17,21,'left','EVENT_RIME_LAKE_NEVERMELTICE'),('SPARK_ISLE',38,38,'down','EVENT_SPARK_ISLE_ELIXER'),('SPARK_HEIGHTS',36,37,'right','EVENT_SPARK_HEIGHTS_THUNDERSTONE'),('MERIDIAN_STATION',17,7,'up','EVENT_MERIDIAN_STATION_MAX_REVIVE')): go(p,m,x,y,f); check(f'{m}: its item',flag(p,ev))
  for m,x,y,f,s in (('EMBER_ISLE',10,23,'up','THUNDER'),('RIME_ISLE',12,25,'up','ICE answers'),('SPARK_ISLE',22,35,'up','ends it'),('TRINE_ISLES',28,36,'up','one sea'),('SPARK_HEIGHTS',38,19,'up','signed V')): a=go(p,m,x,y,f)[0]; check(f'{m}: what is written',s in a,a)
  p.stop(save=False)
else:
  from saves import emu,open_rom,do_save,boot_continue
  for m,x,y in (('TRINE_ISLES',20,30),('EMBER_ISLE',26,23),('EMBER_CRATER',27,34),('RIME_ISLE',22,19),('RIME_LAKE',27,21),('SPARK_ISLE',40,26),('SPARK_HEIGHTS',10,25),('MERIDIAN_STATION',9,14),('TIDE_SHRINE',9,14)):
    rom=emu(ROMPATH,m); p=open_rom(rom); p.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(p); strong(p); w(p,'wRepelEffect',250)
    for e in (JAS,ENGINE,'EVENT_SPARK_HEIGHTS_GATE_1'): setevent(p,e)
    warp(p,m,x,y); do_save(p); p.stop(save=True); p=open_rom(rom); boot_continue(p); shot(p,'loaded_'+m)
    ok=here(p)==MAPS[m] and at(p)==(x,y); g=m!='SPARK_HEIGHTS' or p.memory[SYM['wOverworldMapBlocks']+(12+3)*34+9+3]==0x38
    check(f'{m}: saved and loaded there',ok and g and flag(p,'EVENT_SPARK_HEIGHTS_GATE_1') and free(p),(ok,g,here(p),at(p))); p.stop(save=False)
  # a battery save of the baseline release, made beside James's place and on it
  import shutil
  BASE=os.environ.get('QA_BASE_ROM'); BSTATE=os.environ.get('QA_BASE_STATE')
  for x in (20,21) if BASE else ():
    old=emu(BASE,f'old{x}'); p=open_rom(old); p.load_state(open(BSTATE,'rb')); give_test_mon(p); strong(p); w(p,'wRepelEffect',250); setevent(p,JAS)
    warp(p,'OLIVINE_CITY',x,23); do_save(p); a=(party(p),[rd(p,'wMoney',k) for k in range(3)],[rd(p,'wJohtoBadges'),rd(p,'wKantoBadges')]); p.stop(save=True)
    rom=emu(ROMPATH,f'new{x}'); shutil.copy(old+'.ram',rom+'.ram'); p=open_rom(rom); boot_continue(p); b=(party(p),[rd(p,'wMoney',k) for k in range(3)],[rd(p,'wJohtoBadges'),rd(p,'wKantoBadges')]); check(f'an older save at {x}, 23 in Olivine City loads, with its data',a==b and here(p)==MAPS['OLIVINE_CITY'] and at(p)==(x,23),(a,b,at(p)))
    evs=[e for e in ('EVENT_BEAT_SAILOR_JAMES',*BIRDS,ENGINE,BELLS) if flag(p,e)]; check('the new flags are clear in it',not evs,evs); shot(p,f'old{x}')
    read(p)   # the presses of the start may have read the sign below
    go_on(p,['left']); m=at(p); check('the player can walk away',m==(x-1,23),m); warp(p,'OLIVINE_CITY',20,23); press(p,'right'); press(p,'a',wait=4)
    for _ in range(300):
      press(p,'a',wait=8)
      if rd(p,'wBattleMode'): break
    play(p); check('James is there, and can be beaten',flag(p,'EVENT_BEAT_SAILOR_JAMES')); warp(p,'OLIVINE_CITY',20,23); press(p,'right'); press(p,'a',wait=4); read(p,yes=True); p.tick(240); do_save(p); p.stop(save=True); p=open_rom(rom); boot_continue(p); c=(party(p),[rd(p,'wJohtoBadges'),rd(p,'wKantoBadges')])
    check('then the boat, a save on the isles, and it loads again',here(p)==MAPS['TRINE_ISLES'] and at(p)==(24,42) and c==(a[0],a[2]) and flag(p,'EVENT_BEAT_SAILOR_JAMES') and free(p),(here(p),at(p),c)); p.stop(save=False)
