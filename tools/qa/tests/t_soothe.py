import sys;sys.path.insert(0,sys.argv[1])
from bag import *
def hap(pb,slot): return pb.memory[SYM['wPartyMon1']+48*slot+27]
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
# vitamins at three tiers: slot0 without bell, slot1 with bell
for start,base in ((70,5),(150,3),(210,2)):
  res=[]
  for slot,item in ((0,None),(1,'SOOTHE_BELL')):
    pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_mon(pb,0,'EEVEE',30); set_mon(pb,1,'EEVEE',30,item or 0)
    for s in (0,1): pb.memory[SYM['wPartyMon1']+48*s+27]=start
    set_items(pb,[('HP_UP',3)]); use_item(pb,0,slot)
    res.append(hap(pb,slot)-start)
  exp=(base, base+(base+1)//2)
  rep(f'HP Up at friendship {start}: gain without/with bell', tuple(res)==exp, f'got {res} expected {list(exp)}')
# walking
pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_mon(pb,0,'EEVEE',30); set_mon(pb,1,'EEVEE',30,'SOOTHE_BELL')
for s in (0,1): pb.memory[SYM['wPartyMon1']+48*s+27]=0
warp(pb,'GOLDENROD_DEPT_STORE_3F',1,3)
for i in range(4800): press(pb,'right' if (i//13)%2==0 else 'left',hold=16,wait=2)
a,b=hap(pb,0),hap(pb,1)
rep('walking: bell holder gains ~1.5x', a>0 and abs(b/a-1.5)<0.2, f'without={a} with={b} ratio={b/max(a,1):.2f}')
print('TOTAL',sum(R),'/',len(R))
