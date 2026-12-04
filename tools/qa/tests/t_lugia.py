import sys;sys.path.insert(0,sys.argv[1])
from jlib import *
R=[]
def rep(n,ok,d=''): R.append(ok); print('PASS' if ok else 'FAIL',n,'|',d)
TEACH=('CIANWOOD_LUGIA_SPEECH_HOUSE',2,5,'up')
# before Radio Tower
pb=base(); t=talk(pb,*TEACH)
rep('before the Radio Tower: original legend, no quest, no wing', 'mythical' in t and 'grandpa' not in t and key_count(pb,'SILVER_WING')==0, t[:80])
# after Radio Tower, carving not seen
pb=base(); setevent(pb,'EVENT_CLEARED_RADIO_TOWER'); t=talk(pb,*TEACH)
rep('after the Radio Tower: quest starts, no wing yet', 'grandpa' in t and 'carving' in t and key_count(pb,'SILVER_WING')==0, t[:90])
# read carving in Whirl Island B2F
t=talk(pb,'WHIRL_ISLAND_B2F',8,26,'up'); shot(pb,'carving')
rep('carving readable next to the Lugia chamber door', getevent(pb,'EVENT_READ_WHIRL_ISLAND_CARVING') and 'guardian' in t, t[:90])
t=talk(pb,*TEACH); k1=key_count(pb,'SILVER_WING'); t2=talk(pb,*TEACH); k2=key_count(pb,'SILVER_WING')
rep('teacher gives the Silver Wing once', k1==1 and k2==1 and getevent(pb,'EVENT_GOT_SILVER_WING_IN_CIANWOOD'), f'after 1st={k1} after 2nd={k2}')
pb.save_state(open(f'{OUT}/silverwing.state','wb'))
# Pewter gramps: no duplicate, acknowledges
pb=new(f'{OUT}/silverwing.state'); seen=''
warp(pb,'PEWTER_CITY',26,17)
for i in range(200):
  w(pb,'wPlayerDirection',12); press(pb,'a',wait=30); s=screen_text(pb).replace('\n',' ')
  seen+=s
  if 'WING' in seen or 'JOHTO' in seen: break
for _ in range(20): seen+=screen_text(pb).replace('\n',' '); press(pb,'b',wait=40)
rep('Pewter old man: no second wing, mentions Cianwood', key_count(pb,'SILVER_WING')==1 and 'CIANWOOD' in seen, ' '.join(seen.split())[:100])
# Lugia: run, KO, catch
for action in ('run','ko','catch'):
  pb=new(f'{OUT}/silverwing.state')
  if action=='ko': strong(pb,999)
  warp(pb,'WHIRL_ISLAND_LUGIA_CHAMBER',9,6); press(pb,'up'); ok=until_battle(pb,40); pb.tick(900); e=enemy(pb)
  if action=='catch': use_master_ball(pb,'lugia'); res='caught'
  else: res=finish_result(pb,action)
  warp(pb,'WHIRL_ISLAND_LUGIA_CHAMBER',9,6); press(pb,'up'); again=until_battle(pb,30)
  exp=action!='catch'
  rep(f'Lugia lv40 {action}: {"stays" if exp else "gone"}', ok and e==('LUGIA',40) and again==exp and getevent(pb,'EVENT_FOUGHT_LUGIA')==(not exp), f'enemy={e} result={res} reappears={again} party={party(pb)}')
print('TOTAL',sum(R),'/',len(R))
