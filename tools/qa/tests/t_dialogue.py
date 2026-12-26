# Phase 1.12.1: Gym Leaders, the Elite Four and some trainers who know what the
# player has done. The words are read from the screen of the game.
# Usage: t_dialogue.py <harness> kanto|league|others
import sys;sys.path.insert(0,sys.argv[1])
from capture_lib import *
sys.path.insert(0,os.path.join(ROOT,'tools','balance'))
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
def r1(p,sym):   # animations switch the WRAM bank
  a=SYM[sym]; return p.memory[1,a] if 0xd000<=a<0xe000 else p.memory[a]
def screen_text(p):   # with digits, which the shared one leaves out
  b=SYM['wTilemap']; return '\n'.join(''.join(chr(c-0x80+65) if 0x80<=c<=0x99 else chr(c-0xa0+97) if 0xa0<=c<=0xb9 else chr(c-0xf6+48) if c>=0xf6 else ' ' for c in (p.memory[b+y*20+x] for x in range(20))) for y in range(18))
def start(badges,champion=True,without=None):
  """A save with this many badges. without: a Kanto badge it does not have."""
  p=base(hour=12); give_test_mon(p); strong(p,999); w(p,'wRepelEffect',250)
  w(p,'wJohtoBadges',0xff if badges>=8 else (1<<badges)-1); w(p,'wKantoBadges',sum([1<<i for i in range(8) if i!=without][:max(0,badges-8)])); setevent(p,'EVENT_BEAT_ELITE_FOUR',champion)
  return p
def listen(p,answer=None):
  """Press A until a battle starts or the talk ends. Returns the words, and whether it was a battle."""
  out=[]; idle=0
  for _ in range(260):
    t=' '.join(screen_text(p).split())
    if r1(p,'wBattleMode') or 'wants to' in t: return ' / '.join(out),True
    if re.search('[A-Za-z]{2}',t) and (not out or out[-1]!=t): out.append(t)
    idle=idle+1 if not r1(p,'wScriptMode') else 0
    if idle>=4: break
    if 'YES' in t and answer=='no': press(p,'down',wait=10); answer=None; press(p,'a',wait=30); continue
    press(p,'a',wait=14)
  return ' / '.join(out),False
def talk(badges,mapc,x,y,face,champion=True,answer=None,setup=(),without=None):
  p=start(badges,champion,without)
  for e,on in setup: setevent(p,e,on)
  warp(p,mapc,x,y); press(p,face); press(p,'a',wait=30); t,b=listen(p,answer); p.stop(save=False); return t,b
def expect(n,got,battle,has,hasnot=()):
  t,b=got; ok=b==battle and all(x in t for x in has) and not any(x in t for x in hasnot); check(n,ok,t[-230:] if ok else f'battle={b} missing={[x for x in has if x not in t]} extra={[x for x in hasnot if x in t]} {t}')
MODE=sys.argv[2]
if MODE=='kanto':
  OPEN=[('EVENT_VIRIDIAN_GYM_BLUE',False),('EVENT_TRAINERS_IN_CERULEAN_GYM',False)]
  L=dict(LT_SURGE=('VERMILION_GYM',5,3,'up'),MISTY=('CERULEAN_GYM',5,4,'up'),ERIKA=('CELADON_GYM',5,4,'up'),SABRINA=('SAFFRON_GYM',9,9,'up'),
         BLAINE=('SEAFOAM_GYM',5,3,'up'),BROCK=('PEWTER_GYM',5,2,'up'),BLUE=('VIRIDIAN_GYM',5,4,'up'),JANINE=('FUCHSIA_GYM',2,10,'left'))
  OWN=dict(BROCK=0,MISTY=1,LT_SURGE=2,ERIKA=3,JANINE=4,SABRINA=5,BLAINE=6,BLUE=7)
  go=lambda who,b,**k: talk(b,*L[who],setup=OPEN,without=OWN[who],**k)
  expect('Lt. Surge salutes the Champion',go('LT_SURGE',8),True,['CHAMPION','salute','No mercy'])
  expect('Brock speaks of Lance',go('BROCK',8),True,['You beat LANCE','solid rock','thing back'])
  expect('Sabrina saw the battle against Lance',go('SABRINA',8),True,['fall to you','stays'])
  expect('Janine answers for her father',go('JANINE',8),True,['who beat KOGA','my father'])
  expect('Blue was Champion too',go('BLUE',15),True,['I was CHAMPION','easy on you','JOHTO'])
  expect('Erika keeps her own words',go('ERIKA',8),True,['doze off','shall not lose'],['LANCE','CHAMPION'])
  for b in (8,11): expect(f'Misty with {b} badges: as before',go('MISTY',b),True,['are tough'],['Hold on'])
  for b in (12,15): expect(f'Misty with {b} badges: counts them',go('MISTY',b),True,['Hold on',f'{b} BADGES','my all'])
  for b,yes in ((8,False),(12,False),(13,True),(15,True)):
    for a in ('yes','no'):
      right=(a=='yes')==yes; expect(f'Blaine\'s quiz with {b} badges, answer {a}',go('BLAINE',b,answer=a),True,['12 BADGES','Correct' if right else 'Wrong'],['Wrong' if right else 'Correct'])
if MODE=='league':
  E=[('WILLS_ROOM','Will',['Allow me'],['still echoes'],['Sixteen','hide']),('KOGAS_ROOM','Koga',['live in shadows'],['you return','one more'],['You beat JANINE','proud']),
     ('BRUNOS_ROOM','Bruno',['the extreme'],['You came','train harder'],['JOHTO and KANTO','my']),('KARENS_ROOM','Karen',['How amusing'],['You again'],['Every BADGE','playing nice'])]
  def room(mapc,badges,champ):
    p=start(badges,champ); warp(p,mapc,5,17); p.tick(60)
    for _ in range(60):
      if r(p,'wYCoord')==8 and r(p,'wXCoord')==5: break
      press(p,'up' if r(p,'wXCoord')==5 else 'right',hold=16,wait=8); press(p,'b',wait=20)
    press(p,'up'); press(p,'a',wait=30); x=listen(p); p.stop(save=False); return x
  def lance(badges,champ):
    p=start(badges,champ); warp(p,'LANCES_ROOM',5,9); p.tick(60)
    for _ in range(40):
      if 'LANCE' in screen_text(p): break
      press(p,'up',hold=16,wait=8)
    x=listen(p); p.stop(save=False); return x
  for m,n,a,b,c in E:
    for badges,champ,has,no in ((8,False,a,b+c[:1]),(8,True,b,a+c[:1]),(15,True,b,a+c[:1]),(16,True,c,a+b)): expect(f'{n}, {badges} badges, {"Champion" if champ else "first time"}',room(m,badges,champ),True,has,no)
  for badges,champ,has,no in ((8,False,['waiting for you'],['Welcome','Sixteen']),(12,True,['Welcome','took my title'],['Sixteen']),(16,True,['Sixteen','held my dragons'],['Welcome'])): expect(f'Lance, {badges} badges, {"Champion" if champ else "first time"}',lance(badges,champ),True,has,no)
if MODE=='others':
  J_=[('Falkner','VIOLET_GYM',5,2,'up','FALKNER','TM31_MUD_SLAP',['cities'],['soar']),('Whitney','GOLDENROD_GYM',8,4,'up','WHITNEY','TM45_ATTRACT',['good cry'],['best there is']),
      ('Chuck','CIANWOOD_GYM',4,2,'up','CHUCK','TM01_DYNAMICPUNCH',['a loss is'],['25 hours']),('Jasmine','OLIVINE_GYM',5,4,'up','JASMINE','TM23_IRON_TAIL',['good luck'],['Congratulations','AMPHY']),
      ('Clair','BLACKTHORN_GYM_1F',5,4,'up','CLAIR','TM24_DRAGONBREATH',['NEW BARK'],['my cousin','lose that title'])]
  for n,m,x,y,f,ev,tm,before,after in J_:
    st=[(f'EVENT_BEAT_{ev}',True),(f'EVENT_GOT_{tm}',True),('EVENT_OLIVINE_GYM_JASMINE',False),('EVENT_MADE_WHITNEY_CRY',False)]
    expect(f'{n} before the League',talk(8,m,x,y,f,champion=False,setup=st),False,before,after); expect(f'{n} to the Champion',talk(8,m,x,y,f,setup=st),False,after,before)
  import world as W
  def near(mapc,label,**k):
    m=W.Map(mapc); x,y=map(int,re.search(rf'object_event\s+(\d+),\s*(\d+),.*{label}, ',m.src).groups()); busy={(int(a),int(b)) for a,b in re.findall(r'object_event\s+(\d+),\s*(\d+)',m.src)}
    for dx,dy,key in ((0,1,'up'),(0,-1,'down'),(-1,0,'right'),(1,0,'left')):
      a,b=x+dx,y+dy
      if 0<=b<m.h and 0<=a<m.w and (a,b) not in busy and W.PERM[m.c[b][a]]=='LAND': return talk(8,mapc,a,b,key,**k)
  for n,m,l,has in (('Cooltrainer Carol','FAST_SHIP_CABINS_NNW_NNE_NE','TrainerCooltrainerfCarol',['You ARE the','Perfect']),('Youngster Warren','ROUTE_3','TrainerYoungsterWarren',['CHAMPION right','don']),
                    ('Cooltrainer Quinn','ROUTE_1','TrainerCooltrainerfQuinn',['Even better']),('Gentleman Gregory','VERMILION_GYM','TrainerGentlemanGregory',['CHAMPION or not']),
                    ('Kevin','ROUTE_25','TrainerCooltrainermKevin',['a CHAMPION'])):
    expect(n,near(m,l,setup=[('EVENT_FAST_SHIP_PASSENGERS_EASTBOUND',False)] if 'SHIP' in m else [('EVENT_CLEARED_NUGGET_BRIDGE',True)]),True,has)
  for n,m,l,has in (('Pewter','PEWTER_GYM','PewterGymGuideScript',['CHAMP','rocking']),('Cerulean','CERULEAN_GYM','CeruleanGymGuideScript',['CHAMP','MISTY']),('Vermilion','VERMILION_GYM','VermilionGymGuideScript',['Whoa hold on','You ARE']),
                    ('Fuchsia','FUCHSIA_GYM','FuchsiaGymGuideScript',['CHAMP','Whoops']),('Saffron','SAFFRON_GYM','SaffronGymGuideScript',['CHAMP','Good luck'])):
    expect(f'{n} Gym guide',near(m,l,setup=[('EVENT_TRAINERS_IN_CERULEAN_GYM',False)]),False,has,['in making'] if n!='Vermilion' else [])
if MODE=='people':   # Phase 1.12.2: (name, map, script, what makes them react, words before, words after)
  import world as W
  C=('EVENT_BEAT_ELITE_FOUR',); ALL=16
  OBJ_INDEX,OBJ_X,OBJ_Y=1,16,17   # constants/map_object_constants.asm
  KEYS={(0,-1):'up',(0,1):'down',(1,0):'right',(-1,0):'left'}
  P=[('New Bark Town','NEW_BARK_TOWN','NewBarkTownFisherScript',C,'discovered','first day'),('Guide Gent','GUIDE_GENTS_HOUSE','GuideGentsHouseGuideGent',C,'hot','watering'),
     ('Violet City','VIOLET_CITY','VioletCityGrampsScript',C,'inherited','better man'),('Goldenrod City, lost','GOLDENROD_CITY','GoldenrodCityGrampsScript',C,'big town','train station'),
     ('Goldenrod City, Radio Tower','GOLDENROD_CITY','GoldenrodCityPokefanMScript',('EVENT_CLEARED_RADIO_TOWER',),'creaky','Thank you'),('Ecruteak City','ECRUTEAK_CITY','EcruteakCityYoungsterScript',('EVENT_CLEARED_ROCKET_HIDEOUT',),'rampaging','It was you'),
     ('Olivine City','OLIVINE_CITY','OlivineCitySailor1Script',('EVENT_JASMINE_RETURNED_TO_GYM',),'treacherous','You brought us'),('Mahogany Town','MAHOGANY_TOWN','MahoganyTownFisherScript',('EVENT_CLEARED_ROCKET_HIDEOUT',),'sightseeing','owes you'),
     ('Blackthorn City','BLACKTHORN_CITY','BlackthornYoungsterScript',C,'Dragon masters','you beat LANCE'),('Indigo Plateau','INDIGO_PLATEAU_POKECENTER_1F','IndigoPlateauPokecenter1FCooltrainerMScript',C,'start all','going back in'),
     ('Vermilion City','VERMILION_CITY','VermilionCitySuperNerdScript',ALL,'big building','single BADGE'),('Pewter City','PEWTER_CITY','PewterCityCooltrainerFScript',('EVENT_BEAT_BROCK',),'rock type','smiling'),
     ('Saffron City','SAFFRON_CITY','SaffronCityCooltrainerMScript',('EVENT_BEAT_SABRINA',),'embarrassed','She was right'),('Fuchsia City','FUCHSIA_CITY','FuchsiaCityPokefanM',('EVENT_BEAT_JANINE',),'succeeded','every night'),
     ('Pallet Town','PALLET_TOWN','PalletTownTeacherScript',ALL,'private','in your eyes'),('Lavender Town','LAVENDER_TOWN','LavenderTownYoungsterScript',('EVENT_FOUGHT_SNORLAX',),'Every trainer','for nothing'),
     ('Prof. Elm','ELMS_LAB','ProfElmScript',C,'comes up','proud of'),('Youngster Mikey','ROUTE_30','TrainerYoungsterMikey',C,'really','someday'),('Bird Keeper Abe','VIOLET_GYM','TrainerBirdKeeperAbe',C,'pathetic','better now'),
     ('Sage Li','SPROUT_TOWER_3F','SageLiScript',C,'learn','should learn'),('Lass Carrie','GOLDENROD_GYM','TrainerLassCarrie',C,'cute','a sign')]
  DONE=['EVENT_GOT_SS_TICKET_FROM_ELM','EVENT_GOT_MASTER_BALL_FROM_ELM','EVENT_GOT_EVERSTONE_FROM_ELM','EVENT_BEAT_YOUNGSTER_MIKEY','EVENT_BEAT_BIRD_KEEPER_ABE','EVENT_GOT_HM05_FLASH','EVENT_BEAT_SAGE_LI','EVENT_BEAT_LASS_CARRIE']
  HIDE=['EVENT_GUIDE_GENT_VISIBLE_IN_CHERRYGROVE','EVENT_GOLDENROD_CITY_CIVILIANS']   # set: the person is not there
  STATES={'EVENT_CLEARED_RADIO_TOWER','EVENT_CLEARED_ROCKET_HIDEOUT','EVENT_JASMINE_RETURNED_TO_GYM','EVENT_BEAT_BROCK','EVENT_BEAT_SABRINA','EVENT_BEAT_JANINE','EVENT_FOUGHT_SNORLAX'}
  def say(mapc,script,badges,champ,evs,want):
    m=W.Map(mapc); x,y=map(int,re.search(rf'object_event\s+(\d+),\s*(\d+),.*, {script}, ',m.src).groups()); p=start(badges,champ); w(p,'wElmsLabSceneID',2)
    for e in DONE: setevent(p,e)
    for e in STATES: setevent(p,e,e in evs)
    for e in HIDE: setevent(p,e,False)
    # stand next to the person's place; if they walk, wait until they come by
    idx=[l for l in re.findall(r'object_event .*, (\w+), \S+',m.src)].index(script)+1; st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st; t=''
    rd=lambda a: p.memory[1,a] if a>=0xd000 else p.memory[a]
    for dx,dy in ((0,1),(0,-1),(-1,0),(1,0)):
      a,b=x+dx,y+dy
      if not(0<=b<m.h and 0<=a<m.w and W.PERM[m.c[b][a]]=='LAND'): continue
      warp(p,mapc,a,b)
      for _ in range(150):
        near_=[KEYS[d] for o in (st+ln*k for k in range(12)) if rd(o) and rd(o+OBJ_INDEX)==idx for d in [(rd(o+OBJ_X)-4-a,rd(o+OBJ_Y)-4-b)] if d in KEYS]
        if near_:
          press(p,near_[0],hold=2,wait=2); press(p,'a',wait=20)
          if r1(p,'wScriptMode'): t,_b=listen(p); break
        else: p.tick(8)
      if want in t: break
    p.stop(save=False); return t,False
  for n,m,sc,why,before,after in P:
    all16=why==ALL; evs=set() if all16 else set(why)&STATES; champ=why==C
    expect(f'{n}: before',say(m,sc,15 if all16 else 8,all16,set(),before),False,[before],[after]); expect(f'{n}: after',say(m,sc,16 if all16 else 8,champ or all16,evs,after),False,[after],[before] if before not in ('learn','Dragon masters') else [])
  # Mom speaks once, then goes back to her savings
  p=start(8,True); [setevent(p,e) for e in ('EVENT_TALKED_TO_MOM_AFTER_MYSTERY_EGG_QUEST','EVENT_PLAYERS_HOUSE_MOM_2')]; setevent(p,'EVENT_PLAYERS_HOUSE_MOM_1',False); setevent(p,'EVENT_FIRST_TIME_BANKING_WITH_MOM',False)
  out=[]
  w(p,'wPlayersHouse1FSceneID',1)
  for _ in range(2):
    warp(p,'PLAYERS_HOUSE_1F',6,4); press(p,'right'); press(p,'a',wait=30); t=''
    for _ in range(90):
      s=' '.join(screen_text(p).split()); t+=' '+s
      if not r1(p,'wScriptMode') and t.strip(): break
      press(p,'b' if 'YES' in s or 'save' in s else 'a',wait=20)
    out.append(t)
  check('Mom greets the Champion once',"the CHAMPION" in out[0] and 'proud of' in out[0] and 'the CHAMPION' not in out[1] and getevent(p,'EVENT_MOM_SAW_THE_CHAMPION'),out[0][-160:]+' || '+out[1][-120:])
  check('and still keeps the money','money' in out[0] and 'money' in out[1],''); p.stop(save=False)
