import sys;sys.path.insert(0,sys.argv[1])
from respawn import *
cases=[('ZAPDOS','POWER_PLANT',18,3,'EVENT_RETURNED_MACHINE_PART','EVENT_CAUGHT_ZAPDOS'),
       ('MOLTRES','SILVER_CAVE_ROOM_2',22,6,None,'EVENT_FOUGHT_MOLTRES')]
for mon,mp,x,y,ev,flag in cases:
  for action in ('run','ko','catch'):
    pb=setup(mp,x,y,ev); e=encounter(pb)
    if action=='catch': use_master_ball(pb,mon+'_c')
    else: finish(pb,action)
    res=again(pb,mp,x,y)
    want_back=action!='catch'
    check(f'{mon} {action}: '+('appears again' if want_back else 'caught, then gone'),e[0] and e[1][0]==mon and res[0]==want_back and (action!='catch' or mon in party(pb)),f'first={e[1]} flag={getevent(pb,flag)} party={party(pb)} again={res}')
