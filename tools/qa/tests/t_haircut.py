import sys;sys.path.insert(0,sys.argv[1])
from bag import *
def hap(pb,slot=0): return pb.memory[SYM['wPartyMon1']+48*slot+27]
def money(pb): b=SYM['wMoney']; m=pb.memory; return m[b]<<16|m[b+1]<<8|m[b+2]
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
DAYS=['SUN','MON','TUE','WED','THU','FRI','SAT']
def haircut(pb,y):
  warp(pb,'GOLDENROD_UNDERGROUND',6,y); press(pb,'right'); h0=hap(pb); m0=money(pb)
  press(pb,'a',wait=60)
  for i in range(30):
    t=screen_text(pb)
    if 'YES' in t: press(pb,'a',wait=60); continue
    if 'TEST' in t and 'CANCEL' in t: press(pb,'a',wait=60); continue   # party menu: pick first mon
    press(pb,'a',wait=40)
  for _ in range(6): press(pb,'b',wait=30)
  return hap(pb)-h0, m0-money(pb)
for d in range(7):
  pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_mon(pb,0,'EEVEE',30); pb.memory[SYM['wPartyMon1']+27]=70
  b=SYM['wMoney']; pb.memory[b]=0; pb.memory[b+1]=0x27; pb.memory[b+2]=0x10   # 10000
  w(pb,'wStartDay',d); pb.tick(120)
  wd=r(pb,'wCurDay')%7
  warp(pb,'GOLDENROD_UNDERGROUND',6,14); pb.tick(60)
  vis=(not getevent(pb,'EVENT_GOLDENROD_UNDERGROUND_OLDER_HAIRCUT_BROTHER'), not getevent(pb,'EVENT_GOLDENROD_UNDERGROUND_YOUNGER_HAIRCUT_BROTHER'))
  older=haircut(pb,14); second=haircut(pb,15)
  if d==0: shot(pb,'haircut_sun')
  ok=vis==(True,True) and older[0]>0 and older[1]==500 and second==(0,0)
  rep(f'{DAYS[wd]}: both brothers present, older cuts, younger refuses (1/day)',ok,f'visible={vis} older(gain,cost)={older} younger={second}')
# next day the younger brother works
pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_mon(pb,0,'EEVEE',30); pb.memory[SYM['wPartyMon1']+27]=70
b=SYM['wMoney']; pb.memory[b+1]=0x27; pb.memory[b+2]=0x10; w(pb,'wStartDay',1); pb.tick(60)
y=haircut(pb,15); rep('younger brother cuts on Monday (closed in the original)',y[0]>0 and y[1]==300,f'(gain,cost)={y}')
print('TOTAL',sum(R),'/',len(R))
