import sys;sys.path.insert(0,sys.argv[1])
from lib import *
pb=new()
home=MAPS['PLAYERS_HOUSE_2F']
for i in range(4000):
  pb.button('a',4); pb.tick(16)
  if i%400==0: shot(pb,f'boot{i}')
  if (r(pb,'wMapGroup'),r(pb,'wMapNumber'))==home and r(pb,'wMapStatus')==2 and r(pb,'wScriptRunning')==0 and i>50:
    pb.tick(200); print('in overworld at',i); break
shot(pb,'boot_end'); pb.save_state(open(f'{OUT}/start{SUFFIX}.state','wb'))
