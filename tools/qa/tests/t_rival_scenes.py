# Phase 2.3: the rival between his battles. Argument: a scene, played from each
# side that the player can talk from, or WINDOWS: at which points of the story he is
# in each place. Nobody has to talk to him.
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from jlib import *
rd=lambda p,s,o=0: p.memory[1,SYM[s]+o] if SYM[s]>=0xd000 else p.memory[SYM[s]+o]
def flag(p,e): i=EV[e]; return bool(rd(p,'wEventFlags',i//8)>>(i%8)&1)
def start(**k):
  p=base(hour=12); w(p,'wOptions',r(p,'wOptions')&~7|1|1<<6); w(p,'wRepelEffect',250); w(p,'wJohtoBadges',255)
  for i,c in enumerate([0x92,0x88,0x8b,0x95,0x84,0x91,0x50]): p.memory[SYM['wRivalName']+i]=c
  return p
HIDE=dict(BARN='EVENT_RIVAL_MOOMOO_BARN',MAHOGANY='EVENT_RIVAL_MAHOGANY_POKECENTER',UNDERGROUND='EVENT_RIVAL_UNDERGROUND_PATH',CELADON='EVENT_RIVAL_CELADON_POKECENTER',MT_MORTAR='EVENT_RIVAL_MT_MORTAR',DOJO='EVENT_RIVAL_FIGHTING_DOJO')
MAPC=dict(BARN=('ROUTE_39_BARN',4,6),MAHOGANY=('MAHOGANY_POKECENTER_1F',4,6),UNDERGROUND=('UNDERGROUND_PATH',4,15),CELADON=('CELADON_POKECENTER_1F',4,6),MT_MORTAR=('MOUNT_MORTAR_1F_OUTSIDE',7,24),DOJO=('FIGHTING_DOJO',4,10))
def people(p): return rd(p,'wCurMapObjectEventCount')
def sprites(p):   # sprites of the people that are on the map now
  st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st; return [p.memory[1,st+ln*k] for k in range(12) if p.memory[1,st+ln*k]]
def talk_(p,mapc,x,y,face,yes=True,snap=None):
  """Talk and read everything until the player is free."""
  warp(p,mapc,x,y); press(p,face); press(p,'a',wait=4); words=[]; idle=0
  for n in range(700):
    p.tick(6); t=' '.join(screen_text(p).split())
    if t and (not words or words[-1]!=t): words.append(t)
    if snap and snap in t: shot(p,'scene_'+PART)
    if 'YES' in t and not yes: press(p,'down',wait=6)
    p.button('a',3)
    idle=idle+1 if not rd(p,'wScriptMode') else 0
    if idle==2 and words: break
  for _ in range(80):   # the last A may have started another talk
    press(p,'b',wait=12)
    if not rd(p,'wScriptMode') and _>3: break
  return ' '.join(words)
def free(p):   # the player can walk
  a=(rd(p,'wXCoord'),rd(p,'wYCoord'))
  for d in ('down','up','left','right'):
    press(p,d,hold=20,wait=20)
    if (rd(p,'wXCoord'),rd(p,'wYCoord'))!=a: return True
  return False
RIVAL=4
if PART=='BARN':
  p=start(); w(p,'wOlivineCitySceneID',1); m,x,y=MAPC[PART]
  t=talk_(p,m,5,4,'right',snap='every'); check('he does not understand why they feed it','What do they get' in t and flag(p,'EVENT_TALKED_TO_RIVAL_IN_MOOMOO_BARN'),t[-200:])
  t=talk_(p,m,6,3,'down'); check('the second time he only watches','feeding it' in t and 'What do they' not in t,t)
  setevent(p,'EVENT_HEALED_MOOMOO'); t=talk_(p,m,5,4,'right'); check('it stood up: he leaves',('licked my hand' in t and 'Disgusting' in t and flag(p,'EVENT_RIVAL_LEFT_MOOMOO_BARN') and RIVAL not in sprites(p) and free(p)),t[-200:])
  warp(p,m,4,6); check('and does not come back',RIVAL not in sprites(p)); p.stop(save=False)
  p=start(); w(p,'wOlivineCitySceneID',1); setevent(p,'EVENT_HEALED_MOOMOO'); t=talk_(p,m,7,4,'left'); check('healed before he was seen','licked my hand' in t and free(p),t[-120:]); p.stop(save=False)
elif PART=='MAHOGANY':
  for yes,want,no in ((True,'they do','Yours too'),(False,'Yours too','Of course')):
    p=start(); setevent(p,'EVENT_CLEARED_ROCKET_HIDEOUT'); m=MAPC[PART][0]
    t=talk_(p,m,9,4,'down',yes,snap='right away'); check(f'his question, answered {"yes" if yes else "no"}','need help' in t and want in t and no not in t and 'Mine check my face' in t,t[-300:])
    t=talk_(p,m,9,6,'up'); check('then he wants silence','sleeping' in t and 'help' not in t and RIVAL in sprites(p) and free(p),t); p.stop(save=False)
elif PART=='UNDERGROUND':
  for x,y,face in ((2,13,'up'),(2,11,'down'),(3,11,'down'),(3,13,'up'),(4,12,'left'),(1,13,'up'),(1,11,'down')):
    p=start(); setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); m=MAPC[PART][0]; warp(p,m,x,y); n=len(sprites(p))
    t=talk_(p,m,x,y,face,snap='worse' if y==13 and x==2 else None)
    check(f'from {x},{y}: the whole scene, everyone leaves and the player can walk',n==3 and all(s in t for s in ('bit me','kicked it first','no use to anybody','say things like that','Keep the mutt','Shoo','following me')) and not sprites(p) and flag(p,'EVENT_RIVAL_DEFENDED_GROWLITHE') and free(p),(n,sprites(p),t[-160:]))
    warp(p,m,x,y); check('they do not come back',not sprites(p)); p.stop(save=False)
elif PART=='CELADON':
  for x,y,face in ((2,3,'left'),(1,4,'up')):
    p=start(); setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); m=MAPC[PART][0]; t=talk_(p,m,x,y,face,snap='family')
    check(f'from {x},{y}: he hears the name and leaves',all(s in t for s in ('listening','That was his name','his family','enough','staring at','wrong')) and RIVAL not in sprites(p) and flag(p,'EVENT_RIVAL_HEARD_ABOUT_GIOVANNI') and free(p),t[-260:])
    warp(p,m,x,y); check('he does not come back',RIVAL not in sprites(p)); t=talk_(p,m,1,3,'left'); check('the man has his old words','three years' in t,t); p.stop(save=False)
else:
  # what the story is at each point, and who must be there
  JOHTO=[('before Olivine',{},0),('after Olivine',{'olivine':1},0),('with the badge of Olivine',{'olivine':1},32),
   ('hideout cleared',{'olivine':1,'ev':('EVENT_CLEARED_ROCKET_HIDEOUT',)},32),('Radio Tower cleared',{'olivine':1,'ev':('EVENT_CLEARED_ROCKET_HIDEOUT','EVENT_CLEARED_RADIO_TOWER')},32)]
  WHO=[set(),{'BARN'},{'BARN','MT_MORTAR'},{'BARN','MAHOGANY'},set()]
  ALL='EVENT_CLEARED_ROCKET_HIDEOUT EVENT_CLEARED_RADIO_TOWER EVENT_BEAT_RIVAL_IN_MT_MOON'.split()
  def look(p,k): m,x,y=MAPC[k]; warp(p,m,x,y); return not flag(p,HIDE[k])
  p=start()
  for (name,st,_),who in zip(JOHTO,WHO):
    for e in ALL: setevent(p,e,e in st.get('ev',()))
    w(p,'wOlivineCitySceneID',st.get('olivine',0)); w(p,'wJohtoBadges',255 if name not in ('before Olivine','after Olivine') else 0x0f & ~0x30)
    got={k for k in HIDE if look(p,k)}; check(name,got==who,sorted(got))
  # an old save, far in Kanto: only the scenes of Kanto
  setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); w(p,'wJohtoBadges',255)
  for b,who in ((0,{'UNDERGROUND','CELADON'}),(7,{'UNDERGROUND','CELADON'}),(15,{'UNDERGROUND','CELADON','DOJO'}),(255,{'UNDERGROUND','CELADON','DOJO'})):
    w(p,'wKantoBadges',b); got={k for k in HIDE if look(p,k)}; check(f'Kanto, {bin(b).count("1")} badges there',got==who,sorted(got))
  setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON',False); got={k for k in HIDE if look(p,k)}; check('16 badges, but not met at Mt. Moon: nobody',not got,sorted(got)); p.stop(save=False)
