# Existing DVs, Day-Care Egg and roaming beasts survive an upgrade from the
# baseline ROM (Phase 1.8 save compatibility). Needs QA_BASE_ROM/QA_BASE_STATE.
import sys,os,shutil;sys.path.insert(0,sys.argv[1])
from saves import *
OLD=os.environ.get('QA_BASE_ROM'); BSTATE=os.environ.get('QA_BASE_STATE'); NEW=ROMPATH; SD=OUT
if not OLD: print('SKIP no baseline ROM'); sys.exit(0)
def snap(pb):
  m=pb.memory; g=lambda s,n=2,o=0: tuple(m[SYM[s]+o+i] for i in range(n))
  d={'party':party(pb)}
  for i in range(r(pb,'wPartyCount')): d[f'party{i}DVs']=g('wPartyMon1DVs',2,48*i)
  for k in ('wBreedMon1DVs','wBreedMon2DVs','wEggMonDVs','wRoamMon1DVs','wRoamMon2DVs'): d[k]=g(k)
  d['wRoamMon1HP']=r(pb,'wRoamMon1HP'); d['wRoamMon2HP']=r(pb,'wRoamMon2HP')
  d['breed']=(r(pb,'wBreedMon1Species'),r(pb,'wBreedMon2Species'),r(pb,'wEggMonSpecies'),r(pb,'wDayCareMan'),r(pb,'wDayCareLady'))
  return d
rom=f'{SD}/cs_old.gbc'; shutil.copy(OLD,rom)
for f in (rom+'.ram',rom+'.rtc'):
  if os.path.exists(f): os.remove(f)
pb=PyBoy(rom,window='null',sound_emulated=False); pb.set_emulation_speed(0); pb.load_state(open(BSTATE,'rb'))
give_test_mon(pb); own_mon(pb,1,'GYARADOS',30); own_mon(pb,2,'PIDGEY',10)
m=pb.memory; b=SYM['wPartyMon1']
m[b+48+21]=0xEA; m[b+48+22]=0xAA   # shiny Gyarados
m[b+96+21]=0x12; m[b+96+22]=0x34   # normal Pidgey
# Day-Care with a pre-generated egg, roaming beasts already met
for k,(sp,dv) in ((1,('DITTO',(0xEA,0xAA))),(2,('PIDGEY',(0x33,0x33)))):
  bb=SYM[f'wBreedMon{k}']; m[bb]=MONID[sp]; m[bb+21]=dv[0]; m[bb+22]=dv[1]; m[bb+31]=20
w(pb,'wDayCareMan',0b10000001); w(pb,'wDayCareLady',1); w(pb,'wEggMonSpecies',MONID['PIDGEY']); m[SYM['wEggMonDVs']]=0x9A; m[SYM['wEggMonDVs']+1]=0xBC
w(pb,'wRoamMon1Species',MONID['RAIKOU']); w(pb,'wRoamMon1HP',77); m[SYM['wRoamMon1DVs']]=0xEA; m[SYM['wRoamMon1DVs']+1]=0xAA
w(pb,'wRoamMon2Species',MONID['ENTEI']); w(pb,'wRoamMon2HP',0); m[SYM['wRoamMon2DVs']]=0x11; m[SYM['wRoamMon2DVs']+1]=0x22
s0=snap(pb); do_save(pb); pb.stop(save=True)
nr=f'{SD}/cs_new.gbc'; shutil.copy(NEW,nr); shutil.copy(rom+'.ram',nr+'.ram')
pb=PyBoy(nr,window='null',sound_emulated=False); pb.set_emulation_speed(0); boot_continue(pb); s1=snap(pb)
warp(pb,'NEW_BARK_TOWN',10,8); do_save(pb); pb.stop(save=True)
pb=PyBoy(nr,window='null',sound_emulated=False); pb.set_emulation_speed(0); boot_continue(pb); s2=snap(pb)
for k in s0:
  check(f'baseline save -> current ROM -> save -> reload keeps {k}',s0[k]==s1[k]==s2[k],f'{s0[k]} {s1[k]} {s2[k]}')
