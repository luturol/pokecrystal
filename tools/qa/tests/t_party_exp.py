# Phases 1.9.1-1.9.2: party-wide experience, the Party EXP option and the
# redesigned Exp. Share.
# Real battles in the emulator; after each one the experience of every party
# slot is compared with values computed here, independently, from the
# Generation II rules (base exp / participants * level / 7, then x1.5 for a
# traded Pokemon, a trainer battle and a Lucky Egg, in that order, each
# rounded down) and the party rule (non-participants get the Party EXP option's
# share of the sole-participant amount, 100% with an Exp. Share, rounded down).
import sys,os,re;sys.path.insert(0,sys.argv[1])
from capture_lib import *
sys.path.insert(0,os.path.join(ROOT,'tools','kanto_trainers'))
import rebalance as RB_
OPT={25:2,0:1,50:0,100:4,60:5}   # Phase 1.11.13: 0 = 50%, the default; 3 = 50% as chosen before   # share in percent -> PARTY_EXP_* value of the option byte
CUR={'pct':60}
GROWTH={}; BASEXP={}; STATS={}
for f in os.listdir(f'{ROOT}/data/pokemon/base_stats'):
  t=open(f'{ROOT}/data/pokemon/base_stats/{f}').read(); sp=re.search(r'db (\w+) ; \d+',t).group(1)
  GROWTH[sp]=re.search(r'db (GROWTH_\w+)',t).group(1); BASEXP[sp]=int(re.search(r'db (\d+) ; base exp',t).group(1))
  STATS[sp]=[int(x) for x in re.search(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\n',t).groups()]
def exp_at(sp,n):
  g=GROWTH[sp]
  if g=='GROWTH_FAST': return 4*n**3//5
  if g=='GROWTH_MEDIUM_SLOW': return int(6*n**3/5-15*n**2+100*n-140)
  if g=='GROWTH_SLOW': return 5*n**3//4
  if g=='GROWTH_SLIGHTLY_FAST': return 4*n**3//5  # not used by these species
  return n**3
def boost(e): return (e+(e>>1))&0xffff
def reward(base,L,n,traded,trainer,lucky):
  e=(base//n)*L//7
  if traded: e=boost(e)
  if trainer: e=boost(e)
  if lucky: e=boost(e)
  return e
def gexp(p,s): b=SYM['wPartyMon1']+48*s; return p.memory[b+8]<<16|p.memory[b+9]<<8|p.memory[b+10]
def sexp(p,s): b=SYM['wPartyMon1']+48*s; return [p.memory[b+11+2*k]<<8|p.memory[b+12+2*k] for k in range(5)]
MOVEID={n:i for n,i in RB_.consts('constants/move_constants.asm')}
LUCKY=ITEM['LUCKY_EGG']; SHARE=ITEM['EXP_SHARE']
def setup(p,mons):
  """mons: list of dict(sp, L, item=None, traded=False, hp=None, egg=False); slot 0 is the lead."""
  m=p.memory; give_test_mon(p); strong(p,999)
  for s,d in enumerate(mons):
    if s: own_mon(p,s,d['sp'],d['L'])
    b=SYM['wPartyMon1']+48*s
    m[b]=MONID[d['sp']]; m[b+31]=d['L']; m[b+1]=ITEM[d['item']] if d.get('item') else 0
    e=exp_at(d['sp'],d['L']+1)-1 if d.get('near_next') else exp_at(d['sp'],d['L']); m[b+8]=e>>16; m[b+9]=(e>>8)&255; m[b+10]=e&255
    for k in range(10): m[b+11+k]=0
    if d.get('moves'):
      for k,mv in enumerate(d['moves']+[0]*(4-len(d['moves']))): m[b+2+k]=MOVEID[mv] if mv else 0
    if s:
      for o in range(36,48,2): m[b+o]=0; m[b+o+1]=60
      hp=60 if d.get('hp') is None else d['hp']; m[b+34]=0; m[b+35]=hp
    if d.get('traded'): m[b+6]^=0xff
    m[SYM['wPartySpecies']+s]=0xfd if d.get('egg') else MONID[d['sp']]   # EGG
  if mons[0]['L']!=100:
    b=SYM['wPartyMon1']; m[b+31]=mons[0]['L']; e=exp_at(mons[0]['sp'],mons[0]['L']); m[b+8]=e>>16; m[b+9]=(e>>8)&255; m[b+10]=e&255
  m[SYM['wPartyCount']]=len(mons); m[SYM['wPartySpecies']+len(mons)]=0xff
  w(p,'wPartyExpShareOption',CUR.get('raw',OPT[CUR['pct']]))
  w(p,'wOptions',r(p,'wOptions')|(1<<6)|(1<<7))
SEEN=['']
def finish_battle(p):   # RAM bank 1 by number: animations map another bank
  SEEN[0]=''
  for _ in range(400):
    t=screen_text(p); SEEN[0]+=' '.join(t.split())+' '
    if 'FIGHT' in t and 'RUN' in t: w(p,'wCurMoveNum',0); press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=20); press(p,'a',wait=60)
    else: press(p,'a',wait=30)
    if p.memory[1,SYM['wBattleMode']]==0 and 'FIGHT' not in screen_text(p) and r(p,'wMapStatus')==2:
      for _ in range(10): press(p,'a',wait=30)
      if p.memory[1,SYM['wBattleMode']]==0: return True
  return False
def wild(mons,participants=None,label='',enemy=None):
  p=base(hour=12); setup(p,mons); w(p,'wRepelEffect',0); warp(p,'ROUTE_32',18,16)
  d=['up','down'];k=0
  while k<3000:
    press(p,d[k%2],hold=16,wait=4);k+=1
    if 'FIGHT' in screen_text(p): break
    if r(p,'wBattleMode'):
      for _ in range(30):
        if 'FIGHT' in screen_text(p): break
        press(p,'b',wait=30)
      break
  if enemy:   # replace the wild Pokemon (species, level, base experience), 1 HP left
    w(p,'wEnemyMonSpecies',MONID[enemy[0]]); w(p,'wTempEnemyMonSpecies',MONID[enemy[0]]); w(p,'wEnemyMonLevel',enemy[1]); w(p,'wEnemyMonBaseExp',BASEXP[enemy[0]])
    h=SYM['wEnemyMonHP']; p.memory[h]=0; p.memory[h+1]=1
  sp=MON.get(r(p,'wEnemyMonSpecies')); L=r(p,'wEnemyMonLevel')
  if participants is not None:
    v=0
    for s in participants: v|=1<<s
    w(p,'wBattleParticipantsNotFainted',v)
  e0=[gexp(p,s) for s in range(len(mons))]; s0=[sexp(p,s) for s in range(len(mons))]
  ok=finish_battle(p)
  e1=[gexp(p,s) for s in range(len(mons))]; s1=[sexp(p,s) for s in range(len(mons))]
  return dict(p=p,enemy=(sp,L),ok=ok,gain=[b-a for a,b in zip(e0,e1)],stat=[[b-a for a,b in zip(x,y)] for x,y in zip(s0,s1)],start=e0)
def expected(mons,enemy,participants=(0,),trainer=False):
  sp,L=enemy; base=BASEXP[sp]; out=[0]*len(mons)
  for s in participants:
    d=mons[s]; out[s]=reward(base,L,len(participants),d.get('traded'),trainer,d.get('item')=='LUCKY_EGG')
  for s,d in enumerate(mons):
    if s in participants or d.get('egg') or d.get('hp')==0 or d['L']>=100: continue
    pct=100 if d.get('item')=='EXP_SHARE' else CUR['pct']
    out[s]=reward(base,L,1,d.get('traded'),trainer,d.get('item')=='LUCKY_EGG')*pct//100
  for s,d in enumerate(mons):   # capped at the level 100 experience
    cap=exp_at(d['sp'],100)-(exp_at(d['sp'],d['L']+1)-1 if d.get('near_next') else exp_at(d['sp'],d['L']))
    out[s]=min(out[s],cap) if d['L']<100 else 0
  return out
def run(label,mons,participants=(0,),stat_check=True,enemy=None):
  r_=wild(mons,participants if participants!=(0,) else None,label,enemy)
  want=expected(mons,r_['enemy'],participants)
  ok=r_['ok'] and r_['gain']==want
  if stat_check:   # stat experience only for participants (not passive Pokemon, not Exp. Share holders)
    ok=ok and all((any(x) if s in participants else not any(x)) for s,x in enumerate(r_['stat']) if not mons[s].get('egg'))
  passive=[s for s,v in enumerate(want) if v and s not in participants]
  msg='Your other' in SEEN[0]
  ok=ok and msg==bool(passive)
  check(f'{label} [Party EXP {CUR["pct"]}%]: experience of every slot is exact',ok,f'enemy={r_["enemy"]} got={r_["gain"]} expected={want} stat={[any(x) for x in r_["stat"]]} party message={msg}')
  return r_

LEAD=dict(sp='FERALIGATR',L=40)
run('one Pokemon in the party',[LEAD])
r6=run('six Pokemon: lead + five passive (one traded, one with a Lucky Egg)',
       [LEAD,dict(sp='PIDGEY',L=12),dict(sp='RATTATA',L=20,traded=True),dict(sp='SENTRET',L=15,item='LUCKY_EGG'),
        dict(sp='SPINARAK',L=30),dict(sp='HOOTHOOT',L=25)])
run('fainted Pokemon, Egg and level 100 get nothing',
    [LEAD,dict(sp='PIDGEY',L=12,hp=0),dict(sp='TOGEPI',L=5,egg=True),dict(sp='RATTATA',L=100),dict(sp='SENTRET',L=15)])
run('two participants split, the rest passive',[LEAD,dict(sp='PIDGEY',L=12),dict(sp='RATTATA',L=20),dict(sp='SENTRET',L=15)],participants=(0,1))
PARTY=[LEAD,dict(sp='PIDGEY',L=12,item='EXP_SHARE'),dict(sp='RATTATA',L=20,traded=True),dict(sp='SENTRET',L=15,item='LUCKY_EGG'),
       dict(sp='SPINARAK',L=30,item='EXP_SHARE'),dict(sp='HOOTHOOT',L=25)]
for pct in (0,25,50,60,100):   # every option; two Exp. Share holders always get 100%
  CUR['pct']=pct
  run(f'every option, two Exp. Share holders, traded and Lucky Egg passive Pokemon',PARTY)
CUR['pct']=50; CUR['raw']=3   # 50% as saved before Phase 1.11.13
run('option value 3 (50% chosen before Phase 1.11.13) still gives 50%',PARTY)
del CUR['raw']
CUR['pct']=60
run('participating Exp. Share holder gets only its participant experience',[dict(sp='FERALIGATR',L=40,item='EXP_SHARE'),dict(sp='PIDGEY',L=12)])
run('two participants (one with an Exp. Share) split, holder in the back gets 100%',
    [LEAD,dict(sp='PIDGEY',L=12,item='EXP_SHARE'),dict(sp='RATTATA',L=20,item='EXP_SHARE')],participants=(0,1))
CUR['pct']=0
run('option OFF without holders: nothing shared, no party message',[LEAD,dict(sp='PIDGEY',L=12),dict(sp='RATTATA',L=20)])
run('option OFF, fainted holder and holder Egg get nothing',[LEAD,dict(sp='PIDGEY',L=12,item='EXP_SHARE',hp=0),dict(sp='TOGEPI',L=5,egg=True,item='EXP_SHARE'),dict(sp='RATTATA',L=20,item='EXP_SHARE')])
CUR['pct']=60
# level-ups, move learning and evolution of a passive Pokemon
res=run('passive Pokemon with several level-ups (traded level 2 Clefairy with a Lucky Egg)',
      [LEAD,dict(sp='CLEFAIRY',L=2,traded=True,item='LUCKY_EGG',moves=['POUND','GROWL'])])
p=res['p']; b=SYM['wPartyMon1']+48; lv=p.memory[b+31]; mv=[p.memory[b+2+k] for k in range(4)]
check('passive Pokemon gains two levels at once and learns its level 4 move',lv==4 and MOVEID['ENCORE'] in mv,f'level {lv} moves={mv}')
res=run('passive Pidgey one point from level 18',[LEAD,dict(sp='PIDGEY',L=17,near_next=True)])
check('passive Pidgey reached level 18 and evolved into Pidgeotto after the battle',MON.get(res['p'].memory[SYM['wPartyMon1']+48])=='PIDGEOTTO',f'{MON.get(res["p"].memory[SYM["wPartyMon1"]+48])} level {res["p"].memory[SYM["wPartyMon1"]+48+31]}')
res=run('passive level 99 Pokemon one point from level 100: capped at level 100',[LEAD,dict(sp='RATTATA',L=99,near_next=True)])
check('level 99 Pokemon reached level 100 and its experience stops at the level 100 value',res['p'].memory[SYM['wPartyMon1']+48+31]==100 and gexp(res['p'],1)==exp_at('RATTATA',100),f'level {res["p"].memory[SYM["wPartyMon1"]+48+31]} exp {gexp(res["p"],1)}')
res=run('passive Pokemon with four moves learns a fifth (move replacement)',[LEAD,dict(sp='CLEFAIRY',L=7,near_next=True,moves=['POUND','GROWL','ENCORE','DOUBLESLAP'])])
mv=[res['p'].memory[SYM['wPartyMon1']+48+2+k] for k in range(4)]
check('the replacement prompt was answered and Sing replaced a move',res['p'].memory[SYM['wPartyMon1']+48+31]==8 and MOVEID['SING'] in mv,f'moves={mv}')
run('largest amounts: level 100 Chansey (base 255), traded passive Pokemon with a Lucky Egg',
    [LEAD,dict(sp='RATTATA',L=50,traded=True,item='LUCKY_EGG'),dict(sp='PIDGEY',L=50)],enemy=('CHANSEY',100))
# trainer battle with two opposing Pokemon (Route 6 Pokefan Rex)
p=base(hour=12); mons=[dict(sp='FERALIGATR',L=40),dict(sp='PIDGEY',L=12),dict(sp='RATTATA',L=20,traded=True)]; setup(p,mons)
w(p,'wRepelEffect',250); warp(p,'ROUTE_6',8,12); press(p,'right'); press(p,'a',wait=60)
for _ in range(80):
  if 'FIGHT' in screen_text(p): break
  press(p,'b',wait=40)
foes=[(MON.get(p.memory[SYM['wOTPartyMon1']+48*i]),p.memory[SYM['wOTPartyMon1']+48*i+31]) for i in range(r(p,'wOTPartyCount'))]
e0=[gexp(p,s) for s in range(3)]
ok=finish_battle(p)
gain=[gexp(p,s)-a for s,a in enumerate(e0)]
want=[0,0,0]
for f in foes:
  for s,v in enumerate(expected(mons,f,trainer=True)): want[s]+=v
check('trainer battle against two Pokemon: trainer bonus and a share per opponent',ok and gain==want,f'foes={foes} got={gain} expected={want}')

# ---- Options menu: navigation, display, persistence after saving and restarting
import shutil
from saves import do_save, boot_continue, open_rom
def open_options(p):
  press(p,'start',wait=40)
  for _ in range(10):
    t=screen_text(p).split('\n'); y=next((i for i,l in enumerate(t) if 'OPTION' in l),None)
    if y is not None and p.memory[SYM['wTilemap']+y*20+t[y].index('OPTION')-1]==0xed: break
    press(p,'down',wait=10)
  press(p,'a',wait=90)
import re as _re
_cm={}
for _l in open(f'{ROOT}/constants/charmap.asm'):
  _m=_re.match(r'\s*charmap "(.)",\s*\$([0-9a-f]{2})',_l)
  if _m and int(_m.group(2),16) not in _cm: _cm[int(_m.group(2),16)]=_m.group(1)
def opt_value(p):   # PARTY EXP value text, row 14 from column 13
  return ''.join(_cm.get(p.memory[SYM['wTilemap']+14*20+x],' ') for x in range(13,18)).strip()
p=base(); w(p,'wPartyExpShareOption',0); open_options(p)
t=screen_text(p).split('\n')
check('Options menu shows PARTY EXP at x0.5 by default, all other options in place',
      any('PARTY EXP' in l for l in t) and opt_value(p)=='×0.5' and 'CANCEL' in t[16] and 'TEXT SPEED' in t[1] and 'FRAME' in t[13],
      ' | '.join(l.strip() for l in t[1:17])+' value '+opt_value(p))
for _ in range(7): press(p,'down',wait=10)
cur=[r(p,'wPartyExpShareOption')]
for _ in range(5): press(p,'right',wait=15); cur.append(r(p,'wPartyExpShareOption'))
for _ in range(2): press(p,'left',wait=15); cur.append(r(p,'wPartyExpShareOption'))
# start 50 -> right: 60, 100, OFF, 25, 50 -> left: 25, OFF
check('PARTY EXP cycles OFF, x0.25, x0.5, x0.6, x1 with left and right',cur==[0,5,4,1,2,0,2,1],cur)
w(p,'wPartyExpShareOption',3); press(p,'up',wait=10); press(p,'down',wait=10)   # value saved as 50% before Phase 1.11.13
leg=opt_value(p)
press(p,'right',wait=15)
check('50% chosen in an older save shows x0.5 and steps to x0.6',leg=='×0.5' and r(p,'wPartyExpShareOption')==5,(leg,r(p,'wPartyExpShareOption')))
for _ in range(3): press(p,'down',wait=10)   # TYPE TAGS (Phase 1.10.1), CANCEL, first option
check('cursor moves from PARTY EXP to CANCEL and wraps to TEXT SPEED',r(p,'wJumptableIndex')==0,r(p,'wJumptableIndex'))
rom=f'{OUT}/opt_save.gbc'; shutil.copy(ROMPATH,rom)
for f in (rom+'.ram',rom+'.rtc'):
  if os.path.exists(f): os.remove(f)
q=open_rom(rom); q.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(q)
open_options(q); 
for _ in range(7): press(q,'down',wait=10)
press(q,'left',n=2,wait=15)   # 50 -> 25 -> OFF
press(q,'b',wait=60); q.tick(120)   # close the options; the start menu comes back
for _ in range(5):                  # close the start menu
  if 'SAVE' not in screen_text(q): break
  press(q,'b',wait=60)
q.tick(60)
set_=r(q,'wPartyExpShareOption'); do_save(q); q.stop(save=True)
q=open_rom(rom); boot_continue(q)
check('Party EXP setting survives saving and restarting',set_==1 and r(q,"wPartyExpShareOption")==1,f'set {set_}, after restart {r(q,"wPartyExpShareOption")}')
