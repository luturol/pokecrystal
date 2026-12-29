# Phase 2.6: Green. Argument: SILPH (the first meeting and what the guard asks),
# ROOF (when she is on the roof of Celadon Mansion, and what she says),
# BATTLE (lost, tried again and won; the team for 13 and for 16 badges; her picture).
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from people import *
from callharness import BANKSYM
GREEN=SPRITE['GREEN']; SILPH='SILPH_CO_1F'; ROOF='CELADON_MANSION_ROOF'; HER='CeladonMansionRoofGreenScript'
MET=('EVENT_MET_GREEN',)
if PART=='SILPH':
  p=start(0); warp(p,SILPH,8,5); check('she is there from the first visit',GREEN in sprites(p),sprites(p))
  a=say(p,SILPH,'SilphCoOfficerScript'); check('the guard is as before','CINNABAR' not in a and flag(p,'EVENT_GOT_UP_GRADE'),a[-120:]); p.stop(save=False)
  for yes,want,no in ((True,'Nobody gets past','trouble'),(False,'in trouble','Nobody gets')):
    p=start(0); a=say(p,SILPH,'SilphCo1FGreenScript'); check('she leaves, and the player can walk','see me' in a and 'got lost' in a and GREEN not in sprites(p) and flag(p,'EVENT_MET_GREEN') and free(p),a[-120:])
    warp(p,SILPH,8,5); check('she does not come back',GREEN not in sprites(p))
    a=say(p,SILPH,'SilphCoOfficerScript',yes=yes); check(f'the guard asks, the player says {"yes" if yes else "no"}','CINNABAR LAB' in a and want in a and no not in a and flag(p,'EVENT_TOLD_THE_GUARD_ABOUT_GREEN')==yes,a[-160:])
    a=say(p,SILPH,'SilphCoOfficerScript'); check('then he gives the Up-Grade as always','CINNABAR LAB' not in a and flag(p,'EVENT_GOT_UP_GRADE') and free(p),a[-120:]); p.stop(save=False)
elif PART=='ROOF':
  p=start(255); there=lambda: (warp(p,ROOF,4,8),GREEN in sprites(p))[1]
  check('not before the first meeting',not there()); setevent(p,'EVENT_MET_GREEN')
  for b,want in ((0,False),(15,False),(31,True),(255,True)): w(p,'wKantoBadges',b); check(f'{8+bin(b).count("1")} badges: {"there" if want else "not there"}',there()==want,sprites(p))
  setevent(p,'EVENT_BEAT_GREEN'); check('not after the battle',not there()); p.stop(save=False)
  T,Q='the guard','You kept quiet'
  for name,evs,has,no in (('the guard was not asked',MET,(),(T,Q)),('she knows that the player told',MET+('EVENT_SILPH_CO_GUARD_ASKED_ABOUT_GREEN','EVENT_TOLD_THE_GUARD_ABOUT_GREEN'),(T,),(Q,)),('she knows that the player did not',MET+('EVENT_SILPH_CO_GUARD_ASKED_ABOUT_GREEN',),(Q,),(T,))):
    p=start(31,evs); a=say(p,ROOF,HER); check(name,'GAME CORNER' in a and all(s in a for s in has) and not any(s in a for s in no) and 'It free' in a.replace('  ',' ') and GREEN in sprites(p) and free(p),a[-300:])
    a=say(p,ROOF,HER); check('refused: she asks again later','Back for more' in a and 'GAME CORNER' not in a,a[-120:]); p.stop(save=False)
  p=start(255,('EVENT_BEAT_GREEN','EVENT_BEAT_BLUE','EVENT_BLUE_IN_CINNABAR'),('EVENT_VIRIDIAN_GYM_BLUE',)); a=say(p,'VIRIDIAN_GYM','ViridianGymBlueScript'); b=say(p,'VIRIDIAN_GYM','ViridianGymBlueScript'); check('Blue knows who she is, once','back in KANTO' in a and 'back in KANTO' not in b and 'better not' in b,(a[-160:],b[-80:])); p.stop(save=False)
else:
  def fight(p,win,name):
    m=p.memory; b=SYM['wPartyMon1']; hp=900 if win else 1
    own_mon(p,0,'LUGIA' if win else 'PIDGEY',100 if win else 2)
    for i in range(34,48,2): m[b+i]=hp>>8; m[b+i+1]=hp&255
    if not win: m[b+42]=m[b+43]=m[b+44]=m[b+45]=0
    m[b+2]=0x39; m[b+23]=30
    warp(p,ROOF,4,8); press(p,'left'); press(p,'a',wait=4); words=[]; team=None; idle=0; whited=False; shown=False
    for n in range(2500):
      p.tick(6); t=' '.join(screen_text(p).split()); mode=rd(p,'wBattleMode')
      if t and (not words or words[-1]!=t): words.append(t)
      if 'wants' in t and not shown: shown=True; p.tick(20); shot(p,'green_'+name)
      if mode and 'FIGHT' in t and not team: team=[(MON.get(rd(p,'wOTPartySpecies',k)),rd(p,'wOTPartyMon1',48*k+31)) for k in range(rd(p,'wOTPartyCount'))]
      whited=whited or 'whited' in t
      if 'FIGHT' in t and 'RUN' in t: m[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
      else: p.button('a' if n%2 or 'YES' in t else 'b',3)
      idle=idle+1 if team and not mode and not rd(p,'wScriptMode') and 'FIGHT' not in t else 0
      if idle>40: break
    return ' '.join(words),team,whited
  ORDER=['CLEFABLE','KANGASKHAN','VICTREEBEL','NINETALES','GENGAR','BLASTOISE']
  p=start(31,MET); t,team,whited=fight(p,False,'lost'); check('13 badges: her team',team and [s for s,_ in team]==ORDER and team[-1][1]==83,team)
  check('she has something to say when she wins, and it is not a loss to the rival','a hint' in t and whited and not flag(p,'EVENT_LOST_TO_RIVAL') and not flag(p,'EVENT_BEAT_GREEN'),t[-200:])
  check('nobody learns her name yet','GREEN' not in t and 'TRAINER' in t,t[:400])
  t,team2,whited=fight(p,True,'won'); check('tried again and won','Back for more' in t and 'catch me' in t and 'a secret' in t and team2==team and flag(p,'EVENT_BEAT_GREEN') and GREEN not in sprites(p) and free(p),t[-300:]); p.stop(save=False)
  p=start(255,MET); t,team,_=fight(p,True,'16'); check('16 badges: the same team, five levels higher',team and [s for s,_ in team]==ORDER and team[-1][1]==88,team); p.stop(save=False)
