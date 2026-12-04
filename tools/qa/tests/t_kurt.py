import sys;sys.path.insert(0,sys.argv[1])
from catch import *
ev=lambda pb,*es: {e.replace('EVENT_',''):getevent(pb,e) for e in es}
pb=new(f'{OUT}/start.state'); give_test_mon(pb)
for e in ('EVENT_BEAT_ELITE_FOUR','EVENT_CLEARED_SLOWPOKE_WELL','EVENT_KURT_GAVE_YOU_LURE_BALL'): setevent(pb,e)
# 1. GS Ball in Goldenrod
warp(pb,'GOLDENROD_CITY',15,28); press(pb,'up',hold=16,wait=200); press(pb,'up',hold=16,wait=60)
for _ in range(30): press(pb,'b',wait=40)
e1=ev(pb,'EVENT_GOT_GS_BALL_FROM_GOLDENROD_POKEMON_CENTER','EVENT_CAN_GIVE_GS_BALL_TO_KURT'); check('GS Ball given in the Goldenrod Pokemon Center after the Elite Four',all(e1.values()),e1)
# 2. give to Kurt
warp(pb,'KURTS_HOUSE',3,3); press(pb,'up'); shot(pb,'k1_house')
press(pb,'a'); 
for _ in range(15): press(pb,'b',wait=40)
shot(pb,'k2_gave'); check('GS Ball given to Kurt',getevent(pb,'EVENT_GAVE_GS_BALL_TO_KURT'))
# 2b. same day: Kurt still examining
warp(pb,'KURTS_HOUSE',3,7); 
for _ in range(3): press(pb,'up',hold=16,wait=20)
shot(pb,'k2b_sameday')
# 3. next day
w(pb,'wDailyFlags1',r(pb,'wDailyFlags1')&~1)
warp(pb,'KURTS_HOUSE',3,3); press(pb,'up'); shot(pb,'k3_nextday'); press(pb,'a')
for i in range(25):
  press(pb,'b',wait=40)
  if i==3: shot(pb,'k3_text')
shot(pb,'k3_kurtleft'); check('next day Kurt runs out: the forest is restless',getevent(pb,'EVENT_FOREST_IS_RESTLESS'),ev(pb,'EVENT_FOREST_IS_RESTLESS','EVENT_AZALEA_TOWN_KURT'))
# 4. leave house -> Azalea scene
for _ in range(6): press(pb,'down',hold=16,wait=20)
pb.tick(300); shot(pb,'k4_azalea')
for i in range(30):
  press(pb,'b',wait=40)
  if i==4: shot(pb,'k4_text')
pb.save_state(open(f'{OUT}/kurt_done.state','wb'))
# 5. Ilex shrine
warp(pb,'ILEX_FOREST',8,23); press(pb,'up'); 
ok=until_battle(pb,300); pb.tick(900); check('Ilex Forest shrine starts the Celebi battle',ok and enemy(pb)==('CELEBI',30),f'enemy={enemy(pb)} battletype={r(pb,"wBattleType")}')
use_master_ball(pb,'celebi')
for i in range(40):
  press(pb,'b',wait=40)
  if i==10: shot(pb,'k6_kurt_after')
check('Celebi caught',party(pb)[-1:]==['CELEBI'],party(pb))
