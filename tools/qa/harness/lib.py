import re,os
# Emulator QA harness for this fork. See tools/qa/README.md.
from pyboy import PyBoy
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.environ.get('QA_ROOT',os.path.abspath(os.path.join(HERE,'..','..','..')))
OUT=os.environ.get('QA_OUT',os.path.join(HERE,'..','out','current'))
os.makedirs(OUT,exist_ok=True)
ROMPATH=os.environ.get('QA_ROM',f'{ROOT}/pokecrystal.gbc')
SYMPATH=os.environ.get('QA_SYM',f'{ROOT}/pokecrystal.sym')
SUFFIX=os.environ.get('QA_SUFFIX','')
SYM={}
for l in open(SYMPATH):
  m=re.match(r'([0-9a-f]+):([0-9a-f]+) (\S+)',l)
  if m: SYM[m.group(3)]=int(m.group(2),16)
MAPS={};g=0;n=0
for l in open(f'{ROOT}/constants/map_constants.asm'):
  if re.match(r'\s*newgroup',l): g+=1;n=0
  m=re.match(r'\s*map_const (\w+),',l)
  if m: n+=1; MAPS[m.group(1)]=(g,n)
EV={};i=0
for l in open(f'{ROOT}/constants/event_flags.asm'):
  m=re.match(r'\s*const (EVENT_\w+)',l)
  if m: EV[m.group(1)]=i;i+=1
  elif re.match(r'\s*const_skip',l): i+=1
  else:
    m=re.match(r'\s*const_next (\d+)',l)
    if m: i=int(m.group(1))
MON={};k=0
for l in open(f'{ROOT}/constants/pokemon_constants.asm'):
  m=re.match(r'\s*const (\w+)',l)
  if m and k<251: k+=1; MON[k]=m.group(1)
def new(state=None):
  pb=PyBoy(ROMPATH,window='null',sound_emulated=False)
  pb.set_emulation_speed(0)
  if state:
    if SUFFIX and state.endswith('start.state'): state=state.replace('start.state',f'start{SUFFIX}.state')
    pb.load_state(open(state,'rb'))
  return pb
r=lambda pb,s: pb.memory[SYM[s]]
def w(pb,s,v,off=0): pb.memory[SYM[s]+off]=v
def setevent(pb,e,on=True):
  i=EV[e];a=SYM['wEventFlags']+i//8
  pb.memory[a]= (pb.memory[a]|(1<<(i%8))) if on else (pb.memory[a]&~(1<<(i%8)))
def getevent(pb,e): i=EV[e]; return bool(pb.memory[SYM['wEventFlags']+i//8]>>(i%8)&1)
def press(pb,b,n=1,hold=6,wait=20):
  for _ in range(n): pb.button(b,hold); pb.tick(hold+wait)
def warp(pb,mapc,x,y):
  g,n=MAPS[mapc]
  w(pb,'wMapGroup',g);w(pb,'wMapNumber',n);w(pb,'wXCoord',x);w(pb,'wYCoord',y)
  w(pb,'wDefaultSpawnpoint',0xff);w(pb,'hMapEntryMethod',0xf1);w(pb,'wMapStatus',1)
  pb.tick(240)
def shot(pb,name): pb.screen.image.save(f'{OUT}/{name}.png')
def party(pb): return [MON.get(pb.memory[SYM['wPartySpecies']+i]) for i in range(r(pb,'wPartyCount'))]
MONID={v:k for k,v in MON.items()}
def give_test_mon(pb,species='FERALIGATR'):
  m=pb.memory;b=SYM['wPartyMon1']
  for i in range(48): m[b+i]=0
  m[b]=MONID[species]; m[b+2]=0x21; m[b+23]=35; m[b+31]=100; m[b+27]=255
  m[b+34]=1;m[b+35]=44; m[b+36]=1;m[b+37]=44
  for i in range(38,48,2): m[b+i]=1;m[b+i+1]=0
  m[SYM['wPartyCount']]=1; m[SYM['wPartySpecies']]=MONID[species]; m[SYM['wPartySpecies']+1]=0xff
  for base in (SYM['wPartyMonNicknames'],SYM['wPartyMonOTs']):
    for i,c in enumerate([0x80+5,0x80+4,0x80+18,0x80+19,0x50,0x50]): m[base+i]=c  # "TEST"
  m[SYM['wNumBalls']]=1; m[SYM['wBalls']]=1; m[SYM['wBalls']+1]=99; m[SYM['wBalls']+2]=0xff
def until_battle(pb,maxi=200):
  for i in range(maxi):
    if r(pb,'wBattleMode'): pb.tick(300); return True
    press(pb,'a',wait=30)
  return False
def enemy(pb): return MON.get(r(pb,'wEnemyMonSpecies')), r(pb,'wEnemyMonLevel')
ITEM={};k=0
for l in open(f'{ROOT}/constants/item_constants.asm'):
  m=re.match(r'\s*const (\w+)',l)
  if m: ITEM[m.group(1)]=k; k+=1
  if 'NUM_ITEM_POCKET' in l or 'USE_SCRIPT_VAR' in l: break
def set_items(pb,items):
  m=pb.memory;b=SYM['wNumItems']; m[b]=len(items)
  for i,(it,q) in enumerate(items): m[b+1+2*i]=ITEM[it]; m[b+2+2*i]=q
  m[b+1+2*len(items)]=0xff
def count_item(pb,it):
  m=pb.memory;b=SYM['wNumItems']
  for i in range(m[b]):
    if m[b+1+2*i]==ITEM[it]: return m[b+2+2*i]
  return 0
def set_mon(pb,slot,species,level,item=0):
  m=pb.memory;b=SYM['wPartyMon1']+48*slot
  if slot>=r(pb,'wPartyCount'):
    for i in range(48): m[b+i]=0
    m[b+2]=0x21; m[b+23]=35
    for i in range(34,48,2): m[b+i]=0;m[b+i+1]=50
    for base in (SYM['wPartyMonNicknames']+11*slot,SYM['wPartyMonOTs']+11*slot):
      for i,c in enumerate([0x80+5,0x80+4,0x80+18,0x80+19,0x50,0x50]): m[base+i]=c
    m[SYM['wPartyCount']]=slot+1
  m[b]=MONID[species]; m[b+1]=ITEM[item] if item else 0; m[b+31]=level
  m[SYM['wPartySpecies']+slot]=MONID[species]; m[SYM['wPartySpecies']+r(pb,'wPartyCount')]=0xff
def mon(pb,slot): b=SYM['wPartyMon1']+48*slot; return MON.get(pb.memory[b]),pb.memory[b+31],pb.memory[b+1]

_CHECKS=[]
def check(name,ok,detail=''):
  """Report one test result as a PASS or FAIL line (read by tools/qa/run.py)."""
  ok=bool(ok); _CHECKS.append(ok)
  print('PASS' if ok else 'FAIL',name,'|',detail,flush=True)
  return ok
