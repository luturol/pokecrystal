# Phase 2.8: the laboratory under Cinnabar Island and the headquarters under the Game
# Corner of Celadon City. Argument:
# MAPS   every room can be reached, every stair leads back, nobody can be locked in
# LAB    walked and fought from the cave to the rescue, and the reward in Lavender Town
# BASE   from the poster to the voice, with the switches
# LOSE   lost to the three bosses, and what is kept
# EXITS  Escape Rope in each map, and a save made in each map
# GATES  before the investigation is solved, and after everything
import sys;sys.path.insert(0,sys.argv[1])
PART=sys.argv[2]
from quest import *
from bag import open_pack
LAB1,LAB2,H1,H2,H3='CINNABAR_LAB_B1F','CINNABAR_LAB_B2F','CELADON_HIDEOUT_B1F','CELADON_HIDEOUT_B2F','CELADON_HIDEOUT_B3F'
CI,GC='CINNABAR_ISLAND','CELADON_GAME_CORNER'
S1,S2='EVENT_CELADON_HIDEOUT_SWITCH_1','EVENT_CELADON_HIDEOUT_SWITCH_2'
SOLVED=('EVENT_SOLVED_ROCKET_INVESTIGATION','EVENT_BLUE_IN_CINNABAR','EVENT_FOUND_CLUE_LETTERS','EVENT_STARTED_ROCKET_INVESTIGATION')
RESCUED=SOLVED+('EVENT_RESCUED_DR_HALE',)
def doors(a,b,clear=False): return {(8,4):0x07 if clear or not a else 0x22,(4,8):0x07 if clear or a else 0x36,(12,12):0x07 if clear or b else 0x22}
CELL={(16,10):0x07}; CAVE={(8,4):0x06}; STAIRS={(8,2):0x31}
def cell(m,x,y,ch={}): return Grid(m,ch).c[y][x]
def dex(p): return [t for t in sprites(p)]
if PART=='MAPS':
  G={LAB1:{},LAB2:CELL,H1:doors(1,1,True),H2:{},H3:{}}
  for m,ch in G.items():
    g=Grid(m,ch); busy={(x,y) for x,y,_,_ in g.objects}; reach=g.flood(g.warps[0]); full=set(reach)
    floor={(x,y) for y in range(g.m.h) for x in range(g.m.w) if g.free(x,y)}
    check(f'{m}: all of the floor can be reached',floor<=full,sorted(floor-full)[:6])
    r2=set(g.flood(g.warps[0],busy)); near=lambda x,y: any((x+a,y+b) in r2 for a,b in ((0,1),(0,-1),(1,0),(-1,0)))
    check(f'{m}: everybody and everything can be reached, with everybody in place',all(near(x,y) for x,y,_,_ in g.objects) and all(w_ in r2 for w_ in g.warps),[(x,y,l) for x,y,l,_ in g.objects if not near(x,y)])
    check(f'{m}: nobody stands on a stair',not busy&set(g.warps) and len(busy)==len([1 for o in g.objects if o[2] not in ('OfficeGiovanniScript','CeladonHideoutB3FMasterBall')]))   # one after the other in the same place (2.9)
  # stairs lead to each other
  src={m:re.findall(r'warp_event\s+(\d+),\s*(\d+), (\w+), (\d+)',Grid(m).m.src) for m in (CI,GC,*G)}
  bad=[(m,i,w_) for m in G for i,w_ in enumerate(src[m],1) if (src[w_[2]][int(w_[3])-1][2],int(src[w_[2]][int(w_[3])-1][3]))!=(m,i)]; check('every stair leads back to itself',not bad,bad)
  ch={CI:CAVE,GC:STAIRS}; check('the cave and the stairs are where the warps are',all(cell(m,*map(int,next(w_ for w_ in src[m] if w_[2] in G)[:2]),ch[m]) in (0x7b,0x72) for m in ch))
  check('and are closed before',W.PERM[cell(CI,8,5)]!='LAND' and cell(GC,9,2)==0)
  # the cell of the prisoners
  g=Grid(LAB2); r=g.flood(g.warps[0]); check('the prisoners are locked in until Dr. Voss is beaten',(17,12) not in r and (17,12) in Grid(LAB2,CELL).flood(g.warps[0]))
  # the switches: every state, every room
  sw={S1:((2,7),(3,7)),S2:((16,3),(17,3))}; up,down=Grid(H1).warps; lost=[]; states={}
  for a in (0,1):
    for b in (0,1):
      g=Grid(H1,doors(a,b))
      for start in {(x,y) for y in range(g.m.h) for x in range(g.m.w) if g.free(x,y)}:
        r=g.flood(start); states[a,b,start]=r
  def solve(start,goal):   # can this state reach the goal, pressing switches?
    seen={start}; q=deque([start])
    while q:
      a,b,pos=q.popleft(); r=states[a,b,pos]
      if goal in r: return True
      for c in sw[S1]:
        if c in r and (1-a,b,c) not in seen: seen.add((1-a,b,c)); q.append((1-a,b,c))
      for c in sw[S2]:
        if c in r and (a,1-b,c) not in seen: seen.add((a,1-b,c)); q.append((a,1-b,c))
    return False
  check('from the entrance, the way down needs both switches',down not in states[0,0,up] and down not in states[1,0,up] and down not in states[0,1,up] and down in states[1,1,up])
  check('from the entrance, it can be solved',solve((0,0,up),down))
  # every place that can really be reached, in every state
  seen={(0,0,up),(1,1,down)}; q=deque(seen)
  while q:
    a,b,pos=q.popleft(); r=states[a,b,pos]
    for k,t in (((1-a,b),sw[S1]),((a,1-b),sw[S2])):
      for c in t:
        if c in r and (*k,c) not in seen: seen.add((*k,c)); q.append((*k,c))
  places={(a,b,c) for a,b,pos in seen for c in states[a,b,pos]}; bad=[x for x in places if not solve(x,up)]; check('from anywhere, in every state, there is a way out',not bad,(len(places),bad[:4]))
elif PART=='LAB':
  p=start(255,SOLVED); team(p,True); a=say(p,CI,'CinnabarIslandGreen'); b=say(p,CI,'CinnabarIslandGreen'); check('Green shows the cave','something alive' in a and 'the door' in b and 'alive' not in b,(a[-80:],b[-60:]))
  t,f=walk(p,CI,(8,5),CAVE); check('into the cave',here(p)==MAPS[LAB1],(here(p),rd(p,'wXCoord'),rd(p,'wYCoord'))); shot(p,'lab1')
  t,f=walk(p,LAB1,(17,10)); check('the one by the stairs always stops the player',here(p)==MAPS[LAB2] and flag(p,'EVENT_BEAT_ROCKET_GRUNTF_7') and len(f)>=1,(len(f),t[:60]))
  check('the door of the cell is closed',not Grid(LAB2).free(16,10)); t,f=walk(p,LAB2,(15,9)); press(p,'right'); press(p,'a',wait=4); t2,f2,l=play(p); check('Dr. Voss: six Pokemon, and the door opens',flag(p,'EVENT_BEAT_DR_VOSS') and len(f2[0])==6 and max(v for _,v in f2[0])==86 and 'opened' in t2,(f2,t2[-100:]))
  walk(p,LAB2,(17,12),CELL); press(p,'down'); press(p,'a',wait=4); t,f,l=play(p); check('Dr. Hale: rescued, and everybody is gone','She always knows' in t and 'behind a poster' in t and flag(p,'EVENT_RESCUED_DR_HALE') and SPRITE['SCIENTIST'] not in sprites(p) and SPRITE['ROCKET'] not in sprites(p) and free(p),t[-160:])
  x=[say(p,LAB2,'CinnabarLabB2F'+s) if 0 else '' for s in ()]; walk(p,LAB2,(3,2),CELL); check('back up',here(p)==MAPS[LAB1]); walk(p,LAB1,(3,2)); check('and out of the cave',here(p)==MAPS[CI] and free(p),(rd(p,'wXCoord'),rd(p,'wYCoord')))
  a=say(p,CI,'CinnabarIslandGreen'); check('Green points to the Game Corner','GAME CORNER' in a,a[-100:])
  a=say(p,'LAVENDER_SPEECH_HOUSE','LavenderSpeechHousePokefanFScript'); b=say(p,'LAVENDER_SPEECH_HOUSE','LavenderSpeechHousePokefanFScript'); c=say(p,'LAVENDER_SPEECH_HOUSE','LavenderSpeechHouseDrHaleScript'); check('Lavender Town: he is home, and a PP Up, once','called me by' in a and flag(p,'EVENT_GOT_REWARD_FROM_DR_HALE') and count_item(p,'PP_UP')==1 and 'for two again' in b and 'called me' not in b and 'Really home' in c,(a[-80:],b[-60:],c[-60:],count_item(p,'PP_UP'))); p.stop(save=False)
elif PART=='BASE':
  p=start(255,RESCUED); team(p,True); warp(p,GC,9,1); press(p,'up'); press(p,'a',wait=4)
  for _ in range(80):
    if 'YES' in screen_text(p): break
    p.button('a',3); p.tick(8)
  p.tick(20); p.button('a',3); p.tick(120); t=play(p)[0]; check('the switch behind the poster opens the stairs',flag(p,'EVENT_OPENED_CELADON_HIDEOUT') and 'Stairs' in t,t)
  walk(p,GC,(9,2),STAIRS); check('down the stairs',here(p)==MAPS[H1],here(p))
  def press_switch(cell_,face,ev,a,b):
    t,f=walk(p,H1,cell_,doors(a,b)); press(p,face); press(p,'a',wait=4)
    for _ in range(80):
      if 'YES' in screen_text(p): break
      p.button('a',3); p.tick(8)
    p.tick(20); p.button('a',3); p.tick(150); t2=play(p)[0]; return flag(p,ev),t2,f
  fights=[]; on,t,f=press_switch((16,3),'up',S2,0,0); fights+=f; check('switch 2, in the east room','door moved' in t and on,t)
  on,t,f=press_switch((3,7),'up',S1,0,1); fights+=f; check('switch 1, by the stairs','door moved' in t and on,t)
  # the doors on the screen are those of the test
  dg=Grid(H1,doors(1,1)); t,f=walk(p,H1,(17,10),doors(1,1)); fights+=f; check('both on: the way down, and the one before the last door always stops the player',here(p)==MAPS[H2] and flag(p,'EVENT_BEAT_ROCKET_GRUNTM_36'),(here(p),len(fights)))
  t,f=walk(p,H2,(3,10)); check('the executive stops the player on the only way',here(p)==MAPS[H3] and flag(p,'EVENT_BEAT_HIDEOUT_EXECUTIVEF') and 'because he asked' in t.replace('Because','because') and len(f)==2,(here(p),len(f),t[-120:]))
  walk(p,H3,(7,6)); press(p,'up'); press(p,'a',wait=4); t,f,l=play(p,snap='always'); check('the last executive, and the voice',f and len(f[0])==6 and max(v for _,v in f[0])==89 and all(s in t for s in ('Stand up','GIOVANNI','always a child','burn','He back' if 0 else 'BLUE has to')) and flag(p,'EVENT_CLEARED_CELADON_HIDEOUT'),(f,t[-300:]))
  check('Green and he are gone, and the player can walk',not [s for s in sprites(p) if s!=SPRITE['POKE_BALL']] and free(p),sprites(p))
  walk(p,H3,(3,10)); walk(p,H2,(17,2)); check('back on the first floor',here(p)==MAPS[H1]); t,f=walk(p,H1,(3,2),doors(0,0,True)); check('everything is open and empty on the way out',here(p)==MAPS[GC] and not f,here(p)); p.stop(save=False)
elif PART=='LOSE':
  p=start(255,SOLVED); team(p,False); t,f,l=go(p,LAB2,15,9,'right'); check('lost to Dr. Voss: the cell stays closed',l and not flag(p,'EVENT_BEAT_DR_VOSS')); team(p,True); go(p,LAB2,15,9,'right'); check('and won later',flag(p,'EVENT_BEAT_DR_VOSS')); warp(p,LAB2,16,8); walk(p,LAB2,(17,12),CELL); check('the cell is still open after leaving the map',(rd(p,'wXCoord'),rd(p,'wYCoord'))==(17,12)); p.stop(save=False)
  p=start(255,RESCUED+('EVENT_OPENED_CELADON_HIDEOUT',S1,S2,'EVENT_BEAT_ROCKET_GRUNTF_9')); team(p,False); warp(p,H2,8,12); press(p,'left',hold=16,wait=20); t,f,l=play(p); check('lost to the executive of the second floor',l and not flag(p,'EVENT_BEAT_HIDEOUT_EXECUTIVEF'),t[-80:])
  warp(p,GC,9,3); check('back in the Game Corner, the switches are off',not flag(p,S1) and not flag(p,S2))
  team(p,True); warp(p,H2,8,13); press(p,'left',hold=16,wait=20); t,f,l=play(p); check('won later, from the other step',flag(p,'EVENT_BEAT_HIDEOUT_EXECUTIVEF') and not l and free(p),t[-80:])
  team(p,False); t,f,l=go(p,H3,7,6,'up'); check('lost to the last executive: no voice yet',l and not flag(p,'EVENT_CLEARED_CELADON_HIDEOUT') and 'always a' not in t); team(p,True); t,f,l=go(p,H3,7,6,'up'); check('and won later',flag(p,'EVENT_CLEARED_CELADON_HIDEOUT') and 'always a' in t); p.stop(save=False)
elif PART=='EXITS':
  from saves import emu,open_rom,do_save,boot_continue
  BEATEN=tuple(e for e in EV if e.startswith('EVENT_BEAT_ROCKET_GRUNT'))+('EVENT_BEAT_SCIENTIST_HUGO','EVENT_OPENED_CELADON_HIDEOUT')
  for m,x,y,out in ((LAB1,4,4,CI),(LAB2,3,4,CI),(H1,5,4,'CELADON_CITY'),(H2,17,5,'CELADON_CITY'),(H3,4,12,'CELADON_CITY')):
    rom=emu(ROMPATH,m); p=open_rom(rom); p.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(p); strong(p); w(p,'wRepelEffect',250)
    for e in RESCUED+BEATEN: setevent(p,e)
    # enter as the player does, so that the game knows the way out
    if out==CI: warp(p,CI,8,7); walk(p,CI,(8,5),CAVE)
    else: warp(p,'CELADON_CITY',18,30); d=Grid('CELADON_CITY'); door=next((int(a),int(b)) for a,b,t in re.findall(r'warp_event\s+(\d+),\s*(\d+), (\w+)',d.m.src) if t==GC); warp(p,'CELADON_CITY',door[0],door[1]+1); press(p,'up',hold=20,wait=200); warp(p,GC,9,3); walk(p,GC,(9,2),STAIRS)
    first=here(p); g=rd(p,'wDigMapGroup'),rd(p,'wDigMapNumber'); w(p,'wMapGroup',MAPS[m][0]); warp(p,m,x,y); do_save(p); p.stop(save=True)
    p=open_rom(rom); boot_continue(p); ok=here(p)==MAPS[m] and free(p); set_items(p,[('ESCAPE_ROPE',2)]); open_pack(p); press(p,'a',wait=30); press(p,'a',wait=60)
    for _ in range(60):
      press(p,'a',wait=20)
      if here(p)==MAPS[out]: break
    p.tick(300); check(f'{m}: saved and loaded there, and an Escape Rope leads out',ok and first in (MAPS[LAB1],MAPS[H1]) and here(p)==MAPS[out] and free(p),(ok,first,g,here(p),MAPS[out])); p.stop(save=False)
else:
  p=start(255); warp(p,CI,8,7); check('before: no Green and no cave',SPRITE['GREEN'] not in sprites(p)); press(p,'up',hold=20,wait=20); press(p,'up',hold=20,wait=60); check('the cliff is closed',here(p)==MAPS[CI] and rd(p,'wYCoord')==6,(rd(p,'wXCoord'),rd(p,'wYCoord')))
  def poster(p): warp(p,GC,9,1); press(p,'up'); press(p,'a',wait=4); return play(p)[0]
  a=poster(p); check('the poster hides nothing','nothing' in a and 'switch' not in a,a)
  for e in RESCUED: setevent(p,e)
  a=poster(p); check('after the rescue: the switch, not pressed','switch' in a and not flag(p,'EVENT_OPENED_CELADON_HIDEOUT'),a)
  setevent(p,'EVENT_OPENED_CELADON_HIDEOUT'); a=poster(p); check('pressed before: stuck','stuck' in a,a); warp(p,CI,8,7); check('Green has left Cinnabar Island',SPRITE['GREEN'] not in sprites(p))
  setevent(p,'EVENT_CLEARED_CELADON_HIDEOUT'); setevent(p,'EVENT_BEAT_HIDEOUT_EXECUTIVEF')
  for m,x,y in ((LAB1,5,5),(LAB2,8,5),(H1,5,5),(H1,12,4),(H2,9,5),(H2,5,13),(H3,7,7)):
    warp(p,m,x,y); check(f'{m}: empty at {x},{y}',not [s for s in sprites(p) if s!=SPRITE['POKE_BALL']],sprites(p))
  a=say(p,H1,'x') if 0 else ''; warp(p,H1,3,7); press(p,'up'); press(p,'a',wait=4); a=play(p)[0]; check('the switches do nothing anymore','move anymore' in a,a); p.stop(save=False)
