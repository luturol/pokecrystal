# Setup shared with tests/t_battlelvl2.py (executed up to its battle loop).
import sys;sys.path.insert(0,sys.argv[1])
from bag import *
pb=new(f'{OUT}/start.state'); give_test_mon(pb); set_mon(pb,0,'KADABRA',35)
n=36; exp=int(1.2*n**3-15*n**2+100*n-140)-1
b=SYM['wPartyMon1']; pb.memory[b+8]=exp>>16; pb.memory[b+9]=(exp>>8)&255; pb.memory[b+10]=exp&255
pb.memory[b+6]=pb.memory[SYM['wPlayerID']]; pb.memory[b+7]=pb.memory[SYM['wPlayerID']+1]
for i in range(38,48,2): pb.memory[b+i]=1; pb.memory[b+i+1]=200   # strong stats
warp(pb,'ROUTE_32',18,16); d=['up','down'];k=0
while not r(pb,'wBattleMode') and k<500: press(pb,d[k%2],hold=16,wait=4);k+=1
pb.tick(500); print('enemy',enemy(pb))
for i in range(120):
  t=screen_text(pb)
  if 'evolving' in t: shot(pb,'bl_evolving')
  if not r(pb,'wBattleMode') and i>10 and 'evolving' not in t and mon(pb,0)[0]!='KADABRA': break
  press(pb,'a',wait=40)
for _ in range(10): press(pb,'a',wait=40)
print('after battle',mon(pb,0)[:2]); shot(pb,'bl_end')
