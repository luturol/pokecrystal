# Phase 2.4: the Teddiursa that the rival abandons. Argument:
# ILEX, PEWTER: he offers it there (refuse, ask again, full party, accept, nickname)
# WINDOWS: when he is in each place
# TALK: what he says before and after a battle, in every state
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from jlib import *
from callharness import visit
SILVER=[0x92,0x88,0x8b,0x95,0x84,0x91,0x50]; RIVAL=4
rd=lambda p,s,o=0: p.memory[1,SYM[s]+o] if SYM[s]>=0xd000 else p.memory[SYM[s]+o]
def flag(p,e): i=EV[e]; return bool(rd(p,'wEventFlags',i//8)>>(i%8)&1)
def start():
  p=base(hour=12); w(p,'wOptions',r(p,'wOptions')&~7|1|1<<6); w(p,'wRepelEffect',250); w(p,'wJohtoBadges',255)
  for i,c in enumerate(SILVER): p.memory[SYM['wRivalName']+i]=c
  return p
def sprites(p):
  st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st; return [p.memory[1,st+ln*k] for k in range(13) if p.memory[1,st+ln*k]]
def read(p,answers=(),snap=None):
  """Press A until the player is free. answers: one for each YES/NO box."""
  words=[]; idle=0; k=0; asked=False
  for n in range(900):
    p.tick(6); t=' '.join(screen_text(p).split())
    if t and (not words or words[-1]!=t): words.append(t)
    if snap and snap in t: shot(p,'ted_'+PART)
    if 'YES' in t and 'NO' in t:
      if not asked:
        asked=True; p.tick(20); k+=1
    else: asked=False
    if 'NAME' in t and 'END' in t: p.tick(60); press(p,'a',wait=12); press(p,'start',wait=12)   # the naming screen: one letter, then END
    # B also turns the page, answers NO, and never starts another talk
    q=k-1 if asked else k; p.button('a' if 'END' in t or (q<len(answers) and answers[q]) else 'b',3); idle=idle+1 if not rd(p,'wScriptMode') else 0
    if idle==2 and words: break
  for _ in range(4): press(p,'b',wait=12)
  return ' '.join(words)
def talk_(p,place,answers=(),snap=None): m,x,y,f=place; warp(p,m,x,y); press(p,f); press(p,'a',wait=4); return read(p,answers,snap)
def free(p):
  a=(rd(p,'wXCoord'),rd(p,'wYCoord'))
  for d in ('down','up','left','right'):
    press(p,d,hold=20,wait=20)
    if (rd(p,'wXCoord'),rd(p,'wYCoord'))!=a: return True
  return False
def last(p):
  n=r(p,'wPartyCount')-1; b=SYM['wPartyMon1']+48*n; m=p.memory
  return party(p)[-1],m[b+31],m[b+6]<<8|m[b+7],[m[SYM['wPartyMonOTs']+11*n+i] for i in range(7)]==SILVER,[m[SYM['wPartyMonNicknames']+11*n+i] for i in range(4)]
PLACE=dict(ILEX=(('ILEX_FOREST',9,7,'up'),('ILEX_FOREST',10,7,'up'),14,'froze in a battle','Even you','just like that','EVENT_RIVAL_ILEX_FOREST'),
 PEWTER=(('PEWTER_POKECENTER_1F',8,3,'right'),('PEWTER_POKECENTER_1F',8,4,'right'),60,'ILEX FOREST','Think it','looked back','EVENT_RIVAL_PEWTER_POKECENTER'))
def ready(p,part):
  if part=='ILEX': setevent(p,'EVENT_CLEARED_SLOWPOKE_WELL'); w(p,'wAzaleaTownSceneID',0); setevent(p,'EVENT_RIVAL_BURNED_TOWER',False)
  else: setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); setevent(p,'EVENT_RIVAL_BURNED_TOWER')
if PART in PLACE:
  him,it,level,first,no,after,hide=PLACE[PART]
  p=start(); ready(p,PART); t=talk_(p,it); check('Teddiursa trembles','trembling' in t and free(p),t)
  t=talk_(p,him,(False,),snap='want it' if PART=='ILEX' else 'Please'); check('refused: he and it stay',first in t and no in t and not flag(p,'EVENT_GOT_RIVALS_TEDDIURSA') and RIVAL in sprites(p) and party(p)==['FERALIGATR'],t[-160:])
  while r(p,'wPartyCount')<6: own_mon(p,r(p,'wPartyCount'),'RATTATA',5)
  t=talk_(p,him,(True,)); check('asked again, with a full party: nothing changes',first not in t and 'have room' in t and not flag(p,'EVENT_GOT_RIVALS_TEDDIURSA') and party(p)[-1]=='RATTATA' and RIVAL in sprites(p),t)
  w(p,'wPartyCount',2); p.memory[SYM['wPartySpecies']+2]=255
  t=talk_(p,him,(True,False)); check('accepted: it is his, at its level',last(p)[:4]==('TEDDIURSA',level,2002,True) and 'received' in t and after in t and flag(p,'EVENT_GOT_RIVALS_TEDDIURSA'),(last(p),t[-160:]))
  check('without a nickname it is TEDDIURSA',last(p)[4]==[0x93,0x84,0x83,0x83],last(p)); check('both are gone, and the player can walk',RIVAL not in sprites(p) and flag(p,hide) and free(p),sprites(p))
  warp(p,*him[:3]); check('they do not come back',RIVAL not in sprites(p)); check('it is recognized',visit(p,'FindRivalsMon')==1); p.stop(save=False)
  p=start(); ready(p,PART); t=talk_(p,him,(True,True)); a=last(p); check('with a nickname: still recognized, and the map is drawn again',a[4]!=[0x93,0x84,0x83,0x83] and a[3] and visit(p,'FindRivalsMon')==1 and after in t and free(p),(a,t[-120:])); shot(p,'ted_named'); p.stop(save=False)
elif PART=='WINDOWS':
  def look(p): 
    out=set()
    for k in PLACE: warp(p,*PLACE[k][0][:3]); out|={k} if not flag(p,PLACE[k][6]) else set()
    return out
  p=start()
  for name,well,az,bt,moon,got,want in (('before the Slowpoke Well',0,0,0,0,0,set()),('before his battle in Azalea Town',1,1,0,0,0,set()),('after it',1,0,0,0,0,{'ILEX'}),('after the Burned Tower',1,0,1,0,0,set()),
     ('after Mt. Moon, never offered: an old save',1,0,1,1,0,{'PEWTER'}),('after Mt. Moon, already given',1,0,1,1,1,set()),('given in Ilex Forest',1,0,0,0,1,set())):
    for e,v in (('EVENT_CLEARED_SLOWPOKE_WELL',well),('EVENT_RIVAL_BURNED_TOWER',bt),('EVENT_BEAT_RIVAL_IN_MT_MOON',moon),('EVENT_GOT_RIVALS_TEDDIURSA',got)): setevent(p,e,bool(v))
    w(p,'wAzaleaTownSceneID',az); g=look(p); check(name,g==want,sorted(g))
  p.stop(save=False)
else:
  CLASS={c:i for i,c in enumerate(re.findall(r'^\s*trainerclass (\w+)',open(f'{ROOT}/constants/trainer_constants.asm').read(),re.M))}
  def state(species,owner=True,flags=(),place='DOJO'):
    p=start(); own_mon(p,0,'LUGIA',100); setevent(p,'EVENT_BEAT_RIVAL_IN_MT_MOON'); w(p,'wKantoBadges',15); w(p,'wStartDay',1); p.tick(60)
    m=p.memory
    for i in range(34,48,2): m[SYM['wPartyMon1']+i]=3; m[SYM['wPartyMon1']+i+1]=0xe7
    m[SYM['wPartyMon1']+2]=0x39; m[SYM['wPartyMon1']+23]=30
    if species:
      own_mon(p,1,species,100); m[SYM['wPartyMon1']+48+8:SYM['wPartyMon1']+48+11]=[0x0f,0x42,0x40]   # experience of level 100
      if owner:
        m[SYM['wPartyMon1']+48+6]=2002>>8; m[SYM['wPartyMon1']+48+7]=2002&255
        for i,c in enumerate(SILVER): m[SYM['wPartyMonOTs']+11+i]=c
    for e in flags: setevent(p,e)
    return p
  def meet(p,place='DOJO',swap=False):
    """Fight him and win. swap: the second Pokemon fights. Returns the text before and after the battle."""
    m=p.memory
    if swap:
      a,b=SYM['wPartyMon1'],SYM['wPartyMon1']+48
      for i in range(34,48,2): m[b+i]=3; m[b+i+1]=0xe7
      m[b+2]=0x39; m[b+23]=30; m[a+34]=m[a+35]=0   # the first one has fainted
    if place=='DOJO': warp(p,'FIGHTING_DOJO',6,7); press(p,'up'); press(p,'a',wait=4)
    else: w(p,'wDailyFlags2',0); w(p,'wIndigoPlateauPokecenter1FSceneID',0); warp(p,'INDIGO_PLATEAU_POKECENTER_1F',16,5); p.button_press('up'); p.tick(14); p.button_release('up')
    one,two=[],[]; begun=False; idle=0
    for n in range(2600):
      p.tick(6); t=' '.join(screen_text(p).split()); mode=rd(p,'wBattleMode'); begun=begun or ('FIGHT' in t and mode)
      box=two if begun and not mode else one if not begun else None
      if box is not None and t and (not box or box[-1]!=t): box.append(t)
      if 'FIGHT' in t and 'RUN' in t: m[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
      else: p.button('a' if n%2 or 'YES' in t else 'b',3)
      idle=idle+1 if begun and not mode and not rd(p,'wScriptMode') and 'FIGHT' not in t else 0
      if idle>40: break
    return ' '.join(one),' '.join(two)
  GOT='EVENT_GOT_RIVALS_TEDDIURSA'
  WORDS=dict(small='freeze up on',big='Hold on',gone='none of my',ko='one I left',ace='threw away',bench='on the bench',wrong='never weak',nod='finished',hey='Eating enough')
  def heard(t): return {k for k,v in WORDS.items() if v in t}
  def case(name,p,before,after,place='DOJO',swap=False,then=None):
    a,b=meet(p,place,swap); ok=heard(a)==set(before) and heard(b)==set(after) and free(p); check(name,ok,(sorted(heard(a)),sorted(heard(b)),b[-160:]))
    if then: then(p)
    return p
  half=sys.argv[3]
  if half=='1':
    case('never offered: nothing',state(None),(),()).stop(save=False)
    case("the player's own Ursaring: he asks for the other one",state('URSARING',False,(GOT,)),('gone',),()).stop(save=False)
    case('left in the PC: he asks once',state(None,flags=(GOT,'EVENT_RIVAL_ASKED_WHERE_TEDDIURSA_IS')),(),()).stop(save=False)
    case('brought as Teddiursa, not used',state('TEDDIURSA',flags=(GOT,)),('small',),()).stop(save=False)
    case('brought as Ursaring, not used',state('URSARING',flags=(GOT,)),('big',),()).stop(save=False)
    case('it knocked one out before',state('URSARING',flags=(GOT,'EVENT_RIVAL_SAW_IT_EVOLVED','EVENT_RIVALS_MON_KNOCKED_ONE_OUT')),(),('ko',)).stop(save=False)
    case('it beats his ace in this battle',state('URSARING',flags=(GOT,)),('big',),('ace',),swap=True).stop(save=False)
  else:
    case('Indigo Plateau, on the bench: he asks to see it',state('URSARING',flags=(GOT,)),('big',),('bench',),'INDIGO').stop(save=False)
    p=case('Indigo Plateau, it fights: he admits that he was wrong',state('URSARING',flags=(GOT,'EVENT_RIVAL_SAW_IT_EVOLVED')),(),('wrong','nod'),'INDIGO',True); check('and it is remembered',flag(p,'EVENT_RIVAL_ADMITTED_HE_WAS_WRONG'))
    a,b=meet(p,'INDIGO',True); check('the week after, he greets it',heard(a)=={'hey'} and not heard(b),(sorted(heard(a)),sorted(heard(b)))); p.stop(save=False)
    case('it is still a Teddiursa',state('TEDDIURSA',flags=(GOT,'EVENT_RIVAL_SAW_TEDDIURSA_AGAIN','EVENT_RIVALS_MON_KNOCKED_ONE_OUT')),(),('wrong','nod'),'INDIGO').stop(save=False)
    case('Indigo Plateau, never offered: nothing',state(None),(),(),'INDIGO').stop(save=False)
