# Phase 1.11.2: the game reads every trainer party from the two party banks.
# Every reader of the data is called for every trainer: ReadTrainerParty,
# GetTrainerName, SetTrainerBattleLevel and, for a sample, RandomPhoneMon.
# With QA_DUMP=<file> the loaded parties are also written there, to compare
# two ROMs byte by byte (DVs, stats, PP and money included).
import sys,re,json;sys.path.insert(0,sys.argv[1])
from callharness import *
def check(n,ok,d=''): print(('PASS' if ok else 'FAIL'),n,'|',d,flush=True)
src=open(f'{ROOT}/data/trainers/parties.asm').read()
CLS=re.findall(r'^\s*trainerclass (\w+)',open(f'{ROOT}/constants/trainer_constants.asm').read(),re.M)
MV={};k=0
for l in open(f'{ROOT}/constants/move_constants.asm'):
  m=re.match(r'\s*const (\w+)',l)
  if m: MV[m.group(1)]=k; k+=1
P=[]
for c,n,name,kind,body in re.findall(r'\t; (\w+) \((\d+)\)\n\tdb "([^"]*)@", (\w+)\n(.*?)\tdb -1',src,re.S):
  mons=[]
  for l in re.findall(r'^\tdb\s+([^;\n]+)',body,re.M):
    a=[x.strip() for x in l.split(',')]; it=a[2] if 'ITEM' in kind else None; mv=a[-4:] if 'MOVES' in kind else None
    mons.append((int(a[0]),a[1],it,mv))
  P.append((c,int(n),name,mons))
def txt(b):
  o=''
  for x in b:
    if x==0x50: break
    o+=chr(ord('A')+x-0x80) if 0x80<=x<0x9a else chr(ord('a')+x-0xa0) if 0xa0<=x<0xba else {0x7f:' ',0xe8:'.',0xe9:'&',0xe6:'?',0xe3:'-',**{0xf6+k:str(k) for k in range(10)}}.get(x,'#')
  return o
pb=base(); buf=__import__('io').BytesIO(); pb.save_state(buf)
bad=dict(party=[],name=[],level=[]); dump={}
A=('wOTPartyCount',8+48*6)
for i,(c,n,name,mons) in enumerate(P):
  def fresh():   # a called routine does not return to a running game: start again for each call
    buf.seek(0); pb.load_state(buf)
    w(pb,'wBattleMode',2); w(pb,'wOtherTrainerClass',CLS.index(c)); w(pb,'wTrainerClass',CLS.index(c)); w(pb,'wOtherTrainerID',n); w(pb,'wInBattleTowerBattle',0); w(pb,'wLinkMode',0)
  fresh()
  if (c,n)==('CAL',2):   # Mystery Gift: this party is read from the save, not from the ROM
    data=[z for lv,sp,_,_ in mons for z in (lv,MONID[sp],MV['TACKLE'],0,0,0)]+[255]
    bk,ad=BANKSYM['sMysteryGiftTrainer']
    pb.memory[0]=0x0a
    for z,v in enumerate(data): pb.memory[bk,ad+z]=v
  x=call(pb,'ReadTrainerParty',ei=True,max_frames=240,snap=(A,('wBattleReward',3)))
  d=x[A[0]]; got=[]
  for s in range(d[0]):
    o=d[8+48*s:]; it=mons[s][2] if s<len(mons) else None; mv=mons[s][3] if s<len(mons) else None
    got.append((o[31],MON.get(o[0]),it if it is None or it=='NO_ITEM' and o[1]==0 or ITEM.get(it)==o[1] else o[1],mv if mv is None or [MV[z] for z in mv]==o[2:6] else o[2:6]))
  if x.get('returned') is False or got!=mons: bad['party'].append((c,n,got[:1],mons[:1]))
  dump[f'{c} {n}']=[d,x['wBattleReward']]
  fresh(); y=call(pb,'Battle_GetTrainerName',ei=True,snap=(('wStringBuffer1',11),))
  if c!='CAL' and txt(y['wStringBuffer1'])!=name: bad['name'].append((c,n,name,txt(y['wStringBuffer1'])))
  fresh(); z=call(pb,'SetTrainerBattleLevel',ei=True,snap=(('wCurPartyLevel',1),))
  if z['wCurPartyLevel'][0]!=mons[0][0]: bad['level'].append((c,n,z['wCurPartyLevel'][0]))
if os.environ.get('QA_DUMP'): json.dump(dump,open(os.environ['QA_DUMP'],'w'))
check('every party loads as written (species, level, item, moves)',not bad['party'],f"{len(P)-len(bad['party'])}/{len(P)}; {bad['party'][:2]}")
check('every trainer name is read',not bad['name'],f"{len(P)-len(bad['name'])}/{len(P)}; {bad['name'][:3]}")
check("the battle transition gets the first Pokemon's level",not bad['level'],f"{len(P)-len(bad['level'])}/{len(P)}; {bad['level'][:3]}")
# the phone: a caller talks about one of its own Pokemon. One caller of each party bank.
con=re.findall(r'^\s*phone (\w+),\s*(\w+),',open(f'{ROOT}/data/phone/phone_contacts.asm').read(),re.M)
ids={}; cur=None
for l in open(f'{ROOT}/constants/trainer_constants.asm'):
  m=re.match(r'\s*(trainerclass|const) (\w+)',l)
  if m and m.group(1)=='trainerclass': cur=m.group(2); ids[cur]=[]
  elif m and cur: ids[cur].append(m.group(2))
tested=0; wrong=[]
for i,(c,t) in enumerate(con):
  if c=='TRAINER_NONE' or t not in ids.get(c,[]): continue
  n=ids[c].index(t)+1; mons=next(p[3] for p in P if p[0]==c and p[1]==n); seen=set()
  for seed in range(3):
    buf.seek(0); pb.load_state(buf); pb.tick(seed*3+1); w(pb,'wCurCaller',i)
    v=call(pb,'RandomPhoneMon',ei=True,snap=(('wNamedObjectIndex',1),)); seen.add(MON.get(v['wNamedObjectIndex'][0]))
  tested+=1
  if not seen<={m[1] for m in mons}: wrong.append((c,t,seen))
check('phone callers talk about their own Pokemon',tested>=20 and not wrong,f'{tested} callers; {wrong[:3]}')
