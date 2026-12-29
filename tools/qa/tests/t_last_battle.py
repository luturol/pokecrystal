# Phase 2.12: the rival's last battle, with all 16 badges, at the Indigo Plateau.
# Usage: t_last_battle.py <harness> DATA|PLACES1|PLACES2|WAY|STARTERS|DAYS|STORIES1|STORIES2|TEDDIURSA|SAVE
# DATA:      his six teams: items, legal moves, the strongest of the game
# PLACES1/2: where he is with 15 and 16 badges on each day, and in Dragon's Den
# WAY:       the way to the Elite Four; his words in Dragon's Den
# STARTERS:  every starter, with and without Mt. Moon
# DAYS:      won, lost, refused, once a day, the two teams, another day
# STORIES1/2:  what he says with every history, and what he does not give away
# TEDDIURSA: the Pokemon he abandoned, before and after the battle
# SAVE:      a battery save of the previous release with 16 badges
import sys;sys.path.insert(0,sys.argv[1])
from bench import *
import regions as G
from saves import emu,open_rom,do_save,boot_continue
import shutil
PLATEAU='INDIGO_PLATEAU_POKECENTER_1F'; MET='EVENT_MET_RIVAL_IN_LAST_BATTLE'; LOST='EVENT_LOST_TO_RIVAL_IN_LAST_BATTLE'; BEAT='EVENT_BEAT_RIVAL_IN_LAST_BATTLE'; UMB='EVENT_RIVAL_BRINGS_UMBREON'; WEEKLY='EVENT_BEAT_RIVAL_AT_INDIGO_PLATEAU'; MOON='EVENT_BEAT_RIVAL_IN_MT_MOON'
HIDDEN='EVENT_INDIGO_PLATEAU_POKECENTER_RIVAL'; DEN='EVENT_RIVAL_DRAGONS_DEN'
SUN,MON_,TUE,WED,THU,FRI,SAT=range(7); STARTERS=('CHIKORITA','CYNDAQUIL','TOTODILE'); FOE=dict(CHIKORITA='CYNDAQUIL',CYNDAQUIL='TOTODILE',TOTODILE='CHIKORITA')
def r1(p,s): a=SYM[s]; return p.memory[1,a] if 0xd000<=a<0xe000 else p.memory[a]
def r1_(p,a): return p.memory[1,a] if a>=0xd000 else p.memory[a]
def heal(p):
  for o in range(34,48,2): p.memory[SYM['wPartyMon1']+o]=3; p.memory[SYM['wPartyMon1']+o+1]=0xe7
def tomorrow(p): w(p,'wDailyFlags2',0); heal(p)
def team(starter,n): return [(a,b) for a,b,_,_ in G.current()[G.key(('RIVAL2',f'RIVAL2_{n}_{starter}'))][1]]
def badges(p,n): w(p,'wJohtoBadges',(1<<min(n,8))-1); w(p,'wKantoBadges',(1<<max(0,n-8))-1)
def day(p,d):
  w(p,'wStartDay',(r(p,'wStartDay')+d-r(p,'wCurDay'))%7); p.tick(120)
  if r(p,'wCurDay')%7!=d: raise SystemExit(f'could not set the day: {r(p,"wCurDay")}')
def start(n=16,d=WED,starter='CYNDAQUIL',moon=True,win=True,events=()):
  p=base(hour=12); badges(p,n); day(p,d); set_team(p,[('FERALIGATR',100 if win else 3)]); m=p.memory
  if win:
    for o in range(34,48,2): m[SYM['wPartyMon1']+o]=3; m[SYM['wPartyMon1']+o+1]=0xe7
  for s in STARTERS: setevent(p,f'EVENT_GOT_{s}_FROM_ELM',s==starter)
  setevent(p,'EVENT_BEAT_ELITE_FOUR'); setevent(p,HIDDEN); setevent(p,DEN); setevent(p,MOON,moon); w(p,'wRepelEffect',250)
  for e in events: setevent(p,e)
  for i,c in enumerate([0x92,0x88,0x8b,0x95,0x84,0x91,0x50]): p.memory[SYM['wRivalName']+i]=c
  return p
def there(p,idx,x,y):
  """Is the map's idx-th person drawn on x, y?"""
  st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st; g=lambda a: p.memory[1,a] if a>=0xd000 else p.memory[a]
  return any(g(st+ln*k) and g(st+ln*k+1)==idx and (g(st+ln*k+16)-4,g(st+ln*k+17)-4)==(x,y) for k in range(12))
def silver(p): warp(p,PLATEAU,15,11); return there(p,4,15,9)
def talk(p,answer='yes',maxi=2500):
  """Talk to him from below. Returns the words before the battle, his team, and the words after."""
  silver(p); press(p,'up',hold=16); press(p,'a',wait=30); a=[]; b=[]; foes=None; idle=0
  for _ in range(maxi):
    t=' '.join(screen_text(p).split()); here=(r1(p,'wMapGroup'),r1(p,'wMapNumber'))==MAPS[PLATEAU]
    if r1(p,'wBattleMode'):
      if 'FIGHT' in t:
        if not foes: foes=[(p.memory[1,SYM['wOTPartyMon1']+48*k+31],MON.get(p.memory[1,SYM['wOTPartyMon1']+48*k])) for k in range(r1(p,'wOTPartyCount'))]
        if foes and r1(p,'wBattleMonLevel')==100: p.memory[SYM['wBattleMonMoves']]=MV['SURF']; p.memory[SYM['wBattleMonPP']]=15
        w(p,'wCurMoveNum',0); press(p,'a',wait=20)
    if re.search('[A-Za-z]{2}',t):
      l=b if foes else a
      if not l or l[-1]!=t: l.append(t)
    idle=idle+1 if not r1(p,'wScriptMode') and not r1(p,'wBattleMode') else 0
    if idle>=6: break
    if 'YES' in t and answer=='no': press(p,'down',wait=10); answer=None
    press(p,'a',wait=20) if not idle else p.tick(20)   # A would talk to him again
  return ' '.join(a),foes,' '.join(b)
MODE=sys.argv[2]
if MODE=='DATA':
  cur=G.current(); ts={(n,s):cur[G.key(('RIVAL2',f'RIVAL2_{n}_{s}'))][1] for n in (6,7) for s in STARTERS}
  bad={k:x for k in ts for x in [G.problems(('RIVAL2',f'RIVAL2_{k[0]}_{k[1]}'))] if x}
  check('the teams follow the rules of the overhaul',not bad,bad)
  check('six Pokemon, each with an item and four moves',all(len(t)==6 and all(it and it!='NO_ITEM' and len(mv)==4 for _,_,it,mv in t) for t in ts.values()))
  check('the teams differ only in the starter, and in Magneton or Umbreon',len({str(t[:2]+t[3:5]) for t in ts.values()})==1 and all([ts[n,s][5][1] for s in STARTERS]==['MEGANIUM','TYPHLOSION','FERALIGATR'] for n in (6,7)) and [ts[n,'TOTODILE'][2][1] for n in (6,7)]==['MAGNETON','UMBREON'])
  check('the two teams are as strong',len({str([l for l,*_ in t]) for t in ts.values()})==1)
  a={n:J.ace(t) for n,t in dict(silver=('RIVAL2','RIVAL2_6_CHIKORITA'),other=('RIVAL2','RIVAL2_7_CHIKORITA'),giovanni=('GIOVANNI','GIOVANNI1'),lance=('CHAMPION','LANCE2'),red=('RED','RED1')).items()}
  check('his ace is 97, the highest of the game',a['silver']==a['other']==97>max(v for k,v in a.items() if k not in ('silver','other')) and 97==max(l for t in cur.values() for l,*_ in t[1]),a)
  same=[(r_,n) for n in (1,2,3) for r_ in STARTERS if cur[G.key(('RIVAL2',f'RIVAL2_{n}_{r_}'))][1][-1][0]!={1:73,2:86,3:86}[n]]
  check('his earlier teams did not change',not same,same)
if MODE in ('PLACES1','PLACES2'):
  for d in (range(4) if MODE=='PLACES1' else range(4,7)):
    p=start(15,d); check(f'15 badges, day {d}: he is not waiting',not silver(p)); badges(p,16); check(f'16 badges, day {d}: he is waiting',silver(p) and not getevent(p,HIDDEN))
    warp(p,'DRAGONS_DEN_B1F',20,20); check(f"16 badges, day {d}, not beaten: not in Dragon's Den too",getevent(p,DEN))
    setevent(p,BEAT); den=d in (TUE,THU); a=silver(p); warp(p,'DRAGONS_DEN_B1F',20,20); b=not getevent(p,DEN)
    check(f"beaten, day {d}: he is in {chr(39)+'Dragon Den' if den else 'the Plateau'} only",(a,b)==(not den,den),(a,b))
    p.stop(save=False)
if MODE=='WAY':
  p=start(16,WED,moon=False); check('16 badges are enough, without the battle in Mt. Moon',silver(p)); shot(p,'waiting'); p.stop(save=False)
  p=start(15,TUE); warp(p,'DRAGONS_DEN_B1F',20,20); check("15 badges: Dragon's Den as before",not getevent(p,DEN)); p.stop(save=False)
  # his words in Dragon's Den: he walks around, so wait until he comes next to the player
  st=SYM['wObject1Struct']; ln=SYM['wObject2Struct']-st; KEY={(0,-1):'up',(0,1):'down',(1,0):'right',(-1,0):'left'}
  for beat,has,no in ((False,'ready to beat you','nap'),(True,'nap','ready to beat you')):
    p=start(16 if beat else 15,THU,events=(BEAT,) if beat else ()); warp(p,'DRAGONS_DEN_B1F',20,22); said=''
    for _ in range(600):
      k=[KEY[d] for o in (st+ln*i for i in range(12)) if r1_(p,o) and r1_(p,o+1)==3 for d in [(r1_(p,o+16)-4-r1(p,'wXCoord'),r1_(p,o+17)-4-r1(p,'wYCoord'))] if d in KEY]
      if not k: p.tick(8); continue
      press(p,k[0],hold=2,wait=2); press(p,'a',wait=20)
      if r1(p,'wScriptMode'): break
    for _ in range(60):
      if not r1(p,'wScriptMode'): break
      said+=' '.join(screen_text(p).split())+' '; press(p,'a',wait=20)
    check(f"Dragon's Den, {'beaten' if beat else 'before'}: his words",has in said and no not in said,said[-200:]); p.stop(save=False)
  # the way to the Elite Four
  for n in (15,16):
    for x in (16,17):
      p=start(n,WED); warp(p,PLATEAU,x,6); press(p,'up',2,hold=16,wait=12); amb=False
      for _ in range(80):
        if r1(p,'wBattleMode'): amb=True; break
        press(p,'a',wait=20)
      p.tick(200); foes=[(p.memory[1,SYM['wOTPartyMon1']+48*k+31],MON.get(p.memory[1,SYM['wOTPartyMon1']+48*k])) for k in range(6)] if amb else None
      check(f'{n} badges, Wednesday, column {x}: '+('he stops the player as before' if n==15 else 'nobody stops the player'),amb==(n==15) and (not amb or foes==team('TOTODILE',2)),foes); p.stop(save=False)
  p=start(16,WED); warp(p,PLATEAU,14,9); 
  for k in ('down','right','right','right','up','up','up'): press(p,k,2 if k=='down' else 1,hold=16,wait=12)
  for _ in range(4): press(p,'up',hold=16,wait=12)
  check('the player can walk around him to the corridor',r1(p,'wYCoord')<9 and r1(p,'wXCoord')>=16,(r1(p,'wXCoord'),r1(p,'wYCoord'))); p.stop(save=False)
if MODE=='STARTERS':
  for s in STARTERS:
    moon=s!='TOTODILE'; p=start(16,WED,s,moon=moon); a,f,b=talk(p)
    check(f'{s}: he asks for a battle',all(x in a for x in ('Sixteen','jumping','Battle us','hold back')) and ('CLEFAIRY' in a)==(not moon),a[-250:]); check(f'{s}: his team, the one with Magneton first',f==team(FOE[s],6),f)
    check(f'{s}: beaten, the end of his story',all(x in b for x in ('nothing left','angry','Huh','snoring','bring lunch')) and getevent(p,BEAT) and not getevent(p,MET) and not getevent(p,LOST),b[-300:])
    check(f'{s}: he stays, and the player can walk',there(p,4,15,9) and not r1(p,'wScriptMode'))
    warp(p,'MOUNT_MOON',4,3); p.tick(120); check(f'{s}: nothing waits in Mt. Moon afterwards',not r1(p,'wScriptMode') and getevent(p,MOON) and getevent(p,'EVENT_MT_MOON_RIVAL'))
    for m,e,x,y in (('PEWTER_POKECENTER_1F','EVENT_RIVAL_PEWTER_POKECENTER',5,5),('CELADON_POKECENTER_1F','EVENT_RIVAL_CELADON_POKECENTER',5,5),('UNDERGROUND_PATH','EVENT_RIVAL_UNDERGROUND_PATH',3,20),('FIGHTING_DOJO','EVENT_RIVAL_FIGHTING_DOJO',4,8)):
      warp(p,m,x,y); check(f'{s}: what Mt. Moon opens is open: {m}',not getevent(p,e))
    p.stop(save=False)
if MODE=='DAYS':
  p=start(16,WED); talk(p); a,f,_=talk(p); check('once a day',not f and 'asleep' in a,a[-200:])
  day(p,FRI); tomorrow(p); a,f,b=talk(p); check('another day: another greeting, and Umbreon',f==team('TOTODILE',7) and 'early for' in a and 'Sixteen' not in a,(a,f)); check('and other words after it','more turn' in b and 'angry' not in b and not getevent(p,UMB),b[-160:])
  day(p,SAT); tomorrow(p); a,f,b=talk(p); check('the third day: Magneton again',f==team('TOTODILE',6) and 'warming' in a and getevent(p,UMB),(a,f))
  day(p,TUE); warp(p,'DRAGONS_DEN_B1F',20,20); check("and on Tuesday he trains in Dragon's Den",not getevent(p,DEN)); p.stop(save=False)
  p=start(16,SUN); a,f,_=talk(p,'no'); check('refused: no battle, and he waits',not f and 'going anywhere' in a and not getevent(p,MET),a[-120:])
  a,f,_=talk(p); check('and he can be asked again at once',f==team('TOTODILE',6)); p.stop(save=False)
  p=start(16,WED,win=False); a,f,b=talk(p); check('lost: he is glad for his team, and it is not a win',f and 'talking to' in b and getevent(p,MET) and getevent(p,'EVENT_LOST_TO_RIVAL') and not getevent(p,BEAT),b[-300:])
  a,_,_=talk(p,'no'); check('after a loss he has other words, the same day','ten minutes' in a and 'Sixteen' not in a,a[-200:])
  own_mon(p,0,'FERALIGATR',100); heal(p); a,f,b=talk(p); check('the same team waits; beaten, he keeps his win and his story ends',f==team('TOTODILE',6) and 'I still won one' in b and 'bring lunch' in b and getevent(p,BEAT) and not getevent(p,LOST),(f,b[-300:]))
  day(p,FRI); tomorrow(p); a,f,b=talk(p); check('the next day the loss is not repeated',f and 'still won' not in b and 'ten minutes' not in a,b[-200:]); p.stop(save=False)
if MODE in ('STORIES1','STORIES2'):
  GIO,COPY='EVENT_BEAT_GIOVANNI','EVENT_FREED_THE_COPIES'
  SECRET=('father','GIOVANNI','list','window','CHARIZARD','stripes','PROF')
  for name,moon,ev in (('nothing done',False,()),('Mt. Moon',True,()),('the weekly battle',True,(WEEKLY,)),('Giovanni',True,(GIO,)),('Giovanni, but not Mt. Moon',False,(GIO,)),('everything',True,(WEEKLY,GIO,COPY)))[MODE=='STORIES2'::2]:
    p=start(16,WED,moon=moon,events=ev); a,f,b=talk(p); g=GIO in ev
    check(f'{name}: the greeting',f and ('CLEFAIRY' in a)==(not moon) and ('You and me' in a)==(g and moon) and ('was a GOLBAT' in a)==(WEEKLY not in ev),a)
    check(f'{name}: the end',('list' in b)==g and ('window' in b)==(not g) and 'bring lunch' in b and 'stripes' not in b,b[-400:])
    if not g: check(f'{name}: nothing is given away',not [x for x in SECRET if x in a+b and x!='window'],[x for x in SECRET if x in a+b])
    tomorrow(p); a,f,b=talk(p); check(f'{name}: the copies only when they are free',f and ('stripes' in b)==(COPY in ev),b[-200:]); p.stop(save=False)
if MODE=='TEDDIURSA':
  GOT,ADM='EVENT_GOT_RIVALS_TEDDIURSA','EVENT_RIVAL_ADMITTED_HE_WAS_WRONG'
  def with_it(p,sp,ko=False):
    own_mon(p,1,sp,60); w(p,'wPartyCount',2); b=SYM['wPartyMon1']+48; p.memory[b+6],p.memory[b+7]=2002>>8,2002&255
    for i,c in enumerate([0x92,0x88,0x8b,0x95,0x84,0x91,0x50]): p.memory[SYM['wPartyMonOTs']+11+i]=c
  p=start(16,WED,events=(GOT,)); a,f,b=talk(p); check('left at home: he asks where it is',f and 'Where' in a and 'wrong' not in b,a[-200:]); p.stop(save=False)
  p=start(16,WED,events=(GOT,)); with_it(p,'URSARING'); a,f,b=talk(p); check('it is there and did not fight: he recognizes it, and asks for it next time',f and 'URSARING' in a and 'next time' in b and not getevent(p,ADM),(a[-200:],b[-200:])); p.stop(save=False)
  p=start(16,WED,events=(GOT,)); set_team(p,[('URSARING',100)]); with_it(p,'PIDGEY'); w(p,'wPartyCount',1); heal(p); b_=SYM['wPartyMon1']; p.memory[b_+6],p.memory[b_+7]=2002>>8,2002&255
  for i,c in enumerate([0x92,0x88,0x8b,0x95,0x84,0x91,0x50]): p.memory[SYM['wPartyMonOTs']+i]=c
  p.memory[SYM['wPartySpecies']+1]=0xff; a,f,b=talk(p); check('it beats him: he says that he was wrong, after the end of his story',f and 'bring lunch' in b and 'was wrong' in b and b.index('bring lunch')<b.index('was wrong') and getevent(p,ADM) and getevent(p,BEAT) and not r1(p,'wScriptMode'),b[-300:])
  check('the player can walk',there(p,4,15,9)); tomorrow(p); a,f,b=talk(p); check('and it is not said twice',f and 'was wrong' not in b,b[-200:]); p.stop(save=False)
if MODE=='SAVE':
  BASE=os.environ.get('QA_BASE_ROM'); BS=os.environ.get('QA_BASE_STATE')
  if not BASE: print('SKIP no baseline ROM'); sys.exit(0)
  old=emu(BASE,'last_old'); p=open_rom(old); p.load_state(open(BS,'rb')); give_test_mon(p); badges(p,16); w(p,'wRepelEffect',250)
  for e in ('EVENT_BEAT_ELITE_FOUR',HIDDEN,DEN,MOON,'EVENT_GOT_CYNDAQUIL_FROM_ELM'): setevent(p,e)
  FLAGS=slice(SYM['wEventFlags'],SYM['wEventFlags']+256)
  warp(p,PLATEAU,15,11); do_save(p); before=(party(p),[p.memory[1,a] for a in range(FLAGS.start,FLAGS.stop)],r(p,'wJohtoBadges'),r(p,'wKantoBadges')); p.stop(save=True)
  new=emu(ROMPATH,'last_new'); shutil.copy(old+'.ram',new+'.ram'); shutil.copy(old+'.rtc',new+'.rtc') if os.path.exists(old+'.rtc') else None
  p=open_rom(new); boot_continue(p); now=(party(p),[p.memory[1,a] for a in range(FLAGS.start,FLAGS.stop)],r(p,'wJohtoBadges'),r(p,'wKantoBadges'))
  check('a save of the previous release with 16 badges loads as it was',now==before,now[0])
  check('the new flags start cleared',not getevent(p,MET) and not getevent(p,BEAT))
  check('he is there as soon as the player comes back in',silver(p))
  do_save(p); p.stop(save=True); p=open_rom(new); boot_continue(p); check('saved again and loaded: still there',there(p,4,15,9) and party(p)==before[0])
  press(p,'up',hold=16); press(p,'a',wait=60); t=''
  for _ in range(6): t+=' '.join(screen_text(p).split())+' '; press(p,'a',wait=30)
  check('and he talks right after loading','Sixteen' in t,t[:200]); p.stop(save=False)
