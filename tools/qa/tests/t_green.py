# Phase 2.6: Green. Argument: SILPH (the first meeting and what the guard asks),
# ROOF (when she is on the roof of Celadon Mansion, and what she says),
# BATTLE (lost, tried again and won; the team for 13 and for 16 badges),
# COLORS (brown hair and green clothes, on the map and in battle, and nobody else has two palettes).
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
elif PART=='COLORS':
  BROWN,GRN=3,2   # PAL_OW_*
  def oam(p):
    '''Palettes of the upper and of the lower tiles of each person on the screen.'''
    e=[[p.memory[SYM['wShadowOAM']+4*k+i] for i in range(4)] for k in range(40)]; out=[]
    for k in range(0,40,4):
      g=e[k:k+4]
      if all(0<x[0]<160 for x in g):
        y=min(x[0] for x in g); out.append((tuple({x[3]&7 for x in g if x[0]==y}),tuple({x[3]&7 for x in g if x[0]!=y})))
    return out
  p=start(255,MET)
  for x,y,f in ((4,8,'left'),(2,8,'right'),(3,7,'down')):
    warp(p,ROOF,x,y); press(p,f); p.tick(30); o=oam(p); check(f'on the map, seen from {x},{y}: brown hair, green clothes, only her',o.count(((BROWN,),(GRN,)))==1 and all(a==b for a,b in o if (a,b)!=((BROWN,),(GRN,))),o)
  for win in (False,True):
    m=p.memory; b=SYM['wPartyMon1']; hp=900 if win else 1; own_mon(p,0,'LUGIA' if win else 'PIDGEY',100 if win else 2)
    for i in range(34,48,2): m[b+i]=hp>>8; m[b+i+1]=hp&255
    m[b+2]=0x39; m[b+23]=30; warp(p,ROOF,4,8); press(p,'left'); press(p,'a',wait=4); seen={}; attr=lambda:[[p.memory[1,0x9800+32*y+x]&7 for x in range(12,20)] for y in range(7)]; want=[[5]*8]*2+[[1]*8]*5
    color=lambda q,c:tuple(int(v) for v in p.screen.image.convert('RGB').getpixel(q)) if c is None else None
    for n in range(4500):
      p.tick(4); t=screen_text(p)
      if 'wants' in t and 'intro' not in seen: p.tick(30); seen['intro']=attr()==want; ims=p.screen.image.convert('RGB').crop((96,0,152,56)); cs={c for _,c in ims.getcolors()}; seen['colors']=len(cs)==5; shot(p,f'colors_{win}')
      if 'FIGHT' in t and 'menu' not in seen: p.tick(40); a=attr(); seen['menu']=all(v==1 for r_ in a[1:] for v in r_)
      if ('Oh my' if win else 'Too slow') in t: p.tick(40); seen['end']=attr()==want; break
      if 'FIGHT' in t and 'RUN' in t: m[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
      else: p.button('a' if n%2 or 'YES' in t else 'b',3)
    check(f'in a battle {"won" if win else "lost"}: her two palettes at the start and at the end, and the normal one for her Pokemon',seen=={'intro':True,'colors':True,'menu':True,'end':True},seen)
    for _ in range(200):
      p.button('b',3); p.tick(8)
      if not rd(p,'wScriptMode') and not rd(p,'wBattleMode') and rd(p,'wMapStatus')==2: break
    p.tick(200)
  p.stop(save=False)
else:
  def fight(p,win,name):
    m=p.memory; b=SYM['wPartyMon1']; hp=900 if win else 1
    own_mon(p,0,'LUGIA' if win else 'PIDGEY',100 if win else 2)
    for i in range(34,48,2): m[b+i]=hp>>8; m[b+i+1]=hp&255
    if not win: m[b+42]=m[b+43]=m[b+44]=m[b+45]=0
    m[b+2]=0x39; m[b+23]=30
    warp(p,ROOF,4,8); press(p,'left'); press(p,'a',wait=4); words=[]; team=None; idle=0; whited=False; shown=False
    for n in range(4500):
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
