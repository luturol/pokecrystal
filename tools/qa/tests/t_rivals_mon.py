# Phase 2.1: the Pokemon that the rival abandoned is recognized wherever it is, and
# what it knocks out in his battles is remembered. No script uses this yet, so the
# routines are called directly.
# Argument: 1 = giving it and finding it (party, PC, Day-Care, battery save),
# 2 = battles against the rival.
import sys;sys.path.insert(0,sys.argv[1])
PART=int(sys.argv[2])
from saves import *
from callharness import visit,BANKSYM
SILVER=[0x92,0x88,0x8b,0x95,0x84,0x91,0x50]; OTHER=[0x86,0x91,0x84,0x84,0x8d,0x50]
OTID=2002; NOWHERE,PARTY,DAYCARE,PC=range(4)
rd=lambda p,s,o=0: p.memory[1,SYM[s]+o] if SYM[s]>=0xd000 else p.memory[SYM[s]+o]
def flag(p,e): i=EV[e]; return bool(rd(p,'wEventFlags',i//8)>>(i%8)&1)
def rival(p,name=SILVER):
  for i,c in enumerate(name): p.memory[SYM['wRivalName']+i]=c
def find(p): return visit(p,'FindRivalsMon'),MON.get(rd(p,'wCurPartySpecies')),rd(p,'wCurPartyMon')
def give(p,sp='TEDDIURSA'): w(p,'wScriptVar',MONID[sp]); w(p,'wCurPartyLevel',14); return visit(p,'GiveRivalsMon')
def deposit(p,slot):
  sp=p.memory[SYM['wPartySpecies']+slot]
  w(p,'wCurPartyMon',slot); w(p,'wCurPartySpecies',sp); w(p,'wPokemonWithdrawDepositParameter',1); visit(p,'SendGetMonIntoFromBox')
  w(p,'wCurPartyMon',slot); w(p,'wCurPartySpecies',sp); w(p,'wPokemonWithdrawDepositParameter',0); visit(p,'RemoveMonFromPartyOrBox')
def withdraw(p,slot):
  a=SYM['sBox']; b=BANKSYM['sBox'][0]; p.memory[0]=0x0a; p.memory[0x4000]=b; sp=p.memory[a+1+slot]; p.memory[0]=0
  w(p,'wCurPartyMon',slot); w(p,'wCurPartySpecies',sp); w(p,'wPokemonWithdrawDepositParameter',0); visit(p,'SendGetMonIntoFromBox')
  w(p,'wCurPartyMon',slot); w(p,'wCurPartySpecies',sp); w(p,'wPokemonWithdrawDepositParameter',1); visit(p,'RemoveMonFromPartyOrBox')
def daycare(p,who,slot):
  w(p,'wCurPartyMon',slot); w(p,'wCurPartySpecies',p.memory[SYM['wPartySpecies']+slot]); visit(p,'DepositMonWithDayCare'+who); w(p,'wDayCare'+who,rd(p,'wDayCare'+who)|1)
def back(p,who): visit(p,'RetrieveMonFromDayCare'+who); w(p,'wDayCare'+who,rd(p,'wDayCare'+who)&~1)

if PART==1:
  rom=emu(ROMPATH,'rm'); p=open_rom(rom); p.load_state(open(f'{OUT}/start.state','rb')); give_test_mon(p); strong(p); rival(p); w(p,'wRepelEffect',250)
  check('nothing is found before the gift',find(p)[0]==NOWHERE)
  own_mon(p,1,'TEDDIURSA',20); check("the player's own Teddiursa is not it",find(p)[0]==NOWHERE,find(p))
  check('it is given',give(p)==1 and party(p)[-1]=='TEDDIURSA',party(p))
  b=SYM['wPartyMon1']+48*2; check('with its trainer ID, name and moves',(p.memory[b+6]<<8|p.memory[b+7])==OTID and [p.memory[SYM['wPartyMonOTs']+22+i] for i in range(7)]==SILVER and p.memory[b+2],[p.memory[b+i] for i in range(8)])
  check('it is found in the party, in its place',find(p)==(PARTY,'TEDDIURSA',2),find(p))
  p.memory[b+7]^=1; check('the same name with another ID is not it',find(p)[0]==NOWHERE); p.memory[b+7]^=1
  rival(p,OTHER); check('the same ID with another name is not it',find(p)[0]==NOWHERE); rival(p)
  rival(p,SILVER[:3]+[0x50]); check('a shorter name is not enough',find(p)[0]==NOWHERE); rival(p)
  while r(p,'wPartyCount')<6: own_mon(p,r(p,'wPartyCount'),'RATTATA',5)
  before=[p.memory[SYM['wPartyCount']+i] for i in range(8+48*6+66*2)]
  check('a full party refuses it and does not change',give(p)==0 and before==[p.memory[SYM['wPartyCount']+i] for i in range(8+48*6+66*2)],party(p))
  # the PC: the open box, then another one, after changing boxes
  deposit(p,2); check('deposited, it is found in the open box',(find(p)[:2],len(party(p)))==((PC,'TEDDIURSA'),5),(find(p),party(p)))
  deposit(p,2); visit(p,'SaveBox'); cur=rd(p,'wCurBox'); w(p,'wCurBox',7); visit(p,'LoadBox')
  check('it is found in a closed box',find(p)[:2]==(PC,'TEDDIURSA'),find(p))
  w(p,'wCurBox',cur); visit(p,'LoadBox'); withdraw(p,0); check('withdrawn, it is found in the party again',find(p)==(PARTY,'TEDDIURSA',4),(find(p),party(p)))
  # the Day-Care: both places, and nothing left behind
  for who in ('Man','Lady'):
    n=find(p)[2]; daycare(p,who,n); check(f'it is found in the Day-Care ({who})',find(p)[:2]==(DAYCARE,'TEDDIURSA'),(find(p),party(p)))
    back(p,who); check(f'and in the party after leaving it ({who})',find(p)[0]==PARTY,(find(p),party(p)))
    n=find(p)[2]; w(p,'wCurPartyMon',n); w(p,'wPokemonWithdrawDepositParameter',0); keep=[p.memory[SYM['wPartyCount']+i] for i in range(8+48*6+66*2)]; visit(p,'RemoveMonFromPartyOrBox')
    check(f'released after that, the old data of the Day-Care does not count ({who})',find(p)[0]==NOWHERE,(find(p),party(p)))
    for i,v in enumerate(keep): p.memory[SYM['wPartyCount']+i]=v
  # a battery save, with it in the PC
  n=find(p)[2]; deposit(p,n); warp(p,'NEW_BARK_TOWN',10,8); do_save(p); p.stop(save=True)
  p=open_rom(rom); boot_continue(p); check('it is found in the PC after saving and loading',find(p)[:2]==(PC,'TEDDIURSA'),find(p)); p.stop(save=False)
else:
  CLASS={c:i for i,c in enumerate(re.findall(r'^\s*trainerclass (\w+)',open(f'{ROOT}/constants/trainer_constants.asm').read(),re.M))}
  MOVE={};k=0
  for l in open(f'{ROOT}/constants/move_constants.asm'):
    m=re.match(r'\s*const (\w+)',l)
    if m: MOVE[m.group(1)]=k; k+=1
  KO,ACE='EVENT_RIVALS_MON_KNOCKED_ONE_OUT','EVENT_RIVALS_MON_BEAT_HIS_ACE'
  def fight(cls,tid,sp,gifted,level=100,move='SURF',exp=None,hp=900,stop=None,second=None):
    """Fight until the end, or until `stop` enemies fainted. Returns the flags after each one."""
    p=base(); rival(p); own_mon(p,0,sp,level); m=p.memory; b=SYM['wPartyMon1']
    for i in range(34,48,2): m[b+i]=hp>>8; m[b+i+1]=hp&255
    if gifted:
      m[b+6]=OTID>>8; m[b+7]=OTID&255
      for i,c in enumerate(SILVER): m[SYM['wPartyMonOTs']+i]=c
    for i in range(4): m[b+2+i]=0; m[b+23+i]=0
    m[b+2]=MOVE[move]; m[b+23]=30
    if exp:
      for i in range(3): m[b+8+i]=exp>>(16-8*i)&255
    if second: own_mon(p,1,second,100); [m.__setitem__(b+48+i,3) for i in range(34,48,2)]
    w(p,'wJohtoBadges',255); w(p,'wOptions',r(p,'wOptions')&~7|1|1<<6)
    seen=[]; last=[]; done=[]
    p.hook_register(*BANKSYM['InitEnemy'],lambda _:(w(p,'wOtherTrainerClass',CLASS[cls]),w(p,'wOtherTrainerID',tid)),None)
    p.hook_register(*BANKSYM['NewEnemyMonStatus'],lambda _:seen.append((rd(p,'wCurOTMon'),flag(p,KO),flag(p,ACE))),None)
    p.hook_register(*BANKSYM['ExitBattle'],lambda _:done.append(rd(p,'wOTPartyCount')),None)
    w(p,'wRepelEffect',250); warp(p,'VIOLET_GYM',5,2); press(p,'up'); press(p,'a',wait=60)
    for _ in range(1500):
      if done or (stop and len(seen)>stop): break
      t=screen_text(p)
      if 'FIGHT' in t and 'RUN' in t: p.memory[1,SYM['wBattleMonPP']]=30; press(p,'up',wait=4); press(p,'left',wait=4); press(p,'a',wait=20); press(p,'a',wait=40)
      else: press(p,'a',wait=20)
    return p,seen,done
  p,seen,done=fight('RIVAL2',1,'FERALIGATR',True)
  ko=[s for s in seen if s[1]]; check('it knocks one out: remembered at once',done and len(seen)>=6 and any(s[1] and not s[2] for s in seen),seen)
  check('the last one is his ace: remembered too',done and flag(p,KO) and flag(p,ACE),(seen,done)); p.stop(save=False)
  p,seen,done=fight('RIVAL2',1,'FERALIGATR',False); check('another Pokemon of the species does not count',done and not flag(p,KO) and not flag(p,ACE),(seen,done)); p.stop(save=False)
  p,seen,done=fight('FALKNER',1,'FERALIGATR',True); check('other trainers do not count',done and not flag(p,KO),(seen,done)); p.stop(save=False)
  p,seen,done=fight('RIVAL1',4,'FERALIGATR',True); check('his battles in Johto count',done and flag(p,KO) and flag(p,ACE),(seen,done)); p.stop(save=False)
  # both fall together: the other path through the battle engine
  p,seen,done=fight('RIVAL1',1,'FERALIGATR',True,move='EXPLOSION',second='LUGIA')
  check('falling together with the enemy counts',done and flag(p,KO) and mon(p,0)[0]=='FERALIGATR' and not p.memory[SYM['wPartyMon1']+35],(seen,done)); p.stop(save=False)
  # Teddiursa evolves after the battle and is still the same one
  p,seen,done=fight('RIVAL1',1,'TEDDIURSA',True,level=29,exp=29999-1)
  for _ in range(120): press(p,'a',wait=20)
  for _ in range(40): press(p,'b',wait=20)
  check('it evolves after a battle and is still found',find(p)[:2]==(PARTY,'URSARING'),(find(p),mon(p,0))); p.stop(save=False)
