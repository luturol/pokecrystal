# Phase 2.2: the rival remembers his battles with the player.
# At each place: the first greeting, his words when he wins (seen on the screen),
# another greeting on the next try, and a remark if he is beaten after winning.
# Then the same place won at the first try. Argument: the place, or OTHERS (an
# ordinary trainer says nothing when the player loses, as before).
import sys;sys.path.insert(0,sys.argv[1])
PLACE=sys.argv[2]
from jlib import *
rd=lambda p,s,o=0: p.memory[1,SYM[s]+o] if SYM[s]>=0xd000 else p.memory[SYM[s]+o]
def flag(p,e): i=EV[e]; return bool(rd(p,'wEventFlags',i//8)>>(i%8)&1)
def scene(name): return next(k for f in SCENES for k,s in enumerate(f) if s==name)
SCENES=[re.findall(r'^\s*scene_script \w+,\s*(SCENE_\w+)',open(f'{ROOT}/maps/{f}').read(),re.M) for f in sorted(os.listdir(f'{ROOT}/maps')) if f.endswith('.asm')]
# Apostrophes and other signs are not read from the screen, so the words avoid them.
# map, start, step to the trigger, scene variable, its value, flag part, first, gloats, again, after losing here, after
P={'CHERRYGROVE':('CHERRYGROVE_CITY',34,6,'left','wCherrygroveCitySceneID','SCENE_CHERRYGROVECITY_MEET_RIVAL','IN_CHERRYGROVE','What a waste','back to the LAB',None,None,'My name'),
 'AZALEA':('AZALEA_TOWN',6,10,'left','wAzaleaTownSceneID','SCENE_AZALEATOWN_RIVAL_BATTLE','IN_AZALEA','Is it true that','make me laugh','Some people never','more than one try','I hate the weak'),
 'BURNED_TOWER':('BURNED_TOWER_1F',11,10,'up','wBurnedTower1FSceneID','SCENE_BURNEDTOWER1F_RIVAL_BATTLE','IN_BURNED_TOWER','I came looking for','Crawl back','had enough','first time','Aw whatever'),
 'UNDERGROUND':('GOLDENROD_UNDERGROUND_SWITCH_ROOM_ENTRANCES',20,4,'left','wGoldenrodUndergroundSwitchRoomEntrancesSceneID','SCENE_GOLDENRODUNDERGROUNDSWITCHROOMENTRANCES_RIVAL_BATTLE','IN_UNDERGROUND','I repay my','worth a grudge','Still here','had you beaten','to end here'),
 'VICTORY_ROAD':('VICTORY_ROAD',12,9,'up','wVictoryRoadSceneID','SCENE_VICTORYROAD_RIVAL_BATTLE','IN_VICTORY_ROAD','laugh','even get past me','way back up','How do you do it','given up'),
 'MT_MOON':('MOUNT_MOON',3,3,None,'wMountMoonSceneID','SCENE_MOUNTMOON_RIVAL_BATTLE','IN_MT_MOON','been a while','used to this view','I always did too','know that feeling','fair and square'),
 'INDIGO':('INDIGO_PLATEAU_POKECENTER_1F',16,5,'up','wIndigoPlateauPokecenter1FSceneID','SCENE_INDIGOPLATEAUPOKECENTER1F_RIVAL_BATTLE','AT_INDIGO_PLATEAU','only evolves if it','Go lie down','spot on the floor','going to enjoy','Try not to'),
 # Phase 2.3: he waits there and asks; the third value of the place is where to look
 'MT_MORTAR':('MOUNT_MORTAR_1F_OUTSIDE',7,22,'left',None,None,'IN_MT_MORTAR','since yesterday','How sad is that','you came','only won since','Ten'),
 'DOJO':('FIGHTING_DOJO',6,7,'up',None,None,'IN_DOJO','Nobody cheers','comfortable','Up already','both sore','still look at me')}
def fresh(starter=None):
  p=base(hour=12); w(p,'wOptions',r(p,'wOptions')&~7|1|1<<6); w(p,'wJohtoBadges',255)
  for i,c in enumerate([0x92,0x88,0x8b,0x95,0x84,0x91,0x50]): p.memory[SYM['wRivalName']+i]=c
  for e in ('EVENT_GOT_TOTODILE_FROM_ELM','EVENT_GOT_CHIKORITA_FROM_ELM'): setevent(p,e,e.split('_')[2]==starter)
  if PLACE=='MT_MORTAR': setevent(p,'EVENT_CLEARED_ROCKET_HIDEOUT',False)
  if PLACE=='DOJO': setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); w(p,'wKantoBadges',15)
  return p
def fight(p,win,sees=None):
  """Meet him and fight. Returns all the text, what was on the screen when the player lost, and his team."""
  mapc,x,y,step,var,sc=P[PLACE][:6]; m=p.memory; b=SYM['wPartyMon1']; hp=900 if win else 1
  give_test_mon(p); own_mon(p,0,'LUGIA' if win else 'PIDGEY',100 if win else 2)
  for i in range(34,48,2): m[b+i]=hp>>8; m[b+i+1]=hp&255
  if not win: m[b+44]=m[b+45]=0; m[b+42]=m[b+43]=0
  m[b+2]=0x39; m[b+23]=30   # Surf
  if var: w(p,var,scene(sc))
  w(p,'wRepelEffect',250); warp(p,mapc,x,y)
  if step and not var: press(p,step); press(p,'a',wait=4)
  elif step: p.button_press(step); p.tick(14); p.button_release(step)
  words=[]; team=None; over=False; idle=0; gloat=''; whited=False
  for n in range(2500):
    p.tick(6); t=' '.join(screen_text(p).split()); mode=rd(p,'wBattleMode')
    if t and (not words or words[-1]!=t): words.append(t)
    if mode and rd(p,'wOTPartyCount') and 'FIGHT' in t and not team: team=[(MON.get(rd(p,'wOTPartySpecies',k)),rd(p,'wOTPartyMon1',48*k+31)) for k in range(rd(p,'wOTPartyCount'))]
    whited=whited or 'whited' in t
    if 'FIGHT' in t and 'RUN' in t: p.memory[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
    else: p.button('a' if n%2 or 'YES' in t else 'b',3)
    idle=idle+1 if team and not mode and not rd(p,'wScriptMode') and 'FIGHT' not in t else 0
    if idle>40: break
  return ' ~ '.join(words),team,whited
def said(text,want):
  return want in ' '.join(re.sub(r'~|▼','',text).split()) or any(want in s for s in text.split(' ~ ')) or all(any(x in s for s in text.split(' ~ ')) for x in (want[:len(want)//2].strip(),want[len(want)//2:].strip()))
if PLACE=='OTHERS':
  p=fresh(); own_mon(p,0,'PIDGEY',2); m=p.memory; b=SYM['wPartyMon1']
  for i in range(34,48,2): m[b+i]=0; m[b+i+1]=1
  w(p,'wRepelEffect',250); warp(p,'VIOLET_GYM',5,2); press(p,'up'); press(p,'a',wait=60); words=[]
  for n in range(900):
    p.tick(6); t=' '.join(screen_text(p).split()); words.append(t); p.button('a',3)
    if 'whited' in t: break
  tail=' '.join(words[-60:]); check('another trainer: the player blacks out, with no words from him','whited' in tail and not flag(p,'EVENT_LOST_TO_RIVAL'),tail[-160:]); sys.exit()
mapc,x,y,step,var,sc,part,first,gloat,again,here,after=P[PLACE]
still=lambda p: rd(p,var)==scene(sc) if var else not flag(p,'EVENT_BEAT_RIVAL_'+part)
LOST='EVENT_LOST_TO_RIVAL_'+part
p=fresh(); 
if PLACE=='INDIGO': setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); w(p,'wStartDay',1)
t,team,whited=fight(p,False)
check('first greeting',said(t,first) and (not again or not said(t,again)),t[:220])
check('he gloats on the screen when he wins',team and said(t,gloat),t[-330:])
check('the loss is remembered',flag(p,'EVENT_LOST_TO_RIVAL') and (PLACE!='CHERRYGROVE' or flag(p,LOST)),whited)
if PLACE=='CHERRYGROVE': check('the story goes on after a loss',not whited and said(t,after) and not still(p),whited)
else:
  check('then the player blacks out and he is not beaten',whited and still(p),whited)
  if PLACE=='INDIGO': w(p,'wStartDay',1)
  t2,team2,_=fight(p,True); check('the next try has another greeting',said(t2,again) and not said(t2,first),t2[:260])
  check('the same team waits',team==team2 and team,(team,team2))
  check('beaten after winning: he says it',said(t2,here) and said(t2,after) and (PLACE=='INDIGO' or not still(p)),t2[-420:])
  if not var: warp(p,mapc,x,y); check('he does not come back',flag(p,{'MT_MORTAR':'EVENT_RIVAL_MT_MORTAR','DOJO':'EVENT_RIVAL_FIGHTING_DOJO'}[PLACE]))
if PLACE=='INDIGO':
  check('the week is over: battle flags are clean',flag(p,'EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU') and not flag(p,'EVENT_MET_RIVAL_AT_INDIGO_PLATEAU') and not flag(p,LOST),'')
  crobat='CROBAT' in dict(team) and 'UMBREON' not in dict(team); check('his first team has Crobat and no Umbreon',crobat and len(team)==6,team)
  for want,inside in (('quiet',True),('our day of',False)):
    w(p,'wDailyFlags2',0)   # as a new day does
    w(p,'wStartDay',1); t3,team3,_=fight(p,True)
    check(f'another week: {"with" if inside else "without"} Umbreon',said(t3,want) and team3 and ('UMBREON' in dict(team3))==inside and [l for _,l in team3]==[l for _,l in team] and not said(t3,here),(t3[:200],team3))
p.stop(save=False)
p=fresh('CHIKORITA')
if PLACE=='INDIGO': setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); w(p,'wStartDay',1)
if PLACE=='DOJO': setevent(p,'EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU')
if PLACE=='AZALEA': setevent(p,'EVENT_LOST_TO_RIVAL_IN_CHERRYGROVE')
if PLACE=='BURNED_TOWER': setevent(p,'EVENT_LOST_TO_RIVAL')
t,team,whited=fight(p,True)
check('won at the first try: no word about a loss here',team and said(t,after) and not whited and (not here or not said(t,here)) and not flag(p,LOST),t[-300:])
if PLACE=='DOJO': check('his Golbat is a Crobat after the Indigo Plateau',team and 'CROBAT' in dict(team) and 'GOLBAT' not in dict(team),team)
if PLACE=='AZALEA': check('he remembers Cherrygrove',said(t,'wimp I flattened') and said(t,first),t[:200])
if PLACE=='BURNED_TOWER': check('he remembers an earlier win',said(t,'half asleep') and said(t,first),t[:400])
p.stop(save=False)
