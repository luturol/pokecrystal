# Phase 2.5: Blue after his badge, and what Kanto remembers of Red.
# Argument: PEOPLE1, PEOPLE2 (each tells a memory once, at the right time, and then
# talks as before), BLUE (his scenes, his gym, older saves).
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from jlib import *
sys.path.insert(0,os.path.join(ROOT,'tools','balance'))
import world as W
BLUE=[l.split()[1] for l in open(f'{ROOT}/constants/sprite_constants.asm') if re.match(r'\s*const ',l)].index('SPRITE_BLUE')
rd=lambda p,s,o=0: p.memory[1,SYM[s]+o] if SYM[s]>=0xd000 else p.memory[SYM[s]+o]
def flag(p,e): i=EV[e]; return bool(rd(p,'wEventFlags',i//8)>>(i%8)&1)
def start(kanto=0,events=(),clear=()):
  p=base(hour=12); w(p,'wOptions',r(p,'wOptions')&~7|1|1<<6); w(p,'wRepelEffect',250); w(p,'wJohtoBadges',255); w(p,'wKantoBadges',kanto)
  for e in events: setevent(p,e)
  for e in clear: setevent(p,e,False)
  return p
def sprites(p):
  st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st; return [p.memory[1,st+ln*k] for k in range(13) if p.memory[1,st+ln*k]]
def read(p):
  words=[]; idle=0
  for n in range(900):
    p.tick(6); t=' '.join(screen_text(p).split())
    if t and (not words or words[-1]!=t): words.append(t)
    p.button('b',3); idle=idle+1 if not rd(p,'wScriptMode') else 0
    if idle==2 and words: break
  p.tick(20); return ' '.join(words)
def say(p,mapc,script,far=False):
  """Stand next to the person with this script and talk. far: over a counter."""
  m=W.Map(mapc); x,y=map(int,re.search(rf'object_event\s+(\d+),\s*(\d+),.*, {script}, ',m.src).groups()); d=2 if far else 1
  busy={(int(a),int(b)) for a,b in re.findall(r'object_event\s+(\d+),\s*(\d+)',m.src)}
  for dx,dy,f in ((0,d,'up'),(-d,0,'right'),(d,0,'left'),(0,-d,'down')):
    a,b=x+dx,y+dy
    if 0<=b<m.h and 0<=a<m.w and (a,b) not in busy and W.PERM[m.c[b][a]]=='LAND':
      warp(p,mapc,a,b); press(p,f); press(p,'a',wait=4)
      if rd(p,'wScriptMode') or 'wTilemap' and p.memory[SYM['wTilemap']+12*20]==0x79: return read(p)
      p.tick(12)
      if rd(p,'wScriptMode'): return read(p)
  return ''
def free(p):
  a=(rd(p,'wXCoord'),rd(p,'wYCoord'))
  for d in ('down','up','left','right'):
    press(p,d,hold=20,wait=20)
    if (rd(p,'wXCoord'),rd(p,'wYCoord'))!=a: return True
  return False
RED_GONE=('EVENT_BEAT_ELITE_FOUR','EVENT_OPENED_MT_SILVER','EVENT_RED_IN_MT_SILVER')   # an older save, after Red
# who, map, script, badges of Kanto, events, words of the memory, words of the usual talk, counter
P1=[('Brock','PEWTER_GYM','PewterGymBrockScript',1,(),'My floor',None),('Misty','CERULEAN_GYM','CeruleanGymMistyScript',2,('EVENT_TRAINERS_IN_CERULEAN_GYM',),'soaking',None),
 ('Lt. Surge','VERMILION_GYM','VermilionGymSurgeScript',4,(),'trash cans',None),('Blaine','SEAFOAM_GYM','SeafoamGymBlaineScript',64,(),'shrugged',None),
 ('Mr. Fuji','SOUL_HOUSE','MrFuji',0,('EVENT_MET_MR_FUJI',),'in the tower','respects'),('the receptionist of Silph Co.','SILPH_CO_1F','SilphCoReceptionistScript',0,('EVENT_GOT_UP_GRADE',),'learned','HEAD')]
P2=[('Prof. Oak','OAKS_LAB','Oak',255,('EVENT_OPENED_MT_SILVER','EVENT_TALKED_TO_OAK_IN_KANTO'),'brought it back','coming'),
 ('Red\'s mother, about Blue','REDS_HOUSE_1F','RedsMom',128,('EVENT_MET_REDS_MOM',),'talking to the TV','worry about'),
 ('Red\'s mother, after Red','REDS_HOUSE_1F','RedsMom',0,('EVENT_MET_REDS_MOM',*RED_GONE),'Is he eating','worry about'),
 ('Prof. Oak, after Red','OAKS_LAB','Oak',255,('EVENT_TALKED_TO_OAK_IN_KANTO','EVENT_REMEMBERED_OAK',*RED_GONE),'what he doing there','coming'),
 ('Daisy, after Cinnabar','BLUES_HOUSE','DaisyScript',0,('EVENT_BLUE_IN_CINNABAR',),'strange mood','problems'),('Daisy, after his badge','BLUES_HOUSE','DaisyScript',128,('EVENT_BLUE_IN_CINNABAR',),'missed that','problems'),
 ('Blue, after Red','VIRIDIAN_GYM','ViridianGymBlueScript',128,('EVENT_BEAT_BLUE','EVENT_BLUE_IN_CINNABAR',*RED_GONE),'wanted it to be','better not')]
if PART.startswith('PEOPLE'):
  for who,mapc,script,badges,evs,memory,usual in (P1 if PART[-1]=='1' else P2):
    src=W.Map(mapc).src; hide=re.search(rf'object_event .*, {script}, (\S+)',src).group(1)
    p=start(badges,evs)
    if hide.startswith('EVENT'): setevent(p,hide,False)
    a=say(p,mapc,script); b=say(p,mapc,script); check(f'{who}: the memory once, and then as before',memory in a and memory not in b and b and (not usual or usual in b) and free(p),(a[-160:],b[-120:])); p.stop(save=False)
  if PART[-1]=='1':
    p=start(0,('EVENT_MET_MR_FUJI',)); setevent(p,'EVENT_MET_MR_FUJI',False); a=say(p,'SOUL_HOUSE','MrFuji'); check('Mr. Fuji: first he welcomes','respects' in a and 'tower' not in a,a[-100:])
    a=say(p,'SILPH_CO_1F','SilphCoReceptionistScript'); check('the receptionist: nothing before the officer','HEAD' in a and 'learned' not in a,a)
    a=say(p,'CELADON_GAME_CORNER','CeladonGameCornerFormerRocketScript'); b=say(p,'CELADON_GAME_CORNER','CeladonGameCornerFormerRocketScript'); check('the former Rocket: his story','popcorn' in a and 'popcorn' in b,a[-120:])
    setevent(p,'EVENT_RETURNED_MACHINE_PART'); a=say(p,'CELADON_GAME_CORNER','CeladonGameCornerFormerRocketScript'); check('after the Machine Part: somebody called him','hung up' in a and 'popcorn' not in a,a[-120:]); p.stop(save=False)
  else:
    p=start(0,('EVENT_MET_REDS_MOM','EVENT_TALKED_TO_OAK_IN_KANTO','EVENT_BEAT_ELITE_FOUR'),('EVENT_RED_IN_MT_SILVER',))
    a=say(p,'REDS_HOUSE_1F','RedsMom')+say(p,'OAKS_LAB','Oak')+say(p,'BLUES_HOUSE','DaisyScript'); check('before all of this: nobody says anything new',not any(s in a for s in ('eating','TV','brought it back','doing there','strange mood','missed')),a[:200])
    w(p,'wKantoBadges',255); a=say(p,'OAKS_LAB','Oak'); check('16 badges: Oak still opens Mt. Silver first',flag(p,'EVENT_OPENED_MT_SILVER') and 'arrangements' in a and 'brought it back' not in a,a[-200:]); p.stop(save=False)
else:
  WHERE=dict(route=('ROUTE_22','Route22BlueScript','EVENT_BLUE_ROUTE_22','EVENT_TALKED_TO_BLUE_ON_ROUTE_22'),room=('REDS_HOUSE_2F','RedsHouse2FBlueScript','EVENT_BLUE_REDS_ROOM','EVENT_TALKED_TO_BLUE_IN_REDS_ROOM'))
  p=start(0)
  for k,(m,s,hide,done) in WHERE.items():
    warp(p,m,*((14,12) if k=='route' else (6,2))); check(f'{k}: not there before his badge',flag(p,hide) and BLUE not in sprites(p),sprites(p))
  # Cinnabar, then his gym: the badge can always be won
  setevent(p,'EVENT_BLUE_IN_CINNABAR',False); setevent(p,'EVENT_VIRIDIAN_GYM_BLUE'); a=say(p,'CINNABAR_ISLAND','CinnabarIslandBlue'); check('Cinnabar: he goes to his gym','VIRIDIAN GYM' in a and not flag(p,'EVENT_VIRIDIAN_GYM_BLUE') and flag(p,'EVENT_BLUE_IN_CINNABAR'),a[-120:])
  a=say(p,'BLUES_HOUSE','DaisyScript'); warp(p,'VIRIDIAN_GYM',5,4); check('he waits in his gym',BLUE in sprites(p),sprites(p))
  w(p,'wKantoBadges',128)
  for k,(m,s,hide,done) in WHERE.items():
    a=say(p,m,s); shot(p,'blue_'+k); want='Smell ya' if k=='route' else 'on pause'
    check(f'{k}: his scene, he leaves and the player can walk',want in a and flag(p,done) and BLUE not in sprites(p) and free(p),a[-160:]); warp(p,m,*((14,12) if k=='route' else (6,2))); check(f'{k}: once',BLUE not in sprites(p))
  warp(p,'VIRIDIAN_GYM',5,4); check('his gym still has him',BLUE in sprites(p)); a=say(p,'VIRIDIAN_GYM','ViridianGymBlueScript'); check('as before, while Red is not beaten','better not' in a and 'wanted it' not in a,a); p.stop(save=False)
  p=start(255,RED_GONE); a=say(p,'REDS_HOUSE_2F','RedsHouse2FBlueScript'); check('an older save, after Red: his other words','coming home' in a and 'one life' in a.replace('  ',' '),a[-160:]); p.stop(save=False)
  p=start(255,('EVENT_BEAT_ELITE_FOUR','EVENT_OPENED_MT_SILVER'),('EVENT_RED_IN_MT_SILVER',)); a=say(p,'REDS_HOUSE_2F','RedsHouse2FBlueScript'); check('16 badges, Red not beaten: the first words','coming home' not in a and 'three years ago' in a,a[-160:]); p.stop(save=False)
