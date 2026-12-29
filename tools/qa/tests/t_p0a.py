import sys;sys.path.insert(0,sys.argv[1])
from jlib import *
TAG=SUFFIX or '_current'
def pos(pb): return (r(pb,'wXCoord'),r(pb,'wYCoord'))
# ---- P0-005: invalid object type
pb=base(); warp(pb,'GOLDENROD_DEPT_STORE_3F',6,3); press(pb,'up')
o=SYM['wMapObjects']+16*1+8; pb.memory[o]=(pb.memory[o]&0xf0)|0x0f
press(pb,'a',wait=120); pb.tick(120); p0=pos(pb)
press(pb,'left',hold=16,wait=40); press(pb,'left',hold=16,wait=40); p1=pos(pb)
check('P0-005 talking to an object with an invalid type does not crash',p1!=p0,f'pos before/after walking={p0}/{p1}')
# ---- P0-004: wObjectMasks after loading a map with few objects
pb=base(); m=pb.memory; b=SYM['wObjectMasks']
warp(pb,'GOLDENROD_DEPT_STORE_3F',6,3); pb.tick(60)
check('P0-004 object masks are valid after loading a map with 4 objects',all(m[b+i] in (0,0xff) for i in range(4)),[hex(m[b+i]) for i in range(4)])
# P0-002 is checked by calling ScriptCall directly in t_p0b.py.
# ---- P0-009c: enemy max HP < 4, then switch
pb=base(); own_mon(pb,1,'PIDGEY',10); strong(pb)
warp(pb,'ROUTE_32',18,16); d=['up','down'];k=0
while not r(pb,'wBattleMode') and k<600: press(pb,d[k%2],hold=16,wait=4);k+=1
for _ in range(60):   # wait for the menu: how long the first turn takes depends on the wild Pokemon
  if 'FIGHT' in screen_text(pb): break
  press(pb,'b',wait=40)
pb.tick(40); e=SYM['wEnemyMonHP']; m=pb.memory
for o in (0,2): m[e+o]=0; m[e+o+1]=3
press(pb,'up',wait=10); press(pb,'right',wait=20); press(pb,'a',wait=80)   # PKMN
press(pb,'down',wait=20); press(pb,'a',wait=60); press(pb,'a',wait=60)     # 2nd mon > SWITCH
frames_ok=False
for i in range(40):
  press(pb,'b',wait=40)
  if 'FIGHT' in screen_text(pb): frames_ok=True; break
shot(pb,f'p0_hp4{TAG}')
check('P0-009c switching against an enemy with max HP 3 does not freeze',frames_ok,f'active={MON.get(r(pb,"wCurPartySpecies"))}')
# P0-009e is checked in t_p0c.py.
