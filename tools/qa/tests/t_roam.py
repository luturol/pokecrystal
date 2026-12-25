import sys;sys.path.insert(0,sys.argv[1])
from jlib import *
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
ROAMING=None
for l in open(f'{ROOT}/constants/battle_constants.asm'):
  pass
g,n=MAPS['ROUTE_32']
def place(pb,only=None):   # only: the other beast stays away, on Route 44
  for p in ('wRoamMon1','wRoamMon2'):
    a,b=(g,n) if only in (None,p) else MAPS['ROUTE_44']; w(pb,p+'MapGroup',a); w(pb,p+'MapNumber',b)
  w(pb,'wRoamMon1Species',MONID['RAIKOU']); w(pb,'wRoamMon2Species',MONID['ENTEI'])
  pb.memory[SYM['wRoamMon1Level']]=40; pb.memory[SYM['wRoamMon1Level']+7]=40
def find_roamer(pb,maxsteps=3000,only=None):
  d=['up','down']
  for k in range(maxsteps):
    place(pb,only)
    press(pb,d[k%2],hold=16,wait=4)
    if r(pb,'wBattleMode'):
      pb.tick(500)
      if enemy(pb)[0] in ('RAIKOU','ENTEI'): return enemy(pb)
      finish(pb,'run'); warp(pb,'ROUTE_32',18,16)
  return None
def roam_state(pb): return {p:(MON.get(r(pb,p+'Species')),r(pb,p+'HP'),(r(pb,p+'MapGroup'),r(pb,p+'MapNumber'))) for p in ('wRoamMon1','wRoamMon2')}
pb=base(); strong(pb,999); warp(pb,'ROUTE_32',18,16)
for _ in range(6):   # a beast can flee or use Roar before it is knocked out: meet it again
  e=find_roamer(pb); res=finish_result(pb,'ko')
  if res==0 or not e: break
  warp(pb,'ROUTE_32',18,16)
st=roam_state(pb)
slot='wRoamMon1' if e and e[0]=='RAIKOU' else 'wRoamMon2'
rep(f'{e} KO: keeps roaming with fresh HP', e and e[1]==40 and res==0 and st[slot][0]==e[0] and st[slot][1]>0 and st[slot][2]!=(0xff,0xff), f'result={res} state={st[slot]}')
pb.save_state(open(f'{OUT}/roam_ko.state','wb'))
# meet again, then catch
pb=new(f'{OUT}/roam_ko.state'); warp(pb,'ROUTE_32',18,16)
e2=None
for _ in range(10):
  e2=find_roamer(pb,only=slot)
  if e2 and e2[0]==e[0]: break
  finish(pb,'run'); warp(pb,'ROUTE_32',18,16)
php=None
if e2: 
  b=SYM['wEnemyMonHP']; php=(pb.memory[b]<<8|pb.memory[b+1], pb.memory[b+2]<<8|pb.memory[b+3])
use_master_ball(pb,'roam'); st=roam_state(pb)
rep(f'{e[0]} met again at full HP and caught: removed from roaming', e2 and e2[0]==e[0] and php[0]==php[1] and e[0] in party(pb) and st[slot][0] is None, f'enemy={e2} hp={php} party={party(pb)} state={st[slot]}')
print('TOTAL',sum(R),'/',len(R))
