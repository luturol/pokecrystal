import sys,os,shutil;sys.path.insert(0,sys.argv[1])
from jlib import *
R=[]
def rep(n,ok,d=''): R.append(bool(ok)); print('PASS' if ok else 'FAIL',n,'|',d)
rom=f'{OUT}/roamsh{SUFFIX}.gbc'; shutil.copy(ROMPATH,rom)
for f in (rom+'.ram',rom+'.rtc'):
  if os.path.exists(f): os.remove(f)
g,n=MAPS['ROUTE_32']
def place(pb):
  w(pb,'wRoamMon1MapGroup',g); w(pb,'wRoamMon1MapNumber',n); w(pb,'wRoamMon1Species',MONID['RAIKOU'])
  w(pb,'wRoamMon2Species',0); w(pb,'wRoamMon2MapGroup',0xff); w(pb,'wRoamMon2MapNumber',0xff)
def find(pb,maxsteps=3000):
  d=['up','down']
  for k in range(maxsteps):
    place(pb); press(pb,d[k%2],hold=16,wait=4)
    if r(pb,'wBattleMode'):
      pb.tick(500)
      if enemy(pb)[0]=='RAIKOU': return True
      finish(pb,'run'); warp(pb,'ROUTE_32',18,16)
  return False
def edv(pb): return tuple(pb.memory[SYM['wEnemyMonDVs']+i] for i in range(2))
def rdv(pb): return tuple(pb.memory[SYM['wRoamMon1DVs']+i] for i in range(2))
pb=PyBoy(rom,window='null',sound_emulated=False); pb.set_emulation_speed(0); pb.load_state(open(f'{OUT}/start{SUFFIX}.state','rb'))
give_test_mon(pb); strong(pb,999)
place(pb); w(pb,'wRoamMon1Level',40); w(pb,'wRoamMon1HP',100); pb.memory[SYM['wRoamMon1DVs']]=0xEA; pb.memory[SYM['wRoamMon1DVs']+1]=0xAA
warp(pb,'ROUTE_32',18,16)
b=SYM['wPartyMon1']; pb.memory[b+42]=3; pb.memory[b+43]=0xe7   # faster than Raikou, so it cannot flee first
for attempt in range(12):   # it can flee several times in a row
  pb.tick(37*attempt); ok=find(pb); d1=edv(pb); mx=pb.memory[SYM['wEnemyMonMaxHP']+1]
  res=finish_result(pb,'ko')
  if r(pb,'wRoamMon1HP')!=100: break   # knocked out (a beast that fled keeps the HP it had)
  warp(pb,'ROUTE_32',18,16)
rep('initialized shiny Raikou keeps its DVs in battle', ok and d1==(0xEA,0xAA), f'enemy DVs={d1}')
rep('after a KO: still roaming, full HP stored, same DVs', res==0 and r(pb,'wRoamMon1Species')==MONID['RAIKOU'] and r(pb,'wRoamMon1HP')==mx and rdv(pb)==(0xEA,0xAA), f'result={res} hp={r(pb,"wRoamMon1HP")} max={mx} dvs={rdv(pb)}')
press(pb,'start',wait=40)
for _ in range(8):
  t=screen_text(pb).split('\n'); y=next(i for i,l in enumerate(t) if 'SAVE' in l); x=t[y].index('SAVE')
  if pb.memory[SYM['wTilemap']+y*20+x-1]==0xed: break
  press(pb,'down',wait=10)
press(pb,'a',wait=120)
for _ in range(6): press(pb,'a',wait=120)
pb.tick(300); pb.stop(save=True)
pb=PyBoy(rom,window='null',sound_emulated=False); pb.set_emulation_speed(0)
for i in range(300):
  pb.button('a',4); pb.tick(30)
  if r(pb,'wMapStatus')==2 and r(pb,'wMapGroup') and i>40: break
pb.tick(200)
rep('after save and reload: same roaming DVs and HP', rdv(pb)==(0xEA,0xAA) and r(pb,'wRoamMon1HP')==mx, f'dvs={rdv(pb)} hp={r(pb,"wRoamMon1HP")}')
w(pb,'wRepelEffect',0); warp(pb,'ROUTE_32',18,16); ok=find(pb); d2=edv(pb)
php=(pb.memory[SYM['wEnemyMonHP']+1],pb.memory[SYM['wEnemyMonMaxHP']+1])
rep('met again after reload: still shiny, same DVs, full HP', ok and d2==(0xEA,0xAA) and php[0]==php[1], f'dvs={d2} hp={php}')
print('TOTAL',sum(R),'/',len(R))
