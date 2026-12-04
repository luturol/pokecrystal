import sys;sys.path.insert(0,sys.argv[1])
from respawn import *
pb=new(f'{OUT}/start.state'); give_test_mon(pb)
setevent(pb,'EVENT_FOUGHT_ZAPDOS'); setevent(pb,'EVENT_RETURNED_MACHINE_PART')   # state left by the old bug
warp(pb,'POWER_PLANT',18,3); press(pb,'up'); ok=until_battle(pb,30); pb.tick(600)
print('PASS' if ok and enemy(pb)==('ZAPDOS',50) else 'FAIL','old save with the stray flag gets Zapdos back |',ok,enemy(pb) if ok else None)
