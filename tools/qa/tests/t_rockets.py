# Phase 2.7: the investigation of Team Rocket. Argument:
# ORDER1..ORDER3: two of the six orders each, played from Green's request to her name
# LOSE: each battle lost, then won; nothing is lost with it
# GATES: everybody before the request, before the Machine Part, and after the end
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
import itertools
from people import *
GREEN,BLUE=SPRITE['GREEN'],SPRITE['BLUE']; ROOF='CELADON_MANSION_ROOF'
OPEN=('EVENT_MET_GREEN','EVENT_BEAT_GREEN','EVENT_RETURNED_MACHINE_PART','EVENT_GOT_TM07_ZAP_CANNON','EVENT_GOT_UP_GRADE','EVENT_SILPH_CO_GUARD_ASKED_ABOUT_GREEN','EVENT_REMEMBERED_SILPH_RECEPTIONIST')
CLUE=dict(P='EVENT_FOUND_CLUE_POWER',L='EVENT_FOUND_CLUE_LETTERS',T='EVENT_FOUND_CLUE_TANKS')
YES=dict(P='by a cable',L='volcanic ash',T='Six glass tanks'); NO=dict(P='disappears from',L='Find the wife',T='Crates are missing')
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
    if snap and snap in t: shot(p,'rockets_'+snap.split()[0])
    if 'FIGHT' in t and 'RUN' in t:
      if not inside: inside=True; fights.append([(MON.get(rd(p,'wOTPartySpecies',k)),rd(p,'wOTPartyMon1',48*k+31)) for k in range(rd(p,'wOTPartyCount'))])
      m[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=16); press(p,'a',wait=16)
    else: p.button('a' if inside and n%2 else 'b',3)
    if inside and not mode and not rd(p,'wScriptMode') and 'FIGHT' not in t: inside=False
    whited=whited or 'whited' in t
    idle=idle+1 if not mode and not rd(p,'wScriptMode') else 0
    if idle>12: break
  return ' '.join(words),fights,whited
def go(p,mapc,x,y,face,**k): warp(p,mapc,x,y); press(p,face); press(p,'a',wait=4); return play(p,**k)
def green(p,**k): return go(p,ROOF,4,8,'left',**k)[0]
def clue(p,c,win=True):
  team(p,win)
  if c=='P':
    a=say(p,'POWER_PLANT','PowerPlantManager'); assert 'goes south' in a,a
    return go(p,'POWER_PLANT',18,13,'down')
  if c=='L': return go(p,'LAVENDER_SPEECH_HOUSE',1,3,'right',snap='MAIL')
  if not flag(p,'EVENT_SILPH_CO_GUARD_LET_PLAYER_UP'):
    a=say(p,'SILPH_CO_1F','SilphCoOfficerScript'); assert 'take a look' in a,a
  # up the stairs, past the grunt who sees the player, to the executive
  warp(p,'SILPH_CO_1F',13,2); press(p,'up',hold=20,wait=20); press(p,'up',hold=20,wait=120); up=(rd(p,'wMapGroup'),rd(p,'wMapNumber'))==MAPS['SILPH_CO_2F']
  press(p,'down',hold=20,wait=20); press(p,'down',hold=20,wait=60); t,f,l=play(p)
  if l: return t,f,l
  t2,f2,l=go(p,'SILPH_CO_2F',3,5,'left'); return ('UP ' if up else 'NO STAIRS ')+t+t2,f+f2,l
WANT=dict(P=('South','GILES'),L=('eleven',),T=('begging to join','GLASS TANKS'))
def order(o,blue):
  p=start(255,OPEN+(('EVENT_BLUE_IN_CINNABAR',) if blue else ()),() if blue else ('EVENT_BLUE_IN_CINNABAR',)); name=''.join(o)
  a=green(p); ok='Three things' in a and flag(p,'EVENT_STARTED_ROCKET_INVESTIGATION'); done=[]
  for c in o:
    a=green(p); ok=ok and all((YES if x in done else NO)[x] in a and (NO if x in done else YES)[x] not in a for x in 'PLT') and 'Keep' in a and GREEN in sprites(p)
    t,f,l=clue(p,c); good=flag(p,CLUE[c]) and not l and f and all(s in t for s in WANT[c]) and free(p) and (c!='T' or t.startswith('UP ') and len(f)==2)
    check(f'{name}: clue {c}',good,(len(f),t[-200:])); done.append(c)
  check(f'{name}: Green always knows what is found and what is missing',ok,a[-200:])
  a=green(p,snap='owe me' if blue else 'My name'); b=('owe me' in a)==blue and ('GREEN Oh' in a)==blue
  check(f'{name}: solved, {"Blue comes" if blue else "without Blue, who was not met"}; everybody leaves',all(s in a for s in ('CINNABAR','My name is GREEN','not used to help')) and b and flag(p,'EVENT_SOLVED_ROCKET_INVESTIGATION') and GREEN not in sprites(p) and BLUE not in sprites(p) and free(p),a[-300:])
  warp(p,ROOF,4,8); check(f'{name}: the roof is empty afterwards',GREEN not in sprites(p) and BLUE not in sprites(p)); p.stop(save=False)
if PART.startswith('ORDER'):
  k=int(PART[-1])-1; o=list(itertools.permutations('PLT')); order(o[k],True); order(o[k+3],k==1)
elif PART=='LOSE':
  for x,y,face in ((2,4,'up'),(2,2,'down')):   # wherever the player stands, the mail carrier comes in and leaves
    p=start(255,OPEN+('EVENT_STARTED_ROCKET_INVESTIGATION',)); team(p,True); t,f,l=go(p,'LAVENDER_SPEECH_HOUSE',x,y,face); check(f'letters, from {x},{y}',flag(p,CLUE['L']) and 'eleven' in t and SPRITE['LASS'] not in sprites(p) and free(p),t[-120:]); p.stop(save=False)
  for c in 'PLT':
    p=start(255,OPEN+('EVENT_STARTED_ROCKET_INVESTIGATION',)); t,f,l=clue(p,c,False); check(f'{c}: lost, no clue',l and not flag(p,CLUE[c]),t[-120:])
    if c=='T':   # and lost to the executive, with the grunt beaten
      team(p,True); warp(p,'SILPH_CO_2F',9,3); press(p,'down',hold=20,wait=60); play(p); team(p,False); t,f,l=go(p,'SILPH_CO_2F',3,5,'left'); check('T: lost to the executive, no clue',l and flag(p,'EVENT_BEAT_ROCKET_GRUNTM_32') and not flag(p,CLUE[c]),t[-120:])
      team(p,True); t,f,l=go(p,'SILPH_CO_2F',3,5,'left')
    else: t,f,l=clue(p,c)
    check(f'{c}: tried again and won',flag(p,CLUE[c]) and not l and free(p),(len(f),t[-120:])); p.stop(save=False)
else:
  def words(p): return {k:say(p,m,s) for k,(m,s) in dict(manager=('POWER_PLANT','PowerPlantManager'),wife=('LAVENDER_SPEECH_HOUSE','LavenderSpeechHousePokefanFScript'),guard=('SILPH_CO_1F','SilphCoOfficerScript')).items()}
  OLD=dict(manager='generator',wife='tiny, quiet'.replace(',',''),guard='latest product')
  p=start(255,OPEN); a=words(p); check('before her request: everybody as before',all(OLD[k] in ' '.join(a[k].split()) or OLD[k].split()[0] in a[k] for k in a) and 'south' not in a['manager'] and 'Dear' not in a['wife'] and 'crates' not in a['guard'],{k:v[:80] for k,v in a.items()})
  warp(p,'POWER_PLANT',18,12); check('no night engineer yet',SPRITE['SCIENTIST'] not in sprites(p)); warp(p,'SILPH_CO_1F',12,3); check('the guard is in front of the stairs',flag(p,'EVENT_SILPH_CO_GUARD_LET_PLAYER_UP')==False)
  warp(p,'SILPH_CO_1F',13,2); press(p,'up',hold=20,wait=20); press(p,'up',hold=20,wait=60); check('nobody goes upstairs',(rd(p,'wMapGroup'),rd(p,'wMapNumber'))==MAPS['SILPH_CO_1F'] and rd(p,'wYCoord')==2,(rd(p,'wXCoord'),rd(p,'wYCoord')))
  setevent(p,'EVENT_RETURNED_MACHINE_PART',False); warp(p,ROOF,4,8); check('without the Machine Part Green is not back',GREEN not in sprites(p)); p.stop(save=False)
  p=start(255,OPEN+('EVENT_STARTED_ROCKET_INVESTIGATION',)); a=say(p,'SILPH_CO_1F','SilphCoOfficerScript'); b=say(p,'SILPH_CO_1F','SilphCoOfficerScript') or go(p,'SILPH_CO_1F',12,2,'up')[0]; check('the guard: once, then only the stairs','take a look' in a and 'behind me' in b,(a[-80:],b)); 
  setevent(p,CLUE['T']); a=go(p,'SILPH_CO_1F',12,2,'up')[0]; b=go(p,'SILPH_CO_1F',12,2,'up')[0]; check('the guard thanks once, then as before','a raise' in a and 'latest' in b,(a,b))
  warp(p,'SILPH_CO_2F',5,4); check('the storeroom is empty, the item is there',sprites(p)==[SPRITE['POKE_BALL']],sprites(p)); t=go(p,'SILPH_CO_2F',6,8,'up')[0]; check('a Max Revive',flag(p,'EVENT_SILPH_CO_2F_MAX_REVIVE') and 'REVIVE' in t,t)
  press(p,'b'); warp(p,'SILPH_CO_2F',9,3); press(p,'up',hold=20,wait=150); check('the way back',(rd(p,'wMapGroup'),rd(p,'wMapNumber'))==MAPS['SILPH_CO_1F'],(rd(p,'wXCoord'),rd(p,'wYCoord')))
  for e in list(CLUE.values()): setevent(p,e)
  a=say(p,'POWER_PLANT','PowerPlantManager'); check('the manager knows of the cable','on any of my plans' in ' '.join(a.split()) or 'cable' in a,a[-160:]); setevent(p,'EVENT_SOLVED_ROCKET_INVESTIGATION')
  a=words(p); check('after the end: the manager as before, the wife waits','cable' not in a['manager'] and 'two' in a['wife'],{k:v[:80] for k,v in a.items()}); p.stop(save=False)
  # a save made in the new map
  from saves import emu,open_rom,do_save,boot_continue
  rom=emu(ROMPATH,'rk'); p=open_rom(rom); p.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(p); w(p,'wRepelEffect',250); warp(p,'SILPH_CO_2F',9,5); do_save(p); p.stop(save=True)
  p=open_rom(rom); boot_continue(p); check('saved and loaded in the storeroom',(rd(p,'wMapGroup'),rd(p,'wMapNumber'))==MAPS['SILPH_CO_2F'] and free(p),(rd(p,'wXCoord'),rd(p,'wYCoord'))); p.stop(save=False)
